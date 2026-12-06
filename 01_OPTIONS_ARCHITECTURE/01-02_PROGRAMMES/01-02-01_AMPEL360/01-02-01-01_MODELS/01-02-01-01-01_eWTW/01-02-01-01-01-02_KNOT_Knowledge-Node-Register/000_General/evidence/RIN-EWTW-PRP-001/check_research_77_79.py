#!/usr/bin/env python3
"""Deterministic re-computation of the arithmetic in the research reports #77, #78 and #79 (2026-12-01).

Each check prints the value the report states, the value recomputed here and PASS/FAIL against a tolerance.
Inputs are the figures as the reports state them; nothing is read from the web.
Run: python3 check_research_77_79.py   (exit code 1 if any check fails)
"""
import math
import sys

R, GAMMA, G0 = 287.05287, 1.4, 9.80665
LB, FT, KT, HP = 0.45359237, 0.3048, 0.514444, 745.69987


def isa(h_m):
    """Dry ISA troposphere and lower stratosphere (geopotential altitude). Returns T, p, rho, a."""
    if h_m <= 11000.0:
        t = 288.15 - 0.0065 * h_m
        p = 101325.0 * (t / 288.15) ** (G0 / (0.0065 * R))
    else:
        t = 216.65
        p = 22632.06 * math.exp(-G0 * (h_m - 11000.0) / (R * t))
    rho = p / (R * t)
    return t, p, rho, math.sqrt(GAMMA * R * t)


rows, failed = [], 0


def check(report, label, stated, computed, tol):
    global failed
    ok = abs(stated - computed) <= tol
    failed += not ok
    rows.append((report, label, stated, computed, "PASS" if ok else "FAIL"))


# ---------------------------------------------------------------- #77
_, _, rho, a = isa(9448.8)
V = 360 * KT
q = 0.5 * rho * V * V
check("77", "density at 9,448.8 m, kg/m3", 0.44165, rho, 5e-5)
check("77", "Mach at 360 kt TAS", 0.614, V / a, 1e-3)
check("77", "dynamic pressure, kPa", 7.574, q / 1000, 2e-3)
count_N = q * 94.1 * 1e-4
check("77", "one aircraft drag count on 94.1 m2, N", 71.3, count_N, 0.05)
check("77", "useful power of one count, kW", 13.2, count_N * V / 1000, 0.05)
check("77", "one count at the propeller shaft (eta_p 0.85), kW", 15.5, count_N * V / 0.85 / 1000, 0.05)
check("77", "one count at the turbine shaft (0.85, 0.90, 0.97), kW", 17.8, count_N * V / (0.85 * 0.90 * 0.97) / 1000, 0.05)
ar = 26.6 ** 2 / 59.57
k = 1 / (math.pi * 0.973 * ar)
check("77", "Schouten ATR model: induced-drag factor k", 0.02754, k, 5e-5)
check("77", "Schouten ATR model: formal max L/D", 18.87, 1 / (2 * math.sqrt(k * 0.0255)), 0.01)
check("77", "Schouten: CL/CD at printed cruise point (printed 18.8)", 18.93, 0.78 / 0.0412, 0.01)
check("77", "nacelle share of the component pie, %", 20, 100 * 0.0044 / 0.0224, 0.5)
check("77", "nacelle share of the tabulated clean CD0, %", 17, 100 * 0.0044 / 0.0255, 0.5)
check("77", "HERWINGT braced group by sum, kg", 1443, 828 + 615, 0)
check("77", "HERWINGT relief on the sum, %", 20.8, 100 * (1 - 1443 / 1821), 0.05)
check("77", "HERWINGT relief on the printed total, %", 33.5, 100 * (1 - 1211 / 1821), 0.05)
check("77", "SUGAR flutter increment, %", 6.19, 100 * 501.7 / 8105.7, 0.005)
check("77", "SUGAR flutter increment, kg", 227.6, 501.7 * LB, 0.05)
fold = lambda folded: 100 * 0.659 * (1 - folded / 40.0)
check("77", "fold increment at 35.8 m folded, %", 6.92, fold(35.8), 0.005)
check("77", "fold increment at 35.0 m folded, %", 8.24, fold(35.0), 0.005)
check("77", "fold increment at 35.9 m folded, %", 6.75, fold(35.9), 0.005)
check("77", "East Midlands C/D difference, GBP", 56.14, 97.59 - 41.45, 0.001)
check("77", "65 kt ground gust, m/s", 33.4, 65 * KT, 0.05)
check("77", "midpoint of 8-10 %", 9.0, (8 + 10) / 2, 0)

