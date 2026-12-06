# Generated 2026-12-06 - budget_figures_test.py (0.1.1)
"""Tests of tools/budget_figures.py on the figures of the first budget of the eWTW. Run from the repository root:

    python3 tools/budget_figures_test.py

Each test copies the KNOT register to a temporary folder, changes one input and expects the matching result. The power
at the four boundaries is computed again by hand and checked against the turbogenerator figures, and so is the take-off
demand of the mission screening; the fold method and the heat relations are computed again, and two runs must write the
same bytes.
"""
import pathlib
import shutil
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import budget_figures as bf  # noqa: E402

MODEL = pathlib.Path("01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW")
REG = MODEL / "01-02-01-01-01-02_KNOT_Knowledge-Node-Register"
FIG = REG / "000_General" / "evidence" / "FIG-EWTW-CRZ-001"
TGF = REG / "000_General" / "evidence" / "TGF-EWTW-GEN-001" / "turbogenerator-figures.yaml"


class BudgetFigures(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.reg = self.tmp / "register"
        shutil.copytree(REG, self.reg)
        self.folder = self.reg / "000_General" / "evidence" / "FIG-EWTW-CRZ-001"
        self.path = self.folder / "budget-figures.yaml"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, change):
        doc = yaml.safe_load(self.path.read_text(encoding="utf-8"))
        change(doc["analysis"])
        self.path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")

    def fails(self, text, mode=None):
        bad, lines = bf.run(self.folder, self.reg, mode)
        self.assertTrue(any(text in b for b in bad), bad)
        self.assertEqual(len(lines), 1)

    def computed(self):
        f = yaml.safe_load(self.path.read_text(encoding="utf-8"))["analysis"]
        screening, failure = bf.load_screening(self.folder, self.reg)
        self.assertIsNone(failure)
        r, failure = bf.compute(f, screening)
        self.assertIsNone(failure)
        return f, r

    def test_committed_analysis_passes_and_its_figures_are_current(self):
        bad, lines = bf.run(FIG, REG, "check")
        self.assertEqual(bad, [])
        self.assertTrue(lines[0].startswith("FIG-EWTW-CRZ-001 0.1.1 for KNOT-EWTW-CRZ-001: 5 lines of the budget, 22 values"))

    def test_power_at_four_boundaries_by_hand_and_against_the_turbogenerator_figures(self):
        _, r = self.computed()
        p = r["base"]["power"]
        self.assertAlmostEqual(p["propeller"], p["useful"] / 0.85, places=12)
        self.assertAlmostEqual(p["terminals"], p["propeller"] / 0.90, places=12)
        self.assertAlmostEqual(p["shafts"], p["terminals"] / 0.97, places=12)
        cruise = yaml.safe_load(TGF.read_text(encoding="utf-8"))["analysis"]["reference"]["cruise_mw"]["value"]
        self.assertAlmostEqual(p["shafts"], cruise, places=6)             # one working reference in both folders
        self.assertAlmostEqual(r["losses"]["downstream"], p["terminals"] * 0.10, places=12)
        self.assertAlmostEqual(r["losses"]["with generators"], p["shafts"] - p["terminals"] * 0.90, places=12)

    def test_take_off_demand_by_hand_and_against_the_turbogenerator_figures(self):
        _, r = self.computed()
        mass, t = r["base"]["takeoff"], r["takeoff"]
        self.assertEqual(list(t), ["propulsor-shafts", "generator-terminals", "turbine-shafts"])
        self.assertAlmostEqual(t["propulsor-shafts"], 0.20 * mass / 1000, places=12)          # MW, where the ruling puts the demand
        self.assertAlmostEqual(t["generator-terminals"], 0.20 * mass / 1000 / 0.90, places=12)
        self.assertAlmostEqual(t["turbine-shafts"], 0.20 * mass / 1000 / 0.90 / 0.97, places=12)
        self.assertEqual(r["stated"], {"act": "KNOT-EWTW-NRG-001, ruling R4 of 2026-12-05", "at": "propulsor-shafts", "per_kg": 0.20, "storage_share": 0.0, "other_loads_kw": 0.0})
        demand = yaml.safe_load(TGF.read_text(encoding="utf-8"))["analysis"]["reference"]["takeoff_demand"]
        same = next(s for s in demand["sets"] if s["key"] == demand["working_set"])
        self.assertAlmostEqual(mass, same["takeoff_kg"], delta=0.05)                           # one working reference in both folders
        _, lines = bf.run(self.folder, self.reg)
        self.assertTrue(any(line.startswith("The take-off demand of the mission screening stands at the shafts of the propulsors, here the propeller shafts "
                                            "(KNOT-EWTW-NRG-001, ruling R4 of 2026-12-05). At 0.20 kW for each kilogram of the take-off mass of this case, 39,138.5 kg, it is 7.828 MW there.")
                            and "other electrical loads: 8.697 MW. At the turbine shafts, through the generator, it is 8.966 MW." in line for line in lines))

    def test_nominal_comparator_moves_nothing_and_the_stresses_match_the_budget(self):
        _, r = self.computed()
        shifts = {(line["key"], v["label"]): round(v["shift"], 1) for line in r["lines"] for v in line["values"]}
        self.assertEqual(shifts[("drag", "15.74")], 0.0)                  # the comparator the screening is set on
        for key, label, points in (("propeller", "0.80", 5.0), ("drag", "+1/4 of the excess", 2.8), ("mass_ratio", "2.27", 4.4),
                                   ("chain", "0.88", 1.8), ("brace", "0 %", 1.7)):
            self.assertEqual(shifts[(key, label)], points)               # the review record of 2026-11-24

    def test_fold_by_hand(self):
        _, r = self.computed()
        for span, station, inc in r["fold"]:
            self.assertAlmostEqual(station, span / 40.0, places=12)
            self.assertAlmostEqual(inc, 0.659 * (1 - span / 40.0), places=12)
        self.assertEqual([round(100 * x[2], 2) for x in r["fold"]], [8.24, 6.92, 6.75])

    def test_figures_are_deterministic(self):
        f, r = self.computed()
        self.assertEqual(bf.figures_svg(f, r), bf.figures_svg(*self.computed()))

    def test_an_input_that_is_not_a_figure_fails(self):
        self.edit(lambda a: a["budget_lines"][0]["published"][0]["set"][0].update(path="points.P2.no_such_figure"))
        self.fails("is not a figure of the inputs")

    def test_published_value_needs_read_and_kind(self):
        self.edit(lambda a: a["budget_lines"][1]["published"][1].update(read="maybe"))
        self.fails("`read` is one of")

    def test_heat_relation_needs_a_source(self):
        self.edit(lambda a: a["heat"]["relations"][0].pop("source"))
        self.fails("heat: every relation has a label, kg_per_kw, read and a source")

    def test_stale_svg_fails_and_write_repairs_it(self):
        (self.folder / bf.SVG_FILES["F6"]).write_text("<svg/>", encoding="utf-8")
        self.fails("F6_heat-rejection-mass.svg: differs from the output", "check")
        self.assertEqual(bf.run(self.folder, self.reg, "write")[0], [])
        self.assertEqual(bf.run(self.folder, self.reg, "check")[0], [])


if __name__ == "__main__":
    unittest.main()
