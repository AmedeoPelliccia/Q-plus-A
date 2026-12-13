# `KNOT-EWTW-CRZ-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-CRZ-001` Cruise point · [record](KNOT-EWTW-CRZ-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the 4 records of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-15 — Research record — cruise point

| | |
|---|---|
| Record | [`KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md`](../evidence/KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md) |
| sha256 of the record | `c9406ab3d1067847d4978d3eb214e1811d29fb6479a56b4c0a82e225bdf44406` |
| Its sections | Accepted content · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | R1 (2026-11-16) · R2 (2026-11-24) |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md, lines 3 to 10: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-CRZ-001` Cruise point |
| Serves | `KNU-EWTW-CRZ-001-01` and `-03`. It gives `-02` the points to screen |
| Produced by | A research report of 2026-11-15, relayed by the author. The report does not name its producer |
| Brief | The research briefs of the KNUs of `KNOT-EWTW-CRZ-001`, register 0.11.2 |
| Reviewed by | Claude, 2026-11-15 |
| Accepted | Six statements read by the reviewer, six as reported, five findings of absence |
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md, lines 71 to 78: what follows for the eWTW -->
- **The class flies two regimes, and the options are restated on them.** Propellers cruise at 275 to 360 kt and up to 25,000 ft; fans at Mach 0.78 and above 30,000 ft. The two points first written in the options came from a design study of aircraft of 220 and 250 passengers. Options A and B now name the points in service.
- **The take-off band of the mission screening has its two sources.** Statement 1 gives 0.16 kW of take-off power for each kilogram of take-off mass, and statement 2 gives 0.23 at normal and 0.26 at maximum take-off power. The screening assumed 0.16, 0.20 and 0.25. The band is that of two turboprops, and it says nothing of an aircraft that cruises at Mach 0.78.
- **A turboprop of the class cruises close to its take-off power.** The maximum cruise power of statement 2 is 86 % of the normal take-off power of the same engine. The sheet gives it as a rating and not with the altitude at which it is delivered, so this holds if it is delivered at the cruise altitude (noted on the second issue of the screening, 2026-11-15). If the turbogenerators of the eWTW are sized in the same way, a battery that only shaves the take-off peak removes little of their rating. The screening by cruise point has to compute it.
- **The propulsor follows the cruise Mach.** Propellers lose efficiency toward Mach 0.8 and fans toward lower Mach numbers (statement 5). Nothing measured compares the two at one Mach (finding 14), so `KNOT-EWTW-PRP-001` cannot choose the propulsor before this KNOT is ruled.
- **The rule fixes the cabin; the cruise altitude then sets the compression.** With the cabin at 8,000 ft or below, the pressure ratio that the cabin air compressors work against depends on the cruise altitude alone.
- **The insulation margin falls with altitude by a measured amount.** On the specimens of statement 9 the inception voltage is 83 % of its sea-level value at 500 mbar, 71 % at 250 mbar and 57 % at 100 mbar. These are specimens, not a harness (finding 16).

These are consequences drawn by the reviewer. They are not quotations.
<!-- end of the passage -->

### What research can still give

**Read with R1 (2026-11-16) · R2 (2026-11-24).** The points below are as the record put them on 2026-11-15. A ruling dated on or after that day may have settled or withdrawn some of them: the [record](KNOT-EWTW-CRZ-001.yaml) says what holds.

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md, lines 93 to 98: open, the part before that of the programme and of the authority -->
Research can still give:

- the cruise Mach, altitude and ceiling of the jets of the class, read at a source that opens;
- block time and fuel of a jet of the class on stages of 500 and 1,100 km, to set beside statements 1 and 2;
- measured propeller and fan efficiencies at Mach numbers between 0.6 and 0.8, in the test reports behind statements 5 and 6;
- the power of cabin air compressors against altitude, from the suppliers of electric environmental control systems.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## 2. 2026-11-16 — Research record — measure of environmental effect, and floor of service

| | |
|---|---|
| Record | [`KNOT-EWTW-CRZ-001_environmental-measure-and-floor_2026-11-16.md`](../evidence/KNOT-EWTW-CRZ-001_environmental-measure-and-floor_2026-11-16.md) |
| sha256 of the record | `f91f979215ed82aeacb1c8084ab98fe3cbdf60d9b8489a11807d8353574799be` |
| Its sections | Accepted content · What follows for the eWTW · Not accepted · Open · Decisions that followed |
| Rulings of this KNOT on or after its day | R1 (2026-11-16) · R2 (2026-11-24) |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_environmental-measure-and-floor_2026-11-16.md, lines 3 to 10: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-CRZ-001` Cruise point |
| Serves | `KNU-EWTW-CRZ-001-04` Measure of environmental effect, and `KNU-EWTW-CRZ-001-05` Floor of service |
| Produced by | Two research reports of 2026-11-16, relayed by the author. They do not name their producer |
| Brief | The research briefs of the two KNUs, register 0.11.9 |
| Reviewed by | Claude, 2026-11-16 |
| Accepted | Nine statements read by the reviewer, five as reported, six findings of absence |
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_environmental-measure-and-floor_2026-11-16.md, lines 71 to 89: what follows for the eWTW -->
#### The measure

