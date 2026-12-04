# Research record — the propeller at Mach 0.61 and 31,000 ft, megawatt motors, and noise

| | |
|---|---|
| KNOT | `KNOT-EWTW-PRP-001` Propulsion chain |
| Serves | `KNU-EWTW-PRP-001-02` and `KNU-EWTW-PRP-001-03`, and the line *Propeller efficiency at Mach 0.61* of the first budget of criterion `M5` in the [review record of 2026-11-24](KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md). It gives `KNOT-EWTW-CRT-001` one input, on noise |
| Produced by | One research report of 2026-12-01, version 1.0, on the brief of issue 78, relayed by the author. Its producer was not named to the reviewer. Deposited byte for byte in [`RIN-EWTW-PRP-001`](RIN-EWTW-PRP-001/README.md); it holds the links to the sources |
| Reviewed by | Claude, 2026-12-01. The reviewer did not produce the report |
| Accepted | Twenty-six statements: two read by two readers and three in part, five recomputed by the reviewer, sixteen as reported. Six findings of absence; four items not accepted. Proposed, not ratified |
| Figures | The arithmetic of the report is recomputed in `check_research_77_79.py` and the effects on the margin in `screen_sensitivity_77_79.py`, both in `RIN-EWTW-PRP-001`. Drawn in [`FIG-EWTW-CRZ-001`](FIG-EWTW-CRZ-001/README.md): F1 for the propeller line |

This record keeps what the review accepted from the report. It is a reading of public sources, written in our own words. It recommends no option, and it states no conformity of the eWTW with any rule.

**Safety first.** Nothing here sizes a propeller, a motor or its cooling. Blade loss, the failure of a motor and the noise requirements of the certification basis stay with `KNU-EWTW-PRP-001-04` and with `KNOT-EWTW-CRT-001`.

**Who read what.** *Two readers* means that the report and the reviewer each read the place cited. *In part* says which part the reviewer read. *As reported* means the reviewer did not read it: these statements have no class, and no figure of this record rests on them alone. The NASA tunnel report of the SR-7A was not read by the reviewer; its rows are the report's readings of plotted curves. A docket of the NTSB that the report cites was not read.

---

## Accepted content

### Propellers in service and their efficiency

| # | Statement | Source | Read |
|---|---|---|---|
| 1 | On the routes of one operator the Saab 2000 cruised typically at Mach 0.62 and at 28,000 to 31,000 ft. The account gives no efficiency and no scatter | Humphreys, Totland and Horstmann, ECCOMAS 2000, section 4.2 | As reported |
| 2 | The maker of the Saab 2000 gives 370 kt of maximum cruise speed, 31,000 ft of maximum operating altitude and 4,152 shp of take-off power for each engine, as three separate figures. The type has two six-blade variable-pitch propellers | Saab, product page; NTSB, powerplants factual report of DCA20MA002, 2020 | As reported |
| 3 | A NASA report plots the installed efficiency of the propeller of the Lockheed Electra near 0.80 at Mach 0.60, between about 0.79 and 0.82. The figure counts the drag of the nacelle and gives no altitude, power or advance ratio | Stefko, Rose and Podboy, NASA TM-89917, 1987, figure 1 | As reported |

### A propeller designed for the point

| # | Statement | Source | Read |
|---|---|---|---|
| 4 | A DLR study with one set of measures for open and ducted propulsors designs a propeller, PROP-ADAPT, for a cruise Mach number of 0.62, and a high-speed propeller for 0.8. The paper states flight level 350 for the ambient state of the relation of power coefficient and pressure ratio in its section 4.2, and gives 23,843 Pa and 228.81 K at Mach 0.6 for its figure 12(a). Its table 1 of design data gives no altitude | Schnell and Mennicken, *Unified Assessment of Open and Ducted Propulsors*, Aerospace 11(12), 1002, 2024, sections 3.1 and 4.2 | In part. The reviewer read the text; table 1 is an image and was not read |
| 5 | For PROP-ADAPT table 1 gives an overall efficiency of 0.83, a rotational tip speed of 213 m/s, an advance ratio of 2.79, a power coefficient of 0.78 and a pressure ratio of 1.02, with no uncertainty. A correction of 2025 concerns figure 9 | The same, table 1; correction in Aerospace 12(9), 801 | As reported |
| 6 | A NASA contractor study of 1975 designs a four-blade propeller of 3.38 m and activity factor 220 for 2.528 MW from the charts of its maker, for Mach 0.65 at 6,706 m, and reports more than 0.80 between 3,353 and 7,620 m | NASA CR-137820, 1975, pages 24 and 25 | As reported |

