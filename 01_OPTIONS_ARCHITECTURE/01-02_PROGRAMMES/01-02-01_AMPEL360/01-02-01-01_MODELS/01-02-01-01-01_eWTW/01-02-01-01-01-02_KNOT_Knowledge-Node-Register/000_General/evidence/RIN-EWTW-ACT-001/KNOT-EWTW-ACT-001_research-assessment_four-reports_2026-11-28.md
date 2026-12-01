# Research assessment — four reports and a cross-check for `KNOT-EWTW-ACT-001`, with the arbitration proposed

| | |
|---|---|
| Document ID | `RA-KNOT-EWTW-ACT-001_2026-11-28` — provisional. The register read defines no identifier for an assessment |
| Version | 0.3.1 · 2026-11-28 · steps 1 and 4 of section 6 name report A 0.2.1. Issue 0.3.0: the addendum to the cross-check arbitrated (section 3.12); report A corrected to its issue 0.2.1. Issue 0.2.0: the cross-check arbitrated (section 3.10), report A at 0.2.0 (section 3.11) |
| Status | Assessment and proposed arbitration. Not ratified. No ruling, no change to the register, no closure of a KNU |
| KNOT | `KNOT-EWTW-ACT-001` Actuation and utility power |
| Serves | `KNU-EWTW-ACT-001-01`, `-02` and `-03` |
| Reports assessed | **A** — Claude, `RR-KNOT-EWTW-ACT-001_2026-11-28` 0.1.0, 491 lines, sha256 `5aa47b44…`, with `act001_derived_figures.py`. **B** — *Research report — KNU-EWTW-ACT-001-01 Actuation technologies in service, function by function*, 50 lines. **C** — *Executive Summary for KNOT-EWTW-ACT-001*, 135 lines. **D** — *eWTW actuation and utility power — Public research hand-off*, 305 lines, with `act001_phase_screen.py` and a CSV of 864 rows. The author sent B, C and D without words; their producers are not stated, and none is assumed here. **X** — *Cross-check of report A · eWTW actuation and utility power*, 160 lines, sha256 `a451f4e5…`, with `act001_crosscheck_A.py`: a second reading of A 0.1.0 by the producer of report D, which X calls *B*. X reviewed a pasted text whose sha256 it gives as `c74bfc0a…`, not the file `5aa47b44…`; its 166 numerical comparisons hold on the file (section 3.10, X33). Report A went to 0.2.0, which applies section 3.11. **X′** — *Addendum to cross-check X*, 30 lines, sha256 `47cc4713…`, by the same producer: a visual reading of the Honeywell table, the withdrawal of the comparator of X16, locators for X15 and X17, dispositions for decisions 8 and 9. Report A is now at 0.2.1, which applies section 3.12 |
| Reviewed by | Claude (Opus 5.5), 2026-11-28; issue 0.2.0 by the same. The reviewer is the producer of report A, and X checks report A |
| Register read | `AmedeoPelliccia/Q-plus-A`, branch `claude/ewtw-ecs-cooling-cycle-research` at `1f1bc47d`. Report D read the register at `0bcb2e83`; between the two heads the essential-loads analysis gained two lines of text and no figure |
| Companion | `act001_assessment_checks.py` 0.3.0: hashes of the inputs, the three issues of report A and of its companion among them, every row of motion of D's worksheet recomputed, the arithmetic behind the arbitration of X and X′, and every figure of section 4. `--check` with this file, the folder of the inputs (with `in_act_X` and `archive`) and the register's `essential-loads.yaml` passes |

This assessment compares four research reports with their sources and proposes what a research record should keep. It recommends no option and states no conformity of the eWTW with any rule.

**Safety first.** Nothing below ranks an option. Six points bear on persons, and three of them are new in this round. *A common cause for option A.* On an ATR 72, the one transport read whose hydraulics are pressurised by electric pumps alone, both main hydraulic systems were lost when the crew switched off both AC generators in a smoke procedure: the gear came down by gravity, braking was left to the accumulator of the emergency brake, and the flaps waited for the auxiliary pump, which was available only after the gear was down (statement D4, read). In the eWTW every source is electric, so the pumps of option A fall with the network that `KNOT-EWTW-ESS-001` sizes. *Differential thrust.* The guidance on CS 25.671 gives no credit to differential engine thrust for manoeuvring after a failure or jam of the flight controls; it may hold lateral and directional trim after the recovery (D34, read). Distributed propulsion cannot take the place of a jammed surface under that guidance. *A jam combined with other failures.* CS 25.671(c)(3) asks continued safe flight and landing after a jam at any position normally met, with further failures of a combined probability of 1/1000 or less; the FAA rule of 2024 aligns on it and allows jams just before touchdown to be excluded where their risk is minimised, while EASA's guidance asks that such a jam be shown extremely improbable (D33, read). The basis for the eWTW is the authority's to set. *Brakes after a failure.* The stop must stay within twice the braked roll used to determine the landing distance; where stored energy is credited, it must give six full applications with anti-skid off and a full stop with anti-skid on, with an indication of the energy left (D35, read; report A stated it less precisely, correction 15). *Electric brakes are not four independent channels.* On a 787, an internal failure of one electric brake actuator affected a whole controller (D29, as reported). *The jam of an EMA,* the trim jam of the A220 and the RAT of the 787 stand as report A gives them. *Issue 0.2.0.* The cross-check adds no hazard. It corrects two statements of report A that bear on persons — the braked roll of CS 25.735 (X1, with correction 15) and the A380's cold start, which needed no added heating (X2) — and brings in CS 25.1351(d): unless the loss of normal generation is shown extremely improbable, an independent alternate supply for the services needed to finish the flight and land (X12, read). Report A 0.2.0 carries all three in its own *Safety first*. *Issue 0.3.0.* The FAA proposal of 2016, read now, gives the hazard behind the chafed wiring of the 787's spoiler EMAs: a potential source of ignition in the flammable leakage zone (X′3). Report A 0.2.1 adds it to its *Safety first*.

**Independence.** The reviewer wrote report A. A statement only report A makes is marked *A only*. Where B, C, D or a source read for this assessment bears on it, the tables say so. **X and D are one lineage.** X's producer states that it also produced the earlier public research and its phase worksheet, which is report D here; agreement between X and D is one reading, not two. **X checks the reviewer's own report.** Section 3.10 is the producer of A arbitrating a check of A: each point of X that would change A was taken to its source where the source could be opened, and the decision says which; nothing here is ratified, and the author's ruling at merge stands above it.

**Read.** `page`: the page or the text of the PDF was read through a fetch tool, on 2026-11-28; the tool answers questions on the text and does not return it. `extract`: only what a search returned. `not read`: taken as the report gives it. Planes as in report A: `P1` norm or established engineering, `P2` assumption of the programme, `P3` derivation of the reviewer. D's classes A to D are D's own and are kept where D uses them.

**Inputs.** The attachments were copied to folders of their own and read as data. D's script was read before it was run: it imports only the standard library, writes to standard output and reads the CSV it is given. Run with `python3 -I` from another folder, it reproduces D's CSV byte for byte, and with `--hinge-bias 0.20` gives the cruise figure D states. The checks of this assessment do not run it: they read the CSV and recompute its rows with formulas of their own (section 4, K3).

**Fetches.** None asked an approval in this round. Two failed: the RWTH thesis returned a loading page, and the author manuscript of Chakraborty et al. 2014 had a link too long for the fetch proxy. Their figures stay as D reports them.

**Fetches, issue 0.2.0.** Twelve sources were read on 2026-11-28 for the arbitration of X (section 8); none asked an approval. Earlier attempts in this round that failed: the Cooper thesis is closed to the fetch tool; the Georgia Tech repository returned an error, and the dissertation was read through `core.ac.uk`; the PDF of the Honeywell table could not be downloaded to look at its page image, so the labels of its blocks stayed in dispute (X5). **Fetches, issue 0.3.0.** Three sources read on 2026-11-28 for the addendum (section 8), none asking an approval; the Safran brochure of 2018 failed at its site and was not retried. The page image of the Honeywell table was not seen here: its headings rest on X′'s visual reading (X′1).

---

## 1. In brief

