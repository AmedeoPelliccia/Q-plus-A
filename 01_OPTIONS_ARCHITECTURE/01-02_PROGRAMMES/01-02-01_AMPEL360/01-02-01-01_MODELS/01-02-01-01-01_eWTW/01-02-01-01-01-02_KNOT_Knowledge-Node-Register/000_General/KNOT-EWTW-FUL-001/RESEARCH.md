# `KNOT-EWTW-FUL-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-FUL-001` Fuel location and energy-carrier bay · [record](KNOT-EWTW-FUL-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the one record of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-15 — Research record — fuel location and energy-carrier bay

| | |
|---|---|
| Record | [`KNOT-EWTW-FUL-001_fuel-location_2026-11-15.md`](../evidence/KNOT-EWTW-FUL-001_fuel-location_2026-11-15.md) |
| sha256 of the record | `eccf283958c964d5a60d52236e5aea3b6a39c8ed38c5a4ef1d8b4a7cccdd54f7` |
| Its sections | Accepted content · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-FUL-001_fuel-location_2026-11-15.md, lines 3 to 10: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-FUL-001` Fuel location and energy-carrier bay |
| Serves | `KNU-EWTW-FUL-001-01` and `-03`. It gives `-02` one input from the product tree |
| Produced by | A research report of 2026-11-15, relayed by the author. The report does not name its producer |
| Brief | The research briefs of the KNUs of `KNOT-EWTW-FUL-001`, register 0.11.5 |
| Reviewed by | Claude, 2026-11-15 |
| Accepted | Nine statements read by the reviewer, three as reported, five findings of absence |
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-FUL-001_fuel-location_2026-11-15.md, lines 65 to 75: what follows for the eWTW -->
- **The fuel of the requirement mission does not fit a turboprop of the class.** The [mission screening](../evidence/MSN-EWTW-NRG-001/README.md) loads 6,839 kg on the requirement mission at nominal values, and the [screening of the cruise points](../evidence/CRP-EWTW-CRZ-001/README.md) loads 7,727 kg at the jet point. The two turboprops hold 5,000 and 5,318 kg (statements 1 and 2). At the density of statement 3 the two loads are 8,520 and 9,620 litres.
- **The requirement mission is beyond the largest turboprop of the class.** The Dash 8-400 flies 1,596 km with full passengers (statement 2). The requirement mission is 2,000 km with 100 passengers. That is a fact for `KNOT-EWTW-CRZ-001`: a propeller cruise is in service, but not on this mission.
- **The fuel fits the wing of the reference, and no record gives the eWTW that wing.** The mission screening keeps the airframe of the Embraer 190 as it is. Its wing holds 12,971 kg (statement 3): the two loads above are 53 % and 60 % of it. If the eWTW keeps that wing, option A has the volume with a margin. No record defines the wing of the eWTW. A wing follows the cruise point and the take-off mass, so this KNOT now depends on `KNOT-EWTW-CRZ-001`.
- **A tank in the fuselage pays for three things the rules name.** Within the fuselage contour the factor K doubles, forward from 4.5 to 9 and sideways from 1.5 to 3 (statement 4). The tank is enclosed, fumeproof and fuelproof, against the personnel compartments (statement 7). Its flammability exposure is held to that of a wing tank or to 3 % (statement 8), and a tank in the fuselage does not have the cooling of a wing. Lines and components in the fuselage add statement 9. None of the three has a mass on record (finding 14).
- **The report does not cite the paragraph on flammability.** Statement 8 was read by the reviewer beside the paragraphs the report names. It bears on options B and C more than any of them.
- **The bay was the place of a fuel tank before.** Station `053-900-050` of the product tree is titled *Vacated Auxiliary Fuel Tank Compartment Footprint*. Its note says that the auxiliary fuel tank is deleted and that the footprint is kept inert, with its attach provisions. The note was written when the bay was meant for batteries. It is the first input of `KNU-EWTW-FUL-001-02`: under option A the footprint stays vacated, under options B and C it is the candidate place of a tank. To restate the note is an act of the author of the PBS.
- **The bay has no volume on record.** The records of `053-900` give no dimension. Options B and C cannot be screened before an envelope of the bay exists. Option B alone would put 8.5 to 9.6 m³ of fuel, and its expansion space, inside the fuselage.
- **The centre of gravity cannot be computed yet.** The fuel is about 15 to 17 % of the take-off mass in the two screenings. Its place matters, and no geometry on record gives an arm.
- **The place of the fuel and the position of the turbogenerators are chosen together.** The fragments of a rotor leave near its plane ([record of the generation architecture](../evidence/KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md), statement 12), and statement 4 asks that no fuel be released near the engines. The two KNOTs are now coupled in their records.

These are consequences drawn by the reviewer. They are not quotations.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-FUL-001_fuel-location_2026-11-15.md, lines 91 to 96: open, the part before that of the programme and of the authority -->
Research can still give:

- types of 70 to 100 seats with a tank in the centre section or in the fuselage, and what their manufacturers publish of it; the report examined three types, all with wing tanks only;
- auxiliary fuel tanks installed in the cargo holds of airliners, with their capacity and their empty mass, as a measure of what a tank in the fuselage weighs;
- the wing area and the fuel volume of the jets of the class, to relate one to the other;
- CS 25.981 with its appendix on flammability, and AMC 25.963(d), read in full for a tank inside the pressure shell.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).
