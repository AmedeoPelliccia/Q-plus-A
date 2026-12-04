# Research record — installed mass, efficiency and heat rejection of an electrical propulsion chain of 8 to 10 MW

| | |
|---|---|
| KNOT | `KNOT-EWTW-PRP-001` Propulsion chain, with `KNOT-EWTW-SRC-001` Electrical sources and `KNOT-EWTW-MAS-001` Empty mass of the configuration |
| Serves | `KNU-EWTW-PRP-001-03`, `KNU-EWTW-SRC-001-02` and `KNU-EWTW-MAS-001-02`, and the lines *Mass of the propulsion system* and *Efficiency of the electrical chain* of the first budget of criterion `M5` in the [review record of 2026-11-24](KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md). The heat rejection of the chain has no line there |
| Produced by | One research report of 2026-12-01, version 1.0, on the brief of issue 79, relayed by the author. Its producer was not named to the reviewer. Deposited byte for byte in [`RIN-EWTW-PRP-001`](RIN-EWTW-PRP-001/README.md); it holds the links to the sources |
| Reviewed by | Claude, 2026-12-01. The reviewer did not produce the report |
| Accepted | Twenty-eight statements: seven read by two readers and four in part, four recomputed by the reviewer, thirteen as reported. Seven findings of absence; seven items not accepted. Proposed, not ratified |
| Figures | The arithmetic of the report is recomputed in `check_research_77_79.py` and the effects on the margin in `screen_sensitivity_77_79.py`, both in `RIN-EWTW-PRP-001`. Drawn in [`FIG-EWTW-CRZ-001`](FIG-EWTW-CRZ-001/README.md): F1 for the two lines of the chain, F6 for the heat, F7 for the power at its four boundaries |

This record keeps what the review accepted from the report. It is a reading of public sources, written in our own words. It recommends no option, and it states no conformity of the eWTW with any rule.

**Safety first.** Nothing here sizes a protection, a feeder or a cooling loop. Fault clearing, the segregation of feeders and the loss of cooling stay with `KNU-EWTW-PRP-001-04`, with `KNOT-EWTW-SRC-001` and with the certification basis.

**Who read what.** *Two readers* means that the report and the reviewer each read the place cited, now or in an earlier record named in the row. *In part* says which part the reviewer read. *As reported* means the reviewer did not read it: these statements have no class, and no figure of this record rests on them alone. On 2026-12-01 the repository of the University of Nottingham failed at its site, and the pages of NASA, GE Aerospace and Heart Aerospace on the flights of 2026 needed an approval the reviewer did not have.

**Boundaries.** The screening takes 0.97 for the generator, from its shaft to its terminals, and 0.90 for the chain, from the terminals to the propeller shaft ([configuration](CFG-EWTW-AER-001/README.md)). A figure of this record names its boundary; where a source does not, the row says so.

---

## Accepted content

### Components: mass and efficiency