# ---------------------------------------------------------------- #78
D, rpm = 4.0, 1000.0
n = rpm / 60
for h, rho_s, m_s, cp2_s, cp5_s, mh_s in ((7620, 0.54895, 0.5981, 0.769, 1.921, 0.903),
                                          (9449, 0.44165, 0.6135, 0.955, 2.388, 0.926),
                                          (10668, 0.37960, 0.6245, 1.111, 2.778, 0.943)):
    _, _, rho, a = isa(h)
    check("78", f"density at {h} m", rho_s, rho, 5e-5)
    check("78", f"flight Mach at {h} m", m_s, V / a, 5e-4)
    check("78", f"helical tip Mach at {h} m", mh_s, math.hypot(V, math.pi * n * D) / a, 5e-4)
    check("78", f"CP at 2 MW, {h} m", cp2_s, 2e6 / (rho * n ** 3 * D ** 5), 5e-4)
    check("78", f"CP at 5 MW, {h} m", cp5_s, 5e6 / (rho * n ** 3 * D ** 5), 5e-4)
check("78", "advance ratio J", 2.778, V / (n * D), 5e-4)
check("78", "CP rise 25,000 to 35,000 ft, %", 44.6, 100 * (isa(7620)[2] / isa(10668)[2] - 1), 0.05)
check("78", "shaft-power disc loading 2 MW, kW/m2", 159, 2e3 / (math.pi * D * D / 4), 0.5)
check("78", "shaft-power disc loading 5 MW, kW/m2", 398, 5e3 / (math.pi * D * D / 4), 0.5)
_, _, rho31, a31 = isa(9449)
for P, D_s, rpm_s in ((2e6, 4.46, 894), (5e6, 7.04, 565)):
    Dd = math.sqrt(P * 2.79 ** 3 / (0.78 * rho31 * V ** 3))
    check("78", f"DLR-similar diameter at {P / 1e6:g} MW, m", D_s, Dd, 0.005)
    check("78", f"DLR-similar rpm at {P / 1e6:g} MW", rpm_s, 60 * V / (2.79 * Dd), 0.5)
    check("78", f"DLR-similar disc loading at {P / 1e6:g} MW, kW/m2", 128, P / 1e3 / (math.pi * Dd * Dd / 4), 0.5)
check("78", "DLR-similar helical tip Mach", 0.924, (V / a31) * math.sqrt(1 + (math.pi / 2.79) ** 2), 5e-4)
check("78", "PROP-ADAPT helical tip Mach from M and J", 0.934, 0.62 * math.sqrt(1 + (math.pi / 2.79) ** 2), 5e-4)
# Not a check of the report: what PROP-ADAPT's own tip speed and J imply for the speed of sound of its Table 1 row.
v_row = 213.0 * 2.79 / math.pi
a_row = v_row / 0.62
t_row = a_row ** 2 / (GAMMA * R)
h_row = (288.15 - t_row) / 0.0065
_, _, _, a350 = isa(35000 * FT)
rows.append(("78", "note: PROP-ADAPT row, flight speed implied by tip speed 213 m/s and J 2.79, m/s", None, v_row, "INFO"))
rows.append(("78", "note: speed of sound so implied at M0.62, m/s", None, a_row, "INFO"))
rows.append(("78", "note: ISA altitude with that speed of sound, m", None, h_row, "INFO"))
rows.append(("78", "note: rotational tip speed at M0.62, J 2.79, FL350 ISA, m/s", None, math.pi * 0.62 * a350 / 2.79, "INFO"))
# SR-7A rows at the reference atmosphere of 10,668 m
_, _, rho35, a35 = isa(10668)
check("78", "reference density 10,668 m", 0.3796, rho35, 5e-5)
check("78", "reference speed of sound 10,668 m", 296.54, a35, 0.01)
for lab, M, J, cp, eta, mh_s, pa_s, ta_s in (("Fig 11", 0.60, 3.00, 1.08, 0.81, 0.869, 109, 0.50),
                                             ("Fig 12", 0.70, 3.00, 1.07, 0.81, 1.014, 171, 0.67),
                                             ("design", 0.80, 3.06, 1.45, 0.793, 1.147, 327, 1.09)):
    v = M * a35
    pa = 4 / math.pi * cp * rho35 * (v / J) ** 3 / 1e3
    check("78", f"SR-7A {lab}: helical tip Mach", mh_s, M * math.sqrt(1 + (math.pi / J) ** 2), 1e-3)
    check("78", f"SR-7A {lab}: shaft power per swept disc, kW/m2", pa_s, pa, 1.0)
    check("78", f"SR-7A {lab}: net thrust per swept disc, kN/m2", ta_s, eta * pa / v, 0.01)
