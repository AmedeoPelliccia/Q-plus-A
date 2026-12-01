#!/usr/bin/env python3
"""Checks of the assessment of four research reports, a cross-check and its addendum on KNOT-EWTW-ACT-001 (actuation and
utility power).

Version 0.3.0, 2026-11-28. Standard library only. Deterministic. Plan first, then application:
without --write nothing is changed.

    python3 -I act001_assessment_checks.py --inputs DIR [--register YAML]
    python3 -I act001_assessment_checks.py --inputs DIR [--register YAML] --check ASSESSMENT
    python3 -I act001_assessment_checks.py --inputs DIR [--register YAML] --write ASSESSMENT

DIR holds the copies of the inputs in the folders in_act, in_act_B, in_act_C, in_act_D, in_act_X and archive,
and report A 0.2.1 with its companions. Report D's worksheet and the cross-check's script are never executed here.
YAML is the register's essential-loads.yaml; without it the values below, copied from it, are used.

Report D's worksheet is read as data and never executed here. Its rows of motion are recomputed with
formulas written in this file: closed forms where they exist, a fine quadrature of 100,000 points where
they do not. Every printed figure is plane P3.
"""
import csv
import hashlib
import math
import os
import re
import sys

VERSION = "0.3.0"
BEGIN, END = "<!-- recomputed:begin -->", "<!-- recomputed:end -->"

A_OLD = "archive/KNOT-EWTW-ACT-001_research-report_actuation-and-utility-power_2026-11-28_v0.1.0.md"
A_MID = "archive/KNOT-EWTW-ACT-001_research-report_actuation-and-utility-power_2026-11-28_v0.2.0.md"
A_NEW = "KNOT-EWTW-ACT-001_research-report_actuation-and-utility-power_2026-11-28.md"
INPUTS = {
    A_OLD: "5aa47b442f12c93eaed8eae17c7d5a0713f807cbd54d0934034062c2792cb969",
    "archive/act001_derived_figures_v0.1.0.py": "8a4fa1f0ab0ba59f340cbfd4d1e20613fa19114341123eb18997fef72acd9b75",
    A_MID: "e06f666dca79f8f9910d479bbd7a6c46cee7ec103d0293c35e783c6bfde77aa6",
    "archive/act001_derived_figures_v0.2.0.py": "c998da51b5c73b870c72cc479d818a13c20cbd3c71ef0b30195c20461712dfb9",
    "act001_report_A_v020_patch.py": "c0708f6e4d90e689fbb30ed111d7a2206cfc59b6a2034a877134fd78f778767a",
    A_NEW: "00e1c6881e88a1e5b5e9de1026f2cd787c6d01772716d949fc579bc4795f706b",
    "act001_derived_figures.py": "5a6a9d9784c227b4e09579bbd02f56b9f206b38e8356621263a7aca8763d87ca",
    "act001_report_A_v021_patch.py": "b9d0ede3d522b50456861584a20affbd548739da2d8cf8a767f1380272d1fa3a",
    "in_act/7b5f6044-attachment.txt": "57f438ea95d7bdb746dac58bb13953fa3d2b987dfe26f282e96dd38bab171215",
    "in_act_B/7f5d0bab-attachment.txt": "1cce11d5dbf88fa4eb61072d17ff0602c40416a362061f7fafa229ae945177f3",
    "in_act_C/0a683f89-attachment.txt": "e5f9952ce7572bdf8bc3b224fda8a98ae1757ebec8da0e09eda23560f5975480",
    "in_act_D/6589a8d3-eWTW-ACT-001_public-research_2026-11-28.md":
        "12457e56fbf7ebfddc3962c57cc4d3696d2b906cf96758c463cff619c679b1da",
    "in_act_D/9043e453-act001_phase_screen.py": "6df4b8b20927e7c618800fec5dfd233ad7fe76d285cf6d0082851e4b7ae15108",
    "in_act_D/be84f061-eWTW-ACT-001_phase-screen_2026-11-28.csv":
        "5c13849a44b937d377133b9d09eb85c530a527f8273dbee9bd6955e079333e9f",
    "in_act_X/1d283360-eWTW-ACT-001_cross-check-A_2026-11-28.md":
        "a451f4e5518e4a8da87b27760dd6647746b58f317837123b20e1ee5610991fe8",
    "in_act_X/99e8160e-act001_crosscheck_A.py": "307479dde097fec8c5a90322d87d5a099f9a172d5bebee2fb8af3aa73b02821c",
    "in_act_X/32c98424-eWTW-ACT-001_cross-check-X_source-addendum_2026-11-28.md":
        "47cc47132849460761d4758af157967f95683c76536011f30ce6d32a1ac37242",
}
X_PRIME_LOCATOR = (2.05, 22.44, 1.14, 12.44)   # the addendum's approach row: FC and EMP, Maximum then Minimum Load
X_TEXT_SHA = "c74bfc0af0393aba722f3a77bd4aa1dcf2b7b861ae75d69c5ee13463c7f312c6"   # the text X says it reviewed