| # | Statement | Source | Read |
|---|---|---|---|
| 1 | A generator of 1 MW ran at 1.02 MVA and continuously at 900 kW in 2022. It weighs 127.0 kg, 131.5 kg with its control unit and 154.2 kg with its rectifier, for 300 or 600 V DC: the rectifier package adds 27.2 kg to the machine and 22.7 kg to the AC package. The maker gives 98 % in AC and 97 % in DC as design values at rated load | Honeywell, release of 2022 and brochure | Two readers, through statement 25 of the [record of 2026-11-26](KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md). The increments recomputed |
| 2 | A generator of 4 MW is designed at 232 kg with 98.3 % predicted; its prototype, with another core steel, weighs 249 kg and ran at half speed and half voltage. Its active rectifier of 4 MW and 3 kV weighs 240 kg; its efficiency at full rating, about 98.5 %, is simulated. On the rig at 1.5 kV the losses at the highest power were about 85 kW against 84.3 kW of the model, and the generator with two converter channels gave 92.5 % at 0.35 MW of circulating power | Golovanov and others, IEEE Transactions on Transportation Electrification, 2021; Trentin and others, IEEE Transactions on Industrial Electronics, 2021 | Two readers for all but the 92.5 % and the 84.3 kW, through statements 26 and 27 of the record of 2026-11-26. The 92.5 % and the 84.3 kW as reported |
| 3 | An inverter of 1 MW at 2.4 kV DC is given about 99 % and 12 kVA/kg in the abstract of a journal paper of 2019. A conference abstract of the same group, of 2019, gives 99.1 % and more than 18 kVA/kg. Neither gives the load or the power factor of the point | Zhang, He and Pan, IEEE Transactions on Industry Applications 55(6), 2019; Zhang and others, IEEE ECCE 2019 | The second: two readers, statement 31 of the record of 2026-11-26. The first: as reported, from an abstract on a third-party host |
| 4 | A direct-drive motor of 144 kg is rated 515 kW continuous and 700 kW peak at 2,300 rpm, on 500 to 850 V DC; it ran at 800 V in a chamber at conditions to 27,500 ft in 2024 | magniX, product listing and release of 26 April 2024; NASA, 18 June 2024 | As reported |
| 5 | A solid-state DC breaker of 11.5 kg with its cold plate carried 1 kA on a 1.2 kV bus and was fault-tested at a pressure equal to 35,000 ft. One breaker conducted at more than 99.5 % and two in series at about 99.4 %, with coolant at 50 °C. A hermetic contactor of 1.02 kg is rated 1 kA continuous at 25 °C and 1 kV DC at most | Pratt & Whitney, Collins Aerospace and RTX for NASA, 80GRC020F0166, 19 December 2024; TE Connectivity, KILOVAC K1K data sheet, 2016 | As reported |
| 6 | A counter-rotating propeller gearbox for 9.69 MW was weighed at about 397 kg on a bench in 1987, with housings that are not flight-weight. By oil calorimetry it gave 99.3 % at its design point and about 98.6 % near half torque and 99.0 % near 65 to 70 % of torque | Allison for NASA, NASA-CR-179625, 1987, table 5.9-I and figure 7.5-1 | As reported |
| 7 | Finished high-voltage cables of one family weigh at most 0.256 to 0.995 kg/m from AWG 8 to 00. Their AC partial-discharge inception falls from 4 kV at sea level to 2 kV at 30,000 ft and 1.5 kV at 40,000 ft: an inception voltage in AC, not a DC rating | TE Connectivity, RayFlite RFHVE data sheet, August 2025 | As reported |
| 8 | A NASA study sizes two circuits of 1.378 MW at 1.0 kV DC, 28.3 m each way, at 247 kg of aluminium conductor in all, at 95 °C with a margin of 30 % on current. Its table of efficiencies gives the cable 99.67 % and 9.1 kW of heat | Felder and others, NASA/TM-20210016661, 2022, tables 6 and 7 | In part: the 99.67 % and the 9.1 kW of table 7 by two readers; the sizing as reported |

### Sized studies against a conventional propulsion system

| # | Statement | Source | Read |
|---|---|---|---|
| 9 | A study of an 86-seat regional jet for 2030, with two turbogenerators at the wing tips and eight electric fans, tabulates for each wing 7,274 lbm of electric propulsion system and 5,450 lbm of engine, 12,724 lbm in all, against 8,800 lbm for its baseline engine of today and 6,300 lbm for a conventional engine of the same year. The ratios are 1.446 and 2.020; with the electrical part doubled, 2.273 | Perullo and others, AIAA, 2020, table 3 | Two readers, through statements 29 and 35 of the record of 2026-11-26. The ratios recomputed |
| 10 | A DLR study of a 72-seat turboprop of the ATR 72 class, with component data of 2017 and a mission of 300 nm, converts each engine to a full turboelectric unit. Table 4 gives 1,632.7 kg for a unit with a DC stage between two power electronics stages and 1,675.0 kg for a direct unit with a gearbox, with increases of 1,151.0 and 1,193.3 kg. The reference unit, 481.7 kg, follows from the two; the paper does not print it. The units hold gas turbine, generator, motor, gearbox, wiring, power electronics and cooling; propellers and nacelles are not listed. The ratios are 3.389 and 3.477 | Gesell, Wolters and Plohr, ICAS 2018, tables 1 to 4 | Two readers. The ratios recomputed |
| 11 | A NASA study of a 154-seat jet with two underwing turbofans and one electric aft fan gives 12,259 lb for the propulsion system, of which 2,108 lb electrical, 169 lb of thermal management and 1,828 lb of aft propulsor, against 12,014 lb for its conventional reference. Installed, with an allowance of 5 % and the aircraft resized, 12,870 lb against 12,620 lb: 1.02. It is a partial turboelectric aircraft: the turbofans still give most of the thrust | Felder and others, NASA/TM-20210016661, 2022, tables 8 and 10 | Two readers |
| 12 | A TU Delft study of a 70-seat aircraft with partial turboelectric and distributed propulsion for 2035 sums turbine, generator, converters, motors and other power distribution to 2,070 and 1,770 kg against 1,140 kg of turbine: 1.82 and 1.55. Propulsors, installation and cooling are not in these sums | De Vries, Hoogreef and Vos, AIAA 2019-1811, table A.5 | As reported |

