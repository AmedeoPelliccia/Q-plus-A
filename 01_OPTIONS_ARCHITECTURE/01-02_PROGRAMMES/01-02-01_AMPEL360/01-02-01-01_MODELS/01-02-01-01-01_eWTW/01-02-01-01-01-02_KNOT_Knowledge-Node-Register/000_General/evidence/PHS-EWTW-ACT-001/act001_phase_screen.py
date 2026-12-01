#!/usr/bin/env python3
"""Reproduce the class-D actuation screening CSV. No external dependencies.

python3 -I act001_phase_screen.py > eWTW-ACT-001_phase-screen_2026-11-28.csv
python3 -I act001_phase_screen.py --check eWTW-ACT-001_phase-screen_2026-11-28.csv

Powers are conditional branch motion increments at the actuator/pump feeder.
The CSV omits hydraulic standby, holding power and control electronics. A missing
number is unknown; "no_scheduled_motion" explicitly means motion increment only.
"""
import argparse
import csv
import io
import math
import sys
from dataclasses import dataclass
from pathlib import Path

KT = 1852 / 3600
G = 9.80665
SAMPLES = 720
# Illustrative, equal efficiencies deliberately expose missing component maps.
OPTIONS = ('A', 'B', 'C')

@dataclass(frozen=True)
class Settings:
    eta_a: float = 0.70
    eta_b: float = 0.70
    eta_c: float = 0.70
    hinge_bias: float = 0.0

    def efficiency(self, option):
        return {'A': self.eta_a, 'B': self.eta_b, 'C': self.eta_c}[option]
# Assumed ISA dynamic pressure at which full-travel restoring torque equals
# the comparator stall moment. This is a calibration assumption, NOT donor data.
REFERENCE_Q_PA = 12_000

@dataclass(frozen=True)
class Case:
    phase: str
    altitude_ft: int
    tas_kt: int
    seconds: int
    cmd: str

# Reference windows, not trajectory segments validated for the 1,100-km mission.
# Main stream uses nominal-phase inputs. ESS cases are mutually exclusive examples.
CASES = (
    Case("stand", 0, 0, 1200, "idle"),
    Case("preflight_surface_check", 0, 0, 60, "idle"),
    Case("taxi_out", 0, 15, 600, "idle"),
    Case("takeoff", 0, 125, 120, "takeoff"),
    Case("climb", 15000, 240, 780, "climb"),
    Case("cruise", 31000, 360, 3600, "cruise"),
    Case("descent", 10000, 220, 1020, "descent"),
    Case("initial_approach", 4500, 155, 300, "initial"),
    Case("final_approach", 1500, 130, 300, "final"),
    Case("rollout", 0, 80, 60, "final"),
    Case("rejected_takeoff", 0, 120, 60, "idle"),
    Case("taxi_in", 0, 15, 480, "idle"),
    Case("hold_example", 5000, 170, 2700, "initial"),
    Case("go_around_example", 2500, 150, 120, "takeoff"),
    Case("lost_normal_descent", 10000, 220, 1500, "descent"),
    Case("lost_normal_approach", 1500, 130, 300, "final"),
    Case("lost_normal_pulse_5s", 10000, 220, 5, "final"),
    Case("lost_normal_rollout", 0, 80, 60, "idle"),
)
# Inspired by Lampl et al. (2017) Table 2 / Lampl thesis Table 4.2.
# Entry is (frequency Hz, aileron positive/negative fraction of assumed travel,
# symmetric elevator/rudder fraction, one-sided flight-spoiler fraction).
COMMANDS = {
    "idle": (0, 0, 0, 0, 0),
    "takeoff": (0.4, 0.12, 0.12, 0.20, 0.12),
    "climb": (0.4, 0.12, 0.12, 0.20, 0.12),
    "cruise": (0.2, 0.12, 0.12, 0.20, 0.12),
    "descent": (0.3, 0.12, 0.12, 0.20, 0.12),
    "initial": (0.3, 0.12, 0.12, 0.20, 0.12),
    "final": (0.4, 0.32, 0.40, 0.50, 0.30),
}
# Boggero Table 20 regional analogue counts and stall moments. Assumed travel.
SURFACES = {
    "ailerons": (2, 4200, 25),
    "elevators": (2, 7600, 25),
    "rudder": (1, 8200, 30),
    "flight_spoilers": (4, 4200, 45),
}
# Fractions, stroke times, movements and efficiencies outside cited source
# design tables are hypotheses. An option label indicates a hypothetical family.
UTILITY = ("high_lift", "pitch_trim", "gear_retract", "gear_extend",
           "gear_alternate_release", "gear_doors_locks", "ground_spoilers",
           "wheel_brakes", "nose_steering", "passenger_cargo_doors")
