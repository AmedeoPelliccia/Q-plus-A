# Research record — drag of a propeller aircraft at Mach 0.6, and the braced or folding wing of 40 m

| | |
|---|---|
| KNOT | `KNOT-EWTW-AER-001` Drag polar of the configuration, and `KNOT-EWTW-WNG-001` Wing planform: span, aspect ratio and area |
| Serves | `KNU-EWTW-AER-001-01` and `KNU-EWTW-WNG-001-01`, and three lines of the first budget of criterion `M5` in the [review record of 2026-11-24](KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md): the drag reduction of 2037, the drag of a propeller aircraft and the relief of a brace on the wing mass |
| Produced by | One research report of 2026-12-01, version 1.0, on the brief of issue 77, relayed by the author. Its producer was not named to the reviewer. Deposited byte for byte in [`RIN-EWTW-AER-001`](RIN-EWTW-AER-001/README.md); it holds the links to the sources |
| Reviewed by | Claude, 2026-12-01. The reviewer did not produce the report |
| Accepted | Twenty-seven statements: six read by two readers and one in part, three recomputed by the reviewer, seventeen as reported. Eight findings of absence; five items not accepted. Proposed, not ratified |
| Figures | The arithmetic of the report is recomputed in `check_research_77_79.py` and the effects on the margin in `screen_sensitivity_77_79.py`, both deposited in [`RIN-EWTW-PRP-001`](RIN-EWTW-PRP-001/README.md). Drawn in [`FIG-EWTW-CRZ-001`](FIG-EWTW-CRZ-001/README.md): F1 for the three lines of this record, F5 for the fold |

This record keeps what the review accepted from the report. It is a reading of public sources, written in our own words. It recommends no option, and it states no conformity of the eWTW with any rule.

**Safety first.** Nothing here sizes a structure or clears a wing for flutter. The ground and flight cases of a folding tip, its locks and its indication stay with `KNOT-EWTW-WNG-001` and with the certification basis, `KNOT-EWTW-CRT-001`.

**Who read what.** *Two readers* means that the report and the reviewer each read the place cited. *As reported* means the reviewer did not read it: these statements have no class, and no figure of this record rests on them alone. On 2026-12-01 four sources could not be read by the reviewer: the ICAO environmental report of 2019 failed at its site, the paper of the Do 228 glove has no machine-readable text, and the pages of EASA and of one airport need an approval the reviewer did not have.

---

## Accepted content

### Drag of turboprops in service

| # | Statement | Source | Read |
|---|---|---|---|
| 1 | A published redesign of the ATR 72 by a sizing method gives a maximum lift-to-drag ratio of 15.74, a cruise lift-to-drag ratio of 12.49 at a lift coefficient of 0.503, and a propeller efficiency of 0.86 read off a chart. The cruise Mach number, 0.41, is an input. The maximum ratio is estimated from the aspect ratio and the wetted area with a factor taken from turboprops, 11.22: it is a statistic, not a calculation of the drag. The redesign meets the masses, the wing area, the span and the take-off power of the type within 0.6 % | Scholz and Niță, *Preliminary Sizing of Large Propeller Driven Aeroplanes*, 2008, section 3.6.3 and table 2 | Two readers |
| 2 | A second published model of the ATR 72-600, built in a design tool of a university, gives a clean zero-lift drag coefficient of 0.0255, an Oswald factor of 0.973, a span of 26.6 m on 59.57 m², and a cruise lift-to-drag ratio of 18.8 at Mach 0.45 and 8,000 m. Its own pie of zero-lift drag sums to 0.0224, not 0.0255; the nacelles are 0.0044 of it | Schouten, MSc thesis, TU Delft, April 2018, appendix C | As reported |
| 3 | The maker of the Saab 2000 publishes 370 kt and the maker of the Dash 8-400 360 kt, as speeds. Neither gives the power, the atmosphere or a polar | Saab, product page; De Havilland Canada, special-mission page. The specification sheet of the Dash 8 that carries a mark was excluded by the report | As reported |

### Drag rise of a straight wing at Mach 0.60 to 0.65