# Honeywell for NASA, NASA/CR-2007-214461/VOL1, Table 2, as read (eleven segments, kW taken).
HW_SEGMENTS = ("gate", "engine start", "taxi-out", "take-off", "climb", "cruise", "approach", "flap deploy",
               "emergency (RAT)", "taxi-in", "ground maintenance")
HW_MIN = (None, None, 10, 1, 19, 175, 20, 3, None, 10, None)
HW_FC_UP = (2.05, 2.05, 9.09, 2.05, 11.14, 2.05, 2.05, 11.14, 2.05, 9.09, 0.0)
HW_FC_LO = (0.0, 0.0, 5.05, 1.14, 6.18, 1.14, 1.14, 6.18, 1.14, 5.05, 0.0)
HW_EMP_UP = (0.0, 16.78, 16.78, 22.44, 22.40, 5.56, 22.44, 22.44, 5.56, 16.80, 16.78)
HW_EMP_LO = (0.0, 0.0, 9.33, 12.44, 12.44, 3.11, 12.44, 12.44, 3.11, 9.33, 9.33)
CSV_NAME = "in_act_D/be84f061-eWTW-ACT-001_phase-screen_2026-11-28.csv"

# Register, ELA-EWTW-ESS-001/essential-loads.yaml: the loads that hold always, W (low, nominal, high).
ELA_ALWAYS = {
    "L01": (100, 180, 300), "L02": (60, 120, 200), "L03": (300, 550, 900), "L04": (20, 40, 80),
    "L05": (30, 60, 120), "L06": (40, 70, 120), "L07": (25, 45, 80), "L08": (30, 60, 120),
    "L09": (150, 300, 600), "L10": (600, 1500, 5000), "L11": (100, 250, 500), "L12": (80, 150, 300),
    "L13": (30, 50, 100), "L14": (150, 350, 700), "L15": (60, 120, 250), "L16": (0, 150, 400),
    "L17": (20, 60, 200), "L18": (30, 60, 120), "L19": (20, 40, 80), "L20": (20, 35, 60),
}
E04 = ((1500, 4000, 10000), 5, 20)          # W, s, count
DISTRIBUTION_EFFICIENCY = 0.90

# Report D's scenario, as data. The formulas below are this file's own.
KT = 1852 / 3600
Q_REF = 12_000.0
ETA = 0.70
PHASES = {  # phase: (alt ft, tas kt, seconds, command)
    "stand": (0, 0, 1200, "idle"), "preflight_surface_check": (0, 0, 60, "idle"),
    "taxi_out": (0, 15, 600, "idle"), "takeoff": (0, 125, 120, "takeoff"), "climb": (15000, 240, 780, "climb"),
    "cruise": (31000, 360, 3600, "cruise"), "descent": (10000, 220, 1020, "descent"),
    "initial_approach": (4500, 155, 300, "initial"), "final_approach": (1500, 130, 300, "final"),
    "rollout": (0, 80, 60, "final"), "rejected_takeoff": (0, 120, 60, "idle"), "taxi_in": (0, 15, 480, "idle"),
    "hold_example": (5000, 170, 2700, "initial"), "go_around_example": (2500, 150, 120, "takeoff"),
    "lost_normal_descent": (10000, 220, 1500, "descent"), "lost_normal_approach": (1500, 130, 300, "final"),
    "lost_normal_pulse_5s": (10000, 220, 5, "final"), "lost_normal_rollout": (0, 80, 60, "idle"),
}
COMMANDS = {"takeoff": (0.4, 0.12, 0.12, 0.20, 0.12), "climb": (0.4, 0.12, 0.12, 0.20, 0.12),
            "cruise": (0.2, 0.12, 0.12, 0.20, 0.12), "descent": (0.3, 0.12, 0.12, 0.20, 0.12),
            "initial": (0.3, 0.12, 0.12, 0.20, 0.12), "final": (0.4, 0.32, 0.40, 0.50, 0.30)}