SAMPLES_AT = tuple((i + 0.5) / SAMPLES for i in range(SAMPLES))
FIELDS = ("phase", "screen_option", "evidence_class", "function", "status", "basis", "alt_ft",
          "tas_kt", "phase_s", "active_s", "dynamic_q_Pa", "unit_count", "eta_scenario", "torque_bias_fraction",
          "mechanical_positive_mean_kW", "backdrive_mean_kW", "motion_bus_mean_kW",
          "motion_bus_peak_kW", "motion_bus_energy_kWh")

def dynamic_pressure(case):
    temperature = 288.15 - 0.0065 * case.altitude_ft * 0.3048
    pressure = 101325 * (temperature / 288.15) ** 5.25588
    return 0.5 * pressure / (287.05287 * temperature) * (case.tas_kt * KT) ** 2

def bus_power(option, mechanical, capacity_power, settings):
    # A models a constant-pressure double-acting servo and an electric pump
    # following flow with no accumulator. B/C drive positive load on demand.
    # Overrunning motion is dissipated locally; no regeneration is credited.
    if option == "A":
        return capacity_power / settings.efficiency(option)
    return max(0.0, mechanical) / settings.efficiency(option)

def surface_trace(case, option, name, settings):
    count, stall, travel = SURFACES[name]
    if case.phase.startswith("lost_normal"):
        # Unproven minimum set: single active surface per axis, no spoiler.
        count = 0 if name == "flight_spoilers" else 1
    freq, aplus, aminus, primary, spoiler = COMMANDS[case.cmd]
    limits = {"ailerons": (-aminus, aplus), "elevators": (-primary, primary),
              "rudder": (-primary, primary), "flight_spoilers": (0, spoiler)}
    lo, hi = limits[name]
    angle = math.radians(travel)
    midpoint = (hi + lo) * angle / 2
    amplitude = (hi - lo) * angle / 2
    stiffness = stall / angle * dynamic_pressure(case) / REFERENCE_Q_PA
    omega = 2 * math.pi * freq
    trace = []
    for t in SAMPLES_AT:
        theta = 2 * math.pi * t
        displacement = midpoint + amplitude * math.sin(theta)
        rate = amplitude * omega * math.cos(theta)
        torque = stiffness * (displacement + settings.hinge_bias * angle)
        if abs(torque) > stall:
            raise ValueError(f"{case.phase}/{name}: assumed torque exceeds comparator capacity")
        mech = count * torque * rate
        bus = bus_power(option, mech, count * stall * abs(rate), settings)
        trace.append((mech, bus))
    return count, trace

def add_row(case, option, name, status, basis, count=None, trace=None, active_s=None):
    row = dict(phase=case.phase, screen_option=option, evidence_class="D", function=name, status=status,
               basis=basis, alt_ft=case.altitude_ft, tas_kt=case.tas_kt, phase_s=case.seconds,
               dynamic_q_Pa=round(dynamic_pressure(case), 3), unit_count=count, active_s=active_s)
    if trace is None:
        return row
    if not 0 <= active_s <= case.seconds:
        raise ValueError(f"Invalid active time for {case.phase}/{name}")
    # Surface traces span one complete cycle repeated in the window. Event traces
    # span one complete stroke, with active_s counting all such strokes in phase.
    duty = active_s / case.seconds
    mechanical, bus = zip(*trace)
    mean = sum(bus) / len(bus) / 1000 * duty
    row.update(mechanical_positive_mean_kW=sum(max(0, w) for w in mechanical) / len(bus)/1000*duty,
               backdrive_mean_kW=sum(max(0, -w) for w in mechanical) / len(bus)/1000*duty,
               motion_bus_mean_kW=mean, motion_bus_peak_kW=max(bus)/1000,
               motion_bus_energy_kWh=mean * case.seconds / 3600)
    for field in FIELDS[-5:]:
        row[field] = round(row[field], 7)
    return row

def inactive(case, option, name, note="no_command_in_selected_schedule"):
    return add_row(case, option, name, "no_scheduled_motion", note, trace=[(0,0)], active_s=0)

def unknown(case, option, name, note):
    return add_row(case, option, name, "unquantified", note)

