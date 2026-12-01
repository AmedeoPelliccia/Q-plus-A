#!/usr/bin/env python3
"""Derived figures of the research report on KNOT-EWTW-ACT-001 (actuation and utility power).

Version 0.2.1, 2026-11-28. Standard library only. Deterministic.

    python3 -I act001_derived_figures.py                  # print the tables
    python3 -I act001_derived_figures.py --check [REPORT] # self-checks; with REPORT, its block equals the tables
    python3 -I act001_derived_figures.py --write REPORT   # rewrite the block between the markers of REPORT

Plan first, then application: without --write the script changes nothing.
Every input below is a figure of the report (its section 3) or of the register, with its place.
Every output is plane P3: a product, a sum, a ratio or a conversion, never an estimate of the eWTW.

Changes from 0.1.0: D1 relabelled as budgets held over segments, its blocks named upper and lower;
D3 gains the F-18 pair and the 787-9 brake claim, which states no baseline; D4 takes the
pressure as printed and shows that the per-valve leak and the total do not agree; D6 takes the
nose gear at 10 % of the gear, sets the masses of the register's later reference beside 44.1 t,
withdraws the quotients of the round-trip energy and adds Li and Fielding; D7 drops the ratio of
unlike quantities and keeps the method's 3.0 beside the 3.1 of CS 25.735(f); D8 separates the
mechanical boundary of the roller screw from the overall boundary of the A380 EHA.

Changes from 0.2.0: D1 and D5 head the blocks *Maximum Load* and *Minimum Load* as printed, on the visual
reading of the page by the producer of the cross-check (its addendum). The note on D3 above corrected: a draft
of 0.2.0 had named a comparator; the issue delivered names none.
"""
import sys

VERSION = "0.2.1"
BEGIN, END = "<!-- derived:begin -->", "<!-- derived:end -->"

LB = 0.45359237           # kg per lb, exact
PSI = 6894.757293168      # Pa per psi
HP = 745.69987158         # W per mechanical horsepower

# Figure 35: Mak and Meier, NASA/CR-2007-214461/VOL1, Table 2, printed p. 4. No unit printed; kW taken.
# Maximum Load above, Minimum Load below, as the cross-check's addendum reads the page image. Seven segments with durations.
# (segment, minutes, flight control at Maximum Load, EMP at Maximum Load, flight control at Minimum Load, EMP at Minimum Load)
HONEYWELL = [
    ("Taxi-out, flap deploy", 10, 9.09, 16.78, 5.05, 9.33),
    ("Take-off, lift-off and climb", 1, 2.05, 22.44, 1.14, 12.44),
    ("Climb, high lift and flap stow", 19, 11.14, 22.40, 6.18, 12.44),
    ("Cruise, 35,000 ft", 175, 2.05, 5.56, 1.14, 3.11),
    ("Approach and landing", 20, 2.05, 22.44, 1.14, 12.44),
    ("Flap deploy", 3, 11.14, 22.44, 6.18, 12.44),
    ("Taxi-in", 10, 9.09, 16.80, 5.05, 9.33),
]

# Figure 21: Chakraborty, Georgia Tech, 2015, Table 7 and section 5.2.1.
FORCE_TO_MASS = [("Hydraulic power control unit", 3.8), ("Electro-hydrostatic actuator", 2.2),
                 ("Electromechanical actuator", 2.4), ("Electromechanical brake actuator of an A330 study", 7.57)]
POWER_TO_MASS = [("Engine-driven pump", 3.20, 3.80), ("Electric motor pump", 0.70, 0.76),
                 ("Hydraulic power drive unit", 4.5, 4.5), ("Electric motor", 1.4, 1.4),
                 ("Power electronics", 2.0, 2.0)]

# Figures 1, 8, 9, 22 and 55: conversions.
BRAKE_LB = [("787-8", 141), ("787-9", 244)]          # Safran brochure, September 2016; no baseline stated
F18_EMA_LB, F18_PRODUCTION_LB, F18_HP = 26, 17, 5     # NASA H-2425
F18_A, F18_A_PEAK, F18_V = 30, 70, 270
PRESSURES_PSI = [3000, 5000]
PRESSURES_BAR = [210, 350]

# Figure 19: Maré 2021, section 2.1.3: 0.25 l/min for each servovalve at 210 bar (printed);
# 15 l/min for 30 servoactuators and a permanent loss of 5.25 kW.
LEAK_EACH, LEAK_BAR, SERVOS, LEAK_TOTAL, LEAK_KW = 0.25, 210, 30, 15, 5.25