SURFACES = {"ailerons": (2, 4200, 25), "elevators": (2, 7600, 25), "rudder": (1, 8200, 30),
            "flight_spoilers": (4, 4200, 45)}
GEAR_MOMENT, GEAR_T = 1600 + 2 * 8900, 13.0
HIGH_LIFT_W, HIGH_LIFT_T = 1196.9 * 44.1 ** 0.5551, 20.0
STEER_WORK, STEER_T, STEER_N = 8500 * math.radians(30), 8.0, 2
N = 100_000


def f(x, n):
    return f"{x:,.{n}f}"


def row(*c):
    return "| " + " | ".join(str(x) for x in c) + " |"


def head(*c):
    return [row(*c), "|" + "---|" * len(c)]


def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        h.update(fh.read())
    return h.hexdigest()


def ela_values(register):
    if not register:
        return ELA_ALWAYS, "values copied into this file"
    out = {}
    pat = re.compile(r"id: (L\d\d),.*?power_w: \{low: (\d+), nominal: (\d+), high: (\d+)\}, duty: ([\d.]+),"
                     r" feeds: \d+, when: (\w+)")
    for line in open(register, encoding="utf-8"):
        m = pat.search(line)
        if m and m.group(6) == "always" and float(m.group(5)) == 1.0:
            out[m.group(1)] = tuple(int(m.group(i)) for i in (2, 3, 4))
    return out, "read from the register"


def q_isa(alt_ft, tas_kt):
    t = 288.15 - 0.0065 * alt_ft * 0.3048
    p = 101325 * (t / 288.15) ** 5.25588
    return 0.5 * p / (287.05287 * t) * (tas_kt * KT) ** 2


def surface_series(phase, name):
    """Mechanical power over one cycle, N points, for one surface type; and its unit count."""
    alt, tas, _, cmd = PHASES[phase]
    count, stall, travel = SURFACES[name]
    if phase.startswith("lost_normal"):
        count = 0 if name == "flight_spoilers" else 1
    fr, ap, am, pr, sp = COMMANDS[cmd]
    lo, hi = {"ailerons": (-am, ap), "elevators": (-pr, pr), "rudder": (-pr, pr), "flight_spoilers": (0, sp)}[name]
    ang = math.radians(travel)
    mid, amp = (hi + lo) * ang / 2, (hi - lo) * ang / 2
    k = stall / ang * q_isa(alt, tas) / Q_REF
    w = 2 * math.pi * fr
    mech, cap = [], []
    for i in range(N):
        th = 2 * math.pi * (i + 0.5) / N
        rate = amp * w * math.cos(th)
        mech.append(count * k * (mid + amp * math.sin(th)) * rate)
        cap.append(count * stall * abs(rate))
    return count, mech, cap, count * stall * amp * w


def recompute_surfaces():
    """Per (phase, option, function): mean kW over the phase, peak kW, energy kWh."""
    out = {}
    for phase, (_, _, secs, cmd) in PHASES.items():
        if cmd == "idle":
            continue
        series = {n: surface_series(phase, n) for n in SURFACES}
        for opt in "ABC":
            sums = [0.0] * N
            for n, (count, mech, cap, corner) in series.items():
                if count == 0:
                    continue
                if opt == "A":
                    mean = count and corner * (2 / math.pi) / ETA          # closed form: mean |cos| = 2/pi
                    peak = corner / ETA
                    bus = [c / ETA for c in cap]
                else:
                    bus = [max(0.0, m) / ETA for m in mech]
                    mean, peak = sum(bus) / N, max(bus)
                out[(phase, opt, n)] = (mean / 1000, peak / 1000, mean / 1000 * secs / 3600)
                sums = [s + b for s, b in zip(sums, bus)]
            mean = sum(sums) / N
            out[(phase, opt, "surface_subtotal_in_phase")] = (mean / 1000, max(sums) / 1000, mean / 1000 * secs / 3600)
    return out


