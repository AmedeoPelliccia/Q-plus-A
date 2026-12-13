# `KNOT-EWTW-GEN-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-GEN-001` Generation architecture · [record](KNOT-EWTW-GEN-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the 2 records of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-15 — Research record — generation architecture

| | |
|---|---|
| Record | [`KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md`](../evidence/KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md) |
| sha256 of the record | `8c634435affba4c2c2d264cf86272ba8ebe73a4a5463f05d4d2c91c62160f8fb` |
| Its sections | Accepted content · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md, lines 3 to 10: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-GEN-001` Generation architecture |
| Serves | `KNU-EWTW-GEN-001-01` and `-03`. It gives `-02` the units on record and leaves it the fall of power with altitude |
| Produced by | A research report of 2026-11-15, relayed by the author. The report does not name its producer |
| Brief | The research briefs of the KNUs of `KNOT-EWTW-GEN-001`, register 0.11.3 |
| Reviewed by | Claude, 2026-11-15 |
| Accepted | Ten statements read by the reviewer, three as reported, six findings of absence |
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md, lines 72 to 82: what follows for the eWTW -->
- **Nothing on record is a turbogenerator of the size the eWTW needs.** What has run is a generator of 1 MW tested by itself (statement 1), a turbogenerator of 600 kW on a bench since July 2026 for an aircraft under Part 23 (statement 4), and a generator meant for 2.5 MW that had passed 1 MW with its turbine on a bench (statement 5). None has flown. The [screening of the cruise points](../evidence/CRP-EWTW-CRZ-001/README.md) asks between 5.3 and 9.9 MW in cruise at the terminals of the generators. In either option of this KNOT the eWTW needs several units of a kind that has not flown.
- **The mass on record is that of a generator.** The 127 kg of statements 1 and 2 are the generator, and 1 MW over 127 kg is the 8 kW/kg its maker states. The turbine is not in it. The mass of installed generation stays without a source (finding 15, and finding 21 of the [record of the sources](../evidence/KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md)).
- **The research does not give the fall of power with altitude, so the screening now states a rule.** A gas turbine held at one point of its map takes in air in proportion to the total pressure at its inlet over the square root of the total temperature. At the four cruise points that air flow is 56, 50, 47 and 38 % of the flow at sea level and at rest. If the machines give the same work for each kilogram of air, the cruise power referred to sea level is 9.6, 13.9, 15.3 and 26.1 MW, against 8.8 to 9.0 MW at take-off. The rule is an assumption of first order, declared as one in the screening, and no machine on record confirms it (finding 17). *Note of 2026-12-01, amended in review on 2026-12-05: those four powers are at the terminals of the generators; at the shafts of the gas turbines they are 9.9, 14.3, 15.7 and 26.9 MW ([screening of the cruise points](../evidence/CRP-EWTW-CRZ-001/README.md), 0.3.1). The take-off figure names no boundary. Against it the four are 109, 158, 173 and 290 % if it stands at the terminals of the generators, 112, 163, 178 and 299 % at the shafts of the gas turbines, and 98, 142, 156 and 261 % at the shafts of the propulsors. The two points below say that the cruise sizes the gas turbines at every point: at the slowest point that holds on two of the three readings, by 9 or 12 %, and on the third the take-off asks 2 % more.*
- **At that rule the cruise sizes the gas turbines at every point, and the count of nine units does not hold.** The mission screening counts nine turbogenerators of 1,000 kW for the take-off. At the slowest cruise point they would give 5.0 MW, below the 5.3 MW the cruise asks. Units of 1 MW would number between 10 and 27 by cruise point, and units of 2.5 MW between 4 and 11, before any failure case. These counts follow the rule and move with it.
- **A battery for the take-off peak does not reduce turbogenerators that the cruise sizes.** The record of the cruise point said so with a condition. The rule removes the condition: at every point the cruise referred to sea level is above the take-off power, by 9 % at the slowest and nearly three times at the jet point. It is an input to `KNOT-EWTW-STO-001`: a buffer battery then has to earn its mass elsewhere, in the failure case or in the transients.
- **A generating unit has two counts.** In statement 9 one turbine drives four generators. The loss of a generator and the loss of a turbine are different failure cases, and the options of this KNOT count turbogenerators as if they were one. `KNU-EWTW-GEN-001-02` has to count turbines and generators apart.
- **The one concept that states its failure cases has a single turbine and answers its loss with a battery.** It is not of the class: 180 passengers, and a turbofan that gives thrust itself. It shows a third answer to the failure case, a battery as the survivor, which finding 22 of the record of the sources left open and which belongs to `KNOT-EWTW-STO-001`.
- **Which rule governs a turbogenerator is not settled.** Statement 11 names engines and auxiliary power units, and statement 12 treats the two differently. A gas turbine that gives no thrust and drives generators for propulsion is named in neither. That is a question of the certification basis, and it is added to the brief of `KNU-EWTW-CRT-001-02`. Note of the same day: the [record of the certification basis](../evidence/KNOT-EWTW-CRT-001_certification-basis_2026-11-15.md) reads a certification memorandum that puts a turbogenerator used for propulsion under the definition of an engine (its statement 13).
- **The method for rotor burst gives the geometry of the position question.** Fragments leave within a few degrees of the plane of each rotor (statement 12). The positions `P1` and `P2` differ in what lies in those planes: other units, the pressure cabin, the fuel. No published installation gives it (finding 18), so it is work of the programme, with `KNOT-EWTW-FUL-001`, which places the fuel.

These are consequences drawn by the reviewer. They are not quotations.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md, lines 101 to 107: open, the part before that of the programme and of the authority -->
Research can still give:

- the power of a turboshaft or of an auxiliary power unit of the megawatt class against altitude and speed, from a type-certificate data sheet, an installation manual or a chart of the maker, to replace the rule of the screening. *Note of 2026-11-26: two such tables were read in a NASA contractor report, to 30,000 ft; none comes from a data sheet or from a chart of a maker ([record of 2026-11-26](../evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md)).*
- the altitude and speed at which the maximum cruise power of the Dash 8-400 is delivered, which the check of the screening on its published point takes at the cruise point. *Note of 2026-11-26: looked for again, and not found.*
- the mass of a turbine together with its generator, for the units of statements 2, 4 and 5. *Note of 2026-11-26: not found. The auxiliary power unit of statement 2 weighs 762 lb by its maker, with no weight given for the two together.*
- the redundancy strategy and the number of units of the study of statement 8, in the full paper. *Note of 2026-11-26: the paper was read. It has two turbogenerators at the wing tips and eight electric fans, and its text describes no failure case.*
- CS 25.903 and AMC 20-128A at the amendment in force, read at the source.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## 2. 2026-11-26 — Research record — gas turbine and turbogenerator: efficiency, power against altitude, mass

| | |
|---|---|
| Record | [`KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md`](../evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md) |
| sha256 of the record | `be5ebe9c3bca18071f71a06a5bbdbfb373363f2ed4db76645a371c0d20da8c5f` |
| Its sections | Accepted content · Classes proposed · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md, lines 3 to 11: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-GEN-001` Generation architecture |
| Serves | `KNU-EWTW-GEN-001-01` and `-02`, and two lines of the first budget of criterion `M5` in the [review record of 2026-11-24](../evidence/KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md): the efficiency of the turbogenerator and the cruise altitude. It gives `-03` one input, on the size of the unit |
| Produced by | Three research reports of 2026-11-26 on one brief. **A**: Claude. **B**: relayed by the author as produced with ChatGPT. **C**: relayed by the author as produced with Grok. Then a second reading of report A, relayed by the author as produced with ChatGPT. None of the four is filed here; they hold the links to the sources |
| Brief | The research hand-off of 2026-11-24, issue 76 of the repository, on register 0.11.24 |
| Reviewed by | Claude, 2026-11-26. The reviewer is the producer of report A, and the second reader is the producer of report B |
| Accepted | Thirty-six statements: thirty-one read by two readers, three by the reviewer alone, and two as reported in part. Eight more as reported, and ten findings of absence. Proposed, not ratified |
| Figures | Recomputed in [`TGF-EWTW-GEN-001`](../evidence/TGF-EWTW-GEN-001/README.md), by `tools/turbogenerator_figures.py` |
<!-- end of the passage -->

