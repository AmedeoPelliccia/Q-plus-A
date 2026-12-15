# Generated 2026-12-15 - reference_cases_test.py (0.1.0)
"""Tests of tools/reference_cases.py on the study cases of the eWTW at four abreast. Run from the repository root:

    python3 tools/reference_cases_test.py

Each test copies the KNOT register to a temporary folder, changes one input and expects the matching result. The braced
case in the cabin of the reference type is checked against the solver of the figures of the first budget, the cantilever
is solved again by hand with the wing declared as not braced, the outer dimensions of the wider sections are computed
again, the one statement of the README on a result is checked, and two runs must write the same bytes.

An input that the screening cannot answer for is refused in both modes: the command exits with status 1, prints one line
and no traceback, and leaves the page byte for byte as it was. The identifier, the version and the date are read from
the input, and no test names a version: a new version or date of the input asks for the head of the page to follow.
"""
import contextlib
import copy
import datetime
import io
import pathlib
import shutil
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import budget_figures as bf  # noqa: E402
import configuration_screen as cfg  # noqa: E402
import mission_closure as mc  # noqa: E402
import reference_cases as rc  # noqa: E402
import relations_project as rp  # noqa: E402

MODEL = pathlib.Path("01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW")
REG = MODEL / "01-02-01-01-01-02_KNOT_Knowledge-Node-Register"
SHAPE = "3 sections and 2 wing supports at 2 technology sets, 12 cases; rule failures: "
SOUND = {"span_m": 40.0, "aspect_ratio": 17, "speed_kt": 360, "altitude_ft": 31000}
STALE = "README.md: the generated section differs from the output; run again with --write"


def own(section, name):
    return f"sections: `{name}`: every change addresses section `{section}` of the screening, which the reference names, and has a value above zero"


