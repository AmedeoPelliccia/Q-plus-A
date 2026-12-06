# Generated 2026-12-06 - cruise_points_test.py (0.3.2)
"""Tests of tools/cruise_points.py on the cruise-point screening of the eWTW. Run from the repository root:

    python3 tools/cruise_points_test.py

Each test copies the analysis, the mission screening and the KNOT register to a temporary folder, changes one
input and expects the matching result. The arithmetic of the committed input is computed again by hand, and the
standard atmosphere is checked against its published table.
"""
import math
import pathlib
import shutil
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import cruise_points as cp  # noqa: E402
import mission_closure as mc  # noqa: E402

MODEL = pathlib.Path("01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW")
REG = MODEL / "01-02-01-01-01-02_KNOT_Knowledge-Node-Register"
CRP = REG / "000_General" / "evidence" / "CRP-EWTW-CRZ-001"
G = 9.80665


class CruisePoints(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.reg = self.tmp / "register"
        shutil.copytree(REG, self.reg)
        self.crp = self.reg / "000_General" / "evidence" / "CRP-EWTW-CRZ-001"
        self.path = self.crp / "cruise-points.yaml"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, change):
        doc = yaml.safe_load(self.path.read_text(encoding="utf-8"))
        change(doc["analysis"])
        self.path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")

    def point(self, a, key):
        return next(p for p in a["points"] if p["key"] == key)

    def rows(self):
        a = yaml.safe_load(self.path.read_text(encoding="utf-8"))["analysis"]
        missions = yaml.safe_load((self.crp.parent / a["missions"] / "missions.yaml").read_text(encoding="utf-8"))["analysis"]
        return {r["point"]["key"]: r for r in cp.compute(a, missions)}, missions

    def take_off(self, **stated):
        """Change what the mission screening states for the take-off, in the copy: the normal way in for this tool."""
        msn = self.crp.parent / "MSN-EWTW-NRG-001" / "missions.yaml"
        doc = yaml.safe_load(msn.read_text(encoding="utf-8"))
        for key, value in stated.items():
            doc["analysis"]["takeoff_demand"][key]["value"] = value
        msn.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")

    def cells(self, lines, start):
        return [x.strip() for x in next(l for l in lines if l.startswith(start)).strip("|").split("|")]

    def fails(self, fragment):
        bad, lines = cp.run(self.crp, self.reg)
        self.assertTrue(any(fragment in b for b in bad), f"expected {fragment!r} in {bad}")
        self.assertEqual(len(lines), 1, "a failing run prints only its first line")

    # the analysis as committed
    def test_committed_analysis_passes_and_its_readme_is_current(self):
        bad, lines = cp.run(CRP, REG, "check")
        self.assertEqual(bad, [])
        self.assertEqual(lines[0], "CRP-EWTW-CRZ-001 0.3.2 for KNOT-EWTW-CRZ-001: 4 points on 3 missions of MSN-EWTW-NRG-001 0.4.0; "
                                   "30 figures, 7 of them assumptions; rule failures: none")

    def test_standard_atmosphere_matches_its_table(self):
        for feet, kelvin, hpa in ((0, 288.15, 1013.25), (8000, 272.30, 752.6), (25000, 238.62, 376.0), (35000, 218.81, 238.4), (41000, 216.65, 178.7)):
            t, p, a = cp.atmosphere(feet)
            self.assertAlmostEqual(t, kelvin, delta=0.01)
            self.assertAlmostEqual(p / 100, hpa, delta=0.15)
            self.assertAlmostEqual(a, math.sqrt(1.4 * 287.05287 * kelvin), delta=0.01)

    def test_speed_and_time_by_hand(self):
        rows, _ = self.rows()
        self.assertAlmostEqual(rows["P2"]["tas"], 360 * 1852 / 3600, places=6)             # 185.2 m/s
        self.assertAlmostEqual(rows["P2"]["mach"], 185.2 / 309.66, places=3)                # speed of sound at 25,000 ft
        self.assertAlmostEqual(rows["P4"]["tas"], 0.78 * 296.54, delta=0.02)                # Mach 0.78 at 35,000 ft: 231.3 m/s, 450 kt
        self.assertAlmostEqual(rows["P2"]["flights"]["L"]["minutes"], 2_000_000 / 185.2 / 60, places=6)   # 180 minutes
        self.assertAlmostEqual(rows["P4"]["flights"]["S"]["minutes"], 500_000 / 231.30 / 60, delta=0.01)

    def test_point_with_the_nominal_efficiency_reproduces_the_mission_screening(self):
        rows, missions = self.rows()
        model = mc.Model(missions, "nominal")
        for m in missions["missions"]:
            if m["key"] in ("S", "M", "L"):
                self.assertAlmostEqual(rows["P3"]["flights"][m["key"]]["mass"], model.option_b(m), places=6)
        self.assertAlmostEqual(rows["P3"]["flights"]["L"]["mass"] / 1000, 44.1, delta=0.05)
        self.assertAlmostEqual(rows["P3"]["flights"]["L"]["fuel"], 6839, delta=1)

    def test_mission_at_the_jet_point_by_hand(self):
        rows, a = self.rows()
        product = 0.35 * 0.90 * 0.76 * 15                                                   # turbogenerator, electric chain, fan of P4, lift-to-drag
        per_km = 1000 * G / (product * a["fuel_energy_mj_per_kg"]["value"] * 1e6)
        fitted = mc.fit(a)
        km = 2000 * 1.05 + fitted["terminal_km"] + 185 + 400 * 30 / 60                      # trip with contingency, terminal phases, alternate, final reserve
        share = 1 - math.exp(-per_km * km)
        mass = (a["reference"]["basic_operating_kg"]["value"] + 100 * 95) / (1 - share)
        self.assertAlmostEqual(rows["P4"]["flights"]["L"]["mass"], mass, delta=0.5)
        self.assertAlmostEqual(rows["P4"]["flights"]["L"]["fuel"], mass * share, delta=0.5)
        self.assertGreater(rows["P4"]["flights"]["L"]["fuel"], rows["P3"]["flights"]["L"]["fuel"])

    def test_cruise_power_by_hand(self):
        rows, _ = self.rows()
        self.assertAlmostEqual(rows["P2"]["cruise"], G * 185.2 / (15 * 0.85 * 0.90) / 1000, places=6)       # 0.158 kW/kg
        self.assertAlmostEqual(rows["P4"]["cruise"], G * rows["P4"]["tas"] / (15 * 0.76 * 0.90) / 1000, places=6)
        self.assertGreater(rows["P4"]["cruise"], rows["P4"]["takeoff"], "at the jet point the cruise asks more than the nominal take-off power, read at the terminals")
        self.assertLess(rows["P1"]["cruise"], rows["P1"]["takeoff"])
        self.assertAlmostEqual(rows["P4"]["propulsors"], G * rows["P4"]["tas"] / (15 * 0.76) / 1000, places=6)      # what the propulsors receive: no electric chain
        self.assertLess(rows["P4"]["propulsors"], rows["P4"]["takeoff"], "read at the propulsors, the take-off asks more than the cruise at the jet point too")
        self.assertEqual(cp.on_each_boundary(rows["P4"]), (rows["P4"]["propulsors"], rows["P4"]["cruise"], rows["P4"]["turbines"]))
        _, lines = cp.run(self.crp, self.reg)
        row = next(l for l in lines if l.startswith("| `P4` | 0.221 |"))                                             # the take-off figure read on each boundary in turn
        self.assertEqual([x.strip() for x in row.strip("|").split("|")][-3:], ["99%", "111%", "114%"])

    def test_published_point_by_hand(self):
        q = self.rows()[0]["P2"]["published"]
        self.assertAlmostEqual(q["per_kg"], 7894 * 0.745699872 / 29574, places=6)                            # 0.199 kW/kg at the shaft
        self.assertAlmostEqual(q["share"], 7894 / 9160, places=6)                                            # 86 % of take-off power
        self.assertAlmostEqual(q["product"], G * 185.2 / (1000 * q["per_kg"]), places=6)                     # 9.1
        self.assertAlmostEqual(q["model"], G * 185.2 / (15 * 0.85) / 1000, places=6)                         # 0.142 kW/kg, no electric chain
        self.assertAlmostEqual(q["cruise"], q["per_kg"] / 0.90, places=6)
        self.assertEqual([f"{x / 0.20:.0%}" for x in (q["per_kg"], q["cruise"], q["cruise"] / 0.97)], ["100%", "111%", "114%"])
        _, lines = cp.run(self.crp, self.reg)
        self.assertTrue(any("0.221 kW/kg at the terminals of the generators: 100%, 111% or 114% of the nominal take-off power" in l for l in lines))

    def test_air_flow_of_a_gas_turbine_by_hand(self):
        self.assertAlmostEqual(cp.air_flow(288.15, 101325.0, 0.0), 1.0, places=9)                             # sea level at rest
        self.assertAlmostEqual(cp.air_flow(238.62, 37600.0, 0.0), (376.0 / 1013.25) / math.sqrt(238.62 / 288.15), delta=1e-4)   # 25,000 ft at rest: 0.408
        rows, _ = self.rows()
        ram = 1 + 0.2 * (185.2 / 309.66) ** 2                                                                 # Mach 0.598 at 25,000 ft: 1.0715
        by_hand = (376.0 / 1013.25) * ram ** 3.5 / math.sqrt(238.62 / 288.15 * ram)                           # 0.502
        self.assertAlmostEqual(rows["P2"]["air"], by_hand, delta=5e-4)
        self.assertAlmostEqual(rows["P2"]["air"], 0.502, delta=0.001)
        ram = 1 + 0.2 * 0.78 ** 2                                                                             # 1.1217 at the jet point
        self.assertAlmostEqual(rows["P4"]["air"], (238.4 / 1013.25) * ram ** 3.5 / math.sqrt(218.81 / 288.15 * ram), delta=5e-4)   # 0.381
        self.assertGreater(rows["P1"]["air"], rows["P2"]["air"])
        self.assertGreater(rows["P3"]["air"], rows["P4"]["air"])

    def test_cruise_power_referred_to_sea_level_by_hand(self):
        rows, _ = self.rows()
        for key, low in (("P1", 1.0), ("P2", 1.5), ("P3", 1.7), ("P4", 2.8)):
            self.assertGreater(rows[key]["cruise"] / rows[key]["air"] / rows[key]["takeoff"], low, f"{key}: the cruise referred to sea level is above the take-off power, read at the terminals")
        self.assertLess(rows["P1"]["propulsors"] / rows["P1"]["air"] / rows["P1"]["takeoff"], 1.0, "P1: read at the propulsors, the take-off asks more of the gas turbines than the cruise")
        _, lines = cp.run(self.crp, self.reg)
        row = next(l for l in lines if l.startswith("| `P2` | 50% |"))
        mass = rows["P2"]["flights"]["L"]["mass"]
        self.assertAlmostEqual(rows["P2"]["turbines"], rows["P2"]["cruise"] / 0.97, places=9)                          # the shafts carry the generator loss
        self.assertAlmostEqual(rows["P2"]["propulsors"], rows["P2"]["cruise"] * 0.90, places=9)                        # the propulsors receive what the chain leaves
        by_hand = [G * 185.2 / (15 * 0.85) / 1000 * x / rows["P2"]["air"] / 0.20 for x in (1, 1 / 0.90, 1 / 0.90 / 0.97)]   # 0.142 kW/kg at the propulsors, then each boundary upstream
        self.assertEqual([f"{x:.0%}" for x in by_hand], ["142%", "158%", "163%"])
        self.assertEqual([x.strip() for x in row.strip("|").split("|")][2:],
                         [f"{rows['P2']['cruise'] * mass / 1000:.1f}", f"{rows['P2']['cruise'] / 0.97 * mass / 1000:.1f}",
                          f"{rows['P2']['cruise'] / 0.97 * mass / 1000 / rows['P2']['air']:.1f}", f"{mass * 0.20 / 0.90 / 0.97 / 1000:.1f}", "142%", "142%", "158%", "163%"])
        row = next(l for l in lines if l.startswith("| `P1` | 56% |"))
        self.assertEqual([x.strip() for x in row.strip("|").split("|")][-3:], ["98%", "109%", "112%"])                # at the slowest point one reading is below the take-off
        self.assertAlmostEqual(rows["P2"]["published"]["sea_level_shp"], 7894 / rows["P2"]["air"], places=6)   # 15,700 shp
        self.assertAlmostEqual(rows["P2"]["published"]["sea_level_shp"] / 9160, 1.72, delta=0.01)

    def test_convention_is_read_from_the_mission_screening_and_the_three_readings_are_kept(self):
        _, missions = self.rows()
        self.assertEqual(cp.BOUNDARIES, ("the shafts of the propulsors", "the terminals of the generators", "the shafts of the gas turbines"))
        self.assertEqual(cp.BOUNDARIES, tuple(mc.BOUNDARIES.values()), "one vocabulary for the boundaries in both screenings")
        self.assertEqual(cp.MACHINES, {"motors": "propulsor-shafts", "generators": "generator-terminals", "gas turbines": "turbine-shafts"})
        self.assertEqual(set(cp.MACHINES.values()), set(mc.BOUNDARIES), "each machine has its boundary, and each boundary its machine")
        self.assertEqual(cp.convention(missions), ("the shafts of the propulsors", "KNOT-EWTW-NRG-001, ruling R4 of 2026-12-05"))
        _, lines = cp.run(self.crp, self.reg)
        for start, words, by_the_convention in (
                ("| Point | Cruise, kW/kg |", "Cruise against take-off", "Cruise against the take-off demand of the generators, at their terminals: the convention"),
                ("| Point | Air flow against sea level at rest |", "Against take-off power", "Referred to sea level against the take-off demand of the gas turbines, at their shafts: the convention")):
            cells = self.cells(lines, start)
            self.assertEqual(cells[-4:], [by_the_convention] + [f"{words}, with the take-off figure at {b}: kept for the record" for b in cp.BOUNDARIES])
            self.assertEqual(sum("the convention" in c for c in cells), 1, "one column by the convention in each table, and the three readings beside it")
        self.assertEqual(self.cells(lines, "| Point | Cruise, kW/kg |")[:5],
                         ["Point", "Cruise, kW/kg", "Cruise, MW", "Take-off demand at the shafts of the propulsors, MW", "Take-off demand at the terminals of the generators, MW"])
        self.assertEqual(self.cells(lines, "| Point | Air flow against sea level at rest |")[5], "Take-off demand at the shafts of the gas turbines, MW")
        self.assertTrue(any("is a demand at the shafts of the propulsors (KNOT-EWTW-NRG-001, ruling R4 of 2026-12-05), and the megawatts of the take-off are that demand." in l for l in lines))
        self.assertTrue(any("less the 0% that storage supplies, divided by the electric chain, plus 0 kW of other electrical loads" in l for l in lines))
        self.assertIn("By the convention the cruise referred to sea level is below the take-off demand of the gas turbines, at their shafts, at `P1`, 97.7%, and above it at `P2`, `P3` and `P4`. "
                      "The rule refers the cruise to sea level at rest on a standard day. A hot day, a high field and the loss of a unit are not in the comparison.", lines)

    def test_each_machine_is_set_against_the_demand_on_its_own_boundary(self):
        rows, missions = self.rows()
        r = rows["P1"]
        mass = r["flights"]["L"]["mass"]
        shafts, terminals = mass * 0.20, mass * 0.20 / 0.90                                                    # kW: nothing from storage, no other load, the chain of the cruise
        self.assertEqual(r["demand"], mc.takeoff_demand(missions, mass, 0.90, 0.97))
        for at, by_hand in (("propulsor-shafts", shafts), ("generator-terminals", terminals), ("turbine-shafts", terminals / 0.97)):
            self.assertAlmostEqual(r["demand"][at], by_hand, places=6)
        self.assertEqual([f"{r['demand'][at] / 1000:.5f}" for at in mc.BOUNDARIES], ["8.81832", "9.79813", "10.10116"])       # MW, at 44,091.58 kg
        self.assertAlmostEqual(r["against"]["motors"], r["propulsors"] * mass / shafts, places=12)
        self.assertAlmostEqual(r["against"]["generators"], r["cruise"] * mass / terminals, places=12)
        self.assertAlmostEqual(r["against"]["gas turbines"], r["turbines"] / r["air"] * mass / (terminals / 0.97), places=12)
        self.assertEqual([f"{r['against'][k]:.2%}" for k in cp.MACHINES], ["54.41%", "54.41%", "97.72%"])
        for row in rows.values():                                                                              # with the generators alone on the take-off, each machine has the first reading
            first = cp.on_each_boundary(row)[0] / row["takeoff"]
            self.assertAlmostEqual(row["against"]["motors"], first, places=12)
            self.assertAlmostEqual(row["against"]["generators"], first, places=12)
            self.assertAlmostEqual(row["against"]["gas turbines"], first / row["air"], places=12)
        self.assertAlmostEqual(rows["P2"]["published"]["against"], 7894 * 0.745699872 / 29574 / 0.20, places=12)          # 0.9952: the published cruise is not the whole take-off demand
        _, lines = cp.run(self.crp, self.reg)
        self.assertEqual(self.cells(lines, "| `P1` | 0.121 |")[3:], ["8.8", "9.8", "54%", "54%", "60%", "62%"])
        self.assertEqual(self.cells(lines, "| `P1` | 56% |")[4:], ["9.9", "10.1", "98%", "98%", "109%", "112%"])
        self.assertTrue(any(l.endswith("By the convention, against the take-off demand of the generators at their terminals, it is 99.5%.") for l in lines))

    def test_storage_and_other_loads_at_take_off_turn_the_slowest_point(self):
        before, _ = self.rows()
        _, lines = cp.run(self.crp, self.reg)
        readings = {key: (self.cells(lines, f"| `{key}` | {before[key]['cruise']:.3f} |")[-3:], self.cells(lines, f"| `{key}` | {before[key]['air']:.0%} |")[-3:]) for key in before}
        self.take_off(storage_share=0.25, other_loads_kw=300.0)                                                # a quarter of the demand from storage, 300 kW of other loads on the generators
        bad, lines = cp.run(self.crp, self.reg)
        self.assertEqual(bad, [], "the mission screening admits both, and so does this one")
        rows, missions = self.rows()
        r = rows["P1"]
        mass = r["flights"]["L"]["mass"]
        self.assertAlmostEqual(mass, before["P1"]["flights"]["L"]["mass"], places=9)                           # the take-off does not enter the mission
        terminals = mass * 0.20 * (1 - 0.25) / 0.90 + 300.0                                                    # kW
        self.assertEqual([f"{x / 1000:.5f}" for x in (mass * 0.20, terminals, terminals / 0.97)], ["8.81832", "7.64860", "7.88515"])
        self.assertEqual([f"{r['demand'][at] / 1000:.5f}" for at in mc.BOUNDARIES], ["8.81832", "7.64860", "7.88515"])
        self.assertAlmostEqual(r["against"]["motors"], r["propulsors"] * mass / (mass * 0.20), places=12)      # the motors give the whole demand, whatever supplies them
        self.assertAlmostEqual(r["against"]["generators"], r["cruise"] * mass / terminals, places=12)
        self.assertAlmostEqual(r["against"]["gas turbines"], r["turbines"] / r["air"] * mass / (terminals / 0.97), places=12)
        self.assertEqual([f"{r['against'][k]:.2%}" for k in cp.MACHINES], ["54.41%", "69.70%", "125.19%"])
        self.assertEqual(f"{r['turbines'] / r['air'] * mass / 1000:.5f}", "9.87131")                           # MW: the size the cruise asks is what it was
        self.assertLess(before["P1"]["against"]["gas turbines"], 1.0)
        self.assertGreater(r["against"]["gas turbines"], 1.0, "the cruise, and not the take-off, now asks more of the gas turbines at the slowest point")
        self.assertEqual(self.cells(lines, "| `P1` | 0.121 |")[3:6], ["8.8", "7.6", "70%"])
        self.assertEqual(self.cells(lines, "| `P1` | 56% |")[4:7], ["9.9", "7.9", "125%"])
        self.assertTrue(any(l.startswith("By the convention the cruise referred to sea level is below the take-off demand of the gas turbines, at their shafts, at no point, "
                                         "and above it at `P1`, `P2`, `P3` and `P4`.") for l in lines))
        self.assertTrue(any("less the 25% that storage supplies, divided by the electric chain, plus 300 kW of other electrical loads" in l for l in lines))
        for key in rows:                                                                                       # the three readings take the bare figure: nothing of the take-off moves them
            self.assertEqual((self.cells(lines, f"| `{key}` | {rows[key]['cruise']:.3f} |")[-3:], self.cells(lines, f"| `{key}` | {rows[key]['air']:.0%} |")[-3:]), readings[key])
            self.assertEqual(cp.on_each_boundary(rows[key]), cp.on_each_boundary(before[key]))
        self.assertEqual(readings["P1"], (["54%", "60%", "62%"], ["98%", "109%", "112%"]))
        self.assertAlmostEqual(rows["P2"]["published"]["against"], 7894 * 0.745699872 / 29574 / 0.90 * mass / terminals, places=9)

    def test_outcome_by_the_convention_follows_the_figures(self):
        self.edit(lambda a: self.point(a, "P1")["propulsor_efficiency"].update(value=0.80))                   # the slowest point then asks more than the take-off
        _, lines = cp.run(self.crp, self.reg)
        self.assertTrue(any(l.startswith("By the convention the cruise referred to sea level is below the take-off demand of the gas turbines, at their shafts, at no point, "
                                         "and above it at `P1`, `P2`, `P3` and `P4`.") for l in lines))
        self.assertEqual(cp.listed(["a"]), "a")
        self.assertEqual(cp.listed(["a", "b"]), "a and b")
        self.assertEqual(cp.listed(["a", "b", "c"]), "a, b and c")

    def test_gas_turbine_rule_is_a_declared_assumption(self):
        self.edit(lambda a: a["gas_turbine"].update(basis="source"))
        self.fails("gas_turbine: the rule is `corrected-flow`, an assumption with a note")
        self.edit(lambda a: a["gas_turbine"].update(basis="assumption", rule="density"))
        self.fails("gas_turbine: the rule is `corrected-flow`, an assumption with a note")
        self.edit(lambda a: a.pop("gas_turbine"))
        self.fails("missing section gas_turbine")

    def test_generator_efficiency_is_declared(self):
        self.edit(lambda a: a["gas_turbine"].pop("generator_efficiency"))
        self.fails("gas_turbine: generator_efficiency is a figure between 0 and 1, from the shaft to the terminals")
        self.edit(lambda a: a["gas_turbine"].update(generator_efficiency={"value": 1.2, "basis": "assumption"}))
        self.fails("gas_turbine: generator_efficiency is a figure between 0 and 1, from the shaft to the terminals")

    def test_generator_efficiency_is_counted_among_the_figures(self):
        a = yaml.safe_load(self.path.read_text(encoding="utf-8"))["analysis"]
        self.assertEqual(sum(1 for x in cp.figures(a) if x is a["gas_turbine"]["generator_efficiency"]), 1)
        self.edit(lambda a: a["gas_turbine"]["generator_efficiency"].update(basis="source", ref="Test"))             # one assumption fewer, the same count of figures
        self.assertIn("30 figures, 6 of them assumptions", cp.run(self.crp, self.reg)[1][0])

    # the carbon dioxide metric against the minimum objective
    def test_carbon_dioxide_metric_by_hand(self):
        rows, _ = self.rows()
        c = rows["P2"]["co2"]
        mtom = rows["P2"]["flights"]["L"]["mass"]                                                             # 44.1 t
        self.assertAlmostEqual(mtom, 44100, delta=100)
        high, low = 0.92 * mtom, 0.45 * mtom + 0.63 * mtom ** 0.924
        self.assertAlmostEqual(low, 32170, delta=60)                                                          # 19,845 + 12,320
        per_kg_km = 1000 * 9.80665 / (0.35 * 0.90 * 0.85 * 15 * 43.0e6)                                       # 5.68e-5 kg of fuel for each kg and km
        per_km = per_kg_km * (high + (high + low) / 2 + low) / 3                                              # 2.06 kg/km
        self.assertAlmostEqual(c["per_km"], per_km, delta=1e-4)
        self.assertAlmostEqual(c["per_km"], 2.06, delta=0.01)
        for key, area, metric in (("low", 60, 0.77), ("nominal", 75, 0.73), ("high", 95, 0.69)):
            self.assertAlmostEqual(c["metric"][key], per_km / area ** 0.24, delta=1e-4)
            self.assertAlmostEqual(c["metric"][key], metric, delta=0.006)
        x = math.log10(mtom)
        limit = 10 ** (-2.73780 + 0.681310 * x - 0.0277861 * x * x)                                           # 0.67 kg/km
        self.assertAlmostEqual(c["limit"], limit, delta=1e-6)
        self.assertAlmostEqual(c["limit"], 0.672, delta=0.002)
        self.assertAlmostEqual(c["objective"], 0.89 * limit, delta=1e-6)                                      # the taxonomy: 11 % below
        self.assertAlmostEqual(c["metric"]["nominal"] / c["objective"], 1.23, delta=0.01)
        self.assertAlmostEqual(c["product"], 0.35 * 0.90 * 0.85 * 15, places=6)                               # 4.02
        self.assertAlmostEqual(c["needed"], c["product"] * c["metric"]["nominal"] / c["objective"], places=6)
        self.assertAlmostEqual(c["needed"], 4.92, delta=0.02)

    def test_jet_point_is_further_from_the_objective(self):
        rows, _ = self.rows()
        self.assertEqual(rows["P1"]["co2"]["metric"], rows["P2"]["co2"]["metric"], "one lift-to-drag ratio and one propulsor efficiency: equal metrics")
        self.assertAlmostEqual(rows["P4"]["co2"]["product"], 0.35 * 0.90 * 0.76 * 15, places=6)
        self.assertGreater(rows["P4"]["co2"]["metric"]["nominal"] / rows["P4"]["co2"]["objective"], 1.35)
        _, lines = cp.run(self.crp, self.reg)
        self.assertIn("Points that meet the minimum objective at the nominal cabin area: none. ", "\n".join(lines))
        row = next(l for l in lines if l.startswith("| `P4` | 45.0 |"))
        self.assertEqual([x.strip() for x in row.strip("|").split("|")][2:], ["2.36", "0.88, 0.84 and 0.79", "0.68", "0.60", "139%", "3.59, 4.98"])

    def test_objective_is_the_most_stringent_limit(self):
        self.edit(lambda a: a["co2_metric"]["margins"].pop())                                                # without the taxonomy the stricter standard leads
        c = self.rows()[0]["P2"]["co2"]
        self.assertAlmostEqual(c["objective"], 0.90 * c["limit"], delta=1e-9)
        self.edit(lambda a: a["co2_metric"]["margins"].append({"key": "future", "name": "A limit not yet written", "below": 0.30, "basis": "source", "ref": "Test"}))
        rows, _ = self.rows()
        c = rows["P2"]["co2"]
        self.assertAlmostEqual(c["objective"], 0.70 * c["limit"], delta=1e-9)
        self.assertIn("| A limit not yet written — the most stringent | 30% | Test |", cp.run(self.crp, self.reg)[1])

    def test_better_efficiency_meets_the_objective(self):
        path = next(self.tmp.rglob("missions.yaml"))
        doc = yaml.safe_load(path.read_text(encoding="utf-8"))
        doc["analysis"]["parameters"]["lift_to_drag"]["nominal"] = 17.5                                       # 0.38 x 0.90 x 0.88 x 17.5 = 5.27, above the 4.9 needed
        doc["analysis"]["parameters"]["turbogenerator_efficiency"]["nominal"] = 0.38
        path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")
        self.edit(lambda a: [p["propulsor_efficiency"].update(value=0.88) for p in a["points"] if p["key"] != "P4"])
        _, lines = cp.run(self.crp, self.reg)
        text = "\n".join(lines)
        self.assertIn("Points that meet the minimum objective at the nominal cabin area: `P1`, `P2`, `P3`. ", text)

    def test_carbon_dioxide_inputs_are_declared(self):
        self.edit(lambda a: a["co2_metric"]["cabin_area_m2"].update(basis="source"))
        self.fails("co2_metric: cabin_area_m2 is an assumption with low, nominal and high in rising order and a note")
        self.edit(lambda a: a["co2_metric"]["cabin_area_m2"].update(basis="assumption", low=80))
        self.fails("co2_metric: cabin_area_m2 is an assumption with low, nominal and high in rising order and a note")
        self.edit(lambda a: (a["co2_metric"]["cabin_area_m2"].update(low=60), a["co2_metric"]["margins"][0].pop("ref")))
        self.fails("co2_metric: each margin has a key, a name and a share below the limit from 0 to under 1, read at a source")
        self.edit(lambda a: (a["co2_metric"]["margins"][0].update(ref="Test"), a["co2_metric"]["objective"].update(basis="assumption")))
        self.fails("co2_metric: the objective is a decision that names its act")
        self.edit(lambda a: a.pop("co2_metric"))
        self.fails("missing section co2_metric")

    def test_limit_formula_has_a_range(self):
        self.edit(lambda a: a["co2_metric"]["limit"].update(up_to_kg=40000))
        rows, lines = self.rows()[0], cp.run(self.crp, self.reg)[1]
        self.assertNotIn("co2", rows["P2"])
        self.assertTrue(any(l.startswith("| `P2` | — |") and "beyond the formula" in l for l in lines))

    def test_cabin_compression_by_hand(self):
        rows, _ = self.rows()
        ratio = 752.6 / 376.0
        self.assertAlmostEqual(rows["P2"]["ratio"], ratio, delta=0.002)
        self.assertAlmostEqual(rows["P2"]["work"], 1004.7 * 238.62 * (ratio ** (0.4 / 1.4) - 1) / 1000, delta=0.1)   # 53 kJ/kg
        self.assertGreater(rows["P4"]["work"], 1.5 * rows["P2"]["work"])

    def test_cabin_below_the_cruise_altitude_needs_no_compression(self):
        self.edit(lambda a: self.point(a, "P1")["altitude_ft"].update(value=6000))
        row = self.rows()[0]["P1"]
        self.assertEqual((row["ratio"], row["work"]), (1.0, 0.0))

    def test_inception_voltage_is_interpolated_on_the_measured_rows(self):
        table = [{"mbar": 1013, "kv": 1.79}, {"mbar": 500, "kv": 1.49}, {"mbar": 250, "kv": 1.27}, {"mbar": 100, "kv": 1.02}, {"mbar": 50, "kv": 0.91}]
        self.assertEqual(cp.inception(table, 1013.25), 1.0)
        self.assertAlmostEqual(cp.inception(table, 250), 1.27 / 1.79, places=9)
        x = (math.log(376.0) - math.log(250)) / (math.log(500) - math.log(250))
        self.assertAlmostEqual(cp.inception(table, 376.0), (1.27 + x * 0.22) / 1.79, places=9)               # 78 %
        self.assertIsNone(cp.inception(table, 40))
        self.assertAlmostEqual(self.rows()[0]["P4"]["inception"], 0.70, delta=0.01)

    def test_generated_section_is_checked_and_written(self):
        self.edit(lambda a: self.point(a, "P4")["altitude_ft"].update(value=37000))
        self.assertEqual(cp.run(self.crp, self.reg, "check")[0], ["README.md: the generated section differs from the output; run again with --write"])
        self.assertEqual(cp.run(self.crp, self.reg, "write")[0], [])
        self.assertIn("37,000 ft", (self.crp / "README.md").read_text(encoding="utf-8"))

    # form and references
    def test_speed_is_in_knots_or_in_mach_below_one(self):
        self.edit(lambda a: self.point(a, "P4")["speed"].update(value=1.2))
        self.fails("point P4: speed is a figure in kt of true airspeed or in mach below 1")
        self.edit(lambda a: self.point(a, "P4")["speed"].update(value=0.78, unit="km/h"))
        self.fails("point P4: speed is a figure in kt of true airspeed or in mach below 1")

    def test_figure_read_at_a_source_names_it(self):
        self.edit(lambda a: self.point(a, "P2")["altitude_ft"].pop("ref"))
        self.fails("point P2: altitude_ft is a figure between 0 and 45,000 ft")

    def test_efficiency_and_altitude_have_bounds(self):
        self.edit(lambda a: self.point(a, "P1")["propulsor_efficiency"].update(value=1.0))
        self.fails("point P1: propulsor_efficiency is a figure above 0 and below 1")
        self.edit(lambda a: (self.point(a, "P1")["propulsor_efficiency"].update(value=0.85), self.point(a, "P1")["altitude_ft"].update(value=60000)))
        self.fails("point P1: altitude_ft is a figure between 0 and 45,000 ft")

    def test_point_names_an_option_of_its_knot(self):
        self.edit(lambda a: self.point(a, "P3").update(option="D"))
        self.fails("point P3: option D is not an option of KNOT-EWTW-CRZ-001")

    def test_points_are_unique(self):
        self.edit(lambda a: a["points"].append(dict(self.point(a, "P1"))))
        self.fails("point P1 repeated")

    def test_published_point_is_complete_and_sourced(self):
        self.edit(lambda a: self.point(a, "P2")["published"].pop("takeoff_shp"))
        self.fails("point P2: published gives takeoff_kg, cruise_shp and takeoff_shp read at a source")

    def test_insulation_rows_fall_from_sea_level(self):
        self.edit(lambda a: a["insulation"]["table"].reverse())
        self.fails("insulation: the rows go from sea level down, by falling pressure")

    def test_serves_a_knu_of_its_knot(self):
        self.edit(lambda a: a.update(serves="KNU-EWTW-CRZ-001-09"))
        self.fails("KNU-EWTW-CRZ-001-09 is not a KNU of KNOT-EWTW-CRZ-001")

    def test_mission_screening_is_found_and_sound(self):
        self.edit(lambda a: a.update(missions="MSN-EWTW-XXX-001"))
        self.fails("missions names the folder of a mission screening beside this one")
        self.edit(lambda a: a.update(missions="MSN-EWTW-NRG-001"))
        msn = self.crp.parent / "MSN-EWTW-NRG-001" / "missions.yaml"
        msn.write_text(msn.read_text(encoding="utf-8").replace("id: MSN-EWTW-NRG-001", "id: ''", 1), encoding="utf-8")
        self.fails("the mission screening MSN-EWTW-NRG-001 fails its own check")

    def test_mission_screening_without_its_boundary_fails(self):
        msn = self.crp.parent / "MSN-EWTW-NRG-001" / "missions.yaml"
        text = msn.read_text(encoding="utf-8")
        self.assertEqual(text.count("boundary: {value: propulsor-shafts, basis: decision"), 1)
        msn.write_text(text.replace("boundary: {value: propulsor-shafts, basis: decision", "boundary: {value: propulsor-shafts, basis: assumption", 1), encoding="utf-8")
        self.fails("the mission screening MSN-EWTW-NRG-001 fails its own check")                              # the boundary is a decision, with its act on record


if __name__ == "__main__":
    unittest.main()
