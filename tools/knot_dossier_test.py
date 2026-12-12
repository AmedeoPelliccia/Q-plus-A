# Generated 2026-12-12 - knot_dossier_test.py (0.2.0)
"""Tests of tools/knot_dossier.py on the dossiers of the eWTW KNOT register. Run from the repository root:

    python3 tools/knot_dossier_test.py

Each test copies the register to a temporary folder, changes one thing and expects the matching result.
"""
import contextlib
import io
import pathlib
import re
import shutil
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import knot_dossier as kd  # noqa: E402

MODEL = pathlib.Path("01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW")
REG = MODEL / "01-02-01-01-01-02_KNOT_Knowledge-Node-Register"
LINK = re.compile(r"\]\(([^)\s]+)\)")


class KnotDossier(unittest.TestCase):
    def setUp(self):
        self.tmp = pathlib.Path(tempfile.mkdtemp())
        self.reg = self.tmp / "register"
        shutil.copytree(REG, self.reg)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def record(self, topic):
        return next(p for p in kd.rp.record_files(self.reg) if p.stem == f"KNOT-EWTW-{topic}-001")

    def page(self, topic, name="README.md"):
        return self.record(topic).parent / name

    def edit(self, topic, change):
        p = self.record(topic)
        doc = yaml.safe_load(p.read_text(encoding="utf-8"))
        change(doc["knot"])
        p.write_text(yaml.safe_dump(doc, sort_keys=False, allow_unicode=True), encoding="utf-8")

    def research(self, topic, units=None, accepted="By the authority on 2026-12-12, in review", learned="The two installations close.",
                 heading="## 1. 2026-12-12 — First round", first="### What we learned"):
        """The text of a research page written by hand, with one section."""
        knot = yaml.safe_load(self.record(topic).read_text(encoding="utf-8"))["knot"]
        units = knot["knus"][0]["knu_id"] if units is None else units
        rows = [f"| Units | `{units}` |"] * bool(units) + [f"| Accepted | {accepted} |"] * (accepted is not None)
        return "\n".join([f"# `{knot['knot_id']}` — research", "", heading, "", "| | |", "|---|---|", *rows, "",
                          first, "", learned, "", "### What it rests on", "", "| Units | Accepted |", "|---|---|", "| none | none |", ""])

    def by_hand(self, topic, **what):
        page = self.page(topic, "RESEARCH.md")
        page.write_text(self.research(topic, **what), encoding="utf-8")
        kd.run(self.reg, "write")                                              # the front page says whether the written page is there
        return page

    def fails(self, fragment, mode="check"):
        bad, lines = kd.run(self.reg, mode)
        self.assertTrue(any(fragment in b for b in bad), f"expected {fragment!r} in {bad}")
        self.assertEqual(len(lines), 1, "only the first line is printed after a failure")

    def test_the_pages_of_the_register_are_current(self):
        records = kd.rp.record_files(self.reg)
        bad, lines = kd.run(self.reg, "check")
        self.assertEqual(bad, [])
        actions = sum((p.parent / "ACTIONS.md").is_file() for p in records)
        self.assertEqual(lines, [f"{len(records)} dossiers, {2 * len(records) + actions} generated pages; rule failures: none"])
        for record in records:
            for name in ("README.md", "SBS-EFFECTS.md"):
                self.assertTrue((record.parent / name).is_file(), f"{record.stem}/{name}")

    def test_a_change_of_the_record_makes_its_page_differ(self):
        self.edit("TSI", lambda k: k.update(title="Another title"))
        self.fails("053_Fuselage/KNOT-EWTW-TSI-001/README.md: differs from its record; run again with --write")
        bad, lines = kd.run(self.reg)
        self.assertEqual(bad, [], "without --check a page that differs is reported and is not a failure")
        self.assertIn("053_Fuselage/KNOT-EWTW-TSI-001/README.md: differs from its record", lines)

    def test_write_brings_the_pages_back(self):
        self.edit("TSI", lambda k: k.update(title="Another title"))
        bad, lines = kd.run(self.reg, "write")
        self.assertEqual(bad, [])
        self.assertIn("written: 053_Fuselage/KNOT-EWTW-TSI-001/README.md", lines)
        self.assertIn("# `KNOT-EWTW-TSI-001` — Another title", self.page("TSI").read_text(encoding="utf-8"))
        self.assertEqual(kd.run(self.reg, "check")[0], [])
        self.assertEqual(kd.run(self.reg, "write")[1][1:], [], "a second run writes nothing")

    def test_a_page_edited_by_hand_fails_the_check(self):
        page = self.page("NRG", "SBS-EFFECTS.md")
        before = page.read_text(encoding="utf-8")
        page.write_text(before + "\nA line added by hand.\n", encoding="utf-8")
        self.fails("000_General/KNOT-EWTW-NRG-001/SBS-EFFECTS.md: differs from its record")
        kd.run(self.reg, "write")
        self.assertEqual(page.read_text(encoding="utf-8"), before)

    def test_a_missing_page_fails_the_check(self):
        self.page("WNG").unlink()
        self.fails("057_Wings/KNOT-EWTW-WNG-001/README.md: missing; run again with --write")

    def test_a_record_outside_its_dossier_stops_the_tool(self):
        record = self.record("LUG")
        scope = record.parent.parent
        record.rename(scope / record.name)
        for mode in (None, "check", "write"):
            self.fails("KNOT-EWTW-LUG-001: the record is not in its dossier, expected 053_Fuselage/KNOT-EWTW-LUG-001/KNOT-EWTW-LUG-001.yaml", mode)
        self.assertFalse((scope / "README.md").exists(), "nothing is written beside a record that has no dossier")

    def test_a_dossier_named_otherwise_stops_the_tool(self):
        folder = self.record("LUG").parent
        folder.rename(folder.parent / "LUG")
        self.fails("KNOT-EWTW-LUG-001: the record is not in its dossier")

    def test_a_record_whose_name_is_not_its_identifier(self):
        record = self.record("LUG")
        record.rename(record.parent / "KNOT-EWTW-LUX-001.yaml")
        self.fails("KNOT-EWTW-LUX-001.yaml: no `knot` record whose knot_id is the file name")

    def test_the_written_pages_are_never_changed(self):
        folder = self.record("LUG").parent
        for name in ("RESEARCH.md", "DECISIONS.md"):                           # the test starts from a dossier without written pages
            (folder / name).unlink(missing_ok=True)
        kd.run(self.reg, "write")
        self.assertIn("| `RESEARCH.md` |", self.page("LUG").read_text(encoding="utf-8"))
        self.assertIn("written — not yet written", self.page("LUG").read_text(encoding="utf-8"))
        by_hand = self.research("LUG")
        (folder / "RESEARCH.md").write_text(by_hand, encoding="utf-8")
        self.fails("053_Fuselage/KNOT-EWTW-LUG-001/README.md: differs from its record")
        kd.run(self.reg, "write")
        self.assertEqual((folder / "RESEARCH.md").read_text(encoding="utf-8"), by_hand)
        text = self.page("LUG").read_text(encoding="utf-8")
        self.assertIn("| [`RESEARCH.md`](RESEARCH.md) |", text)
        self.assertIn("| `DECISIONS.md` |", text)
        self.assertFalse((folder / "DECISIONS.md").exists())

    def test_control_characters_of_a_record_are_made_visible(self):
        self.edit("TSI", lambda k: k.update(title="Fairing\x1b[31m red"))
        kd.run(self.reg, "write")
        text = self.page("TSI").read_text(encoding="utf-8")
        self.assertIn("Fairing\\x1b[31m red", text)
        self.assertNotIn("\x1b", text)

    def test_a_pipe_in_a_cell_is_escaped(self):
        self.edit("DFN", lambda k: k["options"][0].update(text="one | two"))
        kd.run(self.reg, "write")
        self.assertIn("| one \\| two |", self.page("DFN").read_text(encoding="utf-8"))

    def test_a_record_without_options_says_so(self):
        self.edit("TSI", lambda k: k.update(options=[]))
        kd.run(self.reg, "write")
        self.assertIn("The record names no option.", self.page("TSI").read_text(encoding="utf-8"))
        self.assertIn("The record names no option.", self.page("TSI", "SBS-EFFECTS.md").read_text(encoding="utf-8"))

    def test_evidence_of_the_register_is_linked_from_the_dossier(self):
        text = self.page("FUS").read_text(encoding="utf-8")
        link = "../../000_General/evidence/KNOT-EWTW-FUS-001_sections-and-cabins_2026-11-17.md"
        self.assertIn(f"[`KNOT-EWTW-FUS-001_sections-and-cabins_2026-11-17.md`]({link})", text)
        self.assertTrue((self.page("FUS").parent / link).is_file())

    def test_a_path_that_leaves_the_register_is_not_linked(self):
        outside = self.tmp / "outside.md"
        outside.write_text("x\n", encoding="utf-8")
        def change(k):
            k["knus"][0]["evidence_refs"] = [{"view": "EBS", "ref": "../outside.md"}, {"view": "EBS", "ref": str(outside)},
                                             {"view": "EBS", "ref": "no such file"}]
        self.edit("TSI", change)
        kd.run(self.reg, "write")
        text = self.page("TSI").read_text(encoding="utf-8")
        self.assertIn("`EBS` ../outside.md · `EBS` " + str(outside) + " · `EBS` no such file", text)
        self.assertNotIn("](../outside.md)", text)

    def test_every_link_of_the_generated_pages_resolves(self):
        count = 0
        for record in kd.rp.record_files(self.reg):
            pages = [record.parent / "README.md", record.parent / "SBS-EFFECTS.md"]
            if (record.parent / "ACTIONS.md").is_file():
                pages.append(record.parent / "ACTIONS.md")
            for page in pages:
                for target in LINK.findall(page.read_text(encoding="utf-8")):
                    if target.startswith(("http://", "https://", "#")):
                        continue                                                # a link that a record carries in its own text
                    self.assertTrue((record.parent / target.split("#", 1)[0]).exists(), f"{page} -> {target}")
                    count += 1
        self.assertGreater(count, 100)

    def maturity(self, topic, levels, state="APPROVED"):
        """Set the KNOT as an anchor with approved criteria, three open options and one maturity record for each level given."""
        def change(k):
            k.update(kind="decision-anchor", resolution="OPEN", rulings=[])
            first = dict(k["options"][0], state="open", by=None)
            k["options"] = [dict(first, id=i) for i in "ABC"]
            k["criteria"] = [dict(c, state="APPROVED") for c in k["criteria"]] or [
                {"id": "C1", "class": "mandatory", "state": "APPROVED", "text": "t", "source": "s", "precedence": None, "weight": None, "threshold": None}]
            k["maturity_required"] = [
                {"id": f"Q{n}", "element": f"element {n}", "taxonomy": "000", "options": options, "decision": "d", "required": 6,
                 "evidence": "e", "level": level, "source": "s", "state": state}
                for n, (level, options) in enumerate(levels, 1)]
        self.edit(topic, change)
        kd.run(self.reg, "write")
        return self.page(topic).read_text(encoding="utf-8")

    def test_scoring_under_rule_5_is_read_from_the_record(self):
        scoring = "**Scoring, rule 5 of CM-004.** The options "
        text = self.maturity("CRZ", [(None, ["A"])])
        declared = len(yaml.safe_load(self.record("CRZ").read_text(encoding="utf-8"))["knot"]["criteria"])
        self.assertIn(scoring + f"may be scored. Criteria: {declared} declared, all approved. Maturity thresholds: 1 declared, all approved.", text)
        self.edit("CRZ", lambda k: k["criteria"][0].update(state="PROPOSED"))
        kd.run(self.reg, "write")
        text = self.page("CRZ").read_text(encoding="utf-8")
        first = yaml.safe_load(self.record("CRZ").read_text(encoding="utf-8"))["knot"]["criteria"][0]["id"]
        self.assertIn(scoring + f"may not be scored. Criteria: {declared} declared, 1 still `PROPOSED`. Maturity thresholds: 1 declared, all approved.", text)
        self.assertIn(f"1 criterion is `PROPOSED`: `{first}`.", text)
        text = self.maturity("CRZ", [(7, ["A"])], state="PROPOSED")
        self.assertIn(scoring + f"may not be scored. Criteria: {declared} declared, all approved. Maturity thresholds: 1 declared, 1 still `PROPOSED`.", text)
        self.assertIn("**Maturity on record against the thresholds, which are only proposed.**", text)
        self.edit("CRZ", lambda k: k.update(criteria=[], maturity_required=[]))
        kd.run(self.reg, "write")
        self.assertIn(scoring + "may not be scored. Criteria: none declared. Maturity thresholds: none declared.", self.page("CRZ").read_text(encoding="utf-8"))
        self.edit("CRZ", lambda k: k.update(rulings=[dict(id="R9", state="COMPLETE", waiver="the deficit, its reason and its term")]))
        self.assertIn("a ruling carries a waiver", "".join(kd.standing(yaml.safe_load(self.record("CRZ").read_text(encoding="utf-8"))["knot"])))
        self.edit("CRT", lambda k: k.update(kind="obligation"))
        self.edit("CRZ", lambda k: k.update(rulings=[]))
        kd.run(self.reg, "write")
        self.assertNotIn(scoring, self.page("CRT").read_text(encoding="utf-8"), "an obligation is not scored")

    def test_an_approved_threshold_is_not_a_level_reached(self):
        text = self.maturity("CRZ", [(None, ["A", "B", "C"]), (None, ["A", "C"]), (None, ["B"])])
        self.assertIn("The options may be scored.", text, "the thresholds are approved")
        self.assertIn("`Q1` no level on record, 6 required · `Q2` no level on record, 6 required · `Q3` no level on record, 6 required. "
                      "3 of 3 elements are not shown to reach their thresholds.", text)
        self.assertIn("Options still standing that depend on such an element: A · B · C. Options still standing that depend on none: none.", text)
        for n in (1, 2, 3):
            self.assertIn(f"| `Q{n}` | `APPROVED` | element {n} | 6 | none | not shown |", text)

    def test_the_level_on_record_is_set_against_the_threshold(self):
        text = self.maturity("CRZ", [(7, ["A", "B", "C"]), (6, ["A", "C"]), (4, ["B"])])
        self.assertIn("`Q1` level 7 on record, 6 required · `Q2` level 6 on record, 6 required · `Q3` level 4 on record, 6 required. "
                      "1 of 3 elements is not shown to reach its threshold.", text)
        self.assertIn("Options still standing that depend on such an element: B. Options still standing that depend on none: A · C.", text)
        self.assertIn("| `Q1` | `APPROVED` | element 1 | 6 | 7 | yes |", text)
        self.assertIn("| `Q2` | `APPROVED` | element 2 | 6 | 6 | yes |", text)
        self.assertIn("| `Q3` | `APPROVED` | element 3 | 6 | 4 | no |", text)
        text = self.maturity("CRZ", [(7, ["A", "B", "C"]), (6, ["A", "C"])])
        self.assertIn("On record, every element reaches its threshold.", text)
        self.assertNotIn("**What the maturity on record leaves.**", text)

    def test_an_option_that_no_longer_stands_is_not_counted(self):
        self.maturity("CRZ", [(None, ["A", "B"])])
        self.edit("CRZ", lambda k: k["options"][1].update(state="excluded"))
        kd.run(self.reg, "write")
        self.assertIn("Options still standing that depend on such an element: A. Options still standing that depend on none: C.",
                      self.page("CRZ").read_text(encoding="utf-8"))

    def test_where_the_decision_stands_comes_after_the_question(self):
        for topic in ("CRZ", "TSI", "LCM"):
            heads = [line for line in self.page(topic).read_text(encoding="utf-8").split("\n") if line.startswith("## ")]
            self.assertEqual(heads[:3], ["## Question", "## Where the decision stands, as the record shows it", "## In this dossier"], topic)

    # a record and its attachments
    def test_a_copy_of_a_record_under_evidence_is_an_attachment(self):
        before, count = kd.run(self.reg, "check"), len(kd.rp.record_files(self.reg))
        record = self.record("FUS")
        for place in (record.parent / "evidence" / "RIN-EWTW-FUS-099", self.reg / "000_General" / "evidence" / "RIN-EWTW-FUS-099"):
            place.mkdir(parents=True)
            (place / record.name).write_text("knot: {knot_id: KNOT-EWTW-FUS-001, title: an older copy}\n", encoding="utf-8")
        self.assertEqual(self.record("FUS"), record)
        self.assertEqual(len(kd.rp.record_files(self.reg)), count)
        kd.run(self.reg, "write")                                              # the front page now links the evidence folder
        self.assertEqual(kd.run(self.reg, "check"), before)
        self.assertNotIn("an older copy", self.page("FUS").read_text(encoding="utf-8"))

    def test_a_copy_of_a_record_elsewhere_stops_the_tool(self):
        record = self.record("FUS")
        (record.parent / "notes").mkdir()
        shutil.copy(record, record.parent / "notes")
        self.fails("KNOT-EWTW-FUS-001: the record is not in its dossier, expected 053_Fuselage/KNOT-EWTW-FUS-001/KNOT-EWTW-FUS-001.yaml")

    # the form of a research page written by hand
    def test_a_section_written_by_hand_passes_when_it_has_its_form(self):
        self.by_hand("LUG")
        self.assertEqual(kd.run(self.reg, "check")[0], [])

    def test_a_section_written_by_hand_names_a_unit_of_its_knot(self):
        self.by_hand("LUG", units="")
        self.fails("KNOT-EWTW-LUG-001/RESEARCH.md, section 1: the row Units names no unit of KNOT-EWTW-LUG-001")
        other = yaml.safe_load(self.record("TSI").read_text(encoding="utf-8"))["knot"]["knus"][0]["knu_id"]
        self.by_hand("LUG", units=other)
        self.fails("section 1: the row Units names no unit of KNOT-EWTW-LUG-001")
        mine = yaml.safe_load(self.record("LUG").read_text(encoding="utf-8"))["knot"]["knus"][0]["knu_id"]
        self.by_hand("LUG", units=f"{mine}` · `{other}")
        self.assertEqual(kd.run(self.reg, "check")[0], [], "a round may serve the units of more than one KNOT")
        self.by_hand("LUG", units=f"{mine}` · `KNU-EWTW-LUG-001-99")
        self.fails("section 1: KNU-EWTW-LUG-001-99 is not a unit of the register")

    def test_a_section_written_by_hand_states_its_acceptance(self):
        for accepted in (None, ""):
            self.by_hand("LUG", accepted=accepted)
            self.fails("section 1: the row Accepted, the act by which the section was accepted, is missing or empty")

    def test_a_section_written_by_hand_opens_with_what_was_learned(self):
        for what in (dict(first="### Method"), dict(learned="")):
            self.by_hand("LUG", **what)
            self.fails("section 1: the first sub-section is `### What we learned`, and it is not empty")

    def test_the_heading_of_a_section_has_a_number_and_a_date(self):
        self.by_hand("LUG", heading="## 1. 2026-13-40 — First round")
        self.fails("KNOT-EWTW-LUG-001/RESEARCH.md, section 1: 2026-13-40 is not a date")
        self.by_hand("LUG", heading="## 1. First round")
        self.fails("the heading of a section reads `## <number>. <date> — <title>`, not `## 1. First round`")
        self.by_hand("LUG", heading="## 2. 2026-12-12 — First round")
        self.fails("KNOT-EWTW-LUG-001/RESEARCH.md: the sections are numbered from 1 in their order, not [2]")
        self.by_hand("LUG", heading="## Notes")
        self.fails("KNOT-EWTW-LUG-001/RESEARCH.md: no section headed `## <number>. <date> — <title>`")

    def test_a_failure_of_form_writes_nothing(self):
        page = self.by_hand("LUG", accepted=None)
        self.edit("LUG", lambda k: k.update(title="Another title"))
        self.fails("the row Accepted", "write")
        self.assertNotIn("Another title", self.page("LUG").read_text(encoding="utf-8"))
        page.write_text(self.research("LUG"), encoding="utf-8")
        self.assertEqual(kd.run(self.reg, "write")[0], [])
        self.assertIn("Another title", self.page("LUG").read_text(encoding="utf-8"))

    def test_a_section_carried_from_a_record_is_left_as_it_is(self):
        page = self.page("LUG", "RESEARCH.md")
        carried = ["## 1. 2026-11-20 — Research record — Carried", "", "<!-- carried from 000_General/evidence/x.md, lines 5 to 9: header -->",
                   "| Units | none |", "<!-- end of the passage -->", ""]
        page.write_text("\n".join(["# research", "", *carried]), encoding="utf-8")
        kd.run(self.reg, "write")
        self.assertEqual(kd.run(self.reg, "check")[0], [], "the first issue of a page is passages of records, and has no form of its own")
        second = self.research("LUG", heading="## 2. 2026-12-12 — Second round", accepted=None).split("\n")[2:]
        page.write_text("\n".join(["# research", "", *carried, *second]), encoding="utf-8")
        self.fails("KNOT-EWTW-LUG-001/RESEARCH.md, section 2: the row Accepted")

    def test_what_a_ruling_authorises_is_on_the_effects_page(self):
        text = self.page("NRG", "SBS-EFFECTS.md").read_text(encoding="utf-8")
        self.assertIn("| Gates on PBS nodes | 1 |", text)
        self.assertIn("| `eWTW-PBS-053-900-000` | Energy-carrier bay contents and installation |", text)
        self.assertIn("| `ReqBS` | create | to be created |", text)
        self.assertIn("None recorded: no ratified baseline is named by a ruling of this KNOT.", text)
        def embody(k):
            k["rulings"][1]["embodied_in"] = [{"view": "baseline", "ref": "BL-TEST-A1"}]
        self.edit("NRG", embody)
        kd.run(self.reg, "write")
        self.assertIn("| R2 | `BL-TEST-A1` |", self.page("NRG", "SBS-EFFECTS.md").read_text(encoding="utf-8"))

    def test_a_record_that_lacks_a_field_is_named(self):
        self.edit("LUG", lambda k: k.pop("couplings"))
        self.fails("KNOT-EWTW-LUG-001: the record lacks what a page needs (KeyError: 'couplings'); run tools/knot_check.py")

    def test_eligible_units_get_individual_launch_actions_even_in_an_active_knot(self):
        def scenario(k):
            source = k["knus"][0]
            k["depends_on"] = ["KNOT-EWTW-FUS-001"]
            cases = [
                {},
                {"start_date": "2026-12-01"},
                {"end_date": "2026-12-01"},
                {"evidence_refs": [{"view": "EBS", "ref": "existing evidence"}]},
                {"progress": "IN_PROGRESS"},
                {"research_brief": None},
                {"research_brief": {"questions": []}},
                {"progress": "DONE"},
                {},
            ]
            k["knus"] = [dict(source, knu_id=f"KNU-EWTW-TSI-001-{i:02}", **changes)
                         for i, changes in enumerate(cases, 1)]

        self.edit("TSI", scenario)
        record = self.record("TSI")
        before = record.read_bytes()
        self.assertEqual(kd.run(self.reg, "write")[0], [])
        page = self.page("TSI", "ACTIONS.md").read_text(encoding="utf-8")
        self.assertIn("## Launch research", page)
        self.assertEqual(set(kd.UNIT.findall(page)), {"KNU-EWTW-TSI-001-01", "KNU-EWTW-TSI-001-09"})
        unit = yaml.safe_load(before)["knot"]["knus"][0]
        for field in (unit["research_brief"]["questions"][0], unit["exit"], unit["owner"], "KNOT-EWTW-FUS-001"):
            self.assertIn(field, page)
        self.assertIn("](ACTIONS.md)", self.page("TSI").read_text(encoding="utf-8"))
        self.assertEqual(record.read_bytes(), before, "publishing an action must not start a KNU")

    def test_mlg_authority_condition_precedes_the_detailed_plan(self):
        record = yaml.safe_load(self.record("MLG").read_bytes())["knot"]
        unit = next(u for u in record["knus"] if u["knu_id"] == "KNU-EWTW-MLG-001-01")
        condition = unit["condition"]
        self.assertTrue(condition.strip())
        page = self.page("MLG", "ACTIONS.md").read_text(encoding="utf-8")
        launch = page.index("## Launch research")
        plan = page.index("## Steps towards the decision and its implementation")
        self.assertIn(condition, page[launch:plan])
        for step in record["action_plan"]:
            self.assertIn(kd.cell(step["action"]), page[plan:])
            self.assertIn(kd.cell(step["when"]), page[plan:])
            self.assertIn(kd.cell(step["deliverable"]), page[plan:])
        self.assertIn("SBS-EFFECTS.md", page)
        self.assertIn("implementation", page[plan:])

    def test_existing_conditional_research_still_names_the_trigger(self):
        page = self.page("STO", "ACTIONS.md").read_text(encoding="utf-8")
        self.assertIn("KNU-EWTW-STO-001-03", page)
        self.assertIn("only if propulsive or buffer batteries are retained", page)
        self.assertNotIn("KNU-EWTW-STO-001-01", page, "another KNU is already in progress")

    def test_ending_eligibility_removes_only_the_generated_launch_page(self):
        page = self.page("TSI", "ACTIONS.md")
        self.assertTrue(page.is_file())
        self.edit("TSI", lambda k: k.update(resolution="DEFERRED"))
        bad, _ = kd.run(self.reg, "check")
        self.assertTrue(any("ACTIONS.md" in b for b in bad))
        self.assertTrue(page.is_file())
        self.assertEqual(kd.run(self.reg, "write")[0], [])
        self.assertFalse(page.exists())
        self.assertNotIn("](ACTIONS.md)", self.page("TSI").read_text(encoding="utf-8"))
        self.assertEqual(kd.run(self.reg, "check")[0], [])

    def test_handwritten_action_pages_are_preserved_with_and_without_launch_work(self):
        page = self.page("TSI", "ACTIONS.md")
        page.write_text("# Authored working notes\n", encoding="utf-8")
        for resolution in ("OPEN", "RULED"):
            self.edit("TSI", lambda k: k.update(resolution=resolution))
            self.fails("ACTIONS.md", "write")
            self.assertEqual(page.read_text(encoding="utf-8"), "# Authored working notes\n")

    def test_invalid_plan_does_not_write_other_dossiers(self):
        self.edit("AER", lambda k: k.update(title="Other dossier changed"))
        original = self.page("AER").read_bytes()
        step = dict(id="A1", purpose="decision-input", after=[], when="Before comparison", action="Study the support",
                    knu="KNU-EWTW-TSI-001-01", deliverable="A support study")
        for label, rows in (
            ("foreign unit", [dict(step, knu="KNU-EWTW-WNG-001-01")]),
            ("forward dependency", [dict(step, after=["A2"]), dict(step, id="A2")]),
            ("two sources of status", [dict(step, status="DONE")]),
            ("duplicate step", [step, step]),
            ("two owners", [dict(step, owner="STK_SE")]),
        ):
            with self.subTest(case=label):
                self.edit("TSI", lambda k: k.update(action_plan=rows))
                self.fails("action_plan", "write")
                self.assertEqual(self.page("AER").read_bytes(), original)

    def test_usage(self):
        said = io.StringIO()
        with contextlib.redirect_stderr(said):
            self.assertEqual(kd.main(["knot_dossier.py"]), 2)
            self.assertEqual(kd.main(["knot_dossier.py", str(self.reg), "--both"]), 2)
            self.assertEqual(kd.main(["knot_dossier.py", str(self.reg), "--check", "--write"]), 2)
        self.assertEqual(said.getvalue().count("python3 tools/knot_dossier.py <KNOT register> [--check | --write]"), 3)


if __name__ == "__main__":
    unittest.main()
