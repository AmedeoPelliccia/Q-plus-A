# `KNOT-EWTW-ACT-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-ACT-001` Actuation and utility power · [record](KNOT-EWTW-ACT-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the one record of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-28 — Research record — actuation and utility power

| | |
|---|---|
| Record | [`KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md`](../evidence/KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md) |
| sha256 of the record | `9fa45120c8f805f29867e87d472a740ab285c5d8784522efb83e7f549cef78db` |
| Its sections | Rulings of the author, 2026-11-28 · Accepted content · Status proposed · Table by function and aircraft · The worksheet of report D · The cross-check and its addendum · Criteria proposed for `KNU-EWTW-ACT-001-03` · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md, lines 3 to 13: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-ACT-001` Actuation and utility power |
| Serves | `KNU-EWTW-ACT-001-01`, with a table by function and aircraft and figures of mass and power, each with its source and status. It gives `-02` a candidate calculation of class D and no table of record, and `-03` twelve mandatory criteria and one traded criterion, all proposed |
| Produced by | Four research reports of 2026-11-28 on one brief, an assessment of them, and a cross-check of one of them with its addendum. **A**: Claude, on the nine questions of the three KNUs, in its issue 0.2.1, with 72 figures, eight derived tables and its sources. **B** and **C**: relayed by the author without words, their producers not stated; C gives almost no source. **D**: relayed in the same message, with a worksheet of 864 rows and the script that writes it. **X**: a cross-check of report A 0.1.0 against its sources, and its addendum of the same day, by the producer of D. The assessment of the reviewer arbitrates B, C, D, X and the addendum point by point, in its issue 0.3.1 |
| Brief | The brief of the three KNUs as the register defines one: `model-context.yaml`, the KNOT and each KNU |
| Reviewed by | Claude, 2026-11-28. The reviewer is the producer of report A and of the assessment |
| Ruled by | The author, 2026-11-28: four rulings and the adoption of the other proposals of the assessment, recorded below. The technology of each function stays open |
| Accepted | Thirty-seven statements: thirty read by two readers, some of them in part, and seven by the reviewer alone. Twenty-one more as reported, and eleven findings of absence. Proposed, not ratified |
| Built from | `act001_record_build.py` 0.1.0 (sha256 `f31cba303f473fea…`), from report A 0.2.1 (sha256 `00e1c6881e88a1e5…`) and the assessment 0.3.1 (sha256 `ef66a207195de971…`), with this record's own source text. Neither document is deposited in the register |
| Figures | Derived figures are shown where they are used; the scripts of report A and of the assessment print them. The worksheet of report D is deposited beside this record as a candidate calculation of class D, in `PHS-EWTW-ACT-001`; the cross-check and its addendum in `XCK-EWTW-ACT-001` |
<!-- end of the passage -->

### Safety first

<!-- carried from 000_General/evidence/KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md, line 17: safety first -->
**Safety first.** Nothing here ranks an option or sizes a system. Seven points bear on persons before they bear on mass or power. First, the rule asks continued safe flight and landing after a jam of a control surface at any position normally met, with further failures of a combined probability of 1/1000 or less, and gives differential thrust no credit for manoeuvring after a failure or jam of the flight controls (statements 18 and 33). Second, the loss of the sources of power: on an ATR 72 whose hydraulics are pressurised by electric pumps alone, both main systems were lost when both generators were switched off in a smoke procedure (statement 8); unless that loss is shown extremely improbable, an independent alternate supply is asked for the services needed to finish the flight and land (statement 34). Third, the gear must come down after any reasonably probable failure of its normal system or the loss of any single source of energy, and a braked roll after the loss of one source of brake energy must not exceed twice the braked roll of the landing distance (statement 32). Fourth, a count of actuators is not a count of channels: on a 787 one failed brake actuator took a whole brake controller, as reported (statement 44). Fifth, chafed wiring of the spoiler actuators of the 787 is treated by the FAA as a potential source of ignition in a flammable leakage zone (statement 23). Sixth, a jam is not only electric: water that freezes in the nut housing of the A220's trim actuator can jam it at the end of cruise (statement 6). Seventh, electric actuators reject their losses where they stand and needed added cooling on the A380, while a central system carries its fluid through the aircraft (statements 10 and 13).
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md, lines 250 to 258: what follows for the eWTW -->
Each point is a derivation of the reviewer and ranks nothing.

- **Electric actuation stands beside hydraulics on the transports read, not in place of it.** The only primary surfaces in service on EMAs are two spoiler pairs of one transport; electric brakes are in service on two; no transport of the class retracts its gear electrically (statements 2, 6 and 28). The one transport whose hydraulics are pressurised by electric pumps alone is option A in service, and its loss of both main systems with both generators off is the case its supply has to answer (statement 8).
- **Every pair of actuators read puts the electric one above the hydraulic one in mass** (statements 10 and 11); the saving claimed at the level of the system rests on what is removed, which no source counts by item (finding 62).
- **The essential load is unchanged.** `L10` and `E04` keep their values; the one table by phase is of another aircraft in normal operation, and the worksheet of class D is a sensitivity (statements 37 and 24). A dated note on the analysis records the shares of statement 37 and the caution on counting `E04` twice; no input changes.
- **The taxonomy: observations for its owner, and no proposal.** The doctrine of `029` forecasts that the central hydraulic system is largely eliminated once flight control and gear electrify, while the aircraft read keep central hydraulics; it prescribes no option uniquely. The drives of trim and high lift have no detailed address of function in `027`; in `032` the children of the neutral parents of extension, brakes and steering carry the names of technologies. The flat subjects of `027-900` and the layout of `032` are debt, flagged and not rewritten. Flags A, B and C stay with the owner of S-ATLAS.
- **Footprints.** The three options create one element at `029`, while the actuators live in `027` and `032`; each physical element is to have one owner and address before the KNOT is ruled. Whether the brief's doors are the cabin, service and cargo doors of `052` or the gear doors of `032`, and whether a pump driven by a turbogenerator at `068` is to be weighed, stay open with the author.
- **The KNOT is reworded where its assumptions were wrong:** assumption 2 on the shares of statement 37; assumption 3 on the pumps and reservoirs of statement 1, its effectivity open; the coupling note with `KNOT-EWTW-PRP-001` on AMC 25.671 §7.e (statement 33).
- **Comparability.** The first clause of the brief takes transports by their type certificates and the second, regionals of 70 to 130 seats, has no date; the A400M is a military transport and is kept apart. Electronic command is not electric actuation: an aircraft flown by wire may keep hydraulic actuators. Where sources disagree, report A sets the disagreement out and says what would settle it.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md, lines 283 to 292: open, the part before that of the programme and of the authority -->
Research can still give:

- the power source of the trim actuators of the 787 and the A220, and the doors of the A220 and the E2, from primary sources (findings 64 and 65);
- a weighed comparison that counts the hydraulics removed, and a measured series of actuation power by phase for the class (findings 62 and 61);
- statements 38 to 58 at a place the reviewer can read: the thesis of RWTH, the manuscript of Chakraborty et al., the thesis of Cranfield and the edition of 2018 of the Safran brochure first;
- CS 25.1309, 25.863, 25.783, 25.629 and the rest of the electrical systems (section *Criteria proposed*);
- the minimum set of surfaces after the loss of normal generation and the loads on the branches that feed it, before any table by phase becomes a figure of record;
- every figure of this record, read again at its document.

A second reader, the producer of reports D and X, has read the places cited for thirty of the thirty-seven statements; the others have one. That producer is one lineage, and the reviewer is the producer of report A and of the assessment: no reader independent of both has read this record.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## Analyses, calculations and deposited inputs

Folders and files of the evidence store that name this KNOT in their title, in their header or in their own name.

| Folder or file | What it says it is |
|---|---|
| [`PHS-EWTW-ACT-001`](../evidence/PHS-EWTW-ACT-001/README.md) | Actuation power by function and phase: candidate worksheet of class D |
| [`RIN-EWTW-ACT-001`](../evidence/RIN-EWTW-ACT-001/README.md) | inputs of the research on `KNOT-EWTW-ACT-001` |
| [`XCK-EWTW-ACT-001`](../evidence/XCK-EWTW-ACT-001/README.md) | Cross-check of report A on actuation, and its addendum |
