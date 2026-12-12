# `KNOT-EWTW-SRC-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-SRC-001` Electrical sources · [record](KNOT-EWTW-SRC-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the 2 records of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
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
| Rulings of this KNOT on or after its day | R1 (2026-11-14) |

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

**Read with R1 (2026-11-14).** The points below are as the record put them on 2026-11-14. A ruling dated on or after that day may have settled or withdrawn some of them: the [record](KNOT-EWTW-SRC-001.yaml) says what holds.

<!-- carried from 000_General/evidence/KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md, lines 109 to 114: open, the part before that of the programme and of the authority -->
Research can still give:

- the article on the 787 and the standard AIR6127, read at the source. *Note of 2026-11-26: the research on the stand did not read the article at the source either; it has it as a forum quotes it. The 450 kVA of the auxiliary unit were read at its maker, and the three ground receptacles of 90 kVA in the airport planning document ([record of 2026-11-26](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md), statements 9, 12 and 39).*
- the figures of statement 2, and whether its method can be run for an aircraft of 100 passengers;
- the report of the investigation behind statement 12, with the special condition in full. *Note of 2026-11-26: the incident report was read for the research on the stand, in its parts on the battery and on the event, with a factual report of its docket on the tests; the figures of statement 12 were not checked in it ([record of 2026-11-26](../evidence/KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md), statements 16, 17 and 37). The special conditions were read on 2026-11-15 ([record of the certification basis](../evidence/KNOT-EWTW-CRT-001_certification-basis_2026-11-15.md), statement 14).*
- sized electric environmental control systems for aircraft of 70 to 100 seats, with their cruise and cabin altitudes.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## 2. 2026-12-01 — Research record — installed mass, efficiency and heat rejection of an electrical propulsion chain of 8 to 10 MW