def gear_stroke(case, option, name, settings):
    # Three legs in unison, nominal 90 degree travel with smooth speed. Boggero
    # Table 21 reference moments; load shape and opposing losses are assumptions.
    duration = 13
    capacity = 1600 + 2 * 8900
    retract = name == "gear_retract"
    trace = []
    for t in SAMPLES_AT:
        angle = math.pi / 4 * (1 - math.cos(math.pi*t))
        rate = math.pi ** 2 / (4 * duration) * math.sin(math.pi*t)
        if not retract:
            angle = math.pi / 2 - angle
            rate = -rate
        required = capacity * (math.sin(angle) + math.copysign(0.2, rate))
        mech = required * rate
        trace.append((mech, bus_power(option, mech, 1.2 * capacity * abs(rate), settings)))
    return add_row(case, option, name, "motion_only_D", "Boggero_T21_90deg_13s_20pct_resist",
                   3, trace, duration)

def smooth_event(case, option, name, capacity_work, load_fraction, duration, count, note, settings):
    # Smooth rate with peak pi/2 times the duration-average; constant resisting
    # generalized load. capacity_work already includes all moving units per event.
    trace = []
    for t in SAMPLES_AT:
        hydraulic = capacity_work * (math.pi/2) * math.sin(math.pi*t) / duration
        mechanical = load_fraction * hydraulic
        trace.append((mechanical, bus_power(option, mechanical, hydraulic, settings)))
    return add_row(case, option, name, "motion_only_D", note, trace=trace, active_s=count*duration)

def utility_row(case, option, name, settings):
    phase = case.phase
    if name == "gear_retract" and phase in ("climb", "go_around_example"):
        return gear_stroke(case, option, name, settings)
    if name == "gear_extend" and phase == "initial_approach":
        return gear_stroke(case, option, name, settings)
    if name == "high_lift" and phase in ("taxi_out", "climb", "initial_approach", "go_around_example"):
        # Eq. 17 of Lampl et al. fits combined installed PCU power in watts from tonnes.
        # Nominal reference mass 44.1 t. Assumed average working power = 45% of the
        # fit over a 20 s stroke. Size the reference flow so its smooth peak matches
        # the fitted corner power under full load.
        rating = 1196.9 * 44.1**0.5551
        duration = 20
        capacity_work = rating * duration * 2 / math.pi
        return smooth_event(case, option, name, capacity_work, 0.45 * math.pi/2,
                            duration, 1, "Lampl_eq17_44.1t_20s_45pct_average", settings)
    if name == "nose_steering" and phase in ("taxi_out","taxi_in"):
        # Boggero 8.5 kNm estimated steering moment, 30deg sweeps ×2 assumed;
        # assumed resisting torque half the reference, 8 s per sweep.
        return smooth_event(case, option, name, 8500*math.radians(30), 0.5, 8, 2,
                            "Boggero_8.5kNm_2x30deg_sweep", settings)
    if name == "pitch_trim":
        return unknown(case, option, name, "trim_device_and_position_hold_schedule_open")
    if name == "wheel_brakes" and phase == "lost_normal_rollout":
        return unknown(case, option, name, "ELA_E02_independent_source_energy_hold_and_modulation_unproved")
    if name == "wheel_brakes" and phase == "rejected_takeoff":
        return unknown(case, option, name, "RTO_brake_application_antiskid_energy_and_survivor_open")
    if name == "wheel_brakes" and phase in ("stand","taxi_out","takeoff","rollout","taxi_in"):
        return unknown(case, option, name, "clamp_release_antiskid_and_hold_trace_required")
    if name == "nose_steering" and phase in ("takeoff","rollout","lost_normal_rollout","rejected_takeoff"):
        return unknown(case, option, name, "steering_handover_and_slew_unknown")
    if name == "passenger_cargo_doors" and phase == "stand":
        return unknown(case, option, name, "door_count_manual_or_powered_and_load_unknown")
    if name == "gear_alternate_release" and phase == "lost_normal_approach":
        return unknown(case, option, name, "ELA_E01_preexisting_allowance_not_properties_of_drive")
    if name == "gear_doors_locks" and phase in ("climb","initial_approach","go_around_example","lost_normal_approach"):
        return unknown(case, option, name, "release_latch_door_torque_and_sequence_unknown")
    if name == "ground_spoilers" and phase in ("rollout","lost_normal_rollout","rejected_takeoff","preflight_surface_check"):
        return unknown(case, option, name, "deployment_angle_aerodynamic_load_and_slew_unknown")
    if name == "high_lift" and phase == "lost_normal_approach":
        return unknown(case, option, name, "minimum_landing_configuration_unproven_ELA_E03")
    return inactive(case, option, name)

