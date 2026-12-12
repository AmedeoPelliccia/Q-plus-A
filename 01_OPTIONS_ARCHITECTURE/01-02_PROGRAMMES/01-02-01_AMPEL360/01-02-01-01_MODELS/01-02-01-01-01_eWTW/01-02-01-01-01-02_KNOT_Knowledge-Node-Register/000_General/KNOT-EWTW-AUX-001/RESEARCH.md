# `KNOT-EWTW-AUX-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-AUX-001` Auxiliary power and supply at the stand · [record](KNOT-EWTW-AUX-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the 2 records of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-26 — Research record — supply at the stand, start of a gas turbine, auxiliary units

| | |
|---|---|
| Record | [`KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md`](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md) |
| sha256 of the record | `d3d31c3acfadad825cdc2f14fe059e8a4b832e0e5ae15ee732927613625510ec` |
| Its sections | Accepted content · Status proposed · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md, lines 3 to 11: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-AUX-001` Auxiliary power and supply at the stand |
| Serves | `KNU-EWTW-AUX-001-01`. It gives `-02` its inputs on the stand and on a start, and `-03` seven criteria, drawn from certification, from rules and from two precedents |
| Produced by | Two research reports of 2026-11-26 on one brief. **A**: Claude, on the nine questions of the three KNUs. **B**: relayed by the author as produced with Grok, on the five questions of `-01`. Then an assessment of both by the reviewer, who read further sources for it, and a second reading of report A, relayed by the author, which does not name its producer. None of the four is filed here; report A and the assessment hold the links to the sources |
| Brief | The brief of the three KNUs as the register defines one: `model-context.yaml`, the KNOT and each KNU, as on pull request 75, register 0.11.26. The reviewer found no issue of the repository that carries it |
| Reviewed by | Claude, 2026-11-26. The reviewer is the producer of report A |
| Accepted | Thirty-seven statements: three read by two readers, one of them in part; thirty-four by the reviewer, thirteen of which the second reading endorses. Twelve more as reported, and twelve findings of absence. Proposed, not ratified |
| Figures | Unit conversions and three products, shown where they are used. No analysis folder holds them yet |
<!-- end of the passage -->

### Safety first

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md, line 17: safety first -->
**Safety first.** Nothing here ranks an option or sizes a unit. Three statements bear on persons before they bear on performance: a machine left running at the stand has people around it (statement 23); a battery that starts an auxiliary unit has a fire on record, on the ground (statement 37); and a start on batteries alone is avoided where an investigator describes it (statement 14). What certification asks of a unit depends on whether the aircraft needs it to fly, not on what it does at the stand (statement 33).
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md, lines 163 to 172: what follows for the eWTW -->
Each point is a derivation of the reviewer and ranks nothing.

- **"The ground alone" is two supplies, and the rule of the Union assures one.** At the airports of the TEN-T networks electricity at the stand is owed by dates, and remote stands may be exempted at the smaller ones; conditioned air is not owed (statement 7), and small airports have remote stands (statement 8). The one transport with electric packs asks the ground for conditioned air as well as for power (statements 9, 10), and with items of equipment cooling inoperative its master list ties ground operations at 30 °C or more to packs or conditioned air (statement 29).
- **The sockets of the class are sized for an aircraft whose packs are off.** 60 kVA is printed for the 737, and regional jets are seen to draw 2 to 7 kW (statements 3, 6). The only figure for an electric pack on the ground is of another class and is an estimate (statement 28): as an order of magnitude and no more, two packs of that size would ask more than one socket of the class gives. It is no load for the eWTW. That load is the work of `KNU-EWTW-AUX-001-02` with `KNOT-EWTW-ECS-001`. *Note of 2026-11-27: regional jets are metered from about 2 kW to about 13 kW, and the point stands. Two studies now give loads of an electric environmental control system on the ground, of about 60 kW ([record of 2026-11-27](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md), correction R2; statements 4, 21 and 22).*
- **Dispatch, more than the stand, is what the two master lists give the auxiliary unit.** On the 787 the unit is not required for dispatch, and on the Embraer its generator is not; on both it must run when an engine generator is out (statements 31, 32). An aircraft with nothing at `049` needs another answer to that case; it belongs to `KNOT-EWTW-GEN-001` and `KNOT-EWTW-ESS-001` as much as to this KNOT.
- **A start on batteries is a matter of battery life and of fire.** Where an investigator describes it, it is possible and avoided (statement 14); the one battery read that starts an auxiliary unit, a lithium-ion one in service, has burned on the ground (statement 37). Both bear on the battery of options A and C, which `KNOT-EWTW-STO-001` owns. The start read is short and hard: 18 kW from 2.22 kWh (statement 17). For a machine of 2 to 5 MW nothing was found (finding 52).
- **The condition of option C is the split of Subpart J.** A module that is an emergency source, as option D of `KNOT-EWTW-ESS-001` has it in the [record of 2026-11-14](../evidence/KNOT-EWTW-ESS-001_option-set_2026-11-14.md), is essential: Category 1, with a start envelope in flight after cold soak (statement 33). A module for the stand alone is not. The two have different footprints at `049` and should not share one mass. Subpart J speaks of an auxiliary power unit: no text read says what stands in its place for a module of another technology.
- **The precedent of option B is not a turbogenerator.** Hotel mode is a propulsion engine with a brake on its propeller, under limits that keep it off during refuelling (statements 23, 36). A turbogenerator at the stand would run at a few percent of its rating, where no figure of fuel, noise or exhaust was found (finding 59); the part-load figures of the [record of 2026-11-26](../evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md) go no lower than 34 % of the power available (its statement 22).
- **The fuel of an auxiliary unit at the stand is 101 kg in an hour under 100 seats, by the one table read** (statement 20). Report B gives 68 kg from tables it does not identify; the handbook that could settle it was not read (statement 42). *Note of 2026-11-27: two inventories are published, and they differ by a factor of about 1.5. The 68 kg of report B is the figure of the US handbook of 2012 for a regional jet, and 100 seats is the boundary of the groups of the ICAO table ([record of 2026-11-27](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md), correction R4; statements 14 and 15).*
- **Seven criteria come from certification, from rules and from two precedents, before any preference.** A unit needed to fly is essential, with what follows (statement 33). A restart in flight has its means and, where windmilling gives none, its independent source (statement 34). The limits of an alternate source are named and shown, as the record of 2026-11-14 holds from a text that the register has as reported. A lithium battery for a start is installed under conditions of its own and its failure is contained (statement 37). Refuelling with a machine running needs approved procedures (statement 36). Running time and noise at the stand are limited locally (statements 22, 49). Persons at the stand are kept clear of a running machine and the flight deck is manned (statement 23). The battery and the persons at the stand rest on a precedent, an accident and the limits of hotel mode, and not on a rule. The second reading proposes the seven for the `criteria` of the KNOT as proposed; whether the last three reach a turbogenerator in a ground mode is settled by no document read.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md, lines 198 to 211: open, the part before that of the programme and of the authority -->
Research can still give:

- chapter 3 of the handbook of statement 42, which settles the fuel of auxiliary units of regional aircraft and what separates its two tables. *Note of 2026-11-27: the fuel by category is read through a study that reproduces it; the handbook itself and what separates its two tables stay open ([record of 2026-11-27](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md), correction R4).*
- which source starts the engines of an ATR 72, and whether the packs of the 787 run on external power, each in a primary source. *Note of 2026-11-27: the first is answered, and it is the main battery; the second stays open ([record of 2026-11-27](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md), correction R3).*
- a mass of the APS2300, and an installed mass of any unit of the class, from a weight statement that separates the unit from its installation;
- the start of a gas turbine of 2 to 5 MW: the power and energy at the starter-generator, from a maker or a test;
- turnaround times by aircraft type for Europe, which EUROCONTROL publishes and the reviewer could not open. *Note of 2026-11-27: opened. EUROCONTROL gives them by wake category and not by type; one airport gives planning values by type ([record of 2026-11-27](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md), correction R7; statements 24 and 25).*
- a cold-day condition for an electric pack on the ground, and the practice of SAE on air conditioning, which is not public;
- the texts of finding 61;
- the sentence of AMC 25.1351(d) on the limits of a source that is not limited in time, which the register has as reported since 2026-11-13 and on which the third criterion rests. *Note of 2026-11-27: read, through a tool. Whether it names speed, attitude and altitude is still to be read at the text ([record of 2026-11-27](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md), correction R9; statement 28).*
- statements 38 to 49 at a place the reviewer can read;
- every figure of this record, read again at its document.

A second reader has read the places cited for three statements. The other thirty-four have one, and so have all the statements that serve `KNU-EWTW-AUX-001-02` and `-03`. *Note of 2026-11-27: statements 7 and 30 have gained a second reader, report C, which makes five; and the [record of 2026-11-27](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md) gives `-02` and `-03` statements with two readers.*
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## 2. 2026-11-27 — Research record — supply at the stand, start of a gas turbine, auxiliary units: second round

| | |
|---|---|
| Record | [`KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md`](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md) |
| sha256 of the record | `940b87e97379faa2778f6d62e0259dbf4f52dfcc8307e367935a0f4dd49d9ca9` |
| Its sections | Corrections to the record of 2026-11-26 · Accepted content · Status proposed · What follows for the eWTW · Not accepted · Open · Source note of 2026-11-30 — proposed criteria and the engine-start budget |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md, lines 3 to 11: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-AUX-001` Auxiliary power and supply at the stand |
| Serves | `KNU-EWTW-AUX-001-01`, `-02` and `-03`. It corrects and extends the [record of 2026-11-26](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md), which is kept as issued. It gives `-02` loads and turnaround times of other aircraft, and no load of the eWTW. It gives `-03` no criterion |
| Produced by | A third research report on the same brief. **C**: relayed by the author on 2026-11-27 as the research of ChatGPT, on the three KNUs, with 39 public sources; it had read pull request 82, and so the record of 2026-11-26. Then an assessment of it by the reviewer, who read its sources and further ones. Neither is filed here; the assessment holds the links to the sources |
| Brief | The brief of the three KNUs as the register defines one: `model-context.yaml`, the KNOT and each KNU, as on pull request 82, register 0.11.27. The reviewer found no issue of the repository that carries it |
| Reviewed by | Claude, 2026-11-27. The reviewer is the producer of the record of 2026-11-26, which this one corrects |
| Accepted | Thirty-one statements: twenty-one read by two readers, some of them in part; ten by the reviewer alone. Twelve more as reported. Nine corrections to the record of 2026-11-26, and its twelve findings of absence as they now stand: six narrowed, one closed for one type. Proposed, not ratified |
| Figures | Unit conversions, ratios and one bound, shown where they are used. No analysis folder holds them |
<!-- end of the passage -->

