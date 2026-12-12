# `KNOT-EWTW-STO-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-STO-001` Role of energy storage · [record](KNOT-EWTW-STO-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the one record of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-14 — Research record — electrical sources and role of energy storage

| | |
|---|---|
| Record | [`KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md`](../evidence/KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md) |
| sha256 of the record | `759a2046c4d962ab50299048187c4848247207f45be64e2cd3cd7ab3b8659306` |
| Its sections | Accepted content · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md, lines 3 to 10: header -->
| | |
|---|---|
| KNOTs | `KNOT-EWTW-SRC-001` Electrical sources · `KNOT-EWTW-STO-001` Role of energy storage |
| Serves | `KNU-EWTW-SRC-001-01` to `-03` · `KNU-EWTW-STO-001-01`, `-02` and `-04`. Background for `-03`, which runs only if a propulsion or buffer battery is retained |
| Produced by | A research report of 2026-11-14, relayed by the author. The report does not name its producer |
| Brief | The research briefs of the KNUs of the two KNOTs, register 0.10.0 |
| Reviewed by | Claude, 2026-11-14 |
| Accepted | Ten statements read by the reviewer, seven as reported, ten findings of absence |
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md, lines 85 to 94: what follows for the eWTW -->
- **Three KNOTs now hold one open question.** Fuel with or without a propulsion battery (`NRG`, options B and C), turbogenerators alone or combined (`SRC`, options B and C), and the role of storage (`STO`) differ only in this: whether a propulsion battery is carried, and whether it carries energy of the flight or power at the peaks.
- **The mission screening tests one of the two roles.** Its option C makes the battery fly a share of the trip, which is the role of propulsive energy. A battery that only shaves the peak at take-off is a question of power and current (statement 6), and the screening does not size it.
- **Without a propulsion battery, option E of essential power has nothing to partition.** Turbogenerators alone leave the essential battery (`024-360`) and remove the propulsion one (`074`); the energy-carrier bay then holds no battery.
- **The role of a battery decides its failure condition.** A battery whose loss is also a loss of thrust is a different case, in the safety assessment, from one whose loss leaves the turbogenerators driving the propulsors. That is a criterion for `KNOT-EWTW-STO-001`, not a weight.
- **The environmental control system is the largest unknown among the loads other than propulsion.** The one sizing read, about 190 kW, is for a larger single-aisle and is a design result (statement 3). Against it stand an essential load of about 5 kW and a take-off power near 8.8 MW in our analyses. The profile by phase for this aircraft does not exist in the literature: it is ours to build.
- **The cruise altitude is missing here too.** It sets the margin against partial discharge, and so the voltage (statement 9), and the pressure ratio of the cabin air compressors. The record of the propulsion chain found the cruise Mach missing for the same reason.
- **A breaker of the right order exists on the bench.** At 1.2 kV and 1 kA it interrupts 1.2 MW. Nothing read has flown at that level, and a network above 1,500 V is outside the guidance read.
- **The propagation test has no public method to borrow.** The standard gives a certification test of an article. The thresholds of correlation that `KNU-EWTW-STO-001-03` asks for are ours to declare.

These are consequences drawn by the reviewer. They are not quotations.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md, lines 109 to 114: open, the part before that of the programme and of the authority -->
Research can still give:

- the article on the 787 and the standard AIR6127, read at the source. *Note of 2026-11-26: the research on the stand did not read the article at the source either; it has it as a forum quotes it. The 450 kVA of the auxiliary unit were read at its maker, and the three ground receptacles of 90 kVA in the airport planning document ([record of 2026-11-26](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md), statements 9, 12 and 39).*
- the figures of statement 2, and whether its method can be run for an aircraft of 100 passengers;
- the report of the investigation behind statement 12, with the special condition in full. *Note of 2026-11-26: the incident report was read for the research on the stand, in its parts on the battery and on the event, with a factual report of its docket on the tests; the figures of statement 12 were not checked in it ([record of 2026-11-26](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md), statements 16, 17 and 37). The special conditions were read on 2026-11-15 ([record of the certification basis](../evidence/KNOT-EWTW-CRT-001_certification-basis_2026-11-15.md), statement 14).*
- sized electric environmental control systems for aircraft of 70 to 100 seats, with their cruise and cabin altitudes.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).