check("78", "SR-7A design point P/D2 from CP, J (Table I 256.85), kW/m2", 256.85, 1.45 * rho35 * (0.80 * a35 / 3.06) ** 3 / 1e3, 1.0)
for lab, M, eta, mh_s, j_s, ta_s in (("Fig 24", 0.60, 0.71, 0.977, 2.45, 1.63), ("Fig 24", 0.70, 0.745, 1.041, 2.85, 1.46)):
    v = M * a35
    pa = 320 * 4 / math.pi
    check("78", f"SR-7A {lab} M{M}: J from 228.6 m/s tip speed", j_s, math.pi * v / 228.6, 0.01)
    check("78", f"SR-7A {lab} M{M}: helical tip Mach", mh_s, math.hypot(v, 228.6) / a35, 1e-3)
    check("78", f"SR-7A {lab} M{M}: P/A from P/D2 = 320, kW/m2", 407, pa, 0.5)
    check("78", f"SR-7A {lab} M{M}: thrust per swept disc, kN/m2", ta_s, eta * pa / v, 0.01)
check("78", "shaft-power multiplier 0.85/0.80", 1.0625, 0.85 / 0.80, 0)
check("78", "Saab 2000 370 kt, m/s", 190.3, 370 * KT, 0.05)
check("78", "Saab 2000 31,000 ft, m", 9449, 31000 * FT, 0.5)
check("78", "Saab 2000 4,152 shp, MW", 3.10, 4152 * HP / 1e6, 0.005)
check("78", "Q400 approach difference, EPNdB", 1.7, 94.8 - 93.1, 1e-9)
check("78", "WM2500 2,550 N m at 7,500 rpm, MW", 2.00, 2550 * 7500 * 2 * math.pi / 60 / 1e6, 0.005)
check("78", "equal-area diameter, 4 propellers", 0.707, 1 / math.sqrt(2), 5e-4)
check("78", "equal-area diameter, 6 propellers", 0.577, 1 / math.sqrt(3), 5e-4)