### Safety first

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md, line 15: safety first -->
**Safety first.** Nothing here ranks an option or sizes a unit, and no criterion of the KNOT changes. Three statements bear on persons before they bear on performance. The maker of the one aircraft with a hotel mode reports four starts made without the propeller brake while a start in hotel mode was intended (statement 17): a hazard to persons at the stand that the record of 2026-11-26 did not hold. An auxiliary unit that starts on the battery of the critical loads may shorten the flight (statement 28). And what no ground supply covers at the stand is, with passengers on board, the air of their cabin (statements 1, 2): no threshold for it is traded. On the eWTW the propellers are electric: a turbogenerator that runs at the stand turns none unless the drives are fed. Report C draws from it that the drives need a positive inhibition; that is a derivation, with no source.
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md, lines 164 to 176: what follows for the eWTW -->
Each point is a derivation of the reviewer and ranks nothing.

- **What the class draws at the gate is now a number, and it is the draw of aircraft whose packs are off.** Regional jets at one airport: 7.6 to 12.5 kW at the median above a cut of 7 kW, and ground power for none to 14 % of their time at the gate at the median (statements 4, 5). These aircraft take their air from an auxiliary unit or from the ground. It is no load for the eWTW.
- **Three estimates put an electric environmental control system on the ground at about 60 kW or more.** For 40 and for 90 passengers (statements 21, 22), and for one pack of a larger aircraft (statement 28 of the record of 2026-11-26). Two schedules of all loads at the gate, for 90 passengers, come to 86 and 107 kW: near or above the one connection of 90 kVA that a stand for a Code C aircraft has at the airport read (statement 1). An order of magnitude and no more: none is of 100 passengers, and for each passenger the two studies differ by a factor of two.
- **Ground air decides what the aircraft asks of electricity, and it is the supply that no rule assures.** One airport has it at every pier stand and at no open stand (statement 2), and the regulation of the Union sets nothing for it (statement 7 of the record of 2026-11-26). A unit for a Code C aircraft has 105 to 115 kW of cooling and 80 kW of heating, on design days of 31 °C and −11 °C (statement 1).
- **A start on batteries is demonstrated for a turboprop of 3 MW, at ambient temperature, and its power is still unknown** (statement 6). On energy there are two bounds, both small beside the tens of kWh of a stand with no ground air: a study allocates 0.78 kWh (statement 21); and if the four starts in a row were made without recharging the bank — the abstract does not say — one start took a quarter of 4.03 kWh at most, about 1 kWh nominal. What sizes the source of a start is its power, and no power was found. Nothing was found on a cold start.
- **Whether the generator of a turbogenerator can crank it depends on its shafts, and the register does not say which it has.** The engine of statement 6 has a free turbine and a starter on an accessory gearbox (statements 7, 8). On such an engine a machine on the power turbine does not turn the gas generator: general engineering, with no source read. The [record of 2026-11-26](../evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md) of `KNOT-EWTW-GEN-001` gives no shaft arrangement. An input for that KNOT and for `KNOT-EWTW-SRC-001`.
- **The fuel of an auxiliary unit at the stand is known to a factor of about 1.5, and neither figure is of a unit that gives electricity only** (statements 14, 15). The units behind both inventories also give bleed air; the one unit tested with no bleed burned about 30 % less (statement 16). The eWTW is bleedless.
- **Hotel mode has a hazard on record that the first record did not hold** (statement 17). On the eWTW it changes form: the inhibition of electric drives takes the place of a propeller brake. It bears on criterion M7.
- **Two concepts of 50 passengers dispose of the unit in opposite ways, and neither prices it** (statements 19, 20).
- **An alternate source that starts on the battery of the critical loads may shorten the flight** (statement 28). It bears on option C taken with option D of `KNOT-EWTW-ESS-001`, and on a separate starting battery: `KNOT-EWTW-ESS-001` and `KNOT-EWTW-STO-001`.
- **The table of `KNU-EWTW-AUX-001-02` is still to be made.** It needs the hot day and the cold day of the stand, the thermal duty of the cabin, which the KNOT couples to `KNOT-EWTW-ECS-001`, and the other loads at the stand, which belong to `KNU-EWTW-SRC-001-01`. A rule asks for it: the capacity and the number of the sources are determined by an electrical load analysis (statement 29). Report C gives a formula for the table and fills it with assumptions of its own; the formula is sound and the assumptions are not findings.
- **The seven criteria of the KNOT stand as they are.** The sources of four of them could be firmer: M3, whose text is now read (statement 28); M4, where a specification is proposed in place of a special condition (statement 30); M6, with two more entries of airports (statements 2, 26); M7, with the four events at the maker (statement 17). Report C proposes tradable criteria, the first being the fuel loaded on the scoring mission: it is the one the description of `KNU-EWTW-AUX-001-03` names, and the one the register has approved as north star for `KNOT-EWTW-CRZ-001`. None is entered with this record.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-27.md, lines 198 to 208: open, the part before that of the programme and of the authority -->
Research can still give:

- the paper of statement 6, six pages, on sale at its publisher: the one document found that may hold the power and the current of a start of a turboprop of 3 MW;
- the US handbook of 2012 itself: its chapter on the fuel by category, and what separates its two tables of electricity;
- the four texts of finding 61, CS-APU 10 in Amendment 1, and the English text of Article 12 of Regulation (EU) 2023/1804;
- the paragraph of AMC 25.1351(d) at the text, for the three words of criterion M3;
- the notice of statement 30 at the document: the tool could not tell new text from deleted text;
- statements 32 to 43 at a place the reviewer can read;
- every figure of this record, read again at its document; the columns of the table of statement 21 and the itemised lines of statement 12 first.

Twenty-one statements have two readers here, some in part, and each of the nine questions of the three KNUs now has at least one. The record of 2026-11-26 has five of thirty-seven. No reader but the reviewer has assessed report C.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## Analyses, calculations and deposited inputs

Folders and files of the evidence store that name this KNOT in their title, in their header or in their own name.

| Folder or file | What it says it is |
|---|---|
| [`KNOT-EWTW-AUX-001_source-urls_2026-11-30.tsv`](../evidence/KNOT-EWTW-AUX-001_source-urls_2026-11-30.tsv) | — |