### What high-speed propeller tests measured

| # | Statement | Source | Read |
|---|---|---|---|
| 7 | A scale model of the SR-7A, 0.6223 m and eight swept blades, was tested in a tunnel with a rotating balance; spinner and nacelle forces were taken out to give the net thrust of the blades. At nearly the same pitch and advance ratio near 3.0, the net efficiency read off the curves is about 0.81 at Mach 0.60 and at 0.70. At a higher loading, 320 kW/m² of power over the square of the diameter and 228.6 m/s of tip speed, it is about 0.71 at Mach 0.60 and 0.745 at 0.70. At the design point, Mach 0.80, it is 0.793 | Stefko, Rose and Podboy, NASA TM-89917, 1987, figures 11, 12, 17 and 24 and table I | As reported, with a reading tolerance of about 0.01 in efficiency |
| 8 | The full-scale SR-7, of 2.74 m, flew on a Gulfstream II in twenty combinations of altitude and speed to 40,000 ft and Mach 0.85. The flight programme measured blade stresses and noise; efficiency was left to the tunnel | Little and others, NASA CR-185138 and CR-182278, 1989 | As reported |
| 9 | The SR-7 is not in production. The six-blade propellers of the Saab 2000 and of the ATR family are. The open fan of CFM is a demonstrator, and the SV-27 contra-rotating propfan flew on the An-70, a military transport | ATR; CFM International, 18 July 2026; Antonov, 2019 | As reported |

### Electric drives of 1 to 2.5 MW

| # | Statement | Source | Read |
|---|---|---|---|
| 10 | A motor of 1 MW reached its rated power on a ground rig in 2023, and an integrated hybrid propulsion system with batteries ran at full power on the ground in 2025. Neither release gives a mass, a speed, an efficiency or an altitude | RTX, 19 June 2023 and 16 June 2025 | As reported |
| 11 | A machine of 1 MW of a university was run as a generator at partial speed in 2021 and was damaged before full power and speed; NASA quotes 15 kW/kg and more than 96 % for it | NASA, 11 August 2021 | Two readers, through statement 32 of the [record of 2026-11-26](KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md) |
| 12 | A maker rates its motor at 2.0 MW peak at 800 V and 2.5 MW peak at 1,200 V, up to 16 kW/kg and 96 %, at 7,500 rpm and 2,550 N·m, with a gearbox; it reports a run under its own inverter and a chamber test at 800 V and 40,000 ft. No map and no continuous rating at altitude are published | Wright Electric, WM2500 product page and two reports of 2025 | As reported |
| 13 | Megawatt-class motor-generators with their converters ran at conditions up to 45,000 ft in a NASA chamber. No power and no voltage are given as numbers | NASA and GE, July 2022 | Two readers, through statement 33 of the record of 2026-11-26 |
| 14 | An integrated drive of 1 MW of a university reached 12,500 rpm with no load; full-load testing is future work in a thesis of May 2026 | MIT, Constant, thesis, May 2026, abstract | As reported |

### Propellers ahead of a wing, and their number

| # | Statement | Source | Read |
|---|---|---|---|
| 15 | Propellers at the tips of a small wing, against the same propellers inboard at equal lift and thrust, gave 5 to 15 % less drag, 15 to 40 counts, at a lift coefficient of 0.5 and thrust coefficients of 0.09 to 0.13, at 40 m/s and a Reynolds number of about 650,000. At a higher thrust the lift-curve slope rose by 14 % inboard and 10 % at the tip, each against its own blades-off case. The two models have aspect ratios of 6.1 and 6.2 | Sinnige, van Arnhem, Stokkermans, Eitelberg and Veldhuis, Journal of Aircraft 56(1), 2019 | In part: the first sentence is statement 3 of the [record of 2026-11-18](KNOT-EWTW-WNG-001_wings-in-service-and-propellers_2026-11-18.md); the rest as reported |
| 16 | A thesis compares 2 to 10 propellers from the tips at a fixed total disc area on a derivative of a 19-seat turboprop, by flow computation with actuator discs: two at the tips are best for that geometry. It sizes propeller mass by a statistical relation of diameter, power and blade count | Zumegen, RWTH Aachen, 2025, sections 4.8.1 and 6.2.1 | As reported |
| 17 | In a DLR illustration two propellers match the efficiency of about sixteen smaller ones, and about twenty-four are needed to match their mass, with that blade sizing | Hepperle, DLR, 2016 | As reported |