def recompute_events():
    """Gear, high lift and steering: closed forms for the means; the peaks of B/C by quadrature."""
    out = {}
    c, T = GEAR_MOMENT, GEAR_T
    a_mean = 1.2 * c * (math.pi / 2) / T / ETA
    a_peak = 1.2 * c * math.pi ** 2 / (4 * T) / ETA
    ret_mean = c * (1 + 0.1 * math.pi) / T / ETA
    s0 = math.asin(0.2)
    ext_mean = c * (0.2 * s0 - (1 - math.cos(s0))) / T / ETA
    ret_peak = ext_peak = 0.0
    for i in range(N):
        t = (i + 0.5) / N
        ang = math.pi / 4 * (1 - math.cos(math.pi * t))
        rate = math.pi ** 2 / (4 * T) * math.sin(math.pi * t)
        ret_peak = max(ret_peak, c * (math.sin(ang) + 0.2) * rate / ETA)
        ext_peak = max(ext_peak, c * (0.2 - math.sin(math.pi / 2 - ang)) * rate / ETA)
    out["gear_retract"] = {"A": (a_mean, a_peak), "B": (ret_mean, ret_peak)}
    out["gear_extend"] = {"A": (a_mean, a_peak), "B": (ext_mean, ext_peak)}
    hl_a = (HIGH_LIFT_W * 2 / math.pi / ETA, HIGH_LIFT_W / ETA)
    scale = 0.45 * math.pi / 2
    out["high_lift"] = {"A": hl_a, "B": (hl_a[0] * scale, hl_a[1] * scale)}
    st_a = (STEER_WORK / STEER_T / ETA, STEER_WORK * (math.pi / 2) / STEER_T / ETA)
    out["nose_steering"] = {"A": st_a, "B": (st_a[0] * 0.5, st_a[1] * 0.5)}
    return out


def check_worksheet(rows):
    problems = []
    surf = recompute_surfaces()
    ev = recompute_events()
    durations = {"gear_retract": GEAR_T, "gear_extend": GEAR_T, "high_lift": HIGH_LIFT_T,
                 "nose_steering": STEER_T * STEER_N}
    checked = 0
    for r in rows:
        if r["status"] not in ("motion_only_D", "overlapping_subtotal_D"):
            continue
        key = (r["phase"], r["screen_option"], r["function"])
        secs = float(r["phase_s"])
        mean, peak, energy = (float(r[k]) for k in ("motion_bus_mean_kW", "motion_bus_peak_kW", "motion_bus_energy_kWh"))
        if r["function"] in durations:
            opt = "A" if r["screen_option"] == "A" else "B"
            m, p = ev[r["function"]][opt]
            exp = (m / 1000 * durations[r["function"]] / secs, p / 1000, m / 1000 * durations[r["function"]] / 3600)
        elif key in surf:
            exp = surf[key]
        elif r["status"] == "overlapping_subtotal_D" and float(r["active_s"] or 0) == 0:
            exp = (0.0, 0.0, 0.0)
        else:
            problems.append(f"no recomputation for {key}")
            continue
        for got, want, what in zip((mean, peak, energy), exp, ("mean", "peak", "energy")):
            if abs(got - want) > 2e-3 * max(abs(want), 1e-3):
                problems.append(f"{key} {what}: CSV {got} against {want:.7f}")
        checked += 1
    q_bad = [r for r in rows if abs(float(r["dynamic_q_Pa"]) - q_isa(float(r["alt_ft"]), float(r["tas_kt"]))) > 0.01]
    if q_bad:
        problems.append(f"{len(q_bad)} rows with a dynamic pressure other than ISA")
    return checked, problems, surf, ev


def get(rows, phase, opt, fn, col):
    for r in rows:
        if (r["phase"], r["screen_option"], r["function"]) == (phase, opt, fn):
            return float(r[col])
    raise KeyError((phase, opt, fn))