# ---------------------------------------------------------------- #79
check("79", "Honeywell 127.0 kg / 1,000 kW", 0.127, 127.0 / 1000, 0)
check("79", "Honeywell 127.0 kg / 900 kW", 0.141, 127.0 / 900, 5e-4)
check("79", "Honeywell DC package minus bare machine, kg", 27.2, 154.2 - 127.0, 1e-9)
check("79", "Honeywell DC minus AC package, kg", 22.7, 154.2 - 131.5, 1e-9)
check("79", "Nottingham rectifier on 4 MW, kg/kW", 0.060, 240 / 4000, 0)
check("79", "Nottingham rectifier on 1 MW, kg/kW", 0.240, 240 / 1000, 0)
check("79", "Nottingham machine on 4 MW, kg/kW", 0.058, 232 / 4000, 0)
rows.append(("79", "note: 4,000 kW / 232 kg against the 17.3 kW/kg the source predicts, kW/kg", 17.3, 4000 / 232, "INFO"))
check("79", "GE inverter 12 kVA/kg as kg/kVA", 0.0833, 1 / 12, 5e-5)
check("79", "magni650 144 kg / 515 kW", 0.280, 144 / 515, 5e-4)
check("79", "magni650 144 kg / 700 kW", 0.206, 144 / 700, 5e-4)
check("79", "RTX breaker 11.5 kg / 1.2 MW, kg/kW", 0.00958, 11.5 / 1200, 5e-6)
check("79", "Allison gearbox 875.775 lb, kg", 397, 875.775 * LB, 0.5)
check("79", "Allison gearbox on 9.69 MW, kg/kW", 0.0410, 875.775 * LB / 9690, 5e-5)
check("79", "Allison 10,290 rpm, rev/s", 171.5, 10290 / 60, 0.05)
check("79", "Perullo electrical part, kg", 3299.4, 7274 * LB, 0.05)
check("79", "Perullo engine part, kg", 2472.1, 5450 * LB, 0.05)
check("79", "Perullo 12,724 lbm, kg", 5771.5, 12724 * LB, 0.05)
check("79", "Perullo 8,800 lbm, kg", 3991.6, 8800 * LB, 0.05)
check("79", "Perullo 6,300 lbm, kg", 2857.6, 6300 * LB, 0.05)
check("79", "Perullo ratio, baseline of today", 1.4459, 12724 / 8800, 5e-5)
check("79", "Perullo ratio, conventional of the same year", 2.0197, 12724 / 6300, 5e-5)
check("79", "Perullo ratio, electrical part doubled", 2.2725, (5450 + 2 * 7274) / 8800, 5e-5)
check("79", "Perullo generator 5,859 hp per wing, MW", 4.369, 5859 * HP / 1e6, 5e-4)
check("79", "DLR DC-link unit ratio", 3.389, 1632.7 / 481.7, 5e-4)
check("79", "DLR direct-AC unit ratio", 3.477, 1675.0 / 481.7, 5e-4)
check("79", "STARC-ABL installed ratio", 1.020, 5838 / 5724, 5e-4)
check("79", "De Vries baseline ratio", 1.82, 2070 / 1140, 5e-3)
check("79", "De Vries improved ratio", 1.55, 1770 / 1140, 5e-3)
chain = 0.96 * 0.99 * 0.9967 * 0.99 * 0.96
check("79", "STARC-ABL chain product", 0.900, chain, 5e-4)
check("79", "STARC-ABL motor output from 2.90 MW, MW", 2.61, 2.90 * chain, 5e-3)
check("79", "STARC-ABL TMS, kg/kW", 0.266, 77 / 289, 5e-4)
for q_kw, m_kg, s in ((563, 210, 0.373), (1141, 410, 0.359), (2453, 864, 0.352)):
    check("79", f"SUSAN {q_kw} kW case, kg/kW", s, m_kg / q_kw, 5e-4)
check("79", "Felder conductor mass per conductor-metre, kg/m", 2.18, 247 / (2 * 56.6), 5e-3)
check("79", "Felder conductor mass per route-metre and MW", 3.17, 247 / (2 * 28.3 * 1.378), 5e-3)
check("79", "Felder transmission efficiency from 4.576 kW", 0.99668, 1 - 4.576 / 1378, 5e-6)
check("79", "Nottingham highest-power loss vs model, kW (85 vs 84.3)", 0.7, 85 - 84.3, 1e-9)
# power balance at the working reference
for p_in, eta, out_s, gen_s, down_s, tot_s in ((5.60, 0.90, 4.889, 0.168, 0.543, 0.711), (5.60, 0.88, 4.780, 0.168, 0.652, 0.820),
                                               (8.00, 0.90, 6.984, 0.240, 0.776, 1.016), (10.0, 0.90, 8.730, 0.300, 0.970, 1.270),
                                               (8.00, 0.88, 6.829, 0.240, 0.931, 1.171), (10.0, 0.88, 8.536, 0.300, 1.164, 1.464)):
    term = p_in * 0.97
    check("79", f"{p_in:g} MW at {eta}: propeller shaft, MW", out_s, term * eta, 6e-4)
    check("79", f"{p_in:g} MW at {eta}: generator loss, MW", gen_s, p_in - term, 6e-4)
    check("79", f"{p_in:g} MW at {eta}: downstream loss, MW", down_s, term * (1 - eta), 6e-4)
    check("79", f"{p_in:g} MW at {eta}: total loss, MW", tot_s, p_in - term * eta, 6e-4)