| # | Statement | Source | Read |
|---|---|---|---|
| 4 | A NACA 23015 section, 15 % thick, at 2° and a Reynolds number of about 2 million, had local sonic flow from Mach 0.59 and its drag diverged at Mach 0.65, by the criterion of a slope of 0.1 | Nitzberg and Crandall, NACA TN 1813, 1949 | As reported |
| 5 | A NASA SC(2)-0714 section, 14 % thick, diverged at Mach 0.726 after correction for the side walls, at a normal-force coefficient of 0.70 and a Reynolds number of 40 million, in a cryogenic tunnel | Jenkins, NASA TP-2890, 1989 | As reported |
| 6 | A laminar section, SHM-1, had a profile drag coefficient of 0.0051 in flight at Mach 0.66, a section lift of 0.26 and a Reynolds number of 13.2 million. In the tunnel its drag diverged above Mach 0.718 at a section lift of 0.30 and above 0.707 at 0.40 | Fujino, Yoshizaki and Kawamura, Journal of Aircraft 40(4), 2003 | As reported |

### Braced wings

| # | Statement | Source | Read |
|---|---|---|---|
| 7 | A study of an 80-seat turboprop, which the report places in the HERWINGT project of Clean Aviation, compares cantilever and strut-braced wings of 73.3 m², stretched from a span of 29.65 m at aspect ratio 12 to about 35 m at 17. In its table 2 the cantilever wing of aspect ratio 17 weighs 1,821 kg. The braced wing lists 828 kg of wing box and 615 kg of strut, which add to 1,443 kg, and prints 1,211 kg as their total: the table does not add up by 232 kg. The relief is 20.8 % on the sum and 33.5 % on the printed total | Toffol and Ricci, *Aeroelastic design and optimization of strut-braced high aspect ratio wings*, Materials Research Proceedings 37, 2023, table 2 | Two readers |
| 8 | The same study refines the braced wing only: 1,108 kg of wing and 383 kg of strut, 1,491 kg. No cantilever wing is refined beside it, and no pair cleared for flutter is published | The same, case ID1 | Two readers |
| 9 | A low-fidelity study of an ATR-like aircraft, with the span held at 36 m or less, finds an aspect ratio of 17.64 and a strut at 0.543 of the span. Its wing is about 45 % lighter than a cantilever wing of the same aspect ratio and about 24 % lighter than the reference wing of aspect ratio 12; the root bending moment falls by about 60 %. Its checks are static and buckling at +2.5 and −1 g. It has no flutter or dynamic load: the authors list them as future work | Sy, Sapre, Benard, Morlier and Le Lamer, Engineering Proceedings 133(1), 126, 2026, section 3.1.3 | Two readers |
| 10 | In the NASA and Boeing study of a truss-braced wing for Mach 0.75, the main strut is about 10 % of the drag of the aircraft and the interference of wing and strut about 1 % | Droney and others, NASA/CR-20205005698, 2020, abstract | Two readers |
| 11 | In the same study, sizing for flutter adds 501.7 lb, 6.19 % of the structure sized for strength and buckling. The wing has an aspect ratio of about 19.6 and a span of about 51.8 m | The same, table 3.5 and wing geometry | As reported |

### Folding tips