def worksheet(settings):
    rows = []
    for case in CASES:
        for option in OPTIONS:
            if case.phase in ("preflight_surface_check", "rejected_takeoff","lost_normal_rollout"):
                # Preflight commands real strokes; q=0 alone would conceal inertial,
                # friction and gust loads. Refused takeoff and unpowered rollout need
                # their own retained surfaces and speed-dependent stopping histories.
                functions = (*SURFACES, "surface_subtotal_in_phase")
                reasons = {"preflight_surface_check": "surface_sweep_order_ramp_friction_wind_unknown",
                           "rejected_takeoff": "control_inputs_through_abort_and_stop_unknown",
                           "lost_normal_rollout": "retained_surfaces_through_safe_stop_unknown"}
                rows.extend(unknown(case, option, name, reasons[case.phase]) for name in functions)
            else:
                traces = []
                for name in SURFACES:
                    count, trace = surface_trace(case, option, name, settings)
                    if not count or case.cmd == "idle":
                        rows.append(inactive(case, option, name))
                    else:
                        rows.append(add_row(case, option, name, "motion_only_D", "regional_stall_Lampl_duty_D_restoring_load",
                                            count, trace, case.seconds))
                    # Credit no exchange between independently powered axes. The coincident
                    # electrical column sums branch input after rectification.
                    traces.append(trace)
                summed = [(sum(max(0, point[0]) for point in sample), sum(point[1] for point in sample))
                          for sample in zip(*traces)]
                subtotal = add_row(case, option, "surface_subtotal_in_phase", "overlapping_subtotal_D",
                                   "same_clock_four_branches_do_not_add_to_individual_rows", trace=summed,
                                   active_s=0 if case.cmd == "idle" else case.seconds)
                subtotal["backdrive_mean_kW"] = round(sum(sum(max(-m,0) for m,_ in tr)/len(tr)
                                                           for tr in traces)/1000,7)
                rows.append(subtotal)
            rows.extend(utility_row(case, option, fn, settings) for fn in UTILITY)
            rows.append(unknown(case, option, "standby_and_holding",
                                "pump_idle_leakage_or_drive_holding_thermal_and_controller_loads"))
    for row in rows:
        row["eta_scenario"] = settings.efficiency(row["screen_option"])
        row["torque_bias_fraction"] = settings.hinge_bias
    return rows

def render(settings):
    rows = worksheet(settings)
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()

def verify(text):
    rows = list(csv.DictReader(io.StringIO(text)))
    expected = {(c.phase, o, f) for c in CASES for o in OPTIONS
                for f in (*SURFACES, *UTILITY, "surface_subtotal_in_phase", "standby_and_holding")}
    assert len(rows) == len(expected)
    assert {(r["phase"],r["screen_option"],r["function"]) for r in rows} == expected
    for row in rows:
        if row["status"] == "unquantified":
            assert all(not row[f] for f in FIELDS[-5:])
            continue
        p = float(row["motion_bus_mean_kW"])
        peak = float(row["motion_bus_peak_kW"])
        energy = float(row["motion_bus_energy_kWh"])
        assert 0 <= p <= peak + 1e-7
        assert math.isclose(energy, p*float(row["phase_s"])/3600, abs_tol=1.1e-7)
    return len(rows)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", type=Path, metavar="CSV")
    for option in OPTIONS:
        parser.add_argument("--eta-" + option.lower(), type=float, default=0.70,
                            help="assumed conversion efficiency, greater than zero and at most one")
    parser.add_argument("--hinge-bias", type=float, default=0,
                        help="steady aero hinge torque as a fraction of donor stall torque at reference q")
    opts = parser.parse_args()
    settings = Settings(opts.eta_a, opts.eta_b, opts.eta_c, opts.hinge_bias)
    if not all(0 < settings.efficiency(o) <= 1 for o in OPTIONS):
        parser.error("efficiency must be in (0, 1]")
    if not math.isfinite(opts.hinge_bias):
        parser.error("hinge bias must be finite")
    text = render(settings)
    row_count = verify(text)
    if opts.check is None:
        sys.stdout.write(text)
    else:
        if opts.check.read_bytes() != text.encode("utf-8"):
            raise SystemExit("CSV differs from regenerated result")
        print(f"Verified {row_count} rows, phase energies, case inventory and byte-for-byte replay.")