### Efficiency of the chain

| # | Statement | Source | Read |
|---|---|---|---|
| 13 | The NASA study of statement 11 assumes 96 % for the generators, 99 % for the rectifiers, 99.67 % for the cable, 99 % for the inverter and 96 % for the motor, 90 % from generator shaft to motor shaft. Its heat loads are 116, 27.8, 9.1, 27.5 and 109 kW, 289 kW in all. The fan is driven directly, with no gearbox | Felder and others, 2022, table 7 | Two readers |

### Heat rejection

| # | Statement | Source | Read |
|---|---|---|---|
| 14 | The thermal management of statement 11, 169 lb for 388 hp of heat, is not sized on its own: it applies the ratio of an earlier NASA design, 241 lb for 554 hp, which carries the heat by heat pipes to panels on the skin and has no ram-air radiator | Felder and others, 2022, section 3.1.2.4 | Two readers |
| 15 | A NASA trade study for a 10 MW-class aircraft at Mach 0.8 and 37,000 ft applies liquid-to-air heat-exchanger relations derived from the study of statement 11 to three cases of component efficiency. With a water-glycol coolant: 210, 410 and 864 kg, 23, 46 and 100 lbf of drag and 204 to 894 W of pumping, for 563, 1,141 and 2,453 kW of heat. With a dielectric coolant: 271, 526 and 1,106 kg, 26, 52 and 112 lbf and 1.8 to 7.7 kW of pumping. The paper does not say whether pumps, pipes and coolant are in the mass | Heersema and Jansen, AIAA SciTech 2022, table 4 | Two readers |
| 16 | A study of a 90-seat battery-electric aircraft with eight motors gives 1,282 or 1,130 kg of thermal management, by independent or shared ram ducts, with battery refrigeration. The net drag is 912 to 1,602 N by case. The hot take-off sizes the condenser and the ram-air frontal area; the hot top of climb sizes the evaporator. Sharing the duct adds 143 N at the hot top of climb | Giuffré, de Vries, Wolleswinkel and De Servi, AIAA 2025-3207, tables 2 to 4 | As reported |
| 17 | A study of a 180-seat turboprop with electric wingtip propellers sizes its ram-air cooling at the top of climb and checks it at a hot-day take-off, where fans and pumps may draw up to 60 kW | Kellermann, Lüdemann, Pohl and Hornung, Aerospace 8(1), 3, 2021 | As reported |
| 18 | The study of statement 9 finds 40.736 MJ of heat its coolers cannot reject early in the mission, and proposes an oil buffer of about 1,633 kg, which it leaves out of the aircraft results | Perullo and others, 2020, section II.E | As reported |

### What ran and what flew

| # | Statement | Source | Read |
|---|---|---|---|
| 19 | A hybrid system with a generator designed for 2.5 MW at 3 kV DC generated more than 1 MW on a ground rig in 2021, with its gas turbine | Rolls-Royce, 7 December 2021; Clean Aviation, highlights of 2022 | As reported. It agrees with the [record of 2026-11-15](KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md) |
| 20 | Megawatt-class motor-generators with their converters ran at conditions up to 45,000 ft in a NASA chamber, and a Saab 340B flew above 30,000 ft with a CT7 that carries them and a battery: a parallel hybrid. No electric power, voltage or efficiency at altitude is published. The report adds a ground campaign announced on 2 June 2026, a flight campaign in July with a hybrid run of more than two hours, and an assisted take-off in November | GE Aerospace and NASA, 2022 and 2026 | Two readers for the chamber and the flight above 30,000 ft, through statements 33 and 34 of the record of 2026-11-26. The dates and the duration as reported: see *Not accepted* |
| 21 | A battery-electric aircraft first flew on 12 August 2026 for 27 minutes, to 335 m above ground, with more than 1 MW from its electric propulsion | Heart Aerospace, 13 August 2026 | As reported |
| 22 | A motor of 1 MW ran at rated power on the ground in 2023, and a hybrid propulsion system with batteries ran at full power on the ground in 2025 | RTX, 2023 and 2025 | As reported. Statement 10 of the [record of the propeller](KNOT-EWTW-PRP-001_propeller-at-the-cruise-point_2026-12-01.md) |

### Arithmetic at the working reference