# Register: ELA-EWTW-ESS-001, load L10 and events E01 to E04 (low, nominal, high W; seconds; count).
ELA = [("L10 power to move the minimum set of surfaces, averaged over descent and approach", (600, 1500, 5000), None, None),
       ("E01 alternate extension of the landing gear", (200, 500, 1500), 15, 1),
       ("E02 wheel braking on the landing roll", (1500, 3000, 6000), 40, 1),
       ("E03 high-lift extension", (0, 3000, 6000), 60, 1),
       ("E04 peaks of surface power above the average of L10", (1500, 4000, 10000), 5, 20)]

# Register masses: 44.1 t, the take-off mass of the 2,000 km requirement mission at cruise point P2
# (360 kt, 25,000 ft) of the earlier screening (tools/cruise_points.py); the working reference of
# 24 November (KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md): 50.0 t nominal, 39.1 t with the
# baskets of the ICAO experts for 2037, 38.2 t favourable.
MASSES_T = [("Earlier screening, P2", 44.1), ("Reference of 24 November, nominal", 50.0),
            ("Reference of 24 November, 2037 baskets", 39.1), ("Reference of 24 November, favourable", 38.2)]
# Figure 44: gear 3 % of the aircraft's mass; nose gear 10 % of the gear (adopted); a survey's 0.5 % of the aircraft.
GEAR_SHARE, NOSE_OF_GEAR, NOSE_SURVEY = 0.03, 0.10, 0.005
# Figures 24, 44, 45 and 61: times on record (s).
TIMES = [("Nose gear of a rig, normal retraction required (ICAS 2012-295)", "under 10"),
         ("Main gear of a 238 t design, retraction required (Li and Fielding)", "15"),
         ("The same, calculated with two motors", "12.5"),
         ("The same, calculated with one motor", "18.8"),
         ("The method of Chakraborty 2015", "20")]
# Figure 61: one main leg of 3,767 kg of a 238 t design, electrical energy and time of retraction.
LI_FIELDING = [("two motors", 275.59, 12.5), ("one motor", 248.22, 18.8)]

# Figures 46 and 48: speeds of the cases of the method; decelerations of the method (Table 12) and of CS 25.735(f).
TOM_KG = 44100
RTO_SPEED, LANDING_SPEED = 72, 75        # m/s
DECEL_RTO, DECEL_LANDING_METHOD, DECEL_LANDING_CS = 1.8, 3.0, 3.1

# Figures 18 and 20: efficiencies, on two boundaries.
MECHANICAL = [("Roller screw at full load (Maré, Fig. 12a)", 0.80, 0.90),
              ("Roller screw at 20 % of full load (Maré, Fig. 12a)", 0.40, 0.60)]
OVERALL = [("A380 EHA at 50 % of maximum power, ambient (van den Bossche)", 0.75),
           ("A380 EHA at 50 % of maximum power, -40 °C (van den Bossche)", 0.50)]


def f(x, n):
    return f"{x:,.{n}f}"


def rng(lo, hi, n):
    return f(lo, n) if lo == hi else f"{f(lo, n)} to {f(hi, n)}"


def row(*cells):
    return "| " + " | ".join(str(c) for c in cells) + " |"


def head(*cells):
    return [row(*cells), "|" + "---|" * len(cells)]


def honeywell_totals():
    minutes = sum(r[1] for r in HONEYWELL)
    held = [sum(r[2 + i] * r[1] for r in HONEYWELL) for i in range(4)]     # kW min
    return minutes, held