### Noise

| # | Statement | Source | Read |
|---|---|---|---|
| 18 | In two Q400s with active noise and vibration suppression, the median cabin level in cruise was 83.2, 82.7 and 82.5 dBA front, middle and rear, and 80.9 dBA over all phases and seats, in May 2003 | NIOSH, HETA 2002-0354-2931, 2004, table 1 | As reported |
| 19 | The noise data sheet of the DHC-8-402 with PW150A engines and six-blade propellers gives 84.0 lateral, 78.3 flyover and 94.8 EPNdB approach at 29,257 kg, ICAO Chapter 4; with a lower propeller speed on approach, 850 rpm, 93.1 EPNdB | UK CAA, type-certificate data sheet for noise UK.TC.A.00066, issue 2, 31 March 2026, records B1059 and B1060 | As reported |
| 20 | On 27 March 2026 the Council of ICAO adopted a stricter noise standard for new subsonic type designs from 2029, six decibels stricter for large aircraft and two for smaller ones, with stricter carbon dioxide standards. The page gives 3 August 2026 as the effective date and 1 January 2027 as the date of global application. It names no chapter of Annex 16 and no mass limit for the noise change | ICAO, *New aircraft will face stricter environmental standards*, 27 March 2026 | Two readers. The report names the new chapter as Chapter 16: as reported |
| 21 | Stage 5 of 14 CFR Part 36 takes in Chapter 14 of Annex 16 Volume I; Regulation (EU) 2025/870 amends the basic regulation of the Union to refer to Amendment 14 of that volume | US Code of Federal Regulations, 2025; Official Journal of the EU, 2025 | As reported |

### Arithmetic at the working reference

| # | Statement | Source | Read |
|---|---|---|---|
| 22 | A propeller of 4.00 m at 1,000 rpm and 185.2 m/s has an advance ratio of 2.778 at every altitude, and a helical tip Mach number of 0.903, 0.926 and 0.943 at 25,000, 31,000 and 35,000 ft. At a fixed shaft power its power coefficient rises by 44.6 % from 25,000 to 35,000 ft: 0.769 to 1.111 at 2 MW. This does not predict the efficiency | The report; recomputed by the reviewer | Recomputed |
| 23 | Keeping the advance ratio and power coefficient of statement 5 at 31,000 ft gives 4.46 m at 894 rpm for 2 MW and 7.04 m at 565 rpm for 5 MW, both about 128 kW/m² of shaft power on the disc and a helical tip Mach number of 0.924 | The report; recomputed by the reviewer | Recomputed, on values as reported |
| 24 | Expressed at 35,000 ft, the rows of statement 7 load the disc with about 109 and 171 kW/m² of shaft power at efficiency 0.81, and about 407 kW/m² at 0.71 and 0.745 | The report; recomputed by the reviewer | Recomputed, on readings as reported |
| 25 | At fixed thrust and speed, 0.80 in place of 0.85 asks 1.0625 times the shaft power. The 5.0 points of the budget are the output of the mission and sizing model, on another measure | The report; recomputed by the reviewer | Recomputed |
| 26 | For two, four or six identical propellers of the same total disc area, the diameters are 1, 0.707 and 0.577 times that of the twin | The report; recomputed by the reviewer | Recomputed |

### Findings of absence

| # | Not found |
|---|---|
| 27 | An installed cruise efficiency of a propeller in service with thrust, torque, rotational speed, altitude and true airspeed taken together, between 25,000 and 35,000 ft |
| 28 | An off-design map of one blade set from 25,000 to 35,000 ft at constant true airspeed |
| 29 | For a motor of 1 to 2.5 MW with its inverter: direct-current input, shaft output, mass as weighed and coolant duty measured together at a cruise point |
| 30 | A measured comparison of two, four and six propulsors at equal thrust, aspect ratio near 17 and Mach 0.61 |
| 31 | A cabin spectrum or a comfort criterion that transfers to a propeller of the eWTW |
| 32 | A measurement comparing a propeller and a ducted fan at one Mach number. It is finding 7 of the [record of the cruise point](KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md), again |

---

## Classes proposed

These are proposals. No figure read is of class `A`.

| Evidence | Class | Why |
|---|---|---|
| Statement 7, the tunnel rows | B, if read at the source | Published tests of similar hardware at another scale. The transfer to the eWTW is not documented |
| Statement 5, the design of the point | C | A calculation, with no uncertainty |
| Statement 3, the Electra band | C | A historical estimate with no conditions |
| Statements 10 to 14 | B for the runs; D for the ratings | Runs with no figures attached, and ratings of makers |
| Statement 15 | B | Measured at small scale; the transfer is open |
| Statement 20 | A regulatory fact, outside the classes | An act of the Council of ICAO |
| The value of the budget, 0.85 | C, as the first budget proposed | No evidence read moves it into another class |