### Safety first

<!-- carried from 000_General/evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md, line 15: safety first -->
**Safety first.** Nothing here ranks an option or sizes a unit. The failure cases, the rotor burst and the certification basis stay with `KNU-EWTW-GEN-001-02` and `-03` and with `KNOT-EWTW-CRT-001`.
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md, lines 160 to 175: what follows for the eWTW -->
Figures in this section that are not in a statement above are arithmetic of the reviewer, in the tables of [`TGF-EWTW-GEN-001`](../evidence/TGF-EWTW-GEN-001/README.md). These are consequences drawn by the reviewer. They are not quotations, and they choose no option.

- **The rule of the screening now has two tables beside it, to 30,000 ft, and they do not confirm it.** On a standard day at 25,000 and 30,000 ft the NASA engine gives 1 to 7 % more than the rule and the Rolls-Royce engine 8 to 20 % more, when the sea-level figure is the maximum rated power. Both give 28 to 53 % more when it is the maximum continuous power at rest. In the model of statement 2 the engine takes 1.09 times the air of the rule and gives 1.13 times its work for each kilogram: there both halves of the rule are low.
- **For the working reference the cruise still sizes the turbines.** At the nearest tabulated point, 30,000 ft and 350 kt, 5.6 MW ask 12.7 to 12.8 MW of maximum rated power at sea level, or 10.0 MW of maximum continuous power at rest, against 13.7 MW by the rule there and against 7.9 to 10 MW at take-off. Carried to 31,000 ft and 360 kt by the shape of the rule, a hypothesis, that is 13.1 MW against 14.1 MW. The climb, the installation, and the rating allowed after a failure with its duration are not in these figures.
- **A power referred to sea level has to name its rating.** The same 5.6 MW are 12.7 MW of one rating and 10.0 MW of another. The rule gives one number and cannot tell them apart.
- *Note of 2026-12-01 on the two points above, amended in review on 2026-12-05: they take 5.6 MW, the power at the terminals of the generators, rounded. At the shafts of the gas turbines 5.808 MW ask, at 30,000 ft and 350 kt, 13.19 to 13.22 MW of maximum rated power at sea level, or 10.37 to 10.40 MW of maximum continuous power at rest, against 14.20 MW by the rule there; carried to 31,000 ft and 360 kt by the shape of the rule, a hypothesis, about 13.6 MW against 14.6 MW by the rule alone. The take-off figure, 7.9 to 10 MW, names no boundary: at the shafts of the gas turbines it is 7.9 to 10.0, 8.1 to 10.3 or 9.0 to 11.5 MW as it is read there, at the terminals of the generators or at the shafts of the propulsors. On each reading the cruise remains the case that sizes the turbines in the screening as it stands; by how much depends on the reading, and the boundary of the take-off figure stays open.*
- **The speed term of the rule is the least certain.** From rest to 350 kt at 25,000 and 30,000 ft the Rolls-Royce engine gains 9 to 10 %, the NASA engine 24 to 26 %, and the rule 22 to 23 %. The working reference is at 360 kt, where the term weighs most.
- **Above 30,000 ft the evidence is figures, not tables.** The working reference stands just outside what is tabulated, and 35,000 ft well outside.
- **Nothing read in regional service shows 0.350 from the fuel to the terminals.** With a generator at 0.97: 0.27 to 0.28 for the PW120A in flight, 0.31 for the model of the PW127E in cruise, 0.31 for the AE1107 as quoted, 0.34 to 0.35 for the models of the GE38 class at sea level, and 0.25 for the T56 on the bench. The value asks 0.361 on the shaft. A model of a current engine of 8.2 MW, above the class, has 0.395 on the shaft and 0.38 at the terminals.
- **The value for 2037 moves with the size of the unit, in the one family of models read.** With a generator at 0.97, its advanced models give 0.29 at 1 MW, 0.37 to 0.38 at 2.2 MW, 0.40 at 3.7 MW and 0.41 at 5.6 MW, all at sea level and at rest. Option B of this KNOT, many units of about 1 MW, and option A, few units of 2 MW or more, would not carry the same value on that line of the budget. It is one family of models, in which the technology and the layout change with the size: it gives no law for the count of the units.
- **A value of the budget has to name its boundary.** The shaft, the AC terminals and the DC bus differ by the generator and by the rectifier, and the electrical chain of the screening starts at the terminals. A rectifier counted on both sides is counted twice.
- **Part load weighs outside the cruise.** Turbines sized by the cruise give 7.9 to 10 MW of 12.7 MW at take-off, 62 to 79 % of their rating. Near its cruise rating the model of statement 2 loses under 1 % at 80 % of the power. The T56, a machine of one shaft, loses 14 % at 64 % on the ground. A straight line through the two points of the NASA engine, an assumption, loses 7 % at 70 %. No measurement at altitude settles it. *Note of 2026-12-05: with 5.808 MW at the shafts the turbines sized by the cruise are of 13.19 to 13.22 MW of maximum rated power, by the two tables at 30,000 ft and 350 kt. The take-off figure names no boundary: its 7.9 to 10 MW are 60 to 76 % of that rating if they stand at the shafts of the gas turbines, 62 to 78 % at the terminals of the generators and 68 to 87 % at the shafts of the propulsors.*
- **No turbogenerator has a mass on record, and the mass ratio of the budget compares two generations.** What is read are parts: a generator of 1 MW at 7 to 8 kW/kg, a prototype of 4 MW at 16 kW/kg for a power it has not run at, engine models at 6 to 16 kW/kg by size, a turboprop in service at 5.3 kW/kg with its gearbox. The 1.45 of the line *Mass of the propulsion system* divides a propulsion system of 2030 by an engine of today; against the conventional engine of the same year in the same table it is 2.02. The study is of a jet at Mach 0.8 with electric fans.
- **One concept of the class by its seats publishes its count: two units, at the wing tips, sized at the top of climb.** It is a jet at Mach 0.8. It narrows findings 16 and 17 of the record of 2026-11-15, and it gives no failure case.
- **Megawatt machines have run at conditions up to 45,000 ft and flown above 30,000 ft, in a chamber and in a parallel hybrid.** Neither is a gas turbine that only drives generators, and neither publishes a power or a voltage.
- **No scenario of the first budget changes.** A scenario stops being credible when the evidence of its line changes class. The two values of the turbogenerator and the mass ratio stay in class D.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md, lines 201 to 209: open, the part before that of the programme and of the authority -->
Research can still give:

- the power at 31,000 and 35,000 ft, read from figures 11 to 25 of the contractor report and reconciled with its tables;
- the paper of statement 6 at a copy of its publisher or of a library, to confirm the three lower powers, the uncertainties, and that the points are measurements;
- the Canadian data sheet of the PW150A, which report C cites and no one read;
- statements 41 to 44 at a place the reviewer can read;
- the altitude and the speed at which the maximum cruise power of the Dash 8-400 is delivered, open since the record of 2026-11-15 and not found.

Not public: the fuel consumption of the Rolls-Royce engines of statement 11, which the report withholds. Asking the maker is a decision of the programme.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## Analyses, calculations and deposited inputs

Folders and files of the evidence store that name this KNOT in their title, in their header or in their own name.

| Folder or file | What it says it is |
|---|---|
| [`TGF-EWTW-GEN-001`](../evidence/TGF-EWTW-GEN-001/README.md) | Turbogenerator figures: read at sources, and recomputed |