def tables():
    L = []
    minutes, held = honeywell_totals()
    # D1 --------------------------------------------------------------------------------------
    L += ["**D1. Design budgets of actuation by segment of a 90-passenger more-electric regional jet** (`P3`, from "
          "figure 35). The two blocks of Table 2 in the seven segments that carry a duration; the table prints no unit "
          "(kW taken). The blocks are headed *Maximum Load* and *Minimum Load* as printed on the page image, read "
          "visually by the producer of the cross-check; the text layer misplaces one heading, and the producer of the "
          "report did not see the image. Each budget is held over its segment: the products are budgets times durations and the means "
          "are budgets weighted by duration, not measured energies, means or peaks. The study is of another aircraft "
          "and does not say what its electric motor pump serves.", ""]
    L += head("Segment", "Minutes", "Flight control, Maximum Load, kW", "EMP, Maximum Load, kW",
              "Flight control, Minimum Load, kW", "EMP, Minimum Load, kW")
    for name, t, a, b, c, d in HONEYWELL:
        L.append(row(name, t, f(a, 2), f(b, 2), f(c, 2), f(d, 2)))
    L.append(row("Budget × duration, kWh", minutes, *(f(e / 60, 2) for e in held)))
    L.append(row("Budget weighted by duration, kW", minutes, *(f(e / minutes, 2) for e in held)))
    L.append(row("Highest segment over the weighted budget", "—",
                 *(f(max(r[2 + i] for r in HONEYWELL) / (held[i] / minutes), 2) for i in range(4))))
    L.append("")
    # D2 --------------------------------------------------------------------------------------
    L += ["**D2. Mass for a given load or power, by the ratios of one conceptual-design method** (`P3`, from figure "
          "21). The ratios are the method's; the masses are what they give for 10 kN and for 10 kW, illustrations "
          "and no data of any product, installation, speed or readiness.", ""]
    L += head("Equipment", "Ratio, kN/kg", "Mass for 10 kN, kg")
    for name, r in FORCE_TO_MASS:
        L.append(row(name, f(r, 2), f(10 / r, 2)))
    L += [""] + head("Equipment", "Ratio, kW/kg", "Mass for 10 kW, kg")
    for name, lo, hi in POWER_TO_MASS:
        L.append(row(name, rng(lo, hi, 2), rng(10 / hi, 10 / lo, 2)))
    L.append("")
    # D3 --------------------------------------------------------------------------------------
    L += ["**D3. Conversions** (`P3`, from figures 1, 8, 9, 22 and 55).", ""]
    L += head("From", "To")
    for model, lb in BRAKE_LB:
        L.append(row(f"{lb} lb, the maker's claim of weight optimisation of electric brakes per {model}, with no "
                     f"baseline stated", f"{f(lb * LB, 1)} kg"))
    L.append(row(f"{F18_EMA_LB} lb, the F-18 aileron EMA", f"{f(F18_EMA_LB * LB, 2)} kg"))
    L.append(row(f"{F18_PRODUCTION_LB} lb, the production actuator of the same maximum load", f"{f(F18_PRODUCTION_LB * LB, 2)} kg"))
    L.append(row("Their ratio", f(F18_EMA_LB / F18_PRODUCTION_LB, 2)))
    L.append(row(f"{F18_HP} hp of maximum output", f"{f(F18_HP * HP / 1000, 2)} kW"))
    L.append(row(f"{F18_A} A and a transient of {F18_A_PEAK} A at {F18_V} V DC",
                 f"{f(F18_A * F18_V / 1000, 2)} kW and {f(F18_A_PEAK * F18_V / 1000, 2)} kW"))
    for p in PRESSURES_PSI:
        L.append(row(f"{p:,} psi", f"{f(p * PSI / 1e6, 2)} MPa, {f(p * PSI / 1e5, 0)} bar"))
    for p in PRESSURES_BAR:
        L.append(row(f"{p} bar", f"{f(p / 10, 1)} MPa, {f(p * 1e5 / PSI, 0)} psi"))
    L.append(row("350 bar over 210 bar", f(PRESSURES_BAR[1] / PRESSURES_BAR[0], 3)))
    L.append(row("5,000 psi over 3,000 psi", f(PRESSURES_PSI[1] / PRESSURES_PSI[0], 3)))
    L.append("")
    # D4 --------------------------------------------------------------------------------------
    kw = lambda lmin: lmin / 60000 * LEAK_BAR * 1e5 / 1000
    L += ["**D4. The leakage of servovalves, as printed in a review** (`P3`, from figure 19). The power of a leak "
          "is flow times pressure, at the 210 bar the review prints. Its figure for each servovalve and its total "
          "for thirty do not agree; both readings are given, and neither is a standby loss measured on an aircraft.", ""]
    L += head("Reading", "Flow, l/min", "Power at 210 bar, kW")
    L.append(row(f"{SERVOS} servovalves at {LEAK_EACH} l/min each", f(SERVOS * LEAK_EACH, 2), f(kw(SERVOS * LEAK_EACH), 3)))
    L.append(row(f"The total printed for {SERVOS}, with its {LEAK_KW} kW", f(LEAK_TOTAL, 2), f(kw(LEAK_TOTAL), 3)))
    L.append(row("The flow of each valve that the total implies", f(LEAK_TOTAL / SERVOS, 2), "—"))
    L.append("")
    # D5 --------------------------------------------------------------------------------------
    L += ["**D5. The actuation loads of the essential load analysis, as energy, and against D1** (`P3`, from the "
          "register, `ELA-EWTW-ESS-001`). Power times seconds times count. They are loads after the loss of normal "
          "generation and every one is an assumption; D1 is normal operation of another aircraft. L10 is 35.8 % of "
          "the nominal essential load and 48.9 % of the high one; with L09, 43.0 % and 54.7 %.", ""]
    L += head("Load or event", "Low, nominal, high, W", "Seconds × count", "Energy, low, nominal, high, kJ")
    for name, (lo, nom, hi), s, n in ELA:
        if s is None:
            L.append(row(name, f"{lo:,}, {nom:,}, {hi:,}", "continuous", "—"))
        else:
            L.append(row(name, f"{lo:,}, {nom:,}, {hi:,}", f"{s} × {n}",
                         ", ".join(f(w * s * n / 1000, 1) for w in (lo, nom, hi))))
    approach = [r for r in HONEYWELL if r[0] == "Approach and landing"][0]
    flaps = [r for r in HONEYWELL if r[0] == "Flap deploy"][0]
    L += [""] + head("Ratio", "Maximum Load", "Minimum Load")
    L.append(row("L10 nominal (1.5 kW) over the flight control budget of D1 in approach",
                 f(1.5 / approach[2], 2), f(1.5 / approach[4], 2)))
    L.append(row("L10 high (5 kW) over the flight control budget of D1 in approach",
                 f(5.0 / approach[2], 2), f(5.0 / approach[4], 2)))
    L.append(row("E04 nominal (4 kW) over the flight control budget of D1 with flaps deploying",
                 f(4.0 / flaps[2], 2), f(4.0 / flaps[4], 2)))
    L.append(row("L10 nominal over flight control plus the whole pump of D1 in approach: a lower bound, the pump's "
                 "share for the surfaces being unknown",
                 f(1.5 / (approach[2] + approach[3]), 3), f(1.5 / (approach[4] + approach[5]), 3)))
    L.append("")
    # D6 --------------------------------------------------------------------------------------
    L += ["**D6. Landing gear: the shares of a method at the masses of the register, the times on record, and one "
          "leg's energy** (`P3`, from figures 24, 44, 45 and 61 and from the register). The method takes the gear at "
          "3 % of the aircraft and adopts 10 % of the gear for the nose gear, after citing a survey's 0.5 % of the "
          "aircraft. The masses are the method's shares times the register's masses, not masses of a gear of the "
          "eWTW. 44.1 t is the take-off mass of the requirement mission at cruise point P2 of the earlier screening; "
          "the working reference of 24 November gives the other three. The round-trip energy of figure 36 counts no "
          "movements, so no power is derived from it.", ""]
    L += head("Mass of the aircraft", "Gear, 3 %, kg", "Nose gear, 10 % of it, kg", "Main gears, kg",
              "Nose gear by the survey's 0.5 %, kg")
    for name, t in MASSES_T:
        m = t * 1000
        g = m * GEAR_SHARE
        L.append(row(f"{name}, {f(t, 1)} t", f(g, 1), f(g * NOSE_OF_GEAR, 1), f(g * (1 - NOSE_OF_GEAR), 1),
                     f(m * NOSE_SURVEY, 1)))
    L += [""] + head("Time on record", "Seconds")
    for name, s in TIMES:
        L.append(row(name, s))
    L += [""] + head("One main leg of 3,767 kg of a 238 t design (Li and Fielding)", "Energy, kJ", "Time, s",
                     "Mean electrical power, kW", "Energy, kWh")
    for name, kj, s in LI_FIELDING:
        L.append(row(f"Retraction, {name}", f(kj, 2), f(s, 1), f(kj / s, 2), f(kj / 3600, 4)))
    L.append("")
    # D7 --------------------------------------------------------------------------------------
    e_rto = 0.5 * TOM_KG * RTO_SPEED ** 2
    t_rto = RTO_SPEED / DECEL_RTO
    e_ldg_t = 0.5 * 1000 * LANDING_SPEED ** 2
    L += ["**D7. The energy the brakes of the whole aircraft turn into heat** (`P3`, from figures 46 and 48 and the "
          "register, 44.1 t as in D6). The speeds and decelerations are those of the cases of a method for another "
          "aircraft (Table 12) and, for landing, also the 3.1 m/s² at which CS 25.735(f) sets its energy test; all "
          "the kinetic energy is put on the brakes, with no reverse thrust and no drag. These are whole-aircraft "
          "figures: they set neither the capacity of one brake nor the electrical power of its actuators. The "
          "landing mass is not in the register, so the landing case is per tonne.", ""]
    L += head("Case", "Mass", "Kinetic energy, MJ", "Deceleration, m/s²", "Time to stop, s", "Mean heat power, MW")
    L.append(row("Accelerate-stop, 72 m/s (method)", "44.1 t", f(e_rto / 1e6, 1), f(DECEL_RTO, 1), f(t_rto, 1),
                 f(e_rto / t_rto / 1e6, 2)))
    for label, a in (("method", DECEL_LANDING_METHOD), ("CS 25.735(f)", DECEL_LANDING_CS)):
        t = LANDING_SPEED / a
        L.append(row(f"Landing, 75 m/s, {label}", "per tonne", f(e_ldg_t / 1e6, 2), f(a, 1), f(t, 1),
                     f(e_ldg_t / t / 1e6, 3)))
    L.append("")
    # D8 --------------------------------------------------------------------------------------
    L += ["**D8. Efficiencies on two boundaries** (`P3`, from figures 18 and 20). The review's figures are the "
          "mechanical efficiency of a roller-screw transmission on a rig, read in context: they give the input at "
          "the motor shaft for 1 kW at the rod, and the friction; the motor, the drive and any holding come on top. "
          "The A380 figures are overall, for the whole unit at half its maximum power.", ""]
    L += head("Transmission and condition", "Mechanical efficiency", "Input at the motor shaft for 1 kW, kW",
              "Friction for 1 kW, kW")
    for name, lo, hi in MECHANICAL:
        L.append(row(name, rng(lo, hi, 2), rng(1 / hi, 1 / lo, 2), rng(1 / hi - 1, 1 / lo - 1, 2)))
    L += [""] + head("Unit and condition", "Overall efficiency", "Electrical input for 1 kW, kW", "Losses for 1 kW, kW")
    for name, eff in OVERALL:
        L.append(row(name, f(eff, 2), f(1 / eff, 2), f(1 / eff - 1, 2)))
    return "\n".join(L) + "\n"