| | |
|---|---|
| Record | [`KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md`](../evidence/KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md) |
| sha256 of the record | `3eb53ef9d03bc042d3f697ddf0660cc11b1df0e57d458e9cc5079bd9323fe37f` |
| Its sections | Accepted content · Classes proposed · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md, lines 3 to 10: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-PRP-001` Propulsion chain, with `KNOT-EWTW-SRC-001` Electrical sources and `KNOT-EWTW-MAS-001` Empty mass of the configuration |
| Serves | `KNU-EWTW-PRP-001-03`, `KNU-EWTW-SRC-001-02` and `KNU-EWTW-MAS-001-02`, and the lines *Mass of the propulsion system* and *Efficiency of the electrical chain* of the first budget of criterion `M5` in the [review record of 2026-11-24](../evidence/KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md). The heat rejection of the chain has no line there |
| Produced by | One research report of 2026-12-01, version 1.0, on the brief of issue 79, relayed by the author. Its producer was not named to the reviewer. Deposited byte for byte in [`RIN-EWTW-PRP-001`](../evidence/RIN-EWTW-PRP-001/README.md); it holds the links to the sources |
| Reviewed by | Claude, 2026-12-01. The reviewer did not produce the report |
| Accepted | Twenty-eight statements: seven read by two readers and four in part, four recomputed by the reviewer, thirteen as reported. Seven findings of absence; seven items not accepted. Proposed, not ratified |
| Figures | The arithmetic of the report is recomputed in `check_research_77_79.py` and the effects on the margin in `screen_sensitivity_77_79.py`, both in `RIN-EWTW-PRP-001`. Drawn in [`FIG-EWTW-CRZ-001`](../evidence/FIG-EWTW-CRZ-001/README.md): F1 for the two lines of the chain, F6 for the heat, F7 for the power at its four boundaries |
<!-- end of the passage -->

### Safety first

<!-- carried from 000_General/evidence/KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md, line 14: safety first -->
**Safety first.** Nothing here sizes a protection, a feeder or a cooling loop. Fault clearing, the segregation of feeders and the loss of cooling stay with `KNU-EWTW-PRP-001-04`, with `KNOT-EWTW-SRC-001` and with the certification basis.
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md, lines 118 to 127: what follows for the eWTW -->
Figures in this section that are not in a statement above are arithmetic of the reviewer, with the tool of the screening at the working reference and the baskets of 2037 (`screen_sensitivity_77_79.py`). These are consequences drawn by the reviewer, not quotations, and they choose no option. Each changes one input of the same aircraft; none is a joint margin.

- **The stress of the mass line, 2.27, is not the end of the published range.** Sized studies read give 1.02 for a partial turboelectric jet (statement 11), 1.45 and 2.02 for a jet with electric fans, by the year of its conventional engine (statement 9), and 3.39 to 3.48 for the one turboprop of the class converted to a full turboelectric chain (statement 10). On the margin: 1.02 moves it by −2.0 points, 2.02 by +3.0, 2.27 by +4.4, 3.39 to 3.48 by +11.8 to +12.5. The boundaries differ: the DLR units leave out propellers and nacelles and divide by a bare engine of today, so their ratio is not the ratio of the screening. The line stays in class D and its scenario does not change; what it lacks is a common inventory on both sides (finding 35).
- **The value of the chain, 0.90 from the terminals, is below the two study assumptions read on that boundary.** The NASA chain of statement 13 is 0.938 from the terminals to the motor shaft, without a gearbox; the study of statement 9 assumes 0.92 ([configuration](../evidence/CFG-EWTW-AER-001/README.md)). On the margin, 0.92 moves it by −1.7 points and 0.938 by −3.2; the stress, 0.88, by +1.8. Nothing on the chain is measured: one rig of a generator with two converters at 0.35 MW gave 92.5 % (statement 2, as reported), and one gearbox 98.6 to 99.3 % (statement 6, as reported). The line stays in class C.
- **The heat of the chain has no line, and the relations read put its mass at 150 to 340 kg in cruise.** At the working reference 0.56 MW is lost downstream of the terminals, 0.74 MW with the generators (statement 23). By the three relations of statements 14 and 15, 0.266, about 0.36 and about 0.46 kg/kW, that is 150 to 260 kg for the first and 196 to 340 kg for the second. The drag ratio of statement 15, carried with no correction of Mach number or altitude, gives about 132 N on 0.74 MW: 1.9 aircraft drag counts of the [record on drag](../evidence/KNOT-EWTW-AER-001_propeller-aircraft-drag-and-braced-wings_2026-12-01.md). These are cruise figures. The studies that size their cooling name the hot take-off and the hot top of climb (statements 16 and 17), and no relation read gives those cases.
- **The two NASA relations are one lineage, not two benchmarks.** The 0.266 kg/kW of statement 14 is the ratio of an earlier design applied to new loads; the relations of statement 15 are derived from the same study. Neither is a measurement.
- **A power of the chain has to name its boundary.** The 8 to 10 MW of the brief named none. The loss downstream moves by up to 0.3 MW with the boundary taken (statement 24). The record of 2026-11-26 found the same for the generator.
- **The voltage has no single ceiling to read.** Tests stand at 1.5 kV on the ground and 1.2 kV to 35,000 ft for one breaker; an AC inception of 2 kV at 30,000 ft for one cable is not a DC rating (statements 2, 5 and 7, as reported; finding 33).
- **`KNU-EWTW-SRC-001-02` gains parts and no turbogenerator.** No turbogenerator of 1 MW or more is weighed; finding 50 of the record of 2026-11-26 stands.
- **`KNU-EWTW-MAS-001-02` takes two inputs from here:** the mass ratio of the chain, a line of class D whose published range is wider than its stress, and a mass for the cooling that the screening does not carry.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md, lines 143 to 148: open, the part before that of the programme and of the authority -->
Research can still give:

- the papers of statement 2 in a copy that opens, for the 92.5 % and the conditions of the rig;
- the accounts of GE and NASA of 2026 read again, for the date of the flight above 30,000 ft;
- the full paper of statement 3 of 2019, for the boundary and the load of its inverter;
- a sized study of a turboprop of the class that counts the propellers, nacelles and cooling on both sides.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).