- **The north star stays fuel, and a published measure of the same kind exists.** The metric of statement 1 is the fuel for each kilometre in cruise, at the altitude and speed the applicant chooses, set against the size of the cabin. It applies to a new propeller-driven type above 8,618 kg. Criterion `T2` measures fuel on a mission; the certified metric measures it in cruise. The programme can compute the metric of the eWTW when a cabin area and a drag polar are on record. Neither is today.
- **The limit is known at the masses of the screening.** The formula of statement 1 gives 0.67 kg/km at a take-off mass of 44.1 t and 0.72 kg/km at 51.8 t. The standard of statement 2 lowers them by 10 % or by 3 %; which of the two applies at these masses was not read. These figures are the reviewer's arithmetic on the formula.
- **A published bar exists for the word ecological.** For an aircraft of this mass, statement 3 asks for a metric 11 % below the new-type limit, 0.60 kg/km at 44.1 t, and from 2028 for certification on 100 % sustainable fuel. It is a criterion for financing manufacture, not for certification, and its first period ends in 2027. Whether the programme takes it as a threshold of the north star is a decision of the authority.
- **The effects other than carbon dioxide point the same way as fuel.** In the two assessments read, a lower cruise reduces the forcing of nitrogen oxides and the coverage of contrails (statements 7 and 8). They study the world fleet at the altitudes of jets. The jet point at 35,000 ft is inside that band; the propeller points are 8,000 to 10,000 ft below it. Nothing found reverses the order of the proposal, and the jet point is last on these effects as it is on fuel.
- **They cannot be scored.** No figure sets them beside the fuel of a mission (finding 15). The one indicator on record is the cruise altitude itself. To add it as a criterion is possible and would be a proxy; it is not proposed here.
- **Sustainable fuel does not change the order.** It acts on the life cycle of the fuel, which is the same at every cruise point (finding 17).
- **The published metric does not reward speed.** It is taken at the conditions of best range. Like the north star, it leaves the usefulness of the aircraft to another requirement.

#### The floor

- **The research does not anchor the floor at 360 kt.** Both speeds are in service, 275 kt and 360 kt. The slower type has the larger fleet and the faster one stopped being built (statement 13, as reported). No rule sets a floor (finding 19), and no figure prices the time (finding 18).
- **It does not refute it either.** The stages the sheets quote are of 200 and 300 nm (statement 10). No aircraft of the class carries 100 passengers over 1,100 or 2,000 km on propellers: the range of the Dash 8-400 with full passengers is 1,596 km ([record of the fuel location](../evidence/KNOT-EWTW-FUL-001_fuel-location_2026-11-15.md), statement 2). The evidence is about shorter stages than those ruling R2 approved.
- **So `M4` is a requirement of the programme and nothing else.** Its ground is not what operators accept. It is that the missions of ruling R2 are flown by jets today, and that the authority does not want the alternative to be slower than the fastest propeller aircraft in service. That is a choice, and the record of the proposal now says so.
- **Without the floor the order still chooses 275 kt.** The figures of the two makers are 69 and 72.4 g of carbon dioxide for each seat-kilometre (statements 10 and 11): the block fuel of statement 10 on 300 nm, at 3.16 kg of carbon dioxide for each kilogram of fuel, the factor in common use. They are 4 % apart, on two aircraft and on conditions that are not the same. That is inside the margin of 5 %, as in the screening, where the propeller points have equal fuel. Installed power then decides, for the slowest point.
- **The one programme of the class that stopped gave a technical reason.** Statement 12 names engine technology, not the market. It is the same dependency that the records of `KNOT-EWTW-GEN-001` and `KNOT-EWTW-PRP-001` show for the eWTW.