| # | Statement | Source | Read |
|---|---|---|---|
| 12 | A fitted method gives the added mass of a fold, as a share of the wing mass, as 0.659 times one minus the fold station over the half-span. It sums a reinforcing insert, about 57 %, the folding mechanism, about 33 %, and the locking pins with their actuation, about 10 %. The data are of carrier-based aircraft: three points at 0.32, 0.48 and 0.64 of the half-span. The author writes that the fit holds between them, that the data are of fighters, that passenger aircraft with lower load factors may need less, that no airliner data were available, and that the plot leaves open whether the figure is for one side or both | Scholz, *Mass Estimation of Folding Wings*, Society of Allied Weight Engineers, 22 May 2024, pages 17 to 25 | Two readers |
| 13 | A sizing of a truss-braced regional jet gives about 510 kg for the fold at a span of 40 m and 40 t of take-off mass, and about 260 to 510 kg from 20 to 40 t, read off a plot | Hosseini, Ovesy and Vaziry-Zanjany, EUCASS 2023, figure 12 | As reported |
| 14 | Spans of 24 m up to but not including 36 m are code letter C, and of 36 m up to 52 m code letter D. The clearance of a stand to adjacent objects is 4.5 m for C and 7.5 m for D | EASA, easy-access rules for aerodromes, March 2026, CS ADR-DSN.A.005 and E.365 | As reported. The code letters agree with statement 4 of the [record of 2026-11-17](KNOT-EWTW-WNG-001_wings-and-span-limits_2026-11-17.md) |
| 15 | The special conditions of the FAA for the folding tips of the 777-8 and 777-9 ask for an alert to the crew and a means against take-off with the tips not set, for freeplay and wear in the flutter work, for a ground gust of 65 kt and taxi loads, for asymmetric folding on the rollout, and for protection against unlocking in flight | FAA, special conditions 25-726-SC, Federal Register of 18 May 2018 | As reported |
| 16 | One airport charges £41.45 for code C and £97.59 for code D for each hour on a stand, 2026 to 2027. The parking charge of the Spanish airports is by take-off mass and time, not by span. One apron of Lyon-Bron has a stand for spans to 36 m and another to 32 m | East Midlands Airport, schedule of charges 2026–27; AIP España, GEN 4.1; AIP France, Lyon-Bron | As reported |

### The forecasts of ICAO

| # | Statement | Source | Read |
|---|---|---|---|
| 17 | The independent experts of ICAO report, for the single-aisle and twin-aisle classes, a reduction of the total drag of 3 to 4 % by 2027 and of 8 to 10 % by 2037, and 7 % more for a single aisle with a new airframe. The report read attributes the 8 to 10 % to the industry association ICCAIA. No turboprop of 100 seats is in the reference set | Cumpsty, Mavris and Kirby, ICAO Environmental Report 2019 | The figures and the classes: two readers, through statement 4 of the [record of 2026-11-18](KNOT-EWTW-AER-001_icao-technology-goals_2026-11-18.md). The attribution to ICCAIA: as reported |
| 18 | An earlier industry table gives separate improvements of lift over drag, each with its own maturity: riblets 1 to 2 %, natural laminar flow 5 to 10 %, hybrid laminar flow 5 to 10 % or more, excrescences 1 %, variable camber 2 % | ICCAIA, ICAO Environmental Report 2010, chapter 2 | As reported |
| 19 | A simulation of a regional wing and body at Mach 0.50 and a Reynolds number of 30 million finds at most 9 % less drag with riblets, 12 % with natural laminar flow and 20 % with both | Catalano, de Rosa, Mele, Tognaccini and Moens, Journal of Aircraft 57(1), 2020 | As reported |

### Laminar flow in flight, clean and behind a propeller

| # | Statement | Source | Read |
|---|---|---|---|
| 20 | A glove of the SHM-1 section on a jet T-33 kept laminar flow to about 0.42 to 0.45 of the chord on the upper surface, at Mach 0.62 to 0.64, section lift 0.23 to 0.35 and Reynolds numbers of 11.5 to 16.7 million. No propeller was present | Fujino and others, 2003, figures 8 and 9 | As reported |
| 21 | A glove of 3.5 m on a Do 228, designed for Mach 0.35, a Reynolds number of 13 million and a lift coefficient of 0.36, was laminar to about 0.55 of the chord outside the slipstream. Inside it, at 0.67 of the propeller radius, flow alternated between laminar and turbulent, and the authors keep 30 % of the clean laminar saving on the upper side and 32 % on the lower | Wohlrath and others, Dornier and DLR, ICAS-94-5.4.1, 1994 | As reported. The paper read by the reviewer has no machine-readable text |

### Arithmetic at the working reference