def self_checks():
    problems = []
    minutes, held = honeywell_totals()
    if minutes != 238:
        problems.append(f"the segments of D1 add to {minutes} minutes, not 238")
    if abs(held[0] / minutes - 3.48) > 0.005 or abs(held[1] / minutes - 9.55) > 0.005:
        problems.append("the weighted budgets of D1 differ from those the report states")
    if abs(LEAK_TOTAL / 60000 * LEAK_BAR * 1e5 / 1000 - LEAK_KW) > 0.005:
        problems.append("the power of the printed total does not follow from its flow at 210 bar")
    if abs(141 * LB - 64.0) > 0.1 or abs(244 * LB - 111.0) > 0.5:
        problems.append("the brake claims do not convert to 64 and 111 kg")
    if abs(5000 * PSI / 1e6 - 34.47) > 0.01:
        problems.append("5,000 psi is not 34.47 MPa")
    if abs(44100 * GEAR_SHARE * NOSE_OF_GEAR - 132.3) > 0.05:
        problems.append("the nose gear of D6 at 44.1 t is not 132.3 kg")
    if abs(275.59 / 12.5 - 22.05) > 0.005 or abs(248.22 / 18.8 - 13.20) > 0.005:
        problems.append("Li and Fielding's means are not 22.05 and 13.20 kW")
    return problems


def block_of(text):
    a, b = text.index(BEGIN), text.index(END)
    return text[a + len(BEGIN):b].strip("\n") + "\n"


def main(argv):
    out = tables()
    problems = self_checks()
    if "--write" in argv:
        if problems:
            print("checks: FAIL, nothing written\n - " + "\n - ".join(problems))
            return 1
        path = argv[argv.index("--write") + 1]
        text = open(path, encoding="utf-8").read()
        a, b = text.index(BEGIN), text.index(END)
        new = text[:a + len(BEGIN)] + "\n\n" + out + "\n" + text[b:]
        if new == text:
            print(f"already current: {path}")
            return 0
        open(path, "w", encoding="utf-8", newline="\n").write(new)
        print(f"written: {path}")
        return 0
    if "--check" in argv:
        rest = argv[argv.index("--check") + 1:]
        if rest:
            text = open(rest[0], encoding="utf-8").read()
            if block_of(text) != out:
                problems.append(f"the block of {rest[0]} is not what this script prints")
        print(f"act001_derived_figures {VERSION}: " + ("checks pass" if not problems
              else "checks FAIL\n - " + "\n - ".join(problems)))
        return 1 if problems else 0
    print(out)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