## What follows for the eWTW

Figures in this section that are not in a statement above are arithmetic of the reviewer, with the tool of the screening at the working reference and the baskets of 2037 (`screen_sensitivity_77_79.py`). These are consequences drawn by the reviewer, not quotations, and they choose no option. Each changes one input of the same aircraft; none is a joint margin.

- **No comparator read at Mach 0.6 or above reaches 0.85.** The design of the point gives 0.83 uninstalled (statement 5), the Electra about 0.80 installed (statement 3), the SR-7A about 0.81 at moderate loading and 0.71 to 0.745 at high loading (statement 7). The 0.86 of the ATR redesign is at Mach 0.41 ([record of 2026-12-01 on drag](KNOT-EWTW-AER-001_propeller-aircraft-drag-and-braced-wings_2026-12-01.md), statement 1). All of these are as reported. If they hold, the stress of the first budget, 0.80, sits inside the comparators and not at their end.
- **On the margin:** 0.83 moves it by +1.9 points, 0.81 by +3.9, 0.80 by +5.0, 0.745 by +11.3 and 0.71 by +15.9. The comparators have different thrust accounting, scale and geometry; these are transfers, class D.
- **Loading decides, and loading is the count and the diameter.** On the same model the efficiency falls by 0.07 to 0.10 when the shaft power on the disc goes from about 110 to 170 kW/m² to about 407 kW/m² (statement 24). Two propellers of 4.46 m at 2 MW are about 128 kW/m² (statement 23). The line cannot be closed before `KNU-EWTW-PRP-001-02` gives the count and the diameter.
- **Altitude moves the loading at fixed geometry.** From 25,000 to 35,000 ft the power coefficient rises by 45 % (statement 22). What that does to the efficiency needs a map of one blade set (finding 28).
- **The altitude of the design of statement 5 is not stated for its table.** Statement 5 of the [record of the cruise point](KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md) says 35,000 ft. The paper states flight level 350 for one relation of its section 4.2, not for table 1. The tip speed and advance ratio of the row, as reported, give 207 m/s at flight level 350 in the standard atmosphere against the 213 m/s printed, and 211.7 m/s at the 228.81 K of its figure 12(a). The row agrees with that ambient temperature within 0.6 %, and with the standard atmosphere at flight level 350 within 2.9 %.
- **No megawatt motor has a measured efficiency at a cruise point with its inverter.** Ratings, runs and a chamber test exist (statements 10 to 14); finding 29 stands.
- **Fewer propellers of the same disc are larger, not more efficient by themselves.** At equal total disc area and power the ideal loading is the same for any count (statement 26). What separates them is blade Reynolds number, tip Mach number, nacelles, slipstream and mass, and no measured comparison exists (finding 30).
- **A stricter noise standard applies to new types from 2029.** The eWTW would be one. The certification basis does not yet carry it; it goes to `KNOT-EWTW-CRT-001` (statement 20). The chapter and the mass limits are still to be read in the text of the Annex.

## Not accepted

| Content | Reason |
|---|---|
| That flight level 350 is explicit for the efficiency comparison of a figure 11 of statement 4 | The text read states it for the relation of section 4.2 and gives an ambient state for figure 12(a). Table 1 gives no altitude |
| *Chapter 16* and *EPNdB* as read on the adoption page of statement 20 | The page names no chapter and speaks of decibels. Both stay as reported until the Annex is read |
| The NTSB docket as read | Not read by the reviewer, by a standing rule of this review. The blade count of statement 2 is as reported |
| A tunnel efficiency distribution pooled across the rows of statement 7 | The rows are different operating points of one model; pooling them discards the effect of loading, as the report itself says |

## Open

Research can still give:

- table 1 of statement 5 and figures 11, 12, 17 and 24 of statement 7, read at the source;
- the text of the new noise chapter of Annex 16 Volume I, with its mass limits and its date of application;
- a measured efficiency of a megawatt motor with its inverter at a stated point;
- the cabin levels of a propeller aircraft cruising at Mach 0.6 or above.

The rest is work of the programme: the count and the diameter of the propulsors, which set the loading; which comparator the propeller line carries, and with which stress; and where the new noise standard enters the criteria.