| # | Statement | Source | Read |
|---|---|---|---|
| 22 | At 9,448.8 m and 185.2 m/s in the standard atmosphere, the density is 0.44165 kg/m³ and the dynamic pressure 7.574 kPa. One aircraft drag count on 94.1 m² is 71.3 N, or 13.2 kW of useful power; with a propeller at 0.85, a chain at 0.90 and a generator at 0.97 it is 15.5 kW at the propeller shaft and 17.8 kW at the turbine shaft | The report; recomputed by the reviewer | Recomputed |
| 23 | With the method of statement 12, a fold at 17.9 m from the centreline of a 40 m wing adds 6.92 % of the wing mass; at folded spans of 35.0 to 35.9 m, 8.24 to 6.75 % | The report; recomputed by the reviewer | Recomputed. The fold station is 0.895 of the half-span, outside the range the method was fitted on: see *Not accepted* |
| 24 | In the model of statement 2, the induced-drag factor is 0.02754 and the maximum lift-to-drag ratio of a two-term polar is 18.87 | The report; recomputed by the reviewer | Recomputed |

### Further statements as reported

| # | Statement | Source |
|---|---|---|
| 25 | A medium-speed section family, by calculation, has a drag rise at about Mach 0.76 at 13 % thickness and 0.72 at 17 % | McGhee and Beasley, NASA TP-1786, 1980 |
| 26 | Riblet film began passenger service on a 777-300ER in October 2022, with a calculated saving; the BLADE laminar wing flew on an A340 to 2019; the variable-camber wing of the F-111 has flight pressures | Lufthansa Technik and BASF, 2022; Clean Aviation, BLADE; NASA, AIAA 88-2555 |
| 27 | The long-term assessment of ICAO of 2022 has a turboprop reference, the Dash 8-400; at medium progress its energy intensity is 88.0 % of 2018 in 2030 and 82.2 % in 2040 | Mavris and Bailey, ICAO Environmental Report 2022. The same values are statement 7 of the [record of 2026-11-18](KNOT-EWTW-AER-001_icao-technology-goals_2026-11-18.md), read there |

### Findings of absence

These say that the search found nothing. They are findings of the search, not properties of the world.

| # | Not found |
|---|---|
| 28 | A clean cruise polar of a turboprop in service, from its maker or from flight test, with the propeller thrust defined |
| 29 | The drag of nacelles, of the wing in the slipstream or of gear fairings, measured on a turboprop of the class |
| 30 | A whole-wing drag rise measured for a straight wing at Mach 0.60 to 0.65 with propellers |
| 31 | A measured drag of a strut and its junctions for a propeller wing at Mach 0.6, and a pair of braced and cantilever wings of the same span cleared for flutter |
| 32 | A weighed fold on a transport other than the 777X, and any public mass of that one |
| 33 | A split of the drag reduction of 2037 by technology, or any figure of it, for regional aircraft or turboprops |
| 34 | Transition maps through the slipstream of a propeller at Mach 0.6 and a section lift near that of the eWTW |
| 35 | A count of the airports and stands of regional networks that a span above 36 m excludes |

---

## Classes proposed

These are proposals. No figure read is of class `A`.

| Evidence | Class | Why |
|---|---|---|
| Statement 1, the comparator of 15.74 | C | A statistic of turboprops inside a sizing method, as the configuration already says |
| Statement 2, the second model of the ATR | None | As reported |
| Statements 7 and 9, the relief of a brace | C | Sized studies. Statement 7 is inconsistent in its own table; statement 9 has no flutter |
| Statement 10, strut and interference as shares of drag | C | Computed for a jet at Mach 0.75; not an increment of brace on minus brace off |
| Statement 12, the fold | C for the method between 0.32 and 0.64 of the half-span; D at the eWTW station | Outside its data the method is an extrapolation |
| Statement 17, the drag reduction of 2037 | D | A forecast for larger classes |
| Statement 22, the drag count | C | Arithmetic on the working reference |

## What follows for the eWTW

Figures in this section that are not in a statement above are arithmetic of the reviewer, with the tool of the screening at the working reference and the baskets of 2037 (`screen_sensitivity_77_79.py`). These are consequences drawn by the reviewer, not quotations, and they choose no option. Each changes one input of the same aircraft; none is a joint margin.