def tables(inputs, register):
    L, problems = [], []
    # K0 --------------------------------------------------------------------------------------------
    L += ["**K0. The inputs** (hashes of the copies assessed; any change fails the check).", ""]
    L += head("File", "sha256, first 16", "Equal to the hash recorded")
    for name, h in INPUTS.items():
        path = os.path.join(inputs, name)
        got = sha(path) if os.path.exists(path) else "missing"
        ok = got == h
        if not ok:
            problems.append(f"input changed or missing: {name}")
        L.append(row(f"`{name}`", f"`{got[:16]}`", "yes" if ok else "**no**"))
    L.append("")
    # K1 --------------------------------------------------------------------------------------------
    ela, src = ela_values(register)
    if ela != ELA_ALWAYS:
        problems.append("the loads of the register differ from the values copied into this file")
    tot = [sum(v[i] for v in ela.values()) for i in range(3)]
    l10 = ela["L10"]
    fc = [ela["L09"][i] + ela["L10"][i] for i in range(3)]
    L += [f"**K1. The share of the power to move the surfaces in the essential load** (`P3`, from the register, "
          f"`ELA-EWTW-ESS-001`, `essential-loads.yaml`: the {len(ela)} loads that hold always, at the loads, base case). "
          "Assumption 2 of the KNOT gives *over two fifths of the nominal and more than half of the high* to the "
          "power to move the minimum set of surfaces, which is L10; the shares are those of L09 and L10 together "
          "(statement D1).", ""]
    L += head("Quantity", "Low", "Nominal", "High")
    L.append(row("All loads that hold always, W", *(f"{t:,}" for t in tot)))
    L.append(row("L10, power to move the minimum set of surfaces, W", *(f"{x:,}" for x in l10)))
    L.append(row("L09 + L10, the service *flight-controls*, W", *(f"{x:,}" for x in fc)))
    L.append(row("Share of L10 alone", *(f"{f(100 * l10[i] / tot[i], 1)} %" for i in range(3))))
    L.append(row("Share of L09 + L10", *(f"{f(100 * fc[i] / tot[i], 1)} %" for i in range(3))))
    L.append("")
    if not (round(100 * l10[1] / tot[1], 1) == 35.8 and round(100 * fc[1] / tot[1], 1) == 43.0
            and round(100 * l10[2] / tot[2], 1) == 48.9 and round(100 * fc[2] / tot[2], 1) == 54.7):
        problems.append("the shares of K1 differ from those report D gives")
    # K2 --------------------------------------------------------------------------------------------
    (lo, nom, hi), s, n = E04
    L += ["**K2. Event E04 and the efficiency of distribution, as report D computes them** (`P3`, from the register).", ""]
    L += head("Quantity", "Low", "Nominal", "High")
    L.append(row("E04, energy of 20 events of 5 s, kWh", *(f(w * s * n / 3.6e6, 4) for w in (lo, nom, hi))))
    L.append(row("L10 plus one E04 at the loads, kW", *(f((l10[i] + (lo, nom, hi)[i]) / 1000, 2) for i in range(3))))
    L.append(row(f"1 kW at the loads, at the source with {DISTRIBUTION_EFFICIENCY}, kW", "—",
                 f(1 / DISTRIBUTION_EFFICIENCY, 3), "—"))
    L.append(row("The same over 30 minutes, kWh", "—", f(0.5 / DISTRIBUTION_EFFICIENCY, 3), "—"))
    L.append("")
    # K3 --------------------------------------------------------------------------------------------
    rows = list(csv.DictReader(open(os.path.join(inputs, CSV_NAME), encoding="utf-8")))
    counts = {}
    for r in rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    empty_ok = all(not any(r[c] for c in ("mechanical_positive_mean_kW", "backdrive_mean_kW", "motion_bus_mean_kW",
                                           "motion_bus_peak_kW", "motion_bus_energy_kWh"))
                   for r in rows if r["status"] == "unquantified")
    checked, wp, surf, ev = check_worksheet(rows)
    problems += wp
    L += ["**K3. Report D's worksheet, recomputed** (`P3`). The CSV is read as data. Every row of motion and every "
          "subtotal is recomputed here: option A in closed form (the mean of |cos| is 2/π), options B and C by a "
          "quadrature of 100,000 points, the gear, high lift and steering in closed form.", ""]
    L += head("Check", "Result")
    L.append(row("Rows; windows × options × functions", f"{len(rows)}; 18 × 3 × 16 = {18 * 3 * 16}"))
    L.append(row("Rows by status", ", ".join(f"{k} {v}" for k, v in sorted(counts.items()))))
    L.append(row("Unquantified rows with no number", "yes" if empty_ok else "**no**"))
    L.append(row("Rows of motion and subtotals recomputed within 0.2 %", f"{checked} of {checked}" if not wp
                 else f"**{len(wp)} differ**"))
    L.append(row("Dynamic pressure of every row equal to ISA", "yes" if not any('ISA' in p for p in wp) else "**no**"))
    L.append("")
    if len(rows) != 864 or counts != {"motion_only_D": 162, "no_scheduled_motion": 438, "unquantified": 219,
                                      "overlapping_subtotal_D": 45} or not empty_ok:
        problems.append("the inventory of the worksheet is not what report D states")
    # K4 --------------------------------------------------------------------------------------------
    L += ["**K4. The tables of report D's section 6, from the recomputation** (`P3`). Surface subtotals by phase, "
          "kW mean over the phase and peak; then the ratio of A to B, which the metering law of A sets.", ""]
    L += head("Phase", "A, mean / peak", "B and C, mean / peak", "A over B, mean")
    for ph in ("takeoff", "climb", "cruise", "descent", "final_approach"):
        a, b = surf[(ph, "A", "surface_subtotal_in_phase")], surf[(ph, "B", "surface_subtotal_in_phase")]
        L.append(row(ph.replace("_", " "), f"{f(a[0], 2)} / {f(a[1], 2)}", f"{f(b[0], 3)} / {f(b[1], 2)}",
                     f(a[0] / b[0], 1)))
    L += [""] + head("Event, one stroke", "Option", "Mean while moving, kW", "Peak, kW", "Energy, Wh")
    for fn, opts, dur in (("gear_retract", "AB", GEAR_T), ("gear_extend", "AB", GEAR_T), ("high_lift", "B", HIGH_LIFT_T),
                          ("nose_steering", "B", STEER_T * STEER_N)):
        for o in opts:
            m, p = ev[fn][o]
            L.append(row(fn.replace("_", " "), "A" if o == "A" else "B or C", f(m / 1000, 3), f(p / 1000, 3),
                         f(m * dur / 3600, 3)))
    L.append("")
    # K5 --------------------------------------------------------------------------------------------
    d = lambda o: get(rows, "lost_normal_descent", o, "surface_subtotal_in_phase", "motion_bus_mean_kW")
    a = lambda o: get(rows, "lost_normal_approach", o, "surface_subtotal_in_phase", "motion_bus_mean_kW")
    p = lambda o, c: get(rows, "lost_normal_pulse_5s", o, "surface_subtotal_in_phase", c)
    L += ["**K5. Report D's read-across to L10 and E04, from the CSV** (`P3`, class D). Three retained surfaces, 25 min "
          "of descent and 5 of approach; twenty windows of 5 s of the final excitation at the pressure of descent, "
          "each replacing 5 s of descent.", ""]
    L += head("Quantity", "A", "B and C", "Register")
    base = {o: (d(o) * 1500 + a(o) * 300) / 1800 for o in "AB"}
    inc = {o: p(o, "motion_bus_mean_kW") - d(o) for o in "AB"}
    L.append(row("Baseline of motion over 30 min, kW", f(base["A"], 3), f(base["B"], 3), "L10 0.6 / 1.5 / 5.0"))
    L.append(row("Mean increment during a window, kW", f(inc["A"], 3), f(inc["B"], 3), "E04 1.5 / 4 / 10"))
    L.append(row("Energy of the twenty windows, kWh", f(inc["A"] * 100 / 3600, 4), f(inc["B"] * 100 / 3600, 4),
                 "0.0417 / 0.1111 / 0.2778"))
    L.append(row("Peak of the three surfaces during a window, kW", f(p("A", "motion_bus_peak_kW"), 3),
                 f(p("B", "motion_bus_peak_kW"), 3), "—"))
    L.append("")
    # K6 --------------------------------------------------------------------------------------------
    LB, HP = 0.45359237, 745.69987
    L += ["**K6. Arithmetic of figures read for this assessment or given by the reports** (`P3`).", ""]
    L += head("Figure", "Value")
    L.append(row("NASA F-18 aileron EMA, about 26 lb", f"{f(26 * LB, 2)} kg"))
    L.append(row("The production actuator of the same maximum load, about 17 lb", f"{f(17 * LB, 2)} kg"))
    L.append(row("Their ratio", f(26 / 17, 2)))
    L.append(row("About 5 hp of maximum output", f"{f(5 * HP / 1000, 2)} kW"))
    L.append(row("30 A at 270 V DC; a 70 A transient at 270 V DC", f"{f(30 * 270 / 1000, 2)} kW; {f(70 * 270 / 1000, 2)} kW"))
    L.append(row("Li and Fielding: 275.59 kJ over 12.5 s; 248.22 kJ over 18.8 s",
                 f"{f(275.59 / 12.5, 2)} kW, {f(275.59 / 3600, 4)} kWh; {f(248.22 / 18.8, 2)} kW, {f(248.22 / 3600, 4)} kWh"))
    L.append(row("Boggero: 1.6 + 8.9 + 8.9 kN·m at 11 °/s, all at once", f"{f(19.4 * math.radians(11), 2)} kW"))
    L.append(row("Röben's balance of the A320 conversion: +148 −41 −87 −287 −125 kg", f"{148 - 41 - 87 - 287 - 125} kg"))
    L.append(row("Report C: 15 kW for 10 s; 30 kW for 15 s (it prints 0.06 to 0.12 kWh)",
                 f"{f(15 * 10 / 3600, 3)} kWh; {f(30 * 15 / 3600, 3)} kWh"))
    L.append(row("787 brakes: 32 actuators on 8 wheels", f"{32 // 8} per wheel"))
    L.append(row("Register E01, alternate extension: 500 W for 15 s", f"{f(500 * 15 / 3600, 2)} Wh"))
    L.append("")
    # K7 --------------------------------------------------------------------------------------------
    L += ["**K7. Arithmetic behind the arbitration of the cross-check, and the two issues of report A** (`P3`).", ""]
    L += head("Quantity", "Value")
    L.append(row("sha256 of the text X says it reviewed, against the file of report A 0.1.0",
                 f"`{X_TEXT_SHA[:16]}` against `{INPUTS[A_OLD][:16]}`: "
                 + ("equal" if X_TEXT_SHA == INPUTS[A_OLD] else "different texts")))
    mins = [m for m in HW_MIN if m]
    tot = sum(mins)
    wmean = lambda v: sum(x * m for x, m in zip(v, HW_MIN) if m) / tot
    kwh = lambda v: sum(x * m for x, m in zip(v, HW_MIN) if m) / 60
    L.append(row("Honeywell Table 2: minutes of the segments with a duration", f"{tot}"))
    L.append(row("Flight control, upper and lower block: budget × duration, kWh",
                 f"{f(kwh(HW_FC_UP), 2)} and {f(kwh(HW_FC_LO), 2)}"))
    L.append(row("Flight control, upper and lower: budget weighted by duration, kW",
                 f"{f(wmean(HW_FC_UP), 2)} and {f(wmean(HW_FC_LO), 2)}"))
    L.append(row("Electric motor pump, upper and lower: budget × duration, kWh",
                 f"{f(kwh(HW_EMP_UP), 2)} and {f(kwh(HW_EMP_LO), 2)}"))
    L.append(row("Electric motor pump, upper and lower: budget weighted by duration, kW",
                 f"{f(wmean(HW_EMP_UP), 2)} and {f(wmean(HW_EMP_LO), 2)}"))
    pairs = list(zip(HW_FC_UP + HW_EMP_UP, HW_FC_LO + HW_EMP_LO))
    ge = sum(1 for u, l in pairs if u >= l)
    gt = sum(1 for u, l in pairs if u > l)
    L.append(row("Upper value at least its lower counterpart (X5); strictly above", f"{ge} of {len(pairs)}; {gt} of {len(pairs)}"))
    if ge != len(pairs) or abs(wmean(HW_FC_UP) - 3.48) > 0.005 or abs(wmean(HW_EMP_LO) - 5.32) > 0.005:
        problems.append("the Honeywell arithmetic of K7 differs from X6")
    ia = HW_SEGMENTS.index("approach")
    approach = (HW_FC_UP[ia], HW_EMP_UP[ia], HW_FC_LO[ia], HW_EMP_LO[ia])
    L.append(row("The locator of X′1 against the approach row as read: FC and EMP, upper then lower",
                 f"{', '.join(f(x, 2) for x in X_PRIME_LOCATOR)} against {', '.join(f(x, 2) for x in approach)}: "
                 + ("equal" if approach == X_PRIME_LOCATOR else "**different**")))
    if approach != X_PRIME_LOCATOR:
        problems.append("the locator of X′1 does not match the approach row")
    L.append(row("Servovalves (X4): 30 × 0.25 l/min at 210 bar; 15 l/min at 210 bar",
                 f"{f(30 * 0.25, 2)} l/min, {f(30 * 0.25 / 60e3 * 210e5 / 1e3, 3)} kW; "
                 f"{f(15 / 60e3 * 210e5 / 1e3, 3)} kW, {f(15 / 30, 2)} l/min each"))
    L.append(row("Nose gear at 44.1 t and 3 % (X7): 10 % of the gear; the survey's 0.5 % of the aircraft; 8 to 12 %",
                 f"{f(44100 * 0.03 * 0.10, 1)} kg, mains {f(44100 * 0.03 * 0.90, 1)} kg; {f(44100 * 0.005, 1)} kg; "
                 f"{f(44100 * 0.03 * 0.08, 1)} to {f(44100 * 0.03 * 0.12, 1)} kg"))
    L.append(row("ICAS 2022 (X8): 1,740 kJ over 2 × 15 s, the quotient report A 0.1.0 made; over 4 × 15 s",
                 f"{f(1740 / 30, 1)} kW; {f(1740 / 60, 1)} kW: no count of movements is printed, so neither is a power"))
    LB = 0.45359237
    L.append(row("Safran brochure (X16): 141 lb and 244 lb", f"{f(141 * LB, 1)} kg and {f(244 * LB, 1)} kg, no baseline stated"))
    # the two issues of report A, parsed
    def census(path):
        text = open(os.path.join(inputs, path), encoding="utf-8").read()
        s3 = text[text.index("## 3. Figures"):text.index("## 4. Derived figures")]
        s2 = text[text.index("## 2. Flags"):text.index("## 3. Figures")]
        figs = len(set(re.findall(r"^\| (\d+) \|", s3, re.M)))
        srcs = len(re.findall(r"^- S\d+\. ", text, re.M))
        withdrawn = len(re.findall(r"^- S\d+\. Withdrawn", text, re.M))
        crit = len(re.findall(r"^\| J\d+ \|", text, re.M))
        flags = len(re.findall(r"^\| [A-Z] \|", s2, re.M))
        lines = text.count("\n")
        return figs, srcs, withdrawn, crit, flags, lines
    old, mid, new = census(A_OLD), census(A_MID), census(A_NEW)
    L += [""] + head("Report A", "Figures", "Sources listed (withdrawn)", "Criteria", "Flags", "Lines")
    for name, c in (("0.1.0", old), ("0.2.0", mid), ("0.2.1", new)):
        L.append(row(name, str(c[0]), f"{c[1]} ({c[2]})", str(c[3]), str(c[4]), str(c[5])))
    if new[:5] != (72, 67, 1, 12, 10) or mid[:5] != (72, 67, 1, 12, 10) or old[:5] != (51, 46, 0, 10, 8):
        problems.append("the census of report A is not what section 3.11 states")
    a_text = open(os.path.join(inputs, A_NEW), encoding="utf-8").read()
    for bad in (r"(?<![\d.,])58 kW", r"Li Wei", r"18 December 2015", r"against a competitor's brake", r"G-ATLAS",
                r"labels of its blocks are in dispute", r"Upper block, flight control"):
        if re.search(bad, a_text):
            problems.append(f"report A 0.2.1 still holds: {bad}")
    return "\n".join(L) + "\n", problems