| # | Statement | Source | Read |
|---|---|---|---|
| 23 | At the working reference the screening gives 5.808 MW at the turbine shafts and 5.634 MW at the terminals of the generators. With 0.90 for the chain the propeller shafts receive 5.070 MW; 0.174 MW is lost in the generators and 0.563 MW downstream, 0.738 MW in all. At 0.88: 4.958 MW, 0.676 MW downstream, 0.850 MW in all. The report computes the same balance on 5.6 MW, the figure of the brief, which was the power at the terminals, rounded: 4.889 MW delivered and 0.711 MW of losses | Screening of the configurations, `TGF-EWTW-GEN-001` 0.1.1; the report | Recomputed |
| 24 | The 8 to 10 MW of the brief name no boundary. At 0.90 the loss downstream of the terminals is 0.776 to 0.970 MW if they are on the turbine shafts, 0.80 to 1.00 MW at the terminals and 0.889 to 1.111 MW if delivered | The report; recomputed by the reviewer | Recomputed |
| 25 | 8 to 10 MW of DC power is 8 to 10 kA at 1 kV and 2.67 to 3.33 kA at 3 kV, summed over all paths | The report; recomputed by the reviewer | Recomputed |
| 26 | 0.543 MW taken by one air stream with a rise of 20 K is about 27.0 kg/s of air | The report; recomputed by the reviewer | Recomputed |

### Further statements as reported

| # | Statement | Source |
|---|---|---|
| 27 | A study of MIT compares a GE inverter at 15 kW/kg, without structure, coolant and heat exchanger, and 99.1 % | Qasim and others, AIAA Aviation 2023, table 1 |
| 28 | A method models cable mass as conductor, insulation and sheath separately | Aretskin-Hariton and others, AIAA Aviation 2021 |

### Findings of absence

| # | Not found |
|---|---|
| 29 | An installed mass of a complete turboelectric chain of 8 to 10 MW, from generator shaft to propeller shaft, weighed or itemised on one boundary |
| 30 | A measured efficiency of such a chain, or of any megawatt chain from generator shaft to propeller shaft, at cruise power and altitude, or a part-load map |
| 31 | A measured mass, net drag and auxiliary power of the cooling of such a chain at the flight conditions of the eWTW |
| 32 | A harness ledger of a flown airframe at these voltages: cables, shields, connectors, supports, protection and cooling |
| 33 | One DC voltage limit for 25,000 to 35,000 ft. The sources give limits of insulation, connectors, cooling and fault clearing, each its own |
| 34 | The electric power and the voltage of the chamber and flight runs of statement 20. It is finding 52 of the record of 2026-11-26, again |
| 35 | A sized study of a turboprop of the class with a full turboelectric chain that counts propellers, nacelles, mounts and cooling on both sides of the comparison |

---

## Classes proposed

These are proposals. No figure read is of class `A`.

| Evidence | Class | Why |
|---|---|---|
| Statements 1 and 2: masses as built, the runs and the rig losses | B | Built and tested, as the record of 2026-11-26 already proposes |
| Statements 1 and 2: design efficiencies and design masses | D | Design values |
| Statements 9 to 11: ratios of propulsion mass | D | Concept values of sized studies; their boundaries differ |
| Statement 13: efficiencies of the chain | D | Assumptions of a study |
| Statements 14 and 15: thermal masses and drag | C for the relations; D for their transfer | Correlations, not measurements |
| Statement 20 | B | Runs and a flight with no figure attached |
| Statements 23 to 26 | C | Arithmetic on the working reference |
| The values of the budget: 1.45 and 0.90 | D and C, as the first budget proposed | No evidence read moves either into another class |

## What follows for the eWTW

Figures in this section that are not in a statement above are arithmetic of the reviewer, with the tool of the screening at the working reference and the baskets of 2037 (`screen_sensitivity_77_79.py`). These are consequences drawn by the reviewer, not quotations, and they choose no option. Each changes one input of the same aircraft; none is a joint margin.