- **The line *Drag, basket of 2037* stays in class D, and its scope is now read twice.** The 8 to 10 % are for single-aisle and twin-aisle aircraft, and no turboprop of 100 seats is in the set (statement 17). The 9 % of the screening is their middle. Who gives the range, the experts or the industry, is not settled: the article could not be read again.
- **The comparator of the line *Drag of a propeller aircraft* is a statistic, and a second published model of the same type disagrees with it.** The 15.74 is estimated from the wetted aspect ratio (statement 1). The model of statement 2 gives the ATR 18.8. Set on 18.8, the method would ask 0.94 times its own zero-lift drag in place of 1.26, and the margin would move by −13.7 points; with no excess carried, by −11.3. The stress of the first budget, a quarter more of the excess, moves it by +2.8. Two published models of one type are further apart than the stress. Neither is a measurement, and the second is as reported. The class stays C; what the line needs is a measured polar (finding 28).
- **The relief of a brace has published values on both sides of 23 %, and none cleared for flutter.** 20.8 % on the sum of the table of statement 7 and 33.5 % on its printed total, and 18 % if its refined braced wing is set against its unrefined cantilever (statement 8); 24 % against a wing of aspect ratio 12 and 45 % against a cantilever of the same aspect ratio (statement 9). The jet of statement 10 pays 6.19 % of a structure for flutter, as reported. The line stays in class C, with the comparator named.
- **The strut is not free in drag.** On a jet at Mach 0.75 it is about a tenth of the drag of the aircraft, and its junction about 1 % (statement 10). Whether the screening counts a share of that size has to be checked on its wetted areas before the brace is given a net gain.
- **Mach 0.614 lies between local sonic flow and drag divergence on a 15 % section of 1949** (statement 4), and below divergence on the later sections of statements 5 and 6. The screening pays no wave drag below Mach 0.70. These are section results, as reported, and none is of a whole wing with propellers (finding 30).
- **One drag count costs 17.8 kW at the turbine shafts in cruise** (statement 22): the common currency in which a strut, a cooling inlet or a fairing can be booked once.
- **A fold of the eWTW sits outside the data of the one public mass method.** At 0.895 of the half-span it is beyond the last point of the fit, 0.64. The 6.92 % is an extrapolation; the 510 kg of statement 13 is as reported. The certification precedent of statement 15 adds functions, locks and indications that a mass ratio does not carry.
- **Span above 36 m is a cost of access, not only of charges.** One tariff charges by span and another by mass (statement 16); no count of excluded stands exists (finding 35).

## Not accepted

| Content | Reason |
|---|---|
| That the authors of statement 1 *calculated the aerodynamics* | The maximum ratio is a statistic of turboprops, as statement 1 says. The configuration already describes it so |
| A fold increment of 6.92 % as a method result for the eWTW | The method is fitted between 0.32 and 0.64 of the half-span and its author warns against extrapolation; the eWTW station is 0.895. Kept as arithmetic, statement 23, class D |
| That the fit of statement 12 is for one wing side | The source leaves it open |
| The attribution of the 8 to 10 % to ICCAIA, as a reading of the reviewer | The article could not be read again on 2026-12-01. The record of 2026-11-18 holds the figures without it |
| Class B for the speeds of statement 3 as evidence of drag | A speed without power, atmosphere and thrust is not a drag datum, as the report itself says |

## Open

Research can still give:

- the article of the experts of ICAO of 2019, read again, for who gives the 8 to 10 %;
- the paper of the Do 228 glove in a readable copy, for statement 21;
- the second model of the ATR, statement 2, read at the source;
- the corrected table of the study of statement 7, from its authors, and whether it belongs to the project of Clean Aviation;
- a measured polar of a turboprop of the class, power on and power off.

The rest is work of the programme: whether the screening counts the drag of the strut at the size of statement 10; which comparator the line of the propeller aircraft carries, and with which stress; whether a fold enters as a scenario before the wing is chosen.