These are consequences drawn by the reviewer. They are not quotations.
<!-- end of the passage -->

### What research can still give

**Read with R1 (2026-11-16) · R2 (2026-11-24).** The points below are as the record put them on 2026-11-16. A ruling dated on or after that day may have settled or withdrawn some of them: the [record](KNOT-EWTW-CRZ-001.yaml) says what holds.

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_environmental-measure-and-floor_2026-11-16.md, lines 104 to 110: open, the part before that of the programme and of the authority -->
Research can still give:

- the certified metric values of the types of the class in the ICAO database of statement 1, which would compare cruise points on a certified measure;
- where the stricter standard of statement 2 draws the line between large and small aeroplanes, and its new limit at 44 to 52 t;
- the effects other than carbon dioxide by flight level for flights of regional length over Europe, in a form that gives a figure for each cruise point;
- a lift-to-drag ratio against Mach number for the class, and the fuel consumption of a turboshaft against altitude (finding 16);
- a published value of block time for a regional aircraft, in the standard inputs that air navigation bodies use for cost-benefit analysis.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## 3. 2026-11-18 — Record — the objective of 26 % and beyond, and the premises it corrects

| | |
|---|---|
| Record | [`KNOT-EWTW-CRZ-001_objective-and-premises_2026-11-18.md`](../evidence/KNOT-EWTW-CRZ-001_objective-and-premises_2026-11-18.md) |
| sha256 of the record | `1d5901fc55e9138621f2e5345cd41d38b75f698a6bef8870e24a309b2a919e8d` |
| Its sections | The decision · What is corrected · Read at the source · What follows for the eWTW · Not accepted · Open |
| Rulings of this KNOT on or after its day | R2 (2026-11-24) |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_objective-and-premises_2026-11-18.md, lines 3 to 8: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-CRZ-001` Cruise point |
| Serves | Criterion `M5` and `KNU-EWTW-CRZ-001-03`; the research of `KNU-EWTW-AER-001-01`; `KNOT-EWTW-PRP-001` |
| Produced by | Claude, 2026-11-18, on a decision of the authority of the same day. The same hand researched and reviewed: no second reader has checked this record |
| Read | Eight statements read at the source on 2026-11-18, four findings of absence |
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_objective-and-premises_2026-11-18.md, lines 65 to 72: what follows for the eWTW -->
- **The whole eWTW does not have to be rethought.** Nothing read reopens the energy carrier, the missions or the method. What moves is the objective, and with it the weight of two KNOTs that were treated as settled in practice: the propulsion chain and the polar.
- **The objective is not met at nominal values, and not by the choice of section or wing alone.** The [screening of the configurations](../evidence/CFG-EWTW-AER-001/README.md) puts the aircraft between 5 % and 19 % above the new-type level at nominal values, between 8 % and 19 % below it with the baskets of the experts for 2037, and at 26 % below in two aircraft of 36 with every favourable value.
- **The electrical chain is where the objective is won or lost.** Statement 3 and the screening agree: with the losses and the mass of a chain of generator, converters and motor, a turboelectric aircraft is behind the same aircraft with a mechanical drive, by about ten points of margin in the screening. Statement 1 reports a gain of 32 % instead. That study changes the airframe and the propulsors together, with the assumptions of statement 2; how it splits its gain was not read. What the propulsors of the eWTW give back has to be shown in `KNOT-EWTW-PRP-001`, and the options of that KNOT that stand — a thermal machine with an electrical chain, distributed or not — include chains in which part of the power does not pass through the electrical machines.
- **The propeller points rest on a statistic.** Statement 6 puts turboprops well below jets in best lift-to-drag ratio at equal geometry, and statement 4 has no figure for them. The screening sets its propeller points on the best ratio of statement 6, which costs them ten points of margin against the drag level of a jet. A measured polar would settle it (finding 9).
- **One check of the scale holds.** Statement 7 and the margin of the experts for the E190-E2 place the Embraer 190 at 7.6 % above the new-type level. The screening, with the metric at the best ratio, places it at 8.5 %.
- **The metric and the fuel are two measures.** The metric is taken where the applicant chooses and does not see the cruise speed; the fuel on the scoring mission does. A larger wing improves the first and costs the second at the floor of speed. Criterion `T2`, the north star, is the one that follows what the aircraft burns in service.

These are consequences drawn by the reviewer. They are not quotations.
<!-- end of the passage -->

### Open points

The record keeps its open points in one list, without a part for the authority; it is carried whole.

**Read with R2 (2026-11-24).** The points below are as the record put them on 2026-11-18. A ruling dated on or after that day may have settled or withdrawn some of them: the [record](KNOT-EWTW-CRZ-001.yaml) says what holds.

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_objective-and-premises_2026-11-18.md, lines 83 to 87: open, whole -->
- **The moment of `M5`.** Ruling R1 asks for the objective at the release of the preliminary-design baseline. At 26 %, the screening meets it only with favourable values or with levers that are not in the options as written. Whether the moment stands is for the authority.
- **The approval of the criteria.** The ten criteria of `KNOT-EWTW-CRZ-001` are still `PROPOSED`.
- **A measured polar or a cruise fuel flow of a turboprop of the class**, and the certified metrics in the database of EASA: the two figures that would replace the statistic of statement 6.
- **What the propulsors along the span give back**, in figures: the research of `KNOT-EWTW-PRP-001`.
- **A second reader** for the screening of the configurations and for this record.
<!-- end of the passage -->

## 4. 2026-11-24 — Review record — a reference for cruise, section and wing, and the interval of criterion M5

| | |
|---|---|
| Record | [`KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md`](../evidence/KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md) |
| sha256 of the record | `cf11e18e9e036d4b9a76a441f640e922179979bac10bfa333fc8df4e41bc9557` |
| Its sections | The proposal, reproduced · What the reviewer added · What the second reader corrected · Two measures proposed for the section, not approved · The interval of criterion M5: a method, proposed · Limits · To reproduce |
| Rulings of this KNOT on or after its day | R2 (2026-11-24) |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md, lines 3 to 9: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-CRZ-001` Cruise point |
| Serves | [Ruling R2](../evidence/KNOT-EWTW-CRZ-001_ruling-R2_2026-11-24.md) of 2026-11-24; `KNOT-EWTW-FUS-001`, `KNOT-EWTW-WNG-001`, `KNOT-EWTW-AER-001`, `KNOT-EWTW-GEN-001` |
| Produced by | Claude, 2026-11-24 |
| Read by | A second reader re-ran the figures of this record with the same tool and obtained the same values. The method has no independent check: both readers use [`tools/configuration_screen.py`](../../../../../../../../tools/configuration_screen.py) |
| Status | Figures of first order, added to the [screening of the configurations](../evidence/CFG-EWTW-AER-001/README.md) 0.2.0 and not part of its tables. The method of the interval is proposed and not ratified |
<!-- end of the passage -->

## Analyses, calculations and deposited inputs

Folders and files of the evidence store that name this KNOT in their title, in their header or in their own name.

| Folder or file | What it says it is |
|---|---|
| [`CRP-EWTW-CRZ-001`](../evidence/CRP-EWTW-CRZ-001/README.md) | Screening of the candidate cruise points |
| [`FIG-EWTW-CRZ-001`](../evidence/FIG-EWTW-CRZ-001/README.md) | Figures of the first budget of criterion `M5` and of its research |