- **The stress of the mass line, 2.27, is not the end of the published range.** Sized studies read give 1.02 for a partial turboelectric jet (statement 11), 1.45 and 2.02 for a jet with electric fans, by the year of its conventional engine (statement 9), and 3.39 to 3.48 for the one turboprop of the class converted to a full turboelectric chain (statement 10). On the margin: 1.02 moves it by −2.0 points, 2.02 by +3.0, 2.27 by +4.4, 3.39 to 3.48 by +11.8 to +12.5. The boundaries differ: the DLR units leave out propellers and nacelles and divide by a bare engine of today, so their ratio is not the ratio of the screening. The line stays in class D and its scenario does not change; what it lacks is a common inventory on both sides (finding 35).
- **The value of the chain, 0.90 from the terminals, is below the two study assumptions read on that boundary.** The NASA chain of statement 13 is 0.938 from the terminals to the motor shaft, without a gearbox; the study of statement 9 assumes 0.92 ([configuration](CFG-EWTW-AER-001/README.md)). On the margin, 0.92 moves it by −1.7 points and 0.938 by −3.2; the stress, 0.88, by +1.8. Nothing on the chain is measured: one rig of a generator with two converters at 0.35 MW gave 92.5 % (statement 2, as reported), and one gearbox 98.6 to 99.3 % (statement 6, as reported). The line stays in class C.
- **The heat of the chain has no line, and the relations read put its mass at 150 to 340 kg in cruise.** At the working reference 0.56 MW is lost downstream of the terminals, 0.74 MW with the generators (statement 23). By the three relations of statements 14 and 15, 0.266, about 0.36 and about 0.46 kg/kW, that is 150 to 260 kg for the first and 196 to 340 kg for the second. The drag ratio of statement 15, carried with no correction of Mach number or altitude, gives about 132 N on 0.74 MW: 1.9 aircraft drag counts of the [record on drag](KNOT-EWTW-AER-001_propeller-aircraft-drag-and-braced-wings_2026-12-01.md). These are cruise figures. The studies that size their cooling name the hot take-off and the hot top of climb (statements 16 and 17), and no relation read gives those cases.
- **The two NASA relations are one lineage, not two benchmarks.** The 0.266 kg/kW of statement 14 is the ratio of an earlier design applied to new loads; the relations of statement 15 are derived from the same study. Neither is a measurement.
- **A power of the chain has to name its boundary.** The 8 to 10 MW of the brief named none. The loss downstream moves by up to 0.3 MW with the boundary taken (statement 24). The record of 2026-11-26 found the same for the generator.
- **The voltage has no single ceiling to read.** Tests stand at 1.5 kV on the ground and 1.2 kV to 35,000 ft for one breaker; an AC inception of 2 kV at 30,000 ft for one cable is not a DC rating (statements 2, 5 and 7, as reported; finding 33).
- **`KNU-EWTW-SRC-001-02` gains parts and no turbogenerator.** No turbogenerator of 1 MW or more is weighed; finding 50 of the record of 2026-11-26 stands.
- **`KNU-EWTW-MAS-001-02` takes two inputs from here:** the mass ratio of the chain, a line of class D whose published range is wider than its stress, and a mass for the cooling that the screening does not carry.

## Not accepted

| Content | Reason |
|---|---|
| Class B for the 97 % of the generator of statement 1, as an efficiency measured in the campaign | The maker gives it as a design value; the record of 2026-11-26 rules so, on two readers |
| 12 kVA/kg as *the* specific power of the inverter of statement 3 | Read from an abstract on a third-party host; another abstract of the same group gives more than 18 kVA/kg. Both are kept, with their sources |
| A flight campaign in July as the first flight above 30,000 ft | The record of 2026-11-26 holds a flight on 20 May 2026 from the account of GE and NASA of 20 July 2026, on two readers. The pages could not be read again on 2026-12-01; the order of the ground campaign of 2 June and the flight is open |
| The two NASA relations as *physically distinct benchmarks* | One is the ratio of an earlier design applied to new loads, the other derived from the same study: see *What follows* |
| The heat-exchanger trade of statement 15 with its water-glycol rows only | The same table gives rows with a dielectric coolant, 0.45 to 0.48 kg/kW with 1.8 to 7.7 kW of pumping. They are added |
| A range of 1.02 to 3.48 as an uncertainty of the mass line | The studies have different boundaries, technology years and degrees of electrification, as the report itself says |
| 5.6 MW on the turbine shafts, in the balance of statement 23 | The figure of our brief, which was the power at the terminals, rounded: the error is ours, corrected on 2026-12-01 in the screening of the cruise points and in `TGF-EWTW-GEN-001`. Statement 23 recomputes on 5.808 MW |

## Open

Research can still give:

- the papers of statement 2 in a copy that opens, for the 92.5 % and the conditions of the rig;
- the accounts of GE and NASA of 2026 read again, for the date of the flight above 30,000 ft;
- the full paper of statement 3 of 2019, for the boundary and the load of its inverter;
- a sized study of a turboprop of the class that counts the propellers, nacelles and cooling on both sides.

The rest is work of the programme: whether the heat of the chain becomes a line of the budget, with its mass, drag and auxiliary power by phase and its sizing case; which boundary the powers of the chain carry; which range the mass line is stressed to.