- **Issue 0.3.0: the addendum to the cross-check (X′) is arbitrated, and report A goes to 0.2.1.** The Honeywell blocks are headed *Maximum Load* and *Minimum Load* as printed, on X′'s visual reading, which the values support; decision 8 is proposed closed. X withdraws the comparator of X16, so the Safran figures stand with their editions and no baseline. The 30 % and the amendment 25-354A-SC were read here: the first adds a hazard of fire to report A's *Safety first*, the second is structural. Decision 9 is proposed as X′ words it. L10 and E04 unchanged; the KNOT stays open (section 3.12).
- **Issue 0.2.0: the cross-check of report A is arbitrated, and report A is corrected.** Its points are grouped here in 34 rows (section 3.10). Accepted, after a reading of the source in this issue or the last: the braked roll of CS 25.735, the A380's cold start without added heating, the mechanical boundary of the roller screw, the servovalve figures as printed, the nose gear at 10 % of the gear, the round trip of the ICAS 2022 study and the withdrawal of the 58 kW, the lineage of the 787 directives and special conditions, the patent's kind code and assignee, the A400M's civil type certificate, CS 25.1351(d) as a criterion. Not accepted as written: that Safran's 64 and 111 kg are measured against a competing brake — the brochure read states no baseline for them (X16). In dispute, for the author: the labels of the Honeywell table (X5, decision 8; proposed closed in issue 0.3.0). Kept as reported: what could not be opened. L10 and E04 stay as the register holds them; the KNOT stays open.
- **D is the reading the brief asked for; B and C are not.** D links its sources at each passage, keeps the classes of evidence apart, separates the boundaries of mass and power, and ships a worksheet that replays and recomputes (K3). B covers the first KNU only, gives no link, and is wrong in four places that matter: two hydraulic systems on post-2005 transports (the 787 has three), electric brakes on the 787 alone (the A220 brakes electrically), central hydraulics on every surface of the regionals (the ATR 72's primary controls are mechanical), and EMAs lighter than the hydraulic actuators they replace (every paired figure read says the contrary). C recommends an allocation, which the brief forbids; gives no source; places EBHAs and four pairs of EMA spoilers on the 787, which no source shows; and fills a table of power by phase that it says replaces L10 and E04, with no method.
- **The register's share of the surfaces is misattributed, and D found it.** Assumption 2 of the KNOT gives *over two fifths of the nominal and more than half of the high essential load* to the power to move the minimum set of surfaces, which is L10. Those shares are of L09 and L10 together, the flight-control computers and electronics included: 43.0 % and 54.7 %. L10 alone is 35.8 % and 48.9 % (K1). Statement 2 of the essential-loads analysis carries the same wording. Report A took the assumption as written and did not check it.
- **The 787's pumps are now on a primary source.** A Boeing presentation of 2011 shows three 5,000 psi systems, engine-driven pumps on the left and right, electric motor pumps on all three, and a ram air turbine (D8, read; the extraction is jumbled). A Parker brochure lists the 787 among its bootstrap reservoirs, pressurised by pump pressure, with no mention of bleed air (D9, read). Assumption 3 of the KNOT, *the large hydraulic pumps are electrical and bleed air stays for the reservoirs*, is wrong on the first count as a whole and contested on the second. Report A's flag F is resolved in part.
- **Report A is corrected in twenty places** (section 3.4). Three change a figure or a rule's wording: the gear time of the 238 t design is 12.5 s with two motors and 18.8 s with one, from Li and Fielding, ICAS 2012, and not the 15 s A gave from a thesis read in part (D26, read); the type certificate of the CS100 is of 17 December 2015 by Transport Canada, not the 18th (D7, read); the wording of CS 25.735(b)(1) and (h) (D35, read). One is confirmed against another report: the Honeywell table, whose unit A said was not printed and D says is kW, prints no unit when read again, so A stands on the unit (D21); on the labels of its blocks the text layer and the page image disagree, and X reads the image as D does (X5, issue 0.2.0). A's derived table D1 called *energy* what are budgets multiplied by durations; it is relabelled.
- **On mass, every paired figure read puts the electric actuator above the hydraulic one,** and only the system level can reverse it. An F-18 aileron EMA weighed about 26 lb against about 17 lb for the production actuator of the same maximum load, a ratio of 1.53 (K6, read); the RWTH rig's aileron EHA and EMA weighed 10 and 15 kg, against 8 kg for a hydraulic unit of a smaller rating (D16, as reported); the A380's EHA weighs twice its neighbour (A). At the level of the aircraft, one modelled A320 conversion that keeps one hydraulic system saves about 390 kg across a boundary that excludes the electrical supply (D18; components and exclusion read, figures as reported). B's 15 to 25 % and C's 150 to 350 kg have no source.
- **D's worksheet answers the form of `KNU-EWTW-ACT-001-02`, not its substance.** It reproduces, and its 207 rows of motion recompute within 0.2 % (K3). Its figures follow from its laws: option A draws stall torque times rate at constant pressure whatever the load, B and C draw positive work only, at one efficiency of 0.70, so A is 37 to 111 times B in the moving-surface subtotals (K4), and B equals C by construction. D says so. It is proposed as a candidate of class D, as the ECS worksheet was (section 3.8).

---

## 2. The four reports against the brief

| Requirement of `model-context.yaml` | A | B | C | D |
|---|---|---|---|---|
| The questions of the KNU, in order, for this class | nine, in order | five of nine; class taken as 70–150 seats | most, by KNU | nine, by KNU |
| Primary sources, with title, body, date and link | 46 sources, 27 with links | named in general, no link | none | links at each passage, with locators |
| Source, date and status for every figure | 51 figures, read level and status | a table of six, sources vague | *published* or *estimated* without a source | at each figure, with D's classes |
| Maturity only as the source gives it | yes | none claimed | sets *TRL ≥ 6 for LC-B* | as the projects report it |
| Disagreements reported, not averaged | section 6 | no | no | in place, and a table of conflicts |
| Only public material | yes | not checkable | not checkable | yes; the A220 lecture it uses is under a Creative Commons licence (read) |
| Footprints by S-ATLAS address; mandatory criteria first | 5.1, 5.2 | no | criteria in order, gates first | eligibility first; footprints by `029`, `027`, `032`, `024`, `052`, `068` |
| No recommendation | none | none | **recommends a hybrid allocation** | none; it says no result ranks the options |
| Deliverable: answers, figures, open points, sources | yes | yes, short | answers and a table by phase | yes, with a worksheet |

---

## 3. Arbitration proposed

Decisions: **accepted** (read at the source by the reviewer, or a rule or engineering fact of plane 1 with no conflict); **accepted, A also** (report A and this report agree, two readers); **accepted in part**; **kept as reported** (not read; the report's own source stands until read); **not accepted** (contradicted at a source, or given with no source for a figure that needs one).

### 3.1 The statements of report D

| # | Statement of D, in short | Read for this assessment | Decision |
|---|---|---|---|
| D1 | L10 alone is 35.8 % of the nominal and 48.9 % of the high essential load; *over two fifths* and *more than half* are L09 + L10, 43.0 % and 54.7 % | register `essential-loads.yaml` and README table: recomputed (K1) | accepted; corrects assumption 2 of the KNOT and statement 2 of the analysis |
| D2 | E04 gives 0.0417, 0.1111, 0.2778 kWh; L10 plus one E04 gives 2.10, 5.50, 15.00 kW; at 0.90 of distribution, 1 kW at the loads is 1.11 kW at the source, 0.56 kWh in 30 min | recomputed (K2); 0.90 is in the inputs | accepted |
| D3 | E04 added to a mean that already holds its pulses counts them twice; two feeds describe availability, not two loads | the inputs give L10 `feeds: 2`, `duty: 1.0` | accepted (method, `P3`) |
| D4 | ATR 72: primary controls manual; Green pump on AC wild bus 2, Blue on bus 1, a Blue auxiliary pump on DC bus 2; on EI-FCY both main systems were lost with both generators off | AAIU 2018-020 (27 December 2018), §1.3.5: pumps and buses as D says; Green serves gear and normal braking, Blue flaps, ground steering, emergency and propeller brakes; the loss and its consequences as D says. The report does not describe how the primaries are actuated; the ATSB and AAIB read by A do | accepted, A also; the attribution of the manual primaries to this report is not |
| D5 | Q400: two engine-driven systems at 20.7 MPa, a standby AC pump and a PTU; ailerons by cable; a third system with a DC motor pump for the elevator; 5 s gear retraction against 8 s on the series 200; brakes lost on taxi after shutting down engine 1 | AAIB 7/2019 and 11/2020 as read by A; the third system and the times not read | accepted in part, A also; the rest kept as reported |
| D6 | E190: two active PCUs on each aileron, cable command; E190-E2 three-axis FBW with hydraulic actuators; E190-E2 certificated 28 February 2018 | not read | kept as reported |
| D7 | A220: hydraulic primaries mapped across systems 1 to 3 (a lecture); electric brakes; TCCA AD CF-2025-68; trim actuator jams by freezing water (TCCA CF-2023-68R1); CS100 type certificate on 17 December 2015 | the TC notice: *received its Canadian type certificate on December 17th, 2015*; the lecture is licensed CC BY-NC-SA, its synoptic not extracted; brakes, AD and jams as A | accepted in part; corrects A's date (correction 5) |
| D8 | 787: three 34.5 MPa systems; left and right each an engine pump and an electric pump; centre two electric pumps and the RAT | Boeing, *Introducing the 787*, slides 28–29: three systems at 5,000 psi; engine-driven pumps on left and right, electric pumps on all three, RAT; the pump-to-system map is jumbled in the extraction. The title slide names Tom Dodt, not *Smith*, and dates it ISASI, September 2011, against footers of ESASI Lisbon, 7 April 2011 | accepted in part; corrects assumption 3 of the KNOT and A's flag F |
| D9 | The 787's reservoirs are bootstrap reservoirs pressurised by pump pressure; keep variant effectivity open | Parker HSD, *Bootstrap Reservoirs*, undated: the 787 listed; pressure from pump pressure on a small piston; no bleed air | accepted |
| D10 | 787 primaries: hydraulic servocontrols; each elevator from two systems; three rudder PCUs, one per system | FAA/Boeing review p. A-2 and the Moog datasheet as read by A; the map by system not read | accepted in part, A also |
| D11 | 787 spoilers: seven pairs, two of them on EMAs, panels 4, 5, 10, 11 in the MMEL; ten hydraulic panels | A: the review and the AD on spoilers 4, 5, 10 and 11; B agrees; the MMEL not read | accepted, A also |
| D12 | 787 brakes: eight wheel brakes and 32 electric brake actuators in the MMEL; dispatch relief conditional; the counts do not make 32 independent sources | not read; B gives the same counts | kept as reported, two reports |
| D13 | 787 pitch trim: one actuator, electromechanical by the supplier (a newsletter of 2012 in a third-party copy) and a paper of 2021 | not read; B and C say the same; the Moog datasheet A read lists a motor brake and a resolver and no power source | kept as reported; A's figure 4 stands |
| D14 | A380: per surface, H and EHA, two EBHAs per rudder, EBHAs on spoilers 5 and 6; flaps on two hydraulic motors, slats one hydraulic and one electric motor; brakes hydraulic with local electric generation as alternate (ATSB, QF32) | van den Bossche as read by A for 2H2E and the types; the map by surface not read | accepted in part, A also |
| D15 | A350: unit counts of Moog; THSA on two electric motors (a decision of the European Commission citing an industry report); hydraulic brakes; main gear on Green, nose gear on Yellow | not read | kept as reported; C disagrees on the THSA (section 6) |
| D16 | RWTH rig: elevator EHSA 8 kg, 30 kN; aileron EHA 10 kg and EMA 15 kg, 43.8 and 44.5 kN | fetch failed | kept as reported, class B by D |
| D17 | NASA F-18 aileron: hydraulic actuator about 7.71 kg, EMA 11.79 kg, EHA 18.82 kg plus 9.07 kg of electronics; EMA 3.73 kW of output, 30 A at 270 V DC, a 70 A transient | NASA H-2425 (October 2000): the EMA about 26 lb; the production actuator of the same maximum load about 17 lb; about 5 hp; 30 A at 270 V DC; a 70 A transient. No EHA mass in this paper, which also calls the EMA lighter than an equivalent EHA | accepted in part (K6); the EHA figures kept as reported from the second NASA report D cites |
| D18 | Aigner et al., DGLRK 2016: about 500 kg less hydraulic supply, 107 kg more flight controls, about 390 kg net; the electrical supply excluded; 2 kW per power management unit assumed | the paper: the components counted, the estimate of pipes and fluid by length, the exclusion and the assumed steady power as D says; the figures are absent from the extracted text | accepted in part; figures kept as reported. Röben's breakdown sums to −392 kg (K6) |
| D19 | Cabaleiro de la Hoz et al. 2024: per-unit masses of hydraulic and EHA actuators; flap systems 328.21 against 204.48 kg; flap and slat power 2.9 to 5.9 kW | the paper (Aerospace 11(6) 468, 11 June 2024): baseline A320neo; EHAs heavier on the primaries; the EMA high lift lighter; no electrical offtake for the hydraulic one; the tables not extracted | accepted in part; figures kept as reported |
| D20 | Schettini et al., ICAS 2014: about 20 kW of peak, obtained by synchronising thirteen surfaces at 100 m/s and a load factor of 2.5 | read: as D says | accepted |
| D21 | Honeywell, Table 2: minimum and maximum load in kW for each case; the EMP's share for the flight controls unknown; budgets, not cycle means | the table read again: *Estimated Regional Jet Mission Load Profile*; no unit printed; *Minimum Load* above the first and third panels, no *Maximum Load*; the values and durations as A and D give them; the two segments A could not name are *Emergency, go-around again (RAT)* and *Ground maintenance* | accepted in part: the values, durations and cautions; the unit not printed (kW taken); in issue 0.2.0 the min–max reading is **open**: X reads *Maximum Load* above the upper block on the page image, and every upper value is at least its lower counterpart (X5); in issue 0.3.0 **accepted** as *Maximum Load* above and *Minimum Load* below, on the visual reading of X′ (X′1) |
| D22 | Chakraborty et al., Proc IMechE G: a 737-800 class; phase means of 0.46 to 4.96 kW; landing 3.48/3.50 kW; 51 kW of mechanical corner power in a one-engine crosswind landing; 927.8/841.4 kg of actuators plus 544 kg of wiring; 0.30 Hz in descent and landing | the manuscript could not be fetched | kept as reported |
| D23 | Lampl et al., AIAA 2017-3066: excitation of 0.30 Hz in descent and initial approach, 0.40 Hz on final | not read | kept as reported |
| D24 | Boggero 2018: 90 passengers, 45 t; gear moments 1.6/8.9/8.9 kN·m at 11 °/s, 3.72 kW all at once; shaft increments of 2.3 to 2.7 kW in gear movement; surface stall moments | not read; 3.72 kW recomputed (K6) | kept as reported |
| D25 | Fioriti et al., ICAS 2020: a 40-seat concept; ratings and masses of single actuators; 5.58 kW to retract the gear, 0.39 kW to steer, 3.35 kW to brake; 445 kg of flight controls | not read | kept as reported |
| D26 | Li and Fielding, ICAS 2012: one main leg of 3,767 kg of a 238 t design; 275.59 kJ in 12.5 s with two motors, 248.22 kJ in 18.8 s with one; 14.23/14.24 kW are motor outputs | read: as D says; *maximum output power* in the table | accepted; corrects A's figure 45 (correction 4) |
| D27 | Doberstein and Thielecke, ICAS 2012 paper 295: a nose-gear rig with a resistor to damp unpowered extension | A read paper 295 (a rig; nose-gear retraction under 10 s; 20 and 25 s emergency extension); authors from D | accepted, A also |
| D28 | Denti et al., CEAS 2011: a regional turboprop, 8 s strokes at 70 m/s and 270 V DC; the nose backdriven in extension | not read | kept as reported |
| D29 | 787, Warsaw, 2 December 2015: an internal failure of one electric brake actuator affected the whole controller; earlier cases alike | not read | kept as reported; in *Safety first* |
| D30 | PC-12/47E gear EMAs (EASA AD 2022-0245, corrosion); Eclipse 500, uncommanded electric gear retraction from voltage transients and Hall sensors (SIL 32-0003) | not read | kept as reported; both below the class |
| D31 | Safran's electric nose-gear actuator on a rig (2022); Clean Aviation SYS D6: equipment TRL 6, system TRL 5, ground test at Filton in July 2023 | not read | kept as reported, maturity as the projects report it |
| D32 | IMOTHEP D3.4: on-board budgets of 196, 149, 162 and 170 kW for a regional concept, flight controls not separable | not read | kept as reported |
| D33 | CS 25.671(c)(3): 1/1000 for further failures, conditional on the jam, no allowed jam rate; FAA Amendment 25-152, effective 26 September 2024, (c)(3)(ii) excludes jams just before touchdown when their risk is minimised | FAA *System Safety Assessments*, published 27 August 2024, effective 26 September 2024: as D says; EASA AMC 25.671 §7.c: *extremely improbable*, with in-service data as last resort | accepted; the two bases differ (section 6) |
| D34 | AMC 25.671 §7.e.(1)(i): no credit for differential thrust to manoeuvre after a flight-control failure; trim after recovery | read: as D says | accepted; bears on the coupling with `KNOT-EWTW-PRP-001` and on model README row 7 |
| D35 | CS 25.735(b)(1): twice the braked roll after the failure of an element or the loss of one source of brake energy; (h): stored energy indicated, six applications with anti-skid off, a full stop with anti-skid on; CS 25.745(c) | read: as D says | accepted; corrects A (correction 15) |
| D36 | CS 25.1351(d), CS 25.783, CS 25.629, CS 25.699 bear on the choice; EASA Amendment 28 and NPA 2026-03 | not read | kept as points to read |
| D37 | Eligibility first; then the fuel loaded on the 1,100 km scoring mission; then the other product criteria; no thresholds | CM-004 rule 19 read; the KNOT's own description | accepted as a proposal |
| D38 | Footprints: A in `029`, its cylinders in `027` and `032`; an engine-driven pump a subcase at `068` with GEN; doors with the owner of `052`; no PBS node created | A's flags D and E | accepted, A also |
| D39 | Phenom 300EV: main-rudder EMA of Liebherr; certified by ANAC, FAA and EASA on 25 August 2026; entry into service planned for 2028 | Embraer, 25 August 2026: triple certification; *rudder-by-wire* through its electronic controller; the actuator's technology not named | accepted in part; the EMA and 2028 kept as reported |
| D40 | PC-24: rotary EMAs on spoilers and flaps; a hydraulic power pack for the brakes | not read | kept as reported |
| D41 | G650, GVI, A321XLR: electronic command is not electric actuation | not read | accepted as a caution (`P3`) |
| D42 | FLIGHT-EMA: an e-rudder of ±30 kN with a disabling device, tested in the cabin of an ATR prototype | not read | kept as reported |
| D43 | AD 2016-11-17: chafing of the wiring of the number 4 spoiler EMA; fire and loss of essential functions possible | A: Federal Register 2016-12842 | accepted, A also |
| D44 | The worksheet: 864 rows, 162 active, 438 unscheduled, 219 unknown, 45 subtotals; byte-for-byte replay; the tables of its section 6; 0.264 kW in cruise with a bias of 0.20 | replayed; every row recomputed (K3, K4); the bias case run | accepted (reproducibility); its figures class D |
| D45 | Read-across: baseline 4.189 / 0.102 kW; increments 7.219 / 0.523 kW; 0.201 / 0.0145 kWh; peaks 16.029 / 1.887 kW; L10 and E04 unchanged | recomputed from the CSV (K5) | accepted as arithmetic; not a design value, as D says |

### 3.2 The statements of report B

| # | Statement of B, in short | Read for this assessment | Decision |
|---|---|---|---|
| B1 | Post-2005 large transports power their primaries from two central hydraulic systems, EHAs or EBHAs on standby | the 787 has three systems (A, D8); it has no EHA or EBHA in any source read | not accepted for the 787; accepted for the A380 and A350 (A) |
| B2 | The A380 flew in 2005 with all hydraulics failed; the table calls it the first flight with no hydraulics, 29 August 2005 | van den Bossche: a flight on that day simulated a dual hydraulic failure (A, figure 8) | accepted in part; *first flight* not accepted |
| B3 | 787 EMAs on spoilers 4, 5, 10 and 11 | A, D11 | accepted, A also |
| B4 | High lift hydraulic or on power drive units | A, D | accepted in part |
| B5 | 787 pitch trim electromechanical | C and D say the same; no primary read | kept as reported (D13) |
| B6 | Gear extension and retraction hydraulic on every type examined | A, D | accepted |
| B7 | Braking electric on the 787 and hydraulic on the other types | the A220 brakes electrically (A, figure 11; D7; Parker) | not accepted |
| B8 | Doors hydraulic or electric | no source; D shows manual, electric and hydraulic doors by type | not accepted as written |
| B9 | The regionals of 70 to 130 seats keep central hydraulics for every primary and secondary surface, gear and brakes | ATR 72 primaries mechanical, Q400 ailerons by cable (A, D); A220 brakes electric; E2 high lift with EMAs (A, D) | not accepted |
| B10 | No EHA or EMA on a primary surface in that class | A, D | accepted, A also |
| B11 | EHAs match the hydraulic actuator they back up, with local fluid | A380 (A, figure 20) | accepted in part |
| B12 | System savings of 15 to 25 % when lines, reservoirs and fluid go | no source | not accepted |
| B13 | High-lift EMAs of 10 to 30 kg per surface and peaks of a few kW, in an MDPI study of 2024 | the study read: its tables not extracted; D's reading of it gives 9.66 to 29.40 kg per unit for the *primary* surfaces and 1.8 to 5.9 kW for flap and slat systems | kept as reported; the attribution to high lift doubtful |
| B14 | EMAs lighter and more efficient per actuator | NASA F-18: EMA about 26 lb against 17 lb (K6); RWTH EMA 15 kg against EHA 10 kg (D16); NASA calls the EMA lighter than an equivalent EHA | not accepted as general |
| B15 | No transport certified for passengers flies EMAs on ailerons, elevators or rudder | A, D; the Phenom 300EV, a light jet certified in August 2026 with an EMA rudder by its supplier, is not in service (D39) | accepted for transports in service |
| B16 | EMAs on the A380 and A350 for high lift and thrust reversers | A380 slats on one hydraulic and one electric motor, not EMAs (D14); reversers not read | not accepted as written |
| B17 | Certification requires jam mitigation: torque limiting, dual load paths, reconfiguration | the rule asks continued safe flight and landing after a jam and names no means (A, D33) | accepted in part |
| B18 | Flight tests of a C-141 aileron and an A320 aileron under COVADIS | A, figures 32, 34 | accepted, A also |
| B19 | No published load analysis for 70 to 150 seats gives *measured* power by phase | A, D | accepted |
| B20 | About 20 kW of peak in a Clean Sky related simulation | Schettini et al. read: the peak is a deliberate synchronisation (D20) | accepted in part; the synchronisation omitted by B |
| B21 | Duty in descent and approach higher than in cruise | as D reports Chakraborty and Lampl; turbulent cruise is higher still in Chakraborty's Table 7 | accepted in part |
| B22 | The 787 is the only large transport with fully electric wheel brakes, 32 actuators on eight wheels | the A220, inside B's own class, brakes electrically; 32 and 8 as D reports from the MMEL | accepted in part |
| B23 | Safran reports nearly fifteen years of operation and most 787 operators | the Safran page read gives neither | kept as reported, no source |
| B24 | Early service issues of the brakes addressed by directives | the directive read concerns the parking-brake and pitch-trim module (A, D); the brake event read by D is an investigation | accepted in part |
| B25 | No transport retracts its gear electromechanically; light aircraft use power packs | A, D (PC-12, Eclipse) | accepted |

### 3.3 The statements of report C

| # | Statement of C, in short | Read for this assessment | Decision |
|---|---|---|---|
| C1 | A hybrid allocation is recommended: B on primaries, C on secondaries, trim and brakes, electro-hydraulic gear | the brief forbids a recommendation; the KNOT is open | not accepted |
| C2 | The eWTW has a wing of about 40 m of high aspect ratio and no engine gearbox on the wing | no source; `KNOT-EWTW-WNG-001` says no record defines the wing | not accepted |
| C3 | 787: three systems at 5,000 psi on EMPs, with EBHAs on elevators and spoilers | engine-driven pumps on left and right (D8); no EBHA in any source read | not accepted |
| C4 | 787: four pairs of EMAs on the mid-board spoilers | two pairs, four panels (A, B, D) | not accepted |
| C5 | 787: high lift on central electric PDUs | the centre hydraulic system drives slats and flaps (A, figure 1); the drive units carry a hydraulic module and an electric controller (A, figure 4) | not accepted as written |
| C6 | A350: 2H2E; THSA on a hydraulic and an electric motor | 2H2E: A, D; THSA: D reports two electric motors | accepted in part; disagreement (section 6) |
| C7 | A220 and E2: 3,000 psi, engine and electric pumps; A220 THSA an EMA with two channels | E2 pumps: A, D; A220 pressure and trim drive not read; D leaves the trim's motive power open | accepted in part |
| C8 | Gear: central hydraulics with gravity or electric alternate; nose-wheel steering hydraulic | A, D | accepted in part |
| C9 | Brakes: 787 and A220 electric, A350 and E2 hydraulic | A, D for 787, A220, A350; E2 not read | accepted in part |
| C10 | 787 cargo doors hydraulic | D reports electric and manual modes in the MMEL | not accepted (no source) |
| C11 | An EHA is 15 to 30 % heavier than a servo actuator, an EMA 10 to 25 % | no source; the pairs read: 2 times on the A380, 1.53 on the F-18 (K6) | not accepted |
| C12 | Net savings of 150 to 350 kg for 100 to 250 seats | no source | not accepted |
| C13 | Option A loses 5 to 12 kW continuously at 100 seats | no source; the one figure read is 5.25 kW for 30 servovalves (A, figure 19) | not accepted |
| C14 | B and C cut the average cruise draw by 50 to 75 % | no source; D's worksheet shows the ratio is set by the metering law (K4) | not accepted |
| C15 | An EMA's jam locks its output; jam-tolerant mechanisms add mass and certification work | A, D, Maré | accepted in part |
| C16 | An EHA fails into a damped by-pass | A380 (A, figure 29) | accepted in part |
| C17 | B and C on essential buses remove the single points of a fluid loss | electrical common causes remain: wiring of the 787 spoiler EMAs (A, D43), the generators of EI-FCY (D4) | not accepted as written |
| C18 | Electric brakes mature, without fluid fires, with finer anti-skid | in service (A, D); the benefits are the makers' claims; the A220 anti-skid AD (A) | accepted in part |
| C19 | Peak power is hinge moment times rate over the efficiencies of actuator and inverter, 0.55–0.70 for an EHA and 0.65–0.80 for an EMA | the product is engineering (`P1`); the efficiencies have no source | accepted in part |
| C20 | Duty of 2 to 5 % in cruise, 10 to 15 % in climb and descent, 20 to 30 % in approach; gear 15 to 30 kW for 10 to 15 s, 0.06 to 0.12 kWh | no source; 15 kW for 10 s is 0.042 kWh, below its own range (K6) | not accepted |
| C21 | A table of mean and peak power by option and phase that replaces L10 and E04 | no method, no source; replacing the register's figures is not a report's to do | not accepted |
| C22 | Gates: CS 25.671, 25.1309 with 10⁻⁹ per flight hour, 25.729 and 25.735 without uncontained fire | 25.671, 25.729, 25.735 read (A, D); the figure of 25.1309 is guidance, not read; *uncontained fire* not in what was read of 25.735 | accepted in part |
| C23 | Trade criteria with the scoring fuel first; TRL ≥ 6 for LC-B | the order agrees with the KNOT and rule 19; no threshold has been approved | accepted in part; the threshold not accepted |

### 3.4 Corrections proposed to report A

1. **Assumption 2 and statement 2 (new flag I).** Report A took the KNOT's assumption 2 as written. The shares belong to L09 and L10 together; L10 alone is 35.8 % and 48.9 % (D1, K1).
2. **Flag F, figure 2 and assumption 3.** The 787 has engine-driven pumps on its left and right systems, electric motor pumps on all three and a RAT, on a Boeing presentation of 2011 whose extraction is jumbled (D8); a Parker brochure lists the 787 among its bootstrap reservoirs (D9). Flag F becomes: assumption 3 is wrong on the pumps as written and contested on the reservoirs, with effectivity open.
3. **Figure 35 and table D1.** The table is *Estimated Regional Jet Mission Load Profile*; the two segments A could not name are *Emergency, go-around again (RAT)* and *Ground maintenance*, and engine start lasts 25 s per engine. A's reading of the unit stands (D21); its reading of *Minimum Load* above the upper block is in dispute with the page image as X reads it, and report A 0.2.0 names the blocks *upper* and *lower* (X5, amended in issue 0.2.0). D1 multiplies design budgets by durations: its rows *Energy* and *Average* are relabelled *budget × duration* and *duration-weighted budget*, not consumption.
4. **Figure 45 and D6.** Replace with Li and Fielding, ICAS 2012 paper 109: one main leg of 3,767 kg of a 238 t design retracts in 12.5 s on two motors with 275.59 kJ, and in 18.8 s on one with 248.22 kJ; 14.23 and 14.24 kW are motor outputs (D26). The 15 s is Li and Fielding's own requirement, fixed from two methods that gave 15 to 20 s to leave time for locks and doors (§2.2, read in issue 0.2.0); its attribution to a 2009 thesis is withdrawn, and source S45 with it (amended in issue 0.2.0).
5. **Figure 11 and question 5.** The CS100 type certificate is of 17 December 2015, by Transport Canada (D7).
6. **Flag H and D5.** The share of the electric motor pump that serves the surfaces is not known; the row of D5 that adds the pump to the flight-control line is a lower bound of the ratio, and is labelled so (D21).
7. **Answer 1 and table T1.** Add from D, as reported where not read: the ATR 72's services by system (read, D4); the Q400's third system for the elevator; the E190 and E2 surfaces; the A220 map by system (secondary); the 787's elevator and rudder by system; the A380 by surface; the A350 counts. Doors: 787 cargo doors with electric and manual modes, the Q400 passenger door manual, the A380 cargo doors hydraulic with electric generation on the ground, the A350 lower cargo door with an actuator and valve. The dates that place the transports after 2005 become those D gives, kept as reported: 787-8 2011, A380 2006, A350-900 2014, E190-E2 28 February 2018, CS100 17 December 2015 (read).
8. **Answer 2 and figure 20.** Add the F-18 pair (read, K6), the RWTH rig (as reported) and the A320 conversion study (in part, D18); note that the NASA paper calls the EMA lighter than an equivalent EHA, against the RWTH pair (section 6).
9. **Answer 3.** *Primary surfaces in production on EMAs* becomes *in service*: the 787's two spoiler pairs; the Phenom 300EV was certified on 25 August 2026 with a rudder-by-wire whose EMA is its supplier's claim and enters service later (D39).
10. **Answer 3 and figure 26.** Add the FAA rule of 2024 and its exception for jams just before touchdown, against EASA's §7.c (D33).
11. **Answer 9, criteria and the coupling with PRP (new flag J).** Add AMC 25.671 §7.e.(1)(i) (D34) as criterion J11; report A's statement that distributed propulsion *changes what the surfaces are asked* is limited by it.
12. **Answer 4.** Add Schettini et al. (read, D20) and Chakraborty et al. 2014 (as reported, D22); B's 20 kW is that synchronised peak.
13. **Answer 5.** Add the PC-12/47E and Eclipse 500 below the class, the Warsaw brake event, and the electric nose-gear rigs of Safran and Clean Aviation (as reported).
14. **Answer 7.** Add Boggero's gear moments for a 90-passenger, 45 t regional (3.72 kW all at once, as reported), Fioriti's 5.58 kW for a 40-seat concept, as reported. D's class-D strokes for the 44.1 t reference (14.5 Wh for A, 10.1 Wh for B or C to retract, K4) are **not** added to report A: they are the arithmetic of a worksheet, kept in section 3.8, not figures of a source (amended in issue 0.2.0).
15. **Figure 48 and criterion J6.** *A braked roll of at most twice the landing distance* becomes *a braked roll stopping distance of not more than twice that obtained in determining the landing distance*; stored energy, where credited, is indicated and gives six full applications with anti-skid off and a full stop with anti-skid on (D35).
16. **Figure 14.** Add AAIU 2018-020 for the pumps and the services (D4).
17. **Sources.** S19 becomes the Transport Canada notice (read); S26 gains the AAIB link D gives; S20 gains the EASA copy of CF-2025-68 D gives; S30 gains its authors; S45 is replaced (correction 4); the Boeing presentation, the Parker brochure, AAIU 2018-020, NASA H-2425, the FAA rule of 2024 and Li and Fielding are added.
18. **Figure 4.** Unchanged: the datasheet names no power source for the trim actuator; B, C and D say electromechanical without a primary read (D13).
19. **Section 7.** *Doors of any aircraft read* is narrowed: D gives doors of five types, as reported.
20. **Section 9.** Add that report A's figure 35 was read twice and its unit is still not printed.

### 3.5 Added by reading for this assessment

- The Boeing presentation names Tom Dodt and carries two dates (D8).
- AAIU 2018-020 was published on 27 December 2018 and maps the services of the ATR 72's Green and Blue systems (D4).
- NASA H-2425 is *Flight Test Experience With an Electromechanical Actuator on the F-18 Systems Research Aircraft*, October 2000 (D17).
- The FAA rule of 2024 is *System Safety Assessments*, docket FAA-2022-1544, Amendment 25-152 (D33).
- The Embraer item calls the 300EV's yaw control rudder-by-wire and does not name the actuator (D39).
- The Safran page on the 787 brake gives real-time wear indication and no service duration (B23).
- The A220 lecture D uses is licensed CC BY-NC-SA and bears no proprietary marking (section 2).

### 3.6 Findings of absence after the four reports

- No aileron, elevator or rudder of a 70 to 130 seat transport in service on an EMA (A, B, D).
- No transport of the class retracting its main gear electromechanically (A, B, C, D).
- No measured, bounded series of actuation power by phase for the class, in normal or degraded operation (A, B, D).
- No weighed shipset comparison that counts the hydraulics removed (A, B, D).
- No certification finding that credits a particular jam disconnect on the 787 or the Phenom (D; A).
- No primary text on the power source of the 787's trim actuator (A; B, C and D assert it without one read here).

### 3.7 Not accepted

X16 for the comparator of Safran's figures (issue 0.2.0); B1 for the 787, B7, B8, B9, B12, B14, B16 as written; C1, C2, C3, C4, C5, C10 to C14, C17, C20, C21; the threshold of C23; D's unit of the Honeywell table (D21; its min–max reading is accepted in issue 0.3.0, X′1) and D's attribution of the ATR 72's manual primaries to AAIU 2018-020 (D4). None of these figures enters a record.

### 3.8 The worksheet of report D: what it is, and where it could go

The exit of `KNU-EWTW-ACT-001-02` asks a table of average and peak power by function and phase for each option, with its assumptions, read by the essential-loads analysis and by the load analysis of `KNU-EWTW-SRC-001-01`. The worksheet has that form: 18 windows, three families, sixteen functions or accounting rows, unknowns left blank, a status on every row. It reproduces, and its rows recompute (K3). Its figures are of class D, as D says, and six choices drive them:

1. **Option A meters capacity, not load.** A constant-pressure servo with an electric pump that follows its flow draws stall torque times rate, whatever the hinge load: A is independent of dynamic pressure, equal in take-off and climb, and 37 to 111 times B in the moving-surface subtotals (K4). Standby, leakage and accumulators are left out, which D marks as unknown.
2. **B and C draw positive work only, at one efficiency.** With 0.70 for all three families B equals C on every row; the result is a statement about the law, not the hardware.
3. **The hinge load is a linear spring with no bias.** About half of each cycle returns work, which is dissipated. A bias of 0.20 raises the cruise subtotal of B and C from 0.105 to 0.264 kW and leaves A unchanged.
4. **The excitation is transferred.** Frequencies and amplitudes of another study (Lampl et al., as reported), with the spoilers moving in cruise and the final-approach excitation continued on the rollout.
5. **Moments and counts of a 90-passenger regional** (Boggero, as reported) for the surfaces and the gear, the stall moments set to full travel at 12 kPa.
6. **High lift from a fit on mass,** Lampl's Eq. 17 at the register's 44.1 t, 20 s and 45 % of loading.

Its read-across to L10 and E04 (K5) puts B and C below the register's low values and A near the nominal ones, and D itself says neither sets an eWTW figure: the retained surfaces after the loss of normal generation, their authority and the standby of each family are missing.

Where it could go, for the author: (a) into the register as a candidate calculation of class D under an evidence folder of its own, `PHS-EWTW-ACT-001`, with its script, CSV and limits, cited by the record for sensitivities, as the author ruled for the ECS worksheet; or (b) left out until the minimum set of surfaces and the actuator maps exist. In either case its rows do not become figures of record, and L10 and E04 keep their budgets.

### 3.9 What a research record could carry, and the status proposed

- **Accepted content:** report A's figures and answers in its issue 0.2.0, which applies the twenty corrections of 3.4 as amended and the decisions of 3.10; D's statements accepted or accepted in part, each with its source; B3, B6, B10, B15, B19, B25 and the parts of B and C accepted.
- **As reported:** D's statements kept as reported, each with D's link, marked unread.
- **Findings of absence:** 3.6.
- **Not accepted:** 3.7, with the reasons.
- **Status proposed:** `KNU-EWTW-ACT-001-01` → `PENDING_REVIEW` (a table by function and aircraft and figures of mass and power, each with source and status, exist, with open cells); `-02` → `IN_PROGRESS` (a candidate of class D, not a table the load analysis can read); `-03` → `IN_PROGRESS` (criteria proposed; precedence and thresholds are for the authority). The KNOT stays `DRAFT`, `OPEN`. As for the ECS, the criteria could enter as mandatory and `PROPOSED` with explicit applicability, the fuel on the scoring mission as the first proposed tradable criterion with its margin to be approved.

### 3.10 The cross-check of report A (X), arbitrated

X is a check of report A 0.1.0, not a report against the brief, and is not in the table of section 2. *Read* says what the reviewer opened: in this issue, or in issue 0.1.0 of this assessment or of report A, both of 2026-11-28. Decisions as in section 3; *accepted, A also* here means that report A or this assessment had already read the same.

| # | Point of X, in short | Read for this assessment | Decision |
|---|---|---|---|
| X1 | CS 25.735(b)(1): a braked roll of at most twice the braked roll of the landing distance; (h): usable stored energy indicated, six full applications with anti-skid off **and** a full stop with anti-skid on; the 3.1 and 1.8 m/s² of (f) are test conditions | EASA CS 25.735, read in issue 0.1.0 (D35) | accepted, A also (correction 15); report A 0.2.0: *Safety first*, answer 9, figure 48, J6 |
| X2 | The A380 EHAs started at −55 °C with no added heating; 75 % and 50 % overall at half maximum power; ISA+35 cooling for the aileron EHAs, the ventilation still to be tested | van den Bossche, read again: as X says; the *permanent heating device* of an earlier section was a concern before the tests | accepted; corrects report A, which said the standby EHAs need a heater (figure 20, *Safety first*) |
| X3 | Maré's Fig. 12a is the mechanical efficiency of a preloaded 50 kN roller screw on a rig; D8's inputs are at the motor shaft; the A380's figures are overall; holding, standby and electronics come on top | Maré, read again: as X says | accepted; D8 split into two boundaries; answer 2 and section 5.3 reworded; *only while moving* removed |
| X4 | Maré prints 0.25 l/min for each servovalve at 210 bar and 15 l/min and 5.25 kW for 30; 30 × 0.25 is 7.5 l/min and 2.625 kW | Maré, read again: the 0.25 l/min at 210 bar is printed, *assumed* for an illustration | accepted; corrects report A's D4, which had called the pressure derived (K7) |
| X5 | On the page image of the Honeywell table the upper block is headed *Maximum Load*, the lower *Minimum Load*; the text layer misplaces a heading | the text layer, read twice in issue 0.1.0, prints *Minimum Load* above the upper block and its repetition; the page image could not be downloaded here | **open**, for the author (decision 8). The values support X: every upper value is at least its lower counterpart (K7). Report A 0.2.0 names the blocks *upper* and *lower* and states the dispute. Closed in issue 0.3.0 on X′1 |
| X6 | D1 is a pair of budgets; 238 minutes; 3.48 and 1.93 kW for flight control, 9.55 and 5.32 kW for the pump; kW consistent with APU outputs labelled in its Table 18 | recomputed (K7); Table 18 not read | accepted; D1 relabelled *budget × duration* and *budget weighted by duration*; the Table 18 support as reported |
| X7 | Chakraborty adopts 10 % of the gear for the nose gear, after a survey's 0.5 % of the aircraft and a breakdown of 8 to 12 %; at 44.1 t and 3 %, 132.3 kg nose and 1,190.7 kg mains | Chakraborty's dissertation, read again: as X says | accepted; corrects report A's D6, whose 220.5 kg was the survey's share (K7) |
| X8 | The ICAS 2022 study is a round trip; 1,740 kJ is a partial sum over the whole duration; two entries of 15 s; no count of movements; withhold the 58 kW and the 23.2 and 145 kW | Johansson et al., read again: as X says; 0.4 of gear efficiency assumed without reference; its tables disagree | accepted; report A 0.2.0 derives no power from it (K7 gives 58 and 29 kW, the sensitivity to the count) |
| X9 | 787: an engine-driven and an electric pump on each of left and right, two electric pumps on the centre, a RAT connection; the reservoir is a separate question | the Boeing slides, read in issue 0.1.0: pumps on all three systems and engine-driven pumps on left and right; the map jumbled in the extraction | accepted in part, A also (correction 2); the exact map as X reads it (figure 52) |
| X10 | J1: a conditional assessment at 1/1000; AMC §7.c's exception before landing; the review's *jam is not tolerated* is no regulatory criterion | AMC 25.671, read in issue 0.1.0; Maré read again: the statement is conditional on an active failure at aircraft level | accepted; J1 reworded; figure 31 keeps the review's statement with its condition |
| X11 | J2 to J4: add CS 25.671(d), controllability with all engines failed, CS 25.699 and AMC §7.e | AMC §7.e read in issue 0.1.0 (D34); (d) and 25.699 not read | accepted in part; J2 and J4 carry (d) and 25.699 as reported; J11 added |
| X12 | CS 25.1351(d) as a criterion: services without crew action, controlled flight, approach and landing, independence, common cause | CS and AMC 25.1351(d), read: as X says; AMC 6.1 gives, as guidance, at least 60 minutes for a source of limited time, at least 30 of them in IMC | accepted; J12, figure 64, *Safety first* |
| X13 | J5 and J7: operational tests, sudden failure of a power unit, interference with gear movement, towing | not read | kept as reported; not applied to J5 and J7 |
| X14 | J8: CS 25.1435(b)(4) calls the fire protection *if a flammable hydraulic fluid is used*; local EHAs are hydraulic elements | (b)(4) not read again | accepted in part; J8 and figure 51 as reported; *Safety first* says the protection depends on the fluid |
| X15 | 25-06-15-SC was a notice; the final was 25-354-SC of 2007, amended as 25-354A-SC in 2011; 25-365-SC in place of 25.1351(d), effective 28 March 2008 | FAA 2007 and 2008 final special conditions, read; the 2011 amendment not read | accepted; figure 50 and S46 corrected; the amendment as reported, read in issue 0.3.0 (X′4) |
| X16 | Safran: 64 and 111 kg per 787-8 and -9 in one brochure, 82 and 107 kg in another; both against a competing brake; up to 2,000 landings between overhauls | the brochure of September 2016, read: 141 lb (64 kg) and 244 lb (111 kg) as *weight optimisation*, with no baseline stated; *lighter than its competitor* elsewhere, without a figure; the second brochure and the product page not read | accepted in part: the figures and the absence of a hydraulic baseline; **not accepted**: that the 64 and 111 kg are against a competitor's brake. Corrects figure 22 of report A, its answer 2 and the label of its D3. X withdraws the comparator in its addendum (X′2) |
| X17 | Figure 30: the 2016 proposal found the separation insufficient on about 30 % of undelivered airplanes and led to AD 2017-15-04; AD 2020-02-12 followed 84 FR 31526 of 2 July 2019; 32 work-hours is an estimate | AD 2020-02-12, read: supersedes AD 2017-15-04, after 84 FR 31526, docket FAA-2019-0442, effective 12 March 2020, 32 work-hours for each EMA replaced at a cost; the 2016 proposal not read | accepted; the 30 % as reported, and no rate of service failures; the proposal read in issue 0.3.0 (X′3) |
| X18 | The patent is US 12,269,582 **B1**, Woodward; passive stowing under prescribed jams; ailerons and opposite spoilers only as the background burden | the patent, read: as X says | accepted; corrects report A's B2 and its reading of the claims (figure 33) |
| X19 | COVADIS and Derrien: 114 hours of flight test; readiness level 6 at the level of the equipment; monitoring anticipates a jam, does not relieve one | Derrien read in issue 0.1.0 for the flight and the hours; the level of the TRL not re-read | accepted in part; figure 32: the hours as read, the level of the TRL as X reads it |
| X20 | Dates: 787-8 EASA 26 August 2011, ANA 26 October 2011; CS100 Canadian certificate 17 December 2015, announced on the 18th; SWISS 15 July 2016; drop unqualified *world first* | the Transport Canada notice, read in issue 0.1.0 (D7); the others not read | accepted in part; figure 67; section 6 row 1 of report A: the order of service as reported, *first* left unsettled |
| X21 | A400M: an EASA civil type certificate of 13 March 2013, superseding a restricted one of April 2012; tag it apart | EASA release, read: as X says | accepted; flag G and figure 66 |
| X22 | Doberstein and Thielecke: a gravity-assisted extension measured near 24–25 s and simulated near 20 s on one figure; normal retraction required under 10 s | the figure is an image; not read | kept as reported; figure 24 says so |
| X23 | Cooper: changes within each technology between two turn rates, not between technologies | the thesis is closed to the fetch tool | kept as reported; figure 39 reworded |
| X24 | ESTER: readiness level 6 for the equipment; a rig campaign and ground tests before an aircraft claim | not read again | kept as reported in part; figure 41 |
| X25 | Flags A to H: A qualified (no unique prescription of C), B and D confirmed, C narrowed (neutral parents exist), E confirmed, F resolved on the pumps, G both cohorts kept, H the denominator stated | the register at `1f1bc47d`, read in issue 0.1.0 | accepted; flags reworded in report A 0.2.0 |
| X26 | Figure 21 and D2: the ratios agree with Chakraborty's Table 7; Eq. 30 and 31 already hold a baseline motor and electronics; the 400 kg of electric taxiing is not established for an installation | the ratios read for report A 0.1.0; Eq. 30 and 31 not re-read | accepted in part; figure 21 completed as X reads it |
| X27 | Figure 12: the FAA trim AD on both A220 variants, the TCCA brake AD on specified -1A11 serials | as report A had them | accepted, A also |
| X28 | Figure 5: 120 kt is a minimum design speed of the RAT, not an operating limit; AD 2023-05-04 traces the loss of backup to cracking of a pump barrel | AD 2016-07-25 as read for report A, an extract; AD 2023-05-04 not re-read for the cause | accepted in part; figure 5: *not an operating limit* as X reads the rule's discussion; the cause not added |
| X29 | 44.1 t is the take-off mass of the requirement mission at P2 of the earlier screening; the reference of 24 November gives 50.0, 39.1 and 38.2 t; none is ratified | the register, read | accepted; D6 carries all four |
| X30 | Absences that can be narrowed: Röben and Aigner on mass; Chakraborty et al. and Lampl on phase power; doors in the MMEL and the A380 JOEB; Warsaw on brakes; Boggero and Denti on gear energy | as section 3.1 (D16, D18, D22, D23, D24, D28, D29) | accepted in part: report A's section 7 narrowed; the figures as reported |
| X31 | One lineage per event: a notice, a maker's release and a supplier's recollection of one certification are one source | — | accepted as method (`P3`) |
| X32 | The KNUs are `NOT_STARTED`; rule 3 asks an evidence reference or a target date for `IN_PROGRESS`; keep L10 and E04; the KNOT stays open | the register, read | accepted; as section 3.9 and section 6 |
| X33 | X's replay: 166 numerical fields of D1 to D8 match at printed precision, on a pasted text | X's script read, then run with `python3 -I` from another folder: on the archived file of report A 0.1.0, 166 match; on report A 0.2.0 it stops at D3, whose rows changed by design | accepted as a replay of issue 0.1.0; it does not check issue 0.2.0, which `act001_derived_figures.py` 0.2.0 does |
| X34 | D7: the ratio of E02 to the mean heat of an accelerate-stop is not an efficiency of anything | — | accepted; the ratio dropped from D7 |

### 3.11 What report A 0.2.0 applies

- The twenty corrections of section 3.4, with corrections 3, 4 and 14 as amended in this issue.
- Every point of section 3.10 decided *accepted* or *accepted in part*, within what was read; points kept as reported carry *as reported* or *as the cross-check reads it* at the figure.
- Four readings of the reviewer's own beyond X: Safran's figures have no stated baseline (X16); the 30 % of undelivered airplanes is X's reading of a proposal not opened (X17); a source of issue 0.1.0 that X replaced with another document is kept, and X's link added as *not opened, not established as the same text* (S8, S9, S14, S37); the authors and dates of sources taken from X or D only where an input gives them.
- Answers 1 to 9, flags A to J, figures 1 to 72, D1 to D8, J1 to J12 and sections 5 to 11 as K7 counts them; the derived block regenerated by `act001_derived_figures.py` 0.2.0, whose `--check` passes on the file.

### 3.12 The addendum to the cross-check (X′), arbitrated

X′ is the addendum of 28 November to X, by the same producer: one lineage with D and X. It amends X16, gives a reading of the page image of the Honeywell table, gives locators for X15 and X17, and proposes dispositions for decisions 8 and 9. *Read* as in section 3.10.

| # | Point of X′, in short | Read for this assessment | Decision |
|---|---|---|---|
| X′1 | Table 2 of NASA/CR-2007-214461/VOL1, printed p. 4, p. 16 of the PDF, inspected visually: *Maximum Load* immediately above the upper grid, *Minimum Load* between the grids, above the lower one; located by the approach row, 2.05 and 22.44 above, 1.14 and 12.44 below; use the printed headings in D1, still as design budgets | the page image not seen here (the download was refused by the network in issue 0.2.0); the locator's four values equal the approach row of the text layer (K7); every upper value is at least its lower counterpart, and above it in 20 of 22 pairs (K7) | **accepted** on X′'s visual reading, with its reader, date and locator recorded: the reading is one lineage with D, which read the same, and is consistent with the values; the text layer misplaces one heading. Report A 0.2.1 heads the blocks as printed. Decision 8 is proposed closed, for the author's ratification |
| X′2 | X withdraws the comparator of X16. The brochure of September 2016 gives up to 64 kg per 787-8 and 111 kg per 787-9 under *Greener Technologies*, the competitor statement in another section; the edition of 2018 gives 82 and 107 kg in the same passage; neither states a reference configuration or a method of weighing; keep each pair with its edition; no range and no electric-against-hydraulic saving follow | the brochure of 2016, read in issue 0.2.0: as X′ says; the edition of 2018: the fetch failed at the site (not retried) | accepted; the pair of 2018 and its date as reported; figure 22 and answer 2 of report A 0.2.1 keep the two editions apart |
| X′3 | The 30 % stands in the discussion of the FAA proposal of 28 December 2016, printed p. 95537, as later checks of undelivered airplanes at Boeing for the clearance of the wiring of spoilers 4, 5, 10 and 11, with no sample count; the final action was AD 2017-15-04; a separate proposal of July 2019 led to AD 2020-02-12, which supports 32 estimated work-hours for each EMA replaced; record the check as X's, keeping A's own read level | the proposal, read: 81 FR 95536, docket FAA-2016-9516; on p. 95537 the 30 % of undelivered airplanes at Boeing, no sample size; its unsafe condition: chafed wiring as a potential source of ignition in the flammable leakage zone, leading to a fire or an explosion. AD 2017-15-04, read: Federal Register 2017-14929, 787-8 and 787-9, effective 25 August 2017, after that proposal, replacing the affected EMAs. The proposal of 2019 not opened; AD 2020-02-12 read in issue 0.2.0 | accepted; read here as well, so figure 30 records the reviewer's reading, and this row records X′'s check beside it. Adds a hazard to *Safety first* of report A 0.2.1 |
| X′4 | The amendment 25-354A-SC is at 76 FR 39763 and concerns sudden engine stoppage | read: 7 July 2011, docket NM362, effective 8 August 2011; a paragraph (e) added to special condition 4: permanent deformation after an engine seizure from a structural failure must not prevent continued safe flight and landing | accepted; a structural condition, not one of actuation; figure 50 and S46 of report A 0.2.1 |
| X′5 | Decision 9: file X beside D in `evidence` as the cross-check of A 0.1.0, with this addendum linked; D and X one lineage; a direct reading keeps its own source, locator, reader and date; keep the file name `…four-reports…`, whose internal title already describes the cross-check | — | accepted as a proposal; nothing is filed here and the register is not touched. Decision 9 is proposed in these terms, for the author's ratification at merge |
| X′6 | The 166-field replay applies to the archived A 0.1.0; the checks of A 0.2.0 belong to its companion, which X′ did not run; L10, E04 and the ruling on ACT need the showing for degraded flight | — | accepted; as X33 and X32. The companion of report A 0.2.1 is `act001_derived_figures.py` 0.2.1 |

Report A 0.2.1 applies X′1 to X′4; X′5 and X′6 bear on the register and on this assessment only.

---

## 4. Recomputed figures

Printed by `act001_assessment_checks.py`. All are `P3`.

<!-- recomputed:begin -->

**K0. The inputs** (hashes of the copies assessed; any change fails the check).

| File | sha256, first 16 | Equal to the hash recorded |
|---|---|---|
| `archive/KNOT-EWTW-ACT-001_research-report_actuation-and-utility-power_2026-11-28_v0.1.0.md` | `5aa47b442f12c93e` | yes |
| `archive/act001_derived_figures_v0.1.0.py` | `8a4fa1f0ab0ba59f` | yes |
| `archive/KNOT-EWTW-ACT-001_research-report_actuation-and-utility-power_2026-11-28_v0.2.0.md` | `e06f666dca79f8f9` | yes |
| `archive/act001_derived_figures_v0.2.0.py` | `c998da51b5c73b87` | yes |
| `act001_report_A_v020_patch.py` | `c0708f6e4d90e689` | yes |
| `KNOT-EWTW-ACT-001_research-report_actuation-and-utility-power_2026-11-28.md` | `00e1c6881e88a1e5` | yes |
| `act001_derived_figures.py` | `5a6a9d9784c227b4` | yes |
| `act001_report_A_v021_patch.py` | `b9d0ede3d522b504` | yes |
| `in_act/7b5f6044-attachment.txt` | `57f438ea95d7bdb7` | yes |
| `in_act_B/7f5d0bab-attachment.txt` | `1cce11d5dbf88fa4` | yes |
| `in_act_C/0a683f89-attachment.txt` | `e5f9952ce7572bdf` | yes |
| `in_act_D/6589a8d3-eWTW-ACT-001_public-research_2026-11-28.md` | `12457e56fbf7ebfd` | yes |
| `in_act_D/9043e453-act001_phase_screen.py` | `6df4b8b20927e7c6` | yes |
| `in_act_D/be84f061-eWTW-ACT-001_phase-screen_2026-11-28.csv` | `5c13849a44b937d3` | yes |
| `in_act_X/1d283360-eWTW-ACT-001_cross-check-A_2026-11-28.md` | `a451f4e5518e4a8d` | yes |
| `in_act_X/99e8160e-act001_crosscheck_A.py` | `307479dde097fec8` | yes |
| `in_act_X/32c98424-eWTW-ACT-001_cross-check-X_source-addendum_2026-11-28.md` | `47cc471328494607` | yes |

**K1. The share of the power to move the surfaces in the essential load** (`P3`, from the register, `ELA-EWTW-ESS-001`, `essential-loads.yaml`: the 20 loads that hold always, at the loads, base case). Assumption 2 of the KNOT gives *over two fifths of the nominal and more than half of the high* to the power to move the minimum set of surfaces, which is L10; the shares are those of L09 and L10 together (statement D1).

| Quantity | Low | Nominal | High |
|---|---|---|---|
| All loads that hold always, W | 1,865 | 4,190 | 10,230 |
| L10, power to move the minimum set of surfaces, W | 600 | 1,500 | 5,000 |
| L09 + L10, the service *flight-controls*, W | 750 | 1,800 | 5,600 |
| Share of L10 alone | 32.2 % | 35.8 % | 48.9 % |
| Share of L09 + L10 | 40.2 % | 43.0 % | 54.7 % |

**K2. Event E04 and the efficiency of distribution, as report D computes them** (`P3`, from the register).

| Quantity | Low | Nominal | High |
|---|---|---|---|
| E04, energy of 20 events of 5 s, kWh | 0.0417 | 0.1111 | 0.2778 |
| L10 plus one E04 at the loads, kW | 2.10 | 5.50 | 15.00 |
| 1 kW at the loads, at the source with 0.9, kW | — | 1.111 | — |
| The same over 30 minutes, kWh | — | 0.556 | — |

**K3. Report D's worksheet, recomputed** (`P3`). The CSV is read as data. Every row of motion and every subtotal is recomputed here: option A in closed form (the mean of |cos| is 2/π), options B and C by a quadrature of 100,000 points, the gear, high lift and steering in closed form.

| Check | Result |
|---|---|
| Rows; windows × options × functions | 864; 18 × 3 × 16 = 864 |
| Rows by status | motion_only_D 162, no_scheduled_motion 438, overlapping_subtotal_D 45, unquantified 219 |
| Unquantified rows with no number | yes |
| Rows of motion and subtotals recomputed within 0.2 % | 207 of 207 |
| Dynamic pressure of every row equal to ISA | yes |

**K4. The tables of report D's section 6, from the recomputation** (`P3`). Surface subtotals by phase, kW mean over the phase and peak; then the ratio of A to B, which the metering law of A sets.

| Phase | A, mean / peak | B and C, mean / peak | A over B, mean |
|---|---|---|---|
| takeoff | 7.81 / 12.27 | 0.071 / 0.23 | 110.7 |
| climb | 7.81 / 12.27 | 0.164 / 0.53 | 47.7 |
| cruise | 3.90 / 6.13 | 0.105 / 0.34 | 37.0 |
| descent | 5.86 / 9.20 | 0.121 / 0.39 | 48.4 |
| final approach | 20.03 / 31.46 | 0.475 / 1.51 | 42.2 |

| Event, one stroke | Option | Mean while moving, kW | Peak, kW | Energy, Wh |
|---|---|---|---|---|
| gear retract | A | 4.018 | 6.312 | 14.511 |
| gear retract | B or C | 2.802 | 5.287 | 10.117 |
| gear extend | A | 4.018 | 6.312 | 14.511 |
| gear extend | B or C | 0.043 | 0.283 | 0.154 |
| high lift | B or C | 6.295 | 9.888 | 34.973 |
| nose steering | B or C | 0.397 | 0.624 | 1.766 |

**K5. Report D's read-across to L10 and E04, from the CSV** (`P3`, class D). Three retained surfaces, 25 min of descent and 5 of approach; twenty windows of 5 s of the final excitation at the pressure of descent, each replacing 5 s of descent.

| Quantity | A | B and C | Register |
|---|---|---|---|
| Baseline of motion over 30 min, kW | 4.189 | 0.102 | L10 0.6 / 1.5 / 5.0 |
| Mean increment during a window, kW | 7.219 | 0.523 | E04 1.5 / 4 / 10 |
| Energy of the twenty windows, kWh | 0.2005 | 0.0145 | 0.0417 / 0.1111 / 0.2778 |
| Peak of the three surfaces during a window, kW | 16.029 | 1.887 | — |

**K6. Arithmetic of figures read for this assessment or given by the reports** (`P3`).

| Figure | Value |
|---|---|
| NASA F-18 aileron EMA, about 26 lb | 11.79 kg |
| The production actuator of the same maximum load, about 17 lb | 7.71 kg |
| Their ratio | 1.53 |
| About 5 hp of maximum output | 3.73 kW |
| 30 A at 270 V DC; a 70 A transient at 270 V DC | 8.10 kW; 18.90 kW |
| Li and Fielding: 275.59 kJ over 12.5 s; 248.22 kJ over 18.8 s | 22.05 kW, 0.0766 kWh; 13.20 kW, 0.0689 kWh |
| Boggero: 1.6 + 8.9 + 8.9 kN·m at 11 °/s, all at once | 3.72 kW |
| Röben's balance of the A320 conversion: +148 −41 −87 −287 −125 kg | -392 kg |
| Report C: 15 kW for 10 s; 30 kW for 15 s (it prints 0.06 to 0.12 kWh) | 0.042 kWh; 0.125 kWh |
| 787 brakes: 32 actuators on 8 wheels | 4 per wheel |
| Register E01, alternate extension: 500 W for 15 s | 2.08 Wh |

**K7. Arithmetic behind the arbitration of the cross-check, and the two issues of report A** (`P3`).

| Quantity | Value |
|---|---|
| sha256 of the text X says it reviewed, against the file of report A 0.1.0 | `c74bfc0af0393aba` against `5aa47b442f12c93e`: different texts |
| Honeywell Table 2: minutes of the segments with a duration | 238 |
| Flight control, upper and lower block: budget × duration, kWh | 13.81 and 7.67 |
| Flight control, upper and lower: budget weighted by duration, kW | 3.48 and 1.93 |
| Electric motor pump, upper and lower: budget × duration, kWh | 37.88 and 21.10 |
| Electric motor pump, upper and lower: budget weighted by duration, kW | 9.55 and 5.32 |
| Upper value at least its lower counterpart (X5); strictly above | 22 of 22; 20 of 22 |
| The locator of X′1 against the approach row as read: FC and EMP, upper then lower | 2.05, 22.44, 1.14, 12.44 against 2.05, 22.44, 1.14, 12.44: equal |
| Servovalves (X4): 30 × 0.25 l/min at 210 bar; 15 l/min at 210 bar | 7.50 l/min, 2.625 kW; 5.250 kW, 0.50 l/min each |
| Nose gear at 44.1 t and 3 % (X7): 10 % of the gear; the survey's 0.5 % of the aircraft; 8 to 12 % | 132.3 kg, mains 1,190.7 kg; 220.5 kg; 105.8 to 158.8 kg |
| ICAS 2022 (X8): 1,740 kJ over 2 × 15 s, the quotient report A 0.1.0 made; over 4 × 15 s | 58.0 kW; 29.0 kW: no count of movements is printed, so neither is a power |
| Safran brochure (X16): 141 lb and 244 lb | 64.0 kg and 110.7 kg, no baseline stated |

| Report A | Figures | Sources listed (withdrawn) | Criteria | Flags | Lines |
|---|---|---|---|---|---|
| 0.1.0 | 51 | 46 (0) | 10 | 8 | 491 |
| 0.2.0 | 72 | 67 (1) | 12 | 10 | 560 |
| 0.2.1 | 72 | 67 (1) | 12 | 10 | 561 |

<!-- recomputed:end -->

---

## 5. What follows for the eWTW (`P3`, no ranking)

- **L10 is a third of the essential load, not two fifths,** and the budget does not change: the narrative of assumption 2 and statement 2 does (K1). Which share moves with the technology depends on where the drive electronics sit, in L09 or in L10.
- **Option A with electric pumps has a precedent and a common cause.** The ATR 72 flies it, and lost both systems when its generators were switched off (D4). In the eWTW, whose every source is electric, an option-A system that must stay powered after the loss of normal generation puts its pump, or stored pressure, on the essential source, and that pump's draw stands where L10 stands.
- **No family can count on differential thrust to replace a jammed surface** under AMC 25.671 §7.e (D34). The coupling note with `KNOT-EWTW-PRP-001` needs that reading before distributed propulsion is credited.
- **The missing input is the same for every family:** the minimum set of surfaces after the loss of normal generation, with its authority, its hinge loads and its duty. D's worksheet shows that without it the metering law, not the hardware, sets the comparison (K4, K5).
- **The cross-check changes no figure of the eWTW.** Every point of X is on the reading of a source, a boundary or a wording; L10 and E04 stay as the register holds them (X32).
- **Gear energy has three references now,** none for the eWTW: Boggero's moments for a 45 t regional, Li and Fielding's estimated energy for one leg of a 238 t design, and D's class-D strokes at 44.1 t (K4, K6). E01, the alternate extension, is a different function and stays as the register holds it.

---

## 6. Plan proposed for the register

Not executed. On the author's go, and after his rulings below, as for `KNOT-EWTW-ECS-001`:

1. A research record `KNOT-EWTW-ACT-001_actuation-and-utility-power_<date>.md` in `evidence`, built by a script from report A 0.2.1, this assessment and a source text, with a trace for every row.
2. If the author admits it, `PHS-EWTW-ACT-001/` with byte copies of D's script and CSV and a README of its assumptions and limits.
3. `KNOT-EWTW-ACT-001.yaml`: the three KNUs as in 3.9, `start_date` and `evidence_refs`; assumption 2 reworded to *L09 and L10 together are over two fifths…; L10 alone is about a third*; assumption 3 rewritten on the Boeing presentation and the Parker brochure, effectivity open; the coupling note with `KNOT-EWTW-PRP-001` given the reading of AMC 25.671 §7.e; the taxonomy field only as the author rules on flag E.
4. Criteria J1 to J12 of report A 0.2.1 as mandatory and `PROPOSED`, each with its applicability; the fuel on the scoring mission as the first proposed tradable criterion, its margin to be approved.
5. A dated note on the essential-loads analysis: statement 2 reworded on its own figures, no input changed; the caution of D on counting E04 twice; the read-across of D as a class-D sensitivity, if the worksheet enters.
6. The register README and the model README: section, counts, agenda, revision rows.
7. Nothing in the taxonomy: flags A, B and C are for its owner.

**Decisions for the author:**

1. Whether D's worksheet enters as a candidate of class D.
2. The readings of flags A to E of report A, and of the two new ones: flag I (assumption 2 and statement 2) and flag J (AMC 25.671 §7.e against the coupling with PRP and model README row 7).
3. The wording of assumption 3, with the 787's pumps and reservoirs.
4. Which doors the question means, and whether `052` and `068` enter the taxonomy field.
5. The states of the three KNUs.
6. Who sets the minimum set of surfaces after the loss of normal generation, which every figure of `-02` waits for.
7. For the authority, not the author: the basis for jams just before touchdown, EASA's §7.c or the FAA's (c)(3)(ii).
8. The labels of the Honeywell table (X5): proposed closed in issue 0.3.0 as *Maximum Load* above and *Minimum Load* below, on the visual reading of printed page 4 by the producer of X, recorded with its locator (X′1). For the author: ratify, or ask a reading outside the lineage of D and X.
9. Whether X enters the evidence folder beside D, as a check of report A with its script, recorded as one lineage with D. Proposed in issue 0.3.0 as X′ words it: X and its addendum beside D, as the cross-check of A 0.1.0; each direct reading with its source, locator, reader and date; the file name of this assessment kept (X′5).

---

## 7. Open

- The minimum set of surfaces after the loss of normal generation, its authority and its duty.
- The power source of the 787's trim actuator, and the A220's.
- Measured masses and draws of electric actuators against hydraulic ones at flight-control size, and a weighed shipset with the hydraulics removed.
- The rules not read: CS 25.1309, CS 25.1351 to 25.1365, CS 25.863, CS 25.1316 and 25.1317, CS 25.783, CS 25.629, CS 25.699; Amendment 28 and NPA 2026-03.
- The figures D reports from sources not read here, and the RWTH and Chakraborty texts that could not be fetched.
- The order of precedence and the thresholds, for the authority.
- The ratification of decisions 8 and 9 (X′1, X′5), and the points of X kept as reported: X11 for (d) and 25.699, X13, X14, X19, X20 but for the CS100, X22 to X24, X26; the Safran edition of 2018 (X′2).
- The configuration of the main gear and distributed propulsion, through `KNOT-EWTW-MLG-001` and `KNOT-EWTW-PRP-001`.

---

## 8. Sources read for this assessment

Each was read on 2026-11-28 through a fetch tool, unless the line says otherwise.

- Boeing, T. Dodt, *Introducing the 787*, ISASI and ESASI Lisbon, 2011, slides 28–29. https://ata-divisions.org/S_TD/pdf/other/IntroducingtheB-787.pdf
- Parker Aerospace, Hydraulic Systems Division, *Bootstrap Reservoirs*, undated. https://www.parker.com/content/dam/Parker-com/Literature/Hydraulic-Systems-Division/HSD-literature-files/HSD_Bootstrap-Reservoir.pdf
- AAIU Ireland, report 2018-020, ATR 72-212A EI-FCY, Cork, 24 August 2016, published 27 December 2018. https://aaiu.ie/sites/default/files/report-attachments/Report%202018-020_0.pdf
- S. C. Jensen, G. D. Jenney, B. Raymond and D. Dawson, *Flight Test Experience With an Electromechanical Actuator on the F-18 Systems Research Aircraft*, NASA H-2425, October 2000. https://ntrs.nasa.gov/api/citations/20010039533/downloads/20010039533.pdf
- B. Aigner et al., *Assessment of Electromechanical Flight Control Actuators with Regard to Direct Operating Costs*, DLRK 2016 (figures not in the extracted text). https://www.dglr.de/publikationen/2016/420171.pdf
- W. Li and J. P. Fielding, *Preliminary Study of EMA Landing Gear Actuation*, ICAS 2012, paper 109. https://icas.org/ICAS_ARCHIVE/ICAS2012/PAPERS/109.PDF
- FAA, *System Safety Assessments*, final rule, Amendment 25-152, Federal Register 2024-18511, 27 August 2024. https://www.govinfo.gov/content/pkg/FR-2024-08-27/pdf/2024-18511.pdf
- EASA, Easy Access Rules for CS-25, AMC 25.671 §§7.c and 7.e. https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=24
- EASA, Easy Access Rules for CS-25, CS 25.735(b)(1) and (h), CS 25.745(c). https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=25
- Embraer, Phenom 300EV triple certification, 25 August 2026. https://embraer.com/media-center?detail=28160&mediatype=NEWS
- F. Schettini, E. Denti, G. Di Rito and R. Galatolo, *Simulation of an All-Electric Flight Control System for the Evaluation of Power Consumption*, ICAS 2014. https://www.icas.org/icas_archive/ICAS2014/data/papers/2014_0897_paper.pdf
- A. Mak and J. Meier, NASA/CR-2007-214461/VOL1, Table 2, read again. https://ntrs.nasa.gov/api/citations/20070014605/downloads/20070014605.pdf
- Transport Canada, notice of the CS100 type certificate. https://tc.canada.ca/sites/default/files/migrated/feedback_1_2016_en.pdf
- C. Cabaleiro de la Hoz, M. Fioriti and L. Boggero, *Performance and Reliability Evaluation of Innovative High-Lift Devices for Aircraft Using Electromechanical Actuators*, Aerospace 11(6) 468, 11 June 2024 (tables not extracted). https://www.mdpi.com/2226-4310/11/6/468
- Safran, *Boeing 787 electric brake*, undated, Paris Air Show 2017. https://www.safran-group.com/news/boeing-787-electric-brake-advanced-technology-meets-airline-requirements-2017-06-22
- J. Rücker and D. Scholz, *The Airbus A220 from a Pilot's Perspective*, HAW Hamburg, 6 June 2024, for its licence (synoptic not extracted). https://www.fzt.haw-hamburg.de/pers/Scholz/dglr/hh/text_2024_06_06_A220.pdf
- Not read: T. Röben, RWTH 2018 (a loading page); I. Chakraborty et al., Proc IMechE G, author manuscript (a link too long for the fetch proxy).
- From the register, at `1f1bc47d`: `ELA-EWTW-ESS-001/essential-loads.yaml` and `README.md`, `KNOT-EWTW-WNG-001.yaml`, `AMPEL360-KNOT-CM-004` rules 15 to 19, `model-context.yaml`.

**Read for issue 0.2.0,** on 2026-11-28, through a fetch tool:

- Safran Landing Systems, *Boeing 787 Dreamliner Electric Brake*, brochure, September 2016. https://www.safran-group.com/download/media/2307
- Woodward, Inc., US 12,269,582 B1, *Electromechanical aircraft spoiler*, granted 8 April 2025. https://patents.google.com/patent/US12269582B1/en
- FAA, special conditions 25-354-SC, Boeing 787-8, Federal Register 07-3689, 30 July 2007. https://www.govinfo.gov/content/pkg/FR-2007-07-30/pdf/07-3689.pdf
- FAA, special condition 25-365-SC, operation without normal electrical power, Federal Register E8-3714, 27 February 2008. https://www.govinfo.gov/content/pkg/FR-2008-02-27/pdf/E8-3714.pdf
- FAA, AD 2020-02-12, Federal Register 2020-02202, 6 February 2020. https://www.govinfo.gov/content/pkg/FR-2020-02-06/pdf/2020-02202.pdf
- EASA, *EASA certifies Airbus A400M*, 13 March 2013. https://www.easa.europa.eu/en/newsroom-and-events/press-releases/easa-certifies-airbus-a400m
- EASA, Easy Access Rules for CS-25, CS and AMC 25.1351(d). https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=43
- W. Li and J. P. Fielding, ICAS 2012, paper 109, §2.2 and Tables 2 and 4, read again. https://icas.org/ICAS_ARCHIVE/ICAS2012/PAPERS/109.PDF
- D. van den Bossche, ICAS 2006, read again. https://icas.org/ICAS_ARCHIVE/ICAS2006/PAPERS/048.PDF
- J.-C. Maré, Actuators 10(9), 233, 2021, §2.1.3, Fig. 12 and the passages on jams and fluid, read again. https://www.mdpi.com/2076-0825/10/9/233
- A. Johansson, M. Yildiz and L. Bertling-Tjernberg, ICAS 2022, paper 0506, read again. https://www.icas.org/icas_archive/ICAS2022/data/papers/ICAS2022_0506_paper.pdf
- I. Chakraborty, PhD thesis, Georgia Institute of Technology, 2015, the sizing of the landing gear and the brakes. https://core.ac.uk/download/77095958.pdf
- Not read: the Cooper thesis (closed to the fetch tool); the page image of the Honeywell table (download refused by the network); every link of X marked *not opened* in report A 0.2.0.

**Read for issue 0.3.0,** on 2026-11-28, through a fetch tool:

- FAA, proposed AD for Boeing 787 airplanes, 81 FR 95536, 28 December 2016, docket FAA-2016-9516, discussion on p. 95537. https://www.govinfo.gov/content/pkg/FR-2016-12-28/pdf/2016-30419.pdf
- FAA, AD 2017-15-04, Federal Register 2017-14929, 21 July 2017. https://www.govinfo.gov/content/pkg/FR-2017-07-21/pdf/2017-14929.pdf
- FAA, amended special conditions 25-354A-SC, Boeing 787-8, 76 FR 39763, 7 July 2011. https://www.govinfo.gov/content/pkg/FR-2011-07-07/pdf/2011-16295.pdf
- Not read: the Safran brochure of 2018 (the fetch failed at the site); the FAA proposal of 2 July 2019; the page image of the Honeywell table, whose headings rest on X′.

---

## 9. What changed, and what stays open

**Changed in issue 0.3.0.** The addendum to the cross-check arbitrated in six rows (section 3.12); decision 8 proposed closed on X′'s visual reading, decision 9 proposed as X′ words it, both for ratification; three sources read; report A corrected to 0.2.1 with its companion 0.2.1; the checks extended to the third issue of report A and to the locator of X′1 (K0, K7). Nothing in the register was touched. L10 and E04 are unchanged, and the KNOT stays open.

**Changed in issue 0.2.0.** The cross-check of report A arbitrated in 34 rows (section 3.10); corrections 3, 4 and 14 amended; decision D21 reopened on the labels of the Honeywell table; report A corrected to 0.2.0 (section 3.11); twelve sources read; the checks extended to both issues of report A and to the arithmetic of the arbitration (K0, K7); two decisions added for the author (8 and 9). Nothing in the register was touched. L10 and E04 are unchanged, and the KNOT stays open.

**Changed in issue 0.1.0.** Four reports assessed against the brief and their sources; 45 statements of D, 25 of B and 23 of C arbitrated; twenty corrections proposed to report A; sixteen sources read; D's worksheet replayed and every row of motion recomputed; two new flags, I and J; a plan for the register and seven decisions set out for the author.

**Open.** Section 7, and the author's decisions of section 6.

---

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-28 | First issue |
| 0.2.0 | 2026-11-28 | Cross-check of report A (X) added to the inputs and arbitrated (3.10); what report A 0.2.0 applies (3.11); *Safety first*, independence and fetches updated; D21 reopened on the labels; corrections 3, 4 and 14 amended; X16 added to 3.7; section 5 gains a line; decisions 8 and 9; sources read for 0.2.0; K0 extended, K7 added (companion 0.2.0) |
| 0.3.0 | 2026-11-28 | Addendum to the cross-check (X′) added to the inputs and arbitrated (3.12); X5, X15, X16, X17 and D21 annotated; *Safety first*, fetches, in brief, decisions 8 and 9, open points and sources read updated; report A at 0.2.1; K0 and K7 extended (companion 0.3.0) |
| 0.3.1 | 2026-11-28 | Correction: steps 1 and 4 of section 6 named report A 0.2.0; they name 0.2.1, the issue the research record is built from. Section 3.7 no longer lists the min–max reading of D21 as not accepted, which issue 0.3.0 had accepted (X′1) |