def block_of(text):
    a, b = text.index(BEGIN), text.index(END)
    return text[a + len(BEGIN):b].strip("\n") + "\n"


def main(argv):
    def arg(name):
        return argv[argv.index(name) + 1] if name in argv else None
    inputs = arg("--inputs") or "."
    out, problems = tables(inputs, arg("--register"))
    target = arg("--write")
    if target:
        if problems:
            print("checks FAIL, nothing written\n - " + "\n - ".join(problems))
            return 1
        text = open(target, encoding="utf-8").read()
        a, b = text.index(BEGIN), text.index(END)
        new = text[:a + len(BEGIN)] + "\n\n" + out + "\n" + text[b:]
        if new == text:
            print(f"already current: {target}")
            return 0
        open(target, "w", encoding="utf-8", newline="\n").write(new)
        print(f"written: {target}")
        return 0
    target = arg("--check")
    if target and block_of(open(target, encoding="utf-8").read()) != out:
        problems.append(f"the block of {target} is not what this script prints")
    if target or "--check" in argv:
        print(f"act001_assessment_checks {VERSION}: " + ("checks pass" if not problems
              else "checks FAIL\n - " + "\n - ".join(problems)))
        return 1 if problems else 0
    print(out)
    if problems:
        print("PROBLEMS:\n - " + "\n - ".join(problems))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