class ReferenceCases(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.reg = self.tmp / "register"
        shutil.copytree(REG, self.reg)
        record = next(p for p in rp.record_files(self.reg) if p.stem == "KNOT-EWTW-FUS-001")
        self.folder = record.parent / "evidence" / "REF-EWTW-FUS-001"         # evidence of the dossier, by rule 20 of CM-004
        self.path, self.page = self.folder / "reference-cases.yaml", self.folder / "README.md"

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def read(self):
        return yaml.safe_load(self.path.read_text(encoding="utf-8"))["analysis"]

    def edit(self, change):
        doc = yaml.safe_load(self.path.read_text(encoding="utf-8"))
        change(doc["analysis"])
        self.path.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")

    def solved(self):
        f = self.read()
        screening, failure = rc.load(f, self.reg)
        self.assertIsNone(failure)
        r, failures = rc.compute(f, screening)
        self.assertEqual(failures, [])
        return f, screening, r

    def refused(self, change):
        """The failures of a changed input, the same in both modes: status 1, one line, no traceback, and the page as it was."""
        self.edit(change)
        before, seen = self.page.read_bytes(), []
        for mode in ("check", "write"):
            bad, lines = rc.run(self.folder, self.reg, mode)
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed):
                status = rc.main(["reference_cases.py", str(self.folder), str(self.reg), "--" + mode])
            self.assertTrue(bad)
            self.assertEqual((status, len(lines), len(printed.getvalue().strip().split("\n"))), (1, 1, 1))
            self.assertEqual(self.page.read_bytes(), before, f"the page changed in mode {mode}")
            seen.append(bad)
        self.assertEqual(seen[0], seen[1])
        return seen[0]

    # ------------------------------------------------------------ the register as it stands
    def test_the_register_passes_and_the_readme_is_current(self):
        f = self.read()
        bad, lines = rc.run(self.folder, self.reg, "check")
        self.assertEqual(bad, [])
        self.assertEqual(lines[0], f"{f['id']} {f['version']} for {f['knot']}: {SHAPE}none")

    def test_the_head_of_the_page_carries_the_identifier_the_version_and_the_date_of_the_input(self):
        f, page = self.read(), self.page.read_text(encoding="utf-8")
        self.assertTrue(page.startswith(f"# {f['id']} "))
        self.assertIn(f"**Version:** {f['version']} · **Date:** {f['date']} ·", page)

    def test_the_analysis_stands_in_the_dossier_of_its_knot(self):
        f = self.read()
        self.assertEqual(self.folder.parent.parent.name, f["knot"])
        self.assertTrue((self.folder.parent.parent / f"{f['knot']}.yaml").is_file())

    def test_every_case_of_the_page_is_sized_within_the_level_of_the_metric(self):
        _, (_, _, points), r = self.solved()
        limit = points["co2_metric"]["limit"]["up_to_kg"]
        self.assertEqual(len(r["rows"]), 12)
        for x in r["rows"]:
            self.assertTrue(x["case"]["converged"])
            self.assertLess(x["case"]["takeoff"], limit)

    # ------------------------------------------------------------ a new version or date of the input
    def test_a_new_version_of_the_input_asks_for_the_head_of_the_page_and_then_for_the_page(self):
        f = self.read()
        major, minor, patch = (int(x) for x in f["version"].split("."))
        later = f"{major}.{minor}.{patch + 1}"                                 # derived from the version read, never named here
        self.assertEqual(self.refused(lambda g: g.update(version=later)), [rc.HEAD])
        text = self.page.read_text(encoding="utf-8")
        self.page.write_text(text.replace(f"**Version:** {f['version']} ·", f"**Version:** {later} ·", 1), encoding="utf-8")
        self.assertEqual(rc.run(self.folder, self.reg, "check")[0], [STALE])
        self.assertEqual(rc.run(self.folder, self.reg, "write")[0], [])
        bad, lines = rc.run(self.folder, self.reg, "check")
        self.assertEqual(bad, [])
        self.assertEqual(lines[0], f"{f['id']} {later} for {f['knot']}: {SHAPE}none")

    def test_a_new_date_of_the_input_asks_for_the_head_of_the_page(self):
        f = self.read()
        later = f["date"] + datetime.timedelta(days=1)
        self.assertEqual(self.refused(lambda g: g.update(date=later)), [rc.HEAD])
        text = self.page.read_text(encoding="utf-8")
        self.page.write_text(text.replace(f"**Date:** {f['date']} ·", f"**Date:** {later} ·", 1), encoding="utf-8")
        self.assertEqual(rc.run(self.folder, self.reg, "check")[0], [], "the generated section does not carry the date")

    # ------------------------------------------------------------ the figures
    def test_the_braced_case_is_the_solver_of_the_first_budget(self):
        f, (a, missions, points), r = self.solved()
        for tech in f["technology"]:
            direct = bf.solve(a, missions, points, dict(f["reference"], technology=tech))
            case = rc.find(r, "S274", "BR", tech)["case"]
            for key in ("takeoff", "empty", "scoring", "margin", "ratio"):
                self.assertEqual(case[key], direct[key])

    def test_the_braced_case_gives_the_figures_of_the_review_record(self):
        _, _, r = self.solved()
        case = rc.find(r, "S274", "BR", "T1")["case"]
        self.assertEqual(f"{100 * case['margin']:.1f}", "-27.1")
        self.assertEqual(f"{case['scoring']:,.0f}", "3,564")

    def test_the_cantilever_is_the_wing_declared_as_not_braced(self):
        f, (a, missions, points), r = self.solved()
        ref = f["reference"]
        base = cfg.reference(a, missions, points["co2_metric"])
        section = next(s for s in a["sections"] if s["key"] == ref["section"])
        geom = cfg.section_geometry(cfg.values(a["cabin"]), section, missions["payload"]["passengers"])
        point = copy.deepcopy(next(p for p in points["points"] if p["key"] == ref["point"]))
        point["altitude_ft"]["value"], point["speed"]["value"] = ref["altitude_ft"], ref["speed_kt"]
        area = ref["span_m"] ** 2 / ref["aspect_ratio"]
        for tech_key in f["technology"]:
            wing = copy.deepcopy(next(w for w in a["wings"] if w["key"] == ref["wing"]))
            wing["aspect_ratio"]["value"], wing["braced"] = ref["aspect_ratio"], False
            tech = next(t for t in a["technology"] if t["key"] == tech_key)
            for _ in range(200):
                by_hand = cfg.evaluate(a, missions, mc.Model(missions, "nominal"), points["co2_metric"], base, geom, wing, point, tech)
                if abs(by_hand["area"] - area) < 1e-6:
                    break
                wing["loading_kg_m2"]["value"] = by_hand["takeoff"] / area
            case = rc.find(r, "S274", "CA", tech_key)["case"]
            for key in ("takeoff", "empty", "scoring", "margin"):
                self.assertAlmostEqual(case[key] / by_hand[key], 1.0, places=9)
            self.assertGreater(case["masses"]["wing"], rc.find(r, "S274", "BR", tech_key)["case"]["masses"]["wing"])

    def test_the_wider_sections_have_the_outer_dimensions_computed_by_hand(self):
        _, (a, _, _), r = self.solved()
        wall = a["cabin"]["wall_m"]["value"]
        outer = 3.0 + 2 * wall
        tall, round_ = rc.find(r, "S300", "CA", "T1")["geom"], rc.find(r, "S300C", "CA", "T1")["geom"]
        self.assertAlmostEqual(tall["outer"], outer)
        self.assertAlmostEqual(tall["height"], outer * 1.113)
        self.assertAlmostEqual(round_["outer"], outer)
        self.assertAlmostEqual(round_["height"], outer)
        self.assertEqual(tall["rows"], 25)
        self.assertEqual(tall["seats"], 100)

    def test_the_circular_section_burns_more_and_stands_lower(self):
        f, _, r = self.solved()
        for tech in f["technology"]:
            narrow, round_ = rc.find(r, "S274", "CA", tech), rc.find(r, "S300C", "CA", tech)
            self.assertGreater(round_["case"]["scoring"], narrow["case"]["scoring"], "the README says that the wider circular fuselage burns more on mission M")
            self.assertLess(round_["case"]["margin"], narrow["case"]["margin"], "and that it stands lower against the level")
            self.assertGreater(round_["geom"]["floor"], narrow["geom"]["floor"], "because the screening counts a larger outer width times cabin length")

    def test_the_differences_are_calculated_before_rounding(self):
        f, _, r = self.solved()
        lines = rc.render(f, r)
        self.assertEqual(lines[-1], rc.NOTE)
        control, tall = rc.find(r, "S274", "CA", "T1")["case"], rc.find(r, "S300", "CA", "T1")["case"]
        shown = round(tall["scoring"]) - round(control["scoring"])             # 3,663 less 3,509 on the page
        exact = round(tall["scoring"] - control["scoring"])                    # 154.69 kg, printed as +155
        self.assertEqual((shown, exact), (154, 155))
        self.assertTrue(any(line.startswith("| `S300` | `CA` | +1.80 | +155 |") for line in lines))

    # ------------------------------------------------------------ inputs that the screening cannot answer for
    def test_a_take_off_mass_beyond_the_level_of_the_metric_is_refused(self):
        bad = self.refused(lambda f: f["reference"].update(span_m=50))
        self.assertEqual(bad, ["S300 with CA at T0: the take-off mass, 60,517 kg, is beyond the 60,000 kg up to which the level of the metric applies"])

    def test_a_reference_section_of_other_seats_abreast_is_refused(self):
        bad = self.refused(lambda f: f["reference"].update(section="F5"))
        self.assertEqual(bad, ["reference: section `F5` seats 5 abreast, and the study is of 4 abreast", own("F5", "S300"), own("F5", "S300C")])

    def test_a_change_that_addresses_another_section_is_refused(self):
        bad = self.refused(lambda f: f["sections"][1]["set"][0].update(path="sections.F5.cabin_width_m"))
        self.assertEqual(bad, [own("F4", "S300")])

    def test_a_section_without_a_width_or_a_height_is_refused(self):
        self.assertEqual(self.refused(lambda f: f["sections"][2]["set"][1].update(value=0)), [own("F4", "S300C")])
        self.assertEqual(self.refused(lambda f: f["sections"][1]["set"][0].update(value=0)), [own("F4", "S300"), own("F4", "S300C")])

    def test_a_support_that_changes_a_section_or_is_negative_is_refused(self):
        message = ["supports: `CA`: no change addresses a section, and none has a negative value"]
        self.assertEqual(self.refused(lambda f: f["supports"][1]["set"][0].update(value=-0.1)), message)
        self.assertEqual(self.refused(lambda f: f["supports"][1]["set"][0].update(path="sections.F4.height_ratio", value=1.0)), message)

    def test_a_point_given_as_a_mach_number_is_refused(self):
        bad = self.refused(lambda f: f["reference"].update(point="P3"))
        self.assertEqual(bad, ["reference: point `P3` gives its speed in mach, and the reference gives it in knots"])

    def test_the_seats_abreast_are_a_whole_number_above_zero(self):
        for value in (0, 4.0, "4", True, None):
            with self.subTest(value=value):
                self.assertEqual(self.refused(lambda f: f.update(abreast=value)), ["abreast: the seats abreast of the study, a whole number above zero"])
                self.edit(lambda f: f.update(abreast=4))

    def test_inputs_that_the_screening_cannot_solve_are_refused_without_a_traceback(self):
        for key, value, word in (("span_m", 2, "ZeroDivisionError"), ("aspect_ratio", 0.05, "ValueError"), ("altitude_ft", 90000, "ValueError")):
            with self.subTest(key=key, value=value):
                bad = self.refused(lambda f: f["reference"].update({key: value}))
                self.assertEqual(len(bad), 6, "one failure for each section and wing support")
                self.assertEqual(bad[0], f"S274 with BR: the screening cannot be solved for these inputs ({word})")
                self.edit(lambda f: f["reference"].update({key: SOUND[key]}))

    def test_a_result_that_is_not_a_positive_figure_is_refused(self):
        bad = self.refused(lambda f: f["supports"][1]["set"][0].update(value=0))    # a wing of no mass
        self.assertEqual(len(bad), 6)
        self.assertEqual(bad[0], "S274 with CA at T0: a figure of the result is not a finite number above zero")

    def test_a_reference_that_is_not_positive_and_finite_fails(self):
        for key, value in (("span_m", -40.0), ("aspect_ratio", 0), ("speed_kt", float("nan")), ("altitude_ft", float("inf")), ("span_m", True), ("speed_kt", "360")):
            with self.subTest(key=key, value=value):
                self.assertEqual(self.refused(lambda f: f["reference"].update({key: value})), [f"reference: `{key}` is a finite number above zero"])
                self.edit(lambda f: f["reference"].update({key: SOUND[key]}))
        self.assertEqual(rc.run(self.folder, self.reg, "check")[0], [], "the page was not written by a run that failed")

    def test_a_change_that_is_not_a_finite_value_fails(self):
        for value in (float("inf"), float("nan"), "3.0", None):
            with self.subTest(value=value):
                bad = self.refused(lambda f: f["sections"][1]["set"][0].update(value=value))
                self.assertEqual(bad, ["sections: `S300`: every change names a path and a finite value"])
        self.assertEqual(self.refused(lambda f: f["sections"][1]["set"][0].update(value=-1.0)), [own("F4", "S300")])

    def test_the_folder_of_the_first_budget_is_named_and_found(self):
        for name in (None, "", "000_General/evidence/NO-SUCH-FOLDER", "../outside", "/tmp"):
            with self.subTest(name=name):
                bad = self.refused(lambda f: f.update(first_budget=name))
                self.assertEqual(bad, ["first_budget: the folder of the figures of the first budget, from the register"])

    def test_a_knot_without_a_record_fails(self):
        self.assertEqual(self.refused(lambda f: f.update(knot="KNOT-EWTW-XXX-001")), ["knot: `KNOT-EWTW-XXX-001` has no record in the register"])

    def test_a_change_that_names_no_input_fails(self):
        bad = self.refused(lambda f: f["sections"][1]["set"].append({"path": "sections.F4.no_such_figure", "value": 1.0}))
        self.assertEqual(len(bad), 2, "one failure for each wing support of the section")
        self.assertIn("is not a figure of the inputs", bad[0])

    def test_an_unknown_technology_set_fails(self):
        self.assertEqual(self.refused(lambda f: f["technology"].append("T9")), ["technology: `T9` is not a technology set of the screening"])

    def test_a_control_that_names_no_case_fails(self):
        self.assertEqual(self.refused(lambda f: f["control"].update(support="XX")), ["control: `support` names one of the supports"])

    def test_a_changed_input_is_caught_by_the_check_and_written_once(self):
        self.edit(lambda f: f["sections"][1]["set"][0].update(value=3.1))
        self.assertEqual(rc.run(self.folder, self.reg, "check")[0], [STALE])
        self.assertEqual(rc.run(self.folder, self.reg, "write")[0], [])
        first = self.page.read_bytes()
        self.assertEqual(rc.run(self.folder, self.reg, "write")[0], [])
        self.assertEqual(self.page.read_bytes(), first)
        self.assertEqual(rc.run(self.folder, self.reg, "check")[0], [])


if __name__ == "__main__":
    unittest.main()
