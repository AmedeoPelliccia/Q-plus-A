# `KNOT-EWTW-ECS-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-ECS-001` Cooling cycle of the packs · [record](KNOT-EWTW-ECS-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the one record of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-28 — Research record — cooling cycle of the packs

| | |
|---|---|
| Record | [`KNOT-EWTW-ECS-001_cooling-cycle-of-the-packs_2026-11-28.md`](../evidence/KNOT-EWTW-ECS-001_cooling-cycle-of-the-packs_2026-11-28.md) |
| sha256 of the record | `81d115601a396f2e0b2550e34c3c29f8545c7628500724edb390173b5aa41a60` |
| Its sections | Rulings of the author, 2026-11-28 · Accepted content · Status proposed · The worksheet of report B · Criteria proposed for `KNU-EWTW-ECS-001-03` · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-ECS-001_cooling-cycle-of-the-packs_2026-11-28.md, lines 3 to 12: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-ECS-001` Cooling cycle of the packs |
| Serves | `KNU-EWTW-ECS-001-01`. It gives `-02` a candidate calculation of class D and no table of record, and `-03` ten mandatory criteria and one traded criterion, all proposed |
| Produced by | Four research reports of 2026-11-27 on one brief, an assessment of them and a reading of one of them against its sources. **A**: Claude, on the nine questions of the three KNUs, with 61 figures, ten derived tables and 38 sources. **B**: relayed by the author without words, its producer not stated, with a worksheet of 75 rows and the script that writes it. **C** and **D**: relayed in the same message; C gives almost no source, D covers the first KNU only. **X**: a reading of report A against its sources, whose author states that it also wrote B. The assessment of the reviewer arbitrates B, C, D and X point by point, in its issue 0.2.1 |
| Brief | The brief of the three KNUs as the register defines one: `model-context.yaml`, the KNOT and each KNU |
| Reviewed by | Claude, 2026-11-27 and 2026-11-28. The reviewer is the producer of report A and of the assessment |
| Ruled by | The author, 2026-11-28: five rulings, recorded below. The choice among the air, vapour and combined cycles stays open |
| Accepted | Fifty statements: thirty-one read by two readers, some of them in part, and nineteen by the reviewer alone. Twenty-one more as reported, and ten findings of absence. Proposed, not ratified |
| Figures | Derived figures are shown where they are used; the scripts of report A and of the assessment print them. The worksheet of report B is deposited beside this record as a candidate calculation of class D, in `PHS-EWTW-ECS-001` |
<!-- end of the passage -->

### Safety first

<!-- carried from 000_General/evidence/KNOT-EWTW-ECS-001_cooling-cycle-of-the-packs_2026-11-28.md, line 16: safety first -->
**Safety first.** Nothing here ranks an option or sizes a system. Four points bear on persons before they bear on power. First, after a probable failure the fresh air may not stay below 0.18 kg per person and minute for more than five minutes (statement 37); the author takes the loss of one pack in flight as a design case with that floor, and for 104 occupants it is 0.3120 kg/s (statement 38). Second, the electric drives of cooling units in service have brought fire or heat into the aircraft: a motor short of a cabin air compressor of the 787 in a bay that can hold fuel vapour, a surge and overheat of an inlet when one compressor ran alone on a failed sensor, worn brushes that set smoke or fire in the tailcone of business jets, and a grounding fault that overheated the structure of a turboprop near its oxygen line (statements 28 and 29). Third, a refrigerant brings a fluid into the pressurised envelope: its leaks are checked from 1 kg of a gas of Annex II section 1, the HFOs among them, or from 3.4965 kg of R-134a (statement 24), and the rules on system safety, flammable fluids and high-energy rotors are named by every report and read by none. Fourth, at the stand there is no ram air: a fan, ground air or a condenser fan replaces it, and the 787 limits ground operation with one ram fan inoperative to outside air below 49 °C (statement 32).
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-ECS-001_cooling-cycle-of-the-packs_2026-11-28.md, lines 243 to 252: what follows for the eWTW -->
Each point is a derivation of the reviewer and ranks nothing.

- **The compression is the common term.** Every option pays it, and at the working reference it is most of the cruise power in the one worksheet on record, 59.5 kW, and would be 35.7 kW at the ventilation floor, by the worksheet of report B above; statement 46 gives the ideal work. The real part depends on the fresh flow the packs are designed for, which no rule fixes above 0.25 kg per occupant and minute.
- **The stand separates the options more than the cruise,** in the worksheet and in the one study at several points, where the vapour cycle takes 1.58 times the ram air of the air cycle on the hot ground and 0.47 kg/s in cruise (statement 21). Both are models. This bears on `KNOT-EWTW-AUX-001`, where the stand power is sized.
- **After the loss of one pack in flight the cabin still needs its floor,** 0.3120 kg/s for 104 occupants; the survivor of two packs that shared the normal minimum, as the only path of fresh air, carries 1.44 times its share (statement 38). The capacity of the compressors of each option follows from the case once its terms are set, every option alike.
- **A refrigerant brings duties from March 2027 and a question of supply after 2030** (statements 24 and 26), and a second track under REACH (statement 27).
- **A shared liquid loop is open to all three options,** at different costs: an air cycle through an exchanger after its turbine, a vapour cycle that can lift heat to a warmer condenser, a combined cycle by mode (statements 34 and 35). Report C's ranges for that lift have no source. The coupling note of the KNOT with `KNOT-EWTW-PRP-001` is reworded with this record; the product breakdown takes an interface only if a later decision selects it. A shared loop would need an explicit allocation at `078`.
- **The taxonomy: observations for its owner, and no proposal.** The chapter README of `021` writes the air-cycle pack as substituted, while the one bleedless transport keeps it behind electric compressors (statement 1); option A has no subject at `021-510` for the cooling of air by expansion. The circuit that rejects the heat of the packs has no address either: `021-250` is the ventilation of the cabin by ram air when the packs do not supply it, and `021-290` the conditioned air from the ground. Report B proposes one technology-neutral function at `021-510` with the air-cycle machine among its realisations; report C notes that `021-510` names no air-cycle machine. The tree of technical publications of `021` was withdrawn on 2026-11-18. Flag A stays open for the owner of S-ATLAS (second ruling).
- **The concept of operations:** its case `pack-inoperative` sizes a reduced flow without a floor. A dated note of 2026-11-28 records the floor of statement 37, the design case of the third ruling and the reference of 104 occupants.
- **On the questions of the brief:** question 3 asks the rules of the Union after 2030, and the answer covers the F-gas rules and the PFAS track; question 2 asks the conditions of a 100-seat aircraft, and regional points exist from 70 to 100 seats, none matched at Mach 0.61 and FL 310; the stand is the case with no ram air, as every source confirms.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-ECS-001_cooling-cycle-of-the-packs_2026-11-28.md, lines 277 to 287: open, the part before that of the programme and of the authority -->
Research can still give:

- the cycle of the integrated cooling system of the 787, from a primary source (statement 2);
- figures of the 787 packs from a primary source, and a coefficient measured against electrical input (findings 72 and 73);
- statements 51 to 71 at a place the reviewer can read: the docket of the Citation 560 first, which needs an approval of the author for the reading tool (statement 68);
- whether the 41 kW and 28 N of statement 21 are weighted;
- CS 25.1309, 25.863 and 25.1461, and the means of compliance of CS 25.1438 (finding 80 and statement 31);
- cabin loads of the eWTW's own cabin and pack maps, before any table by phase becomes a figure of record;
- every figure of this record, read again at its document.

A second reader, the producer of reports B and X, has read the places cited for thirty-one of the fifty statements; the others have one. That producer is also the author of the reading of report A, and the reviewer is the producer of report A and of the assessment: no reader independent of both has read this record.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## Analyses, calculations and deposited inputs

Folders and files of the evidence store that name this KNOT in their title, in their header or in their own name.

| Folder or file | What it says it is |
|---|---|
| [`CONOPS-EWTW-ECS-001`](../evidence/CONOPS-EWTW-ECS-001/README.md) | Concept of operations of the environmental control system |
| [`PHS-EWTW-ECS-001`](../evidence/PHS-EWTW-ECS-001/README.md) | Pack power by phase: candidate worksheet of class D |