check("79", "turbine input for 4.889 MW delivered at 0.88, MW", 5.727, 4.889 / 0.88 / 0.97, 6e-4)
check("79", "losses for 4.889 MW delivered at 0.88, MW", 0.838, 4.889 / 0.88 / 0.97 - 4.889, 6e-4)
check("79", "downstream loss, 8 MW delivered at 0.90, MW", 0.889, 8 / 0.9 - 8, 6e-4)
check("79", "downstream loss, 10 MW delivered at 0.90, MW", 1.111, 10 / 0.9 - 10, 6e-4)
check("79", "air mass flow for 0.543 MW at 20 K, kg/s", 27.0, 543 / (1.005 * 20), 0.05)
check("79", "DC current 10 MW at 3 kV, kA", 3.33, 10 / 3, 5e-3)

# ---------------------------------------------------------------- reviewer's own arithmetic, used in the records
a_fig12 = math.sqrt(GAMMA * R * 228.81)
rows.append(("78", "note: rotational tip speed at M0.62, J 2.79, T 228.81 K (ambient of Fig. 12a), m/s", None,
             math.pi * 0.62 * a_fig12 / 2.79, "INFO"))
check("79", "SUSAN PSF-5 nominal, kg/kW", 0.461, 526 / 1141, 5e-4)
check("79", "SUSAN PSF-5 maximum-efficiency case, kg/kW", 0.481, 271 / 563, 5e-4)
check("79", "SUSAN PSF-5 minimum-efficiency case, kg/kW", 0.451, 1106 / 2453, 5e-4)
check("79", "SUSAN PGW30 nominal drag per kW, N/kW", 0.179, 46 * 4.44822 / 1141, 5e-4)
check("79", "HEATheR factor 241 lb for 554 hp, kg/kW", 0.265, 241 * LB / (554 * HP / 1000), 5e-4)
check("79", "STARC-ABL chain from the generator terminals (no generator, no gearbox)", 0.938, 0.99 * 0.9967 * 0.99 * 0.96, 5e-4)
# The report balances 5.6 MW, the brief's figure, which was the power at the terminals (corrected 2026-12-01).
# The screening gives 5.808042 MW at the turbine shafts, 5.633800 MW at the terminals (TGF-EWTW-GEN-001 0.1.1).
shaft_mw = 5.808042
term_mw = shaft_mw * 0.97
check("79", "corrected: propeller shafts from 5.808042 MW at the turbines, MW", 5.070, term_mw * 0.90, 6e-4)
check("79", "corrected: generator loss, MW", 0.174, shaft_mw - term_mw, 6e-4)
check("79", "corrected: downstream loss at 0.90, MW", 0.563, term_mw * 0.10, 6e-4)
check("79", "corrected: total loss at 0.90, MW", 0.738, shaft_mw - term_mw * 0.90, 6e-4)
check("79", "corrected: propeller shafts at 0.88, MW", 4.958, term_mw * 0.88, 6e-4)
check("79", "corrected: total loss at 0.88, MW", 0.850, shaft_mw - term_mw * 0.88, 6e-4)
for loss_mw in (term_mw * 0.10, shaft_mw - term_mw * 0.90):
    for k_ratio in (0.266, 0.359, 0.461):
        rows.append(("79", f"note: {loss_mw:.4f} MW of loss at {k_ratio} kg/kW, kg", None, loss_mw * 1000 * k_ratio, "INFO"))
loss_kw = (shaft_mw - term_mw * 0.90) * 1000
rows.append(("79", "note: SUSAN drag ratio on the total loss, N (no transfer of Mach or altitude)", None, loss_kw * 46 * 4.44822 / 1141, "INFO"))
rows.append(("79", "note: the same, in aircraft drag counts of #77", None, loss_kw * 46 * 4.44822 / 1141 / count_N, "INFO"))

w = max(len(r[1]) for r in rows)
for rep, lab, st, co, res in rows:
    st_s = "" if st is None else f"{st:g}"
    print(f"#{rep}  {lab:<{w}}  stated {st_s:>9}  computed {co:>12.5g}  {res}")
print(f"\n{sum(r[4] == 'PASS' for r in rows)} pass, {failed} fail, {sum(r[4] == 'INFO' for r in rows)} notes")
sys.exit(1 if failed else 0)
