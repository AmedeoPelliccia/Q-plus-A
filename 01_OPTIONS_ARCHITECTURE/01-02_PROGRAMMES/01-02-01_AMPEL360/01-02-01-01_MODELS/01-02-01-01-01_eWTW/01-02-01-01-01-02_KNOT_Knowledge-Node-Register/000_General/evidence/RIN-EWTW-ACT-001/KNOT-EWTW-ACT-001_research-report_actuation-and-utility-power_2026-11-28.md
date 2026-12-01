# Research report — actuation and utility power

| | |
|---|---|
| Document ID | `RR-KNOT-EWTW-ACT-001_2026-11-28` — provisional. The register read defines no identifier for a research report; the file name follows its evidence folder |
| Version | 0.2.1 · 2026-11-28 · corrected after the assessment `RA-KNOT-EWTW-ACT-001_2026-11-28` 0.3.0 and the addendum to the cross-check of the same day; issue 0.2.0 after the assessment 0.1.0 and the cross-check |
| Status | Research report. Not arbitrated, not a research record. Nothing in it is ratified |
| KNOT | `KNOT-EWTW-ACT-001` Actuation and utility power, as attached to the request. The attachment equals the file on the heads of pull requests #75 (`10212452`), #82 (`f19f74db`), #83 (`0bcb2e83`) and #84 (`1f1bc47d`), but for its CRLF line endings and the newline at the end; it is not on `main` (`19a5d91b`) |
| Serves | `KNU-EWTW-ACT-001-01` (five questions), `-02` (two) and `-03` (two): nine questions, answered in that order |
| Brief | `model-context.yaml`, the KNOT and its three KNUs, as the register defines a brief |
| Register read | `AmedeoPelliccia/Q-plus-A`, branch `claude/ewtw-ecs-cooling-cycle-research` at `1f1bc47d`, on 2026-11-28 |
| Produced by | Claude (Opus 5.5), 2026-11-28. Issues 0.2.0 and 0.2.1 by the same, after an assessment of four reports, a cross-check of issue 0.1.0 by the producer of one of them, and that cross-check's addendum; the revision history lists what changed |
| Companion | `act001_derived_figures.py` 0.2.1: every derived figure of section 4. `--check` with this file passes |

This report is a reading of public sources, written in our own words. It recommends no option and states no conformity of the eWTW with any rule. The aircraft is a concept: no figure here is measured on it, and no figure of another aircraft is a figure of the eWTW. A figure marked *as reported* was taken from another report or from the cross-check and not opened by the producer of this one.

**Safety first.** Nothing below trades a criterion of section 5.1 against mass, power, fuel or cost. Seven findings bear on persons before any preference. *A jam.* The rule asks continued safe flight and landing after a jam of a control surface at any position normally met, from take-off to landing, together with further failures of a combined probability of 1/1000 or less (figure 26); for the maker of the A380 the probability of a jam of an EMA on a primary surface was hard to predict and substantiate, while an EHA with a by-pass could be shown to make it extremely improbable (figure 29). A jam is not only an electric matter: on the A220, water that freezes in the nut housing of the trim actuator's ballscrew can jam it at the end of cruise, which the FAA says could result in loss of control (figure 12). *No differential thrust for manoeuvring.* The guidance gives differential engine thrust no credit for manoeuvring after a failure or jam of the flight controls; it may hold lateral and directional trim after the recovery (figure 63). *The loss of the power sources.* On the 787 the backup hydraulic power for the flight controls comes from a ram air turbine, whose failure in an all-engine-out event would, by the FAA, result in loss of control (figure 5). On an ATR 72, whose hydraulics are pressurised by electric pumps alone, both main systems were lost when the crew switched off both AC generators in a smoke procedure: the gear came down by gravity and braking was left to the emergency accumulator (figure 54). Unless the loss of normal generation is shown extremely improbable, the rule asks an independent alternate supply for the services needed to finish the flight and land (figure 64). *The gear and the brakes after a failure.* The gear must come down after any reasonably probable failure of its normal system or the loss of any single source of energy (figure 47). After the failure of a connecting element or the loss of one source of brake energy, the braked roll must not exceed twice the braked roll obtained in determining the landing distance; where stored energy is credited, its usable amount is indicated and it gives six full applications with anti-skid off and a full stop with anti-skid on (figure 48). *A count of actuators is not a count of channels.* On a 787 an internal failure of one electric brake actuator affected a whole brake controller (figure 68, as reported). *Damage and wiring.* On the 787, debris from a tyre or wheel could take the braking of one main truck and the nose-wheel steering (figure 7), and the wiring of its spoiler actuators chafed for want of separation, which the FAA treats as a potential source of ignition in a flammable leakage zone (figure 30). *Heat and fluid.* Electric actuators reject their losses where they stand: the aileron EHAs of the A380 needed added cooling at ISA+35, the ventilation still to be tested when the paper was written, while the units started at −55 °C with no added heating (figure 20). A central hydraulic system carries its fluid through the aircraft, over 200 kg on an A320 (figure 16); the fire protection its rule calls for depends on a fluid not yet chosen (figure 51).

---

## How to read it

- **Planes.** `P1` a norm or established engineering. `P2` an assumption or a doctrine of the programme. `P3` a derivation or a hypothesis of this report. A statement of plane 2 or 3 is never given as plane 1.
- **Read.** `page`: the page or the text of the PDF was read through a fetch tool, which answers questions on the text and does not return it. `extract`: only the passage a search returned was read. `reported`: taken from someone else's account. `as reported`: taken from another report or from the cross-check of issue 0.1.0, not opened here. `◐`: read in part.
- **Status.** The words of the exit of `KNU-EWTW-ACT-001-01`: *measured*, *published* or *estimated*; then *demonstrated*, in test or in service, or *projected*, and by whom. A study or a method that computes a figure gives an *estimated* figure. A maker's figure that the reading cannot trace to a test is *published, maker's claim*. No readiness level is given unless a source gives it.
- **Words.** A *power control unit* (PCU, servocontrol) is a hydraulic actuator fed from a central system. An *electro-hydrostatic actuator* (EHA) carries its own electric motor, pump and fluid and needs no central lines; an *electrical backup hydraulic actuator* (EBHA) is fed from a central system normally and works as an EHA when that system is lost. An *electromechanical actuator* (EMA) moves the surface through gears and a screw, with no fluid. An *engine-driven pump* (EDP) is driven by an engine gearbox; an *electric motor pump* (EMP) by an electric motor. A *power transfer unit* (PTU) moves power from one hydraulic system to another. A *jam* is a failure that fixes a surface or an actuator in place.
- **Units.** SI. Pressures in psi and bar are converted in table D3. Where a source prints no unit, the report says so.

```mermaid
flowchart LR
  subgraph FUN["Actuated functions, where the taxonomy houses them"]
    PFC["Primary surfaces<br/>027-120 · 027-220 · 027-320"]
    SPL["Spoilers and air brakes<br/>027-620 · 027-650 · 027-680"]
    HLT["High lift and trim<br/>027-510/530 · 027-810/830 · 027-410/430<br/>no powered-actuation node (flag B)"]
    LG["Extension and retraction<br/>032-300 to 032-350"]
    BRK["Brakes 032-400 to 032-490<br/>Steering 032-500 to 032-530"]
    DOR["Doors<br/>052, or gear doors 032-120 · 032-220 (flag E)"]
  end
  subgraph OPT["Options of the KNOT, all footprints at 029 (flag D)"]
    A["A central hydraulics<br/>electric motor pumps<br/>029-100 · 029-110 · 029-120"]
    B["B local electro-hydraulic units<br/>EHA, zonal packs<br/>029-900-300"]
    C["C electromechanical actuators<br/>029-900-100 · -500 · -700"]
  end
  NET["Electrical network 024<br/>normal and after its loss<br/>KNOT-EWTW-SRC-001, -ESS-001"]
  GEN["Turbogenerator offtake 068<br/>coupling KNOT-EWTW-GEN-001"]
  NET --> A
  NET --> B
  NET --> C
  GEN -.->|only if a pump is driven by the turbogenerator| A
  A --> FUN
  B --> FUN
  C --> FUN
```

---

## 1. Answers

**Question 1 — what powers each function, and from how many independent sources.** On the transports of the first clause that were read, ailerons, elevators and rudders are moved hydraulically in normal operation, with electric actuators as standby or backup; the only primary surfaces moved electrically in normal operation are two spoiler pairs of the 787. Electric actuation stands beside hydraulics, not in place of it. The transports enter the clause by type certificate: the CS100, first of the A220 family, on 17 December 2015 (figure 67, read); the 787-8 on 26 August 2011, the A350-900 on 30 September 2014, the E190-E2 on 28 February 2018 and the A380 in 2006, as reported (figure 67); the A400M, a military transport, holds a civil EASA type certificate of 13 March 2013 (figure 66). The 787 has three independent hydraulic systems at 5,000 psi (34.5 MPa, D3): left and right power flight controls, wing spoilers and their thrust reversers; the centre system also the landing gear, slats, flaps, spoilers and the nose gear (figure 1). Engine-driven pumps serve its left and right systems and electric motor pumps all three, with a ram air turbine on the centre (figure 52), and its reservoirs are bootstrap reservoirs pressurised by pump pressure (figure 53). Hydraulic actuators position its ailerons, flaperons, elevators and rudder (figures 3, 4); the RAT gives backup hydraulic power for the flight controls (figure 5); two of its seven spoiler pairs fly on electromechanical actuators (figure 3) and its wheel brakes are electric (figure 6). The A380 has two hydraulic and two electrical power systems for its flight controls, with hydraulic servocontrols normally active and EHAs or EBHAs on standby (figure 8); the A350 two hydraulic circuits at 5,000 psi in place of three at 3,000 psi, one removed thanks to its EHAs and EBHAs (figure 9); the A400M EHAs on elevators and ailerons and EBHAs on the rudder (figure 10). The A220 brakes electromechanically, emergency and parking brake included (figure 11). The E2 has engine-driven pumps, AC electric motor pumps and PTUs, and high lift with hydraulic actuators and EMAs (figure 13). Of the regionals that enter by the clause of 70 to 130 seats, which has no date, the ATR 72 pressurises its Green system, for gear and normal braking, and its Blue system, for flaps, ground steering, emergency and propeller brakes, each by an AC electric pump on a generator of its own, with an auxiliary Blue pump on a DC bus (figure 54), and its rudder and pitch controls are mechanical linkages (figure 14) — a transport in service whose hydraulics are pressurised by electric pumps alone, which is option A. The Q400 has two 3,000 psi systems with engine-driven pumps, a PTU and a standby power unit, its No 1 system powering flight controls, flaps, inboard roll spoilers and brakes, mechanically linked ailerons (figure 15), and, as reported, a third system with a DC motor pump for the elevator (figure 71). No transport read retracts its gear electrically (figure 40). The sources read give no power source for the trim actuators of the 787 and the A220 (figures 4, 12); three other reports call the 787's electromechanical. Doors are given only as reported: the 787's cargo doors with electric and manual modes, the Q400's passenger door manual, the A380's cargo doors hydraulic with electric generation on the ground and its passenger doors electric with manual and emergency modes (figure 72). Table T1 sets this out by function and aircraft.

**Question 2 — what EHAs and EMAs of flight-control size weigh and draw against the hydraulic actuators they replace.** Every pair read puts the electric actuator above the hydraulic one in mass. On the A380 the EHA is twice the weight of the adjacent hydraulic actuator, and the saving of the system is called very significant, without a figure (figure 20). On an F-18 research aircraft the aileron EMA weighed about 26 lb, 11.8 kg, against about 17 lb, 7.7 kg, for the production actuator of the same maximum load, a ratio of 1.53 (figure 55, D3); the same paper calls the EMA lighter than an equivalent EHA. On a rig, an aileron EHA and an aileron EMA of the same stroke and about 44 kN weighed 10 and 15 kg, as reported (figure 56). One conceptual-design method takes 2.2 kN/kg for an EHA, 2.4 kN/kg for an EMA and 3.8 kN/kg for a PCU, so 4.55 and 4.17 kg against 2.63 kg for 10 kN, and 0.70 to 0.76 kW/kg for an electric motor pump against 3.20 to 3.80 kW/kg for an engine-driven pump (figure 21, D2): ratios of a method, not data of products. A review gives about 1 kg per N·m of motor-shaft torque, an order of magnitude, against hinge torques of up to about 200 N·m at an A320 aileron drive and over 7,000 N·m for nose-wheel steering (figure 17). At the level of the aircraft, one modelled A320 conversion to two electric channels and one remaining hydraulic system saves about 390 kg across a boundary that leaves out the electrical supply to the actuators, as reported (figure 57); the A350 removes one circuit and claims a significant cut in parts (figure 9); a review gives over 200 kg of fluid on an A320 and pipes, fittings and brackets that can weigh twice the equipment on a double-deck aircraft, neither of them net removable mass (figure 16), and 350 bar in place of 210 bar saving about 20 % of the hydraulic system's weight on the A380 (figure 8). No source counts the pumps, lines and reservoirs removed for an aircraft of this class. On draw: the review's 80 to 90 % at full load and 40 to 60 % at a fifth of it are the mechanical efficiency of a roller-screw transmission on a rig, so 1.11 to 2.50 kW at the motor shaft for each kW at the rod (figure 18, D8); the motor and the drive come on top, the inverter typically above 95 %, and actuators work on average below 10 to 30 % of their rated power. The A380 EHA was about 75 % efficient overall at ambient and 50 % at −40 °C, at half its maximum power (figure 20). A central system loses power through its servovalves: the review prints 0.25 l/min for each at 210 bar, and 15 l/min and 5.25 kW for 30 of them, which do not agree (figure 19, D4). For the 787's electric brake its maker claims a weight optimisation of up to 64 kg per 787-8 and 111 kg per 787-9 in a brochure of September 2016, and of 82 and 107 kg in an edition of 2018, as reported, neither stating its reference configuration; each pair stands with its edition, and together they make no range and no installed saving against a hydraulic brake (figure 22, D3). Two EMAs on a regional aileron were expected by an EU project to save 150 kg and 4 % of fuel (figure 23).

**Question 3 — the jam of an EMA on a primary surface, and which primary surfaces fly on EMAs.** The rule asks that the aircraft be capable of continued safe flight and landing after a jam at any position normally met from take-off to landing, together with additional failures of a combined probability of 1/1000 or less: a conditional assessment that sets no allowed rate of jams (figure 26). EASA's guidance allows exceptionally that a jam just before landing be shown extremely improbable, and in-service data with its agreement, and says nothing specific to EMAs (figure 27); the FAA rule of 2024 allows jams just before touchdown to be left out where their risk is minimised to the extent practical (figure 62). The rules on stability augmentation, trim and high lift add their own cases (figure 28). The certified answer read is to keep the EMA off the surfaces whose jam is not tolerated, or to use a fluid actuator that can be by-passed: the A380 used EHAs, whose jam could be shown extremely improbable when properly by-passed, found the jam of an EMA on a primary surface hard to predict and substantiate, and needed no new special condition (figure 29). A review states that a jam is not tolerated where it causes an active failure at aircraft level, as on primary flight controls, steering and extension and retraction (figure 31). The only primary surfaces in service on EMAs found are two of the seven spoiler pairs of the 787, which the FAA review calls the first such use on a production civil transport (figure 3); the review records findings on their resolver and their motor brake, and directives followed on chafing of their wiring (figure 30). A light business jet, the Phenom 300EV, was certified on 25 August 2026 with a rudder-by-wire; its supplier calls the actuator electromechanical and service is planned for 2028, both as reported (figure 65). An aileron EMA flew 114 hours on an A320 test aircraft from 2011, at a readiness level of 6 for the equipment by its authors, with monitoring meant to detect degradation, not to free a jam already present (figure 32); earlier flight tests flew an EMA on a C-141A aileron and on an F-18 aileron (figures 34, 55). A patent of 2025 describes a spoiler EMA that, jammed or unpowered, lets air loads stow the surface and not deploy it (figure 33): an applicant's design, not a certified basis.

**Question 4 — average and peak electrical power of actuation by phase.** One published load table by phase was found for an aircraft near this class: a 90-passenger more-electric regional jet studied by Honeywell for NASA (figure 35). It prints two blocks of design budgets by segment, *Maximum Load* above and *Minimum Load* below, and no unit (kW taken); the headings are those the producer of the cross-check read on the page image, where the text layer misplaces one (section 6). At Maximum Load it gives flight controls 2.05 kW in take-off, cruise and approach, 9.09 kW in taxi and 11.14 kW with the high lift moving, and an electric motor pump of 5.56 to 22.44 kW whose use the table does not state. Weighted by the 238 minutes from taxi-out to taxi-in, the budgets at Maximum Load are 3.48 kW for flight controls and 9.55 kW for the pump, and those at Minimum Load about half (D1): budgets held over segments, not measured means or transient peaks. A model of a 737-800 class aircraft gives electrical phase means of primary and secondary actuation from 0.46 kW in take-off to 3.48 kW in landing and 4.96 kW in turbulent cruise, and 51 kW of mechanical corner power in a one-engine-inoperative crosswind landing, as reported (figure 60). A regional all-electric flight-control model reached about 20 kW by synchronising the demand of thirteen surfaces at 100 m/s and a load factor of 2.5, a coincidence made on purpose (figure 59). A study of an A320-like round trip gives 62.5 kW of AC actuator power and 4 kW of DC flight-control power, both in cruise, in tables that do not agree with each other (figure 36). Two methods treat pumps and hinge moments (figures 37, 38), and a thesis compares the energy of each technology between two turn rates, not the technologies with each other, as reported (figure 39). Against these the register holds L10, 1.5 kW nominal averaged over descent and approach for the minimum set of surfaces, which is 0.73 and 1.32 of the flight-control budget at Maximum and at Minimum Load in approach, and 0.061 and 0.110 of that budget with the whole pump, a lower bound since the pump's share for the surfaces is unknown; and E04, 4 kW in peaks (D5). No analysis read gives the electrical peaks of the surviving actuators of a 100-seat aircraft in descent and approach.

**Question 5 — which transports brake or retract their gear electrically, with what experience.** Two transports brake electrically: the 787, with brakes of two makers, and the A220, with the Ebrake, flown first on a Global 5000 test aircraft in 2008 (figures 6, 11). By the dates reported, the 787 entered passenger service first, on 26 October 2011, and the CS100 on 15 July 2016 (figure 67); claims of being first by product or by flight test differ and are not settled here (section 6). Experience in service is known through directives and one investigation: on the 787 the risk that debris takes the braking of one main truck and the steering (figure 7), a parking brake and alternate pitch trim module that may disengage (figure 30), and an internal failure of one brake actuator that affected a whole controller, as reported (figure 68); on the A220 a degraded anti-skid on contaminated runways of specified A220-300 aircraft (figure 12). One maker claims up to 2,000 landings between overhauls, without the population behind it, as reported (figure 22). No transport of the class retracts its gear electromechanically; gear EMAs of low power are in service, the first EASA certification of gear EMAs was for a VTOL aircraft (figure 40), and two smaller aircraft, the PC-12/47E and the Eclipse 500, move their gear by electric actuators, with a directive on corrosion and uncommanded retractions from voltage transients, as reported (figure 69). An EHA for a nose gear reached a readiness level of 6 for the equipment, with an aircraft-representative rig campaign still to come (figure 41); EU projects worked on electric main gears (figure 42); a rig study found the direct substitution of its gear actuators by EMAs not useful for its geometry (figure 24).

**Question 6 — how hinge moments and surface rates become actuator power at concept stage, and the duty cycles of descent and approach.** The method read takes the hinge moment as dynamic pressure times surface area, chord and a hinge-moment coefficient, at design cases set by the rules on manoeuvring loads for the ailerons and the elevators and on minimum control speed and lateral loads for the rudder; the spoiler at a drag coefficient of 1.5 to 1.8 and 38° in flight; the trim at about 17.5° of travel at about 1°/s; and the mean power of a sinusoidal motion as a fraction 2/π of the corner power, scaled by the ratio of peak to maximum rate and by efficiency (figure 43). The output power is the signed hinge moment times the hinge rate, or the rod force times the rod speed, and holding a load can cost power at zero speed (`P1`). Another method writes the hinge moment the same way and adds friction and efficiency, for a two-seat aircraft (figure 38); a third sizes hydraulic pumps from flow and pressure at 85.5 % efficiency (figure 37). For duty cycles: the review's below 10 to 30 % of rated power on average (figure 18); the budgets by segment of the one load table (figure 35, D1); and, as reported, excitations of 0.30 Hz in descent and landing in one model and 0.40 Hz on final approach in another (figure 60). Their use on the eWTW is an assumption.

**Question 7 — power and energy of the extension and retraction of a gear of this class.** No figure for a gear of 100 seats was found. For one main leg of 3,767 kg of a 238 t design, retraction was required in 15 s and calculated at 12.5 s and 275.59 kJ of electrical energy with two motors, and at 18.8 s and 248.22 kJ with one, means of 22.05 and 13.20 kW; 14.23 and 14.24 kW are the motors' maximum outputs (figures 45, 61, D6). A study of an A320-like round trip gives 1,740 kJ for the gear over the whole duration, with intervals of 15 s for extension and for retraction and no count of movements: no power follows from it (figure 36). The method takes the gear at about 3 % of the aircraft's mass and adopts 10 % of the gear for the nose gear, the mean of a breakdown of 8 to 12 %, after citing a survey's 0.5 % of the aircraft, with retraction in 20 s and a mechanical efficiency of 0.80 (figure 44); at the masses of the register these shares give 1,146 to 1,500 kg of gear and 115 to 150 kg of nose gear (D6), the method's and not the eWTW's. As reported, a study of a 90-passenger, 45 t regional gives gear moments of 1.6, 8.9 and 8.9 kN·m at about 11 °/s, 3.72 kW all at once, and a 40-seat concept budgets 5.58 kW to retract (figure 70). Times on record are under 10 s for a nose gear by a rig requirement, with a gravity-assisted extension measured at about 25 s and simulated at about 20 s on that rig (figure 24), and 5 s for the Q400 against 8 s for its series 200, as reported (figure 71). The register's E01 holds 0.5 kW for 15 s for the alternate extension (D5). The configuration of the main gear is open (`KNOT-EWTW-MLG-001`), and with it what retraction asks.

**Question 8 — the criteria published designs use to allocate a technology to a function.** The designs and studies read weigh mass at the level of the actuator and of the system (figures 9, 16, 20, 21, 23, 24, 55, 57), power drawn and its peaks (figures 18, 35, 36, 59, 60), the jam (figures 27, 29, 31, 32), heat rejected at the actuator and its cooling, including the drag of scoops (figures 9, 20), fluid and its handling, leakage and parts (figures 9, 16, 19), maintenance in work-hours estimated by an authority for one mandated action (figure 30), space (figure 24), torque density, lubrication, power management, software, the weight of EMC filters and partial discharge near 600 V (figure 25), and fuel (figure 23). The review adds, from the history of EHAs, 10 to 20 years from a readiness level of 5 to 9 (figure 25). None sets an order of precedence; the KNOT asks the fuel on the scoring mission first.

**Question 9 — the criteria from certification of flight controls and landing gear that cannot be traded.** From the flight controls: continued safe flight and landing after the failures and jams of CS 25.671(c) (figure 26), and, as the cross-check reads it, controllability with all engines failed under CS 25.671(d) (figure 28); warning and counteraction for the failures of stability augmentation and power-operated systems, CS 25.672; trim, CS 25.677; high lift, CS 25.697, 25.699 as reported and 25.701 (figure 28); no credit for differential thrust to manoeuvre after a flight-control failure, AMC 25.671 §7.e (figure 63). From the landing gear: emergency extension after any reasonably probable failure of the normal system or the loss of any single source of hydraulic, electric or equivalent energy, with position indication and aural warning, CS 25.729 (figure 47); after the failure of a connecting element or the loss of one source of brake energy, a braked roll of not more than twice that obtained in determining the landing distance; a parking brake; anti-skid where installed; kinetic energy at the conditions of CS 25.735(f); an indication of worn brakes; and, where stored energy is credited, its usable amount indicated, six full applications with anti-skid off and a full stop with anti-skid on, a battery or an accumulator being examples of stored energy, CS 25.735 (figure 48); steering with no single failure giving a hazardous position of the nose wheel, CS 25.745 (figure 49). From the electrical system: an independent alternate supply for the services needed to finish the flight and land, unless the loss of normal generation is shown extremely improbable, CS 25.1351(d) (figure 64). For options with fluid, the hydraulic systems rule, CS 25.1435 (figure 51). The 787 had final special conditions on electronic flight control and the interaction of systems and structures, and on operation without normal electrical power in place of 25.1351(d) (figure 50). Section 5.1 lists them; CS 25.1309 bears on every option and was not read.

---

## 2. Flags on the brief and on the register

| Flag | What | Plane | Proposed handling |
|---|---|---|---|
| A | The taxonomy's doctrine of `029` forecasts that once flight control and gear electrify the central hydraulic system is largely eliminated, with actuation power drawn from the HVDC bus (`024-900`), and keeps neutral addresses for the hydraulics that programmes retain; `029-900` holds both EHA and EMA and a local hydraulic loop. The forecast reads as engineering fact while the aircraft read keep central hydraulics (table T1). It prescribes no option uniquely — B fits it as well as C — but applied to the eWTW it would prejudge the supply | `P2` stated as `P1` | Owner of S-ATLAS: word the forecast as doctrine, or drop it. The KNOT stays open on its three options |
| B | In `027` six surfaces have a *Powered-Actuation* section (`027-120`, `-220`, `-320`, `-620`, `-650`, `-680`); the horizontal stabiliser, the flap and the slat have mechanical and electrical sections under the neutral parents `027-400`, `-500` and `-800`, and no powered section. The drives of trim and high lift have no detailed house of function. `027-900` has its README; its four subjects are flat `.md` files | `P2` | Owner of S-ATLAS: a neutral detailed address for the drives; the flat subjects are debt, to be moved and edited in two commits |
| C | In `032` the neutral parents `032-300` *Extension and Retraction*, `032-400` *Wheels and Brakes* and `032-500` *Steering* exist; their children carry technologies: `032-310` and `-320` *electric EMA*, `032-410` *electric brake-by-wire*, `032-440` *electric*, `032-520` and `-530`. A hydraulic retraction or brake has a neutral parent and no detailed child, as flag A of the ECS report found for `021`. The chapter has its README; its lower folders sit as siblings with same-name `.md` files | `P2` | Owner of S-ATLAS: function names for the children; the layout is debt, flagged and not rewritten here |
| D | The three options create one element at `029`, key `actuation-power-installation`, as rule 18 of CM-004 allows within one KNOT, while the actuators live in `027` and `032` by the taxonomy's own `027-900` and `032-900`, and their power electronics touch `024`. Option C's element, *electromechanical actuators, their controllers and their feeders*, puts end devices of `027` and `032` in the house of `029` | `P2` | `STK_SE`: each physical element under one owner and address (section 5.2) before the KNOT is ruled |
| E | The first question names *doors*. If it means cabin, service and cargo doors, their chapter `052` is not in the KNOT's taxonomy field; if gear doors, they are `032-120` and `032-220`. The coupling with `KNOT-EWTW-GEN-001` names chapter `068` for a pump driven by a turbogenerator, a case option A as written does not take, since it uses electric motor pumps. `024` is in the field with no footprint | `P2` | `STK_SE`: state which doors; add `052` to the field if meant; record a mechanical subcase with GEN only if it is to be weighed |
| F | Assumption 3 of the KNOT says that on the one transport without bleed air for the cabin the large hydraulic pumps are electrical, and bleed air stays for pressurising the reservoirs, as reported from a maker publication that could not be opened. A Boeing presentation of 2011 shows engine-driven pumps on the left and right systems and electric motor pumps on all three (figure 52); a Parker brochure lists the 787 among its bootstrap reservoirs, pressurised by pump pressure (figure 53). The part on the pumps is wrong as written; the part on the reservoirs is contradicted for the hardware identified, with effectivity open | `P2` corrected | `STK_SE`: reword assumption 3 on these sources; no dependency of the eWTW on bleed air or on `068` follows |
| G | The first clause of question 1 takes transports certified since 2005, and type certificates place them (figure 67). The second clause, regionals of 70 to 130 seats, has no date: the ATR 72 and the Q400 enter by it. The A400M, a military transport, holds a civil EASA type certificate of 2013 and enters the first clause; it is tagged apart for comparability with passenger aircraft (figure 66) | `P3` | None: read as written |
| H | The essential-loads analysis puts L10, the power to move the minimum set of surfaces averaged over descent and approach, at 0.6, 1.5 and 5 kW. The one published load table near this class gives 2.05 kW at Maximum Load and 1.14 kW at Minimum Load for flight controls in approach on another aircraft with its own surfaces, and a pump of 22.44 and 12.44 kW whose use it does not state (D1, D5). L10 nominal is of the order of the flight-control budget alone; its ratio to both lines together is a lower bound. Nothing here changes the budget | `P3` | None here: the comparison is for `KNU-EWTW-ACT-001-02`, which replaces L10 and E04 |
| I | Assumption 2 of the KNOT gives *over two fifths of the nominal and more than half of the high* essential load to the power to move the minimum set of surfaces, which is L10; statement 2 of the essential-loads analysis says the same of the power to move the flight controls. Those shares are of L09 and L10 together, the computers and actuator electronics included: 43.0 % and 54.7 %. L10 alone is 35.8 % and 48.9 % (register; D5) | `P2` misattributed | `STK_SE`: reword the assumption and the statement; no input changes |
| J | The KNOT's coupling with `KNOT-EWTW-PRP-001` and row 7 of the model README hold differential thrust as a control function where propulsion is distributed. AMC 25.671 §7.e gives it no credit for manoeuvring after a flight-control failure or jam, and allows it to hold trim after the recovery (figure 63) | `P1` against `P2` | `STK_SE`: word the coupling on that guidance before distributed propulsion is credited against L10 or E04 |

---

## 3. Figures

Each figure is numbered once and cited by number. *Source* is the number of section 10.

### Question 1 — what powers each function

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 1 | 787: three independent hydraulic systems at 5,000 psi. Left and right power flight controls, wing spoilers and their engine's thrust reverser; the centre powers flight controls, landing gear actuation, slats, flaps, spoilers and the nose gear | S1 | extract | published, trade press; demonstrated in service |
| 2 | 787: the pressure of its hydraulic system is generated by electrically powered pumps, says one trade article; the maker's presentation shows engine-driven pumps on the left and right systems as well (figure 52) | S2 | extract | published, trade press; incomplete |
| 3 | 787: hydraulic actuators position ailerons, flaperons, elevators and rudders (p. A-2); electromechanical actuators on two of seven spoiler pairs, for roll, speedbrake and droop, the first use of an EMA on a primary flight-control surface of a production civil transport or military aircraft, in the review's words paraphrased (p. A-3) | S3 | page | published, FAA and Boeing review; demonstrated in service |
| 4 | 787, by the maker of the actuation system: aileron PCU ×4, flaperon PCU ×4, inboard spoiler PCU ×4, outboard spoiler PCU ×6, EM spoiler actuator ×4, electric motor control unit ×6, elevator PCU ×4, rudder PCU ×3, horizontal stabiliser trim actuator ×1 (power source not stated); leading- and trailing-edge power drive units each with a hydraulic control module and an electric motor control unit; three other reports call the trim actuator electromechanical, without a primary source read here | S4 | page | published, maker |
| 5 | 787: the ram air turbine gives backup hydraulic power for the flight controls; a failure of the RAT pump means loss of that backup (AD 2023-05-04). A failure of the RAT to operate in an all-engine-out event would result in loss of control; the minimum design speed of the RAT is 120 kt, not an operating limit as the cross-check reads the rule's discussion (AD 2016-07-25, effective 18 May 2016) | S5, S6 | extract | published, FAA |
| 6 | 787: electric wheel brakes, from Safran or from Goodrich, driven by electric brake actuator controllers. Goodrich: "the world's first electric brake system on a commercial airplane". Ethiopian was launch customer of the Safran brakes; the first ANA 787 carried the Goodrich brake, as reported (figure 67) | S8, S9 | extract | published, makers' claims; demonstrated in service |
| 7 | 787: damage in tyre and wheel threat zones could cause loss of braking on one main gear truck, loss of nose-wheel steering and loss of directional control on the ground below rudder effectiveness speed; the AD requires hydraulic tubing, a pressure-operated check valve and new flight-control software (AD 2019-08-05) | S7 | extract | published, FAA |
| 8 | A380: two hydraulic systems (Green, Yellow) and two electrical systems (E1, E2) power the flight controls; hydraulic servocontrols normally active, electrical actuators on standby: EHAs on ailerons and elevators, EBHAs on rudder and spoilers. A flight on 29 August 2005 simulated a dual hydraulic failure; more than 1,500 hours on three test aircraft (van den Bossche). The 2H2E concept, developed in the 1990s, first applied on the A380 in place of three hydraulic circuits (Airbus). 350 bar in place of 210 bar saves about 20 % of the hydraulic system's weight; three local electro-hydraulic generation systems back up steering and braking (Maré) | S10, S11, S12 | page | published, maker and review; demonstrated in service |
| 9 | A350: a 2-circuit, 5,000 psi hydraulic system in place of three circuits at 3,000 psi; EHAs and EBHAs allow the removal of one hydraulic circuit; the number of parts significantly reduced (Airbus). Its aileron EHAs are cooled by scoops under the wing, which add drag and weight (Maré) | S13, S12 | page | published, maker and review; demonstrated in service |
| 10 | A400M: EHAs on the elevators (two) and the ailerons (one each), six spoiler servocontrols, two rudder EBHAs | S14 | extract | published, maker |
| 11 | A220: Parker Meggitt Ebrake, combining brake-by-wire with electromechanical actuation, emergency and parking brake included; the maker: "the first commercial airplane model to incorporate the Ebrake system", and the Ebrake the first electric braking system to fly on a commercial aircraft with no hydraulic fall-back. Flight-tested in 2008 on a Bombardier Global 5000 demonstrator with its hydraulic brakes removed; the CSeries system was quoted at 48 line-replaceable units. airBaltic: "world's first electric braking system". Canadian type certificate of the CS100 on 17 December 2015, announced on the 18th as reported (figure 67) | S15, S16, S17, S18, S19 | extract; page for the date | published, maker, trade press, operator, authority; demonstrated in service |
| 12 | A220: TCCA AD CF-2025-68 (issued 16 December 2025, effective 30 December 2025): degraded anti-skid on contaminated runways on specified A220-300 (BD-500-1A11) aircraft, remedied by brake control software P/N MAB4B-9558-1207. FAA AD 2025-03-05, which adopts TCCA AD CF-2023-68R1 as reported, on aircraft of both variants: the horizontal stabiliser trim actuator jams at the end of cruise from water that enters the ballscrew nut housing and freezes; it "could result in loss of control"; improved lubrication at a shorter interval | S20, S21 | extract | published, TCCA and FAA |
| 13 | E2: Eaton engine-driven pumps, AC electric motor pumps and PTUs; Liebherr high lift with hydraulic actuators and EMAs. E190-E2 in service from April 2018 | S22 | extract | published, makers |
| 14 | ATR 72: two hydraulic systems, Green and Blue, supply landing gear, nose-wheel steering, flaps, spoilers and brakes; each is pressurised to 3,000 psi by an AC electric pump powered by a wild-frequency generator on a propeller gearbox (AAIB 8/2010). The rudder linkage is mechanical, of quadrants, pulleys, rods and a cable (AAIB S1/2011); the pitch control cables run from the control columns to the rear fuselage (ATSB AO-2014-032). The buses and services of each system on another ATR 72: figure 54 | S23, S24, S25 | page; extract; extract | published, AAIB and ATSB; demonstrated in service |
| 15 | Q400: two hydraulic systems at 3,000 psi with engine-driven pumps; No 1 powers flight controls, flaps, inboard roll spoilers and wheel brakes; a PTU; a standby power unit (AAIB 7/2019). Roll inputs reach the ailerons mechanically through quadrants, cables, levers and pushrods (AAIB 11/2020). A third system for the elevator: figure 71 | S26, S27 | page; extract | published, AAIB; demonstrated in service |

**Table T1. By function and aircraft** (from figures 1 to 15 and 52 to 72; *not read* means no source read says it; *rep.* marks a cell taken as reported).

| Function | 787 | A380 | A350 | A220 | E2 | ATR 72 | Q400 |
|---|---|---|---|---|---|---|---|
| Primary surfaces | Hydraulic PCUs; RAT backup (3, 4, 5) | Hydraulic, EHA/EBHA standby (8) | Hydraulic, EHA/EBHA (9) | Hydraulic, rep. | Hydraulic FBW, rep. | Mechanical rudder and pitch (14) | Mechanical ailerons; elevator on a third system, rep. (15, 71) |
| Spoilers | 5 pairs hydraulic, 2 pairs EMA (3, 4) | EBHA on spoilers (8) | not read | not read | not read | Hydraulic (14) | Inboard roll spoilers on No 1 (15) |
| High lift | Centre hydraulic; drive units with hydraulic module and electric motor control (1, 4) | not read | not read | not read | Hydraulic actuators and EMAs (13) | Flaps on Blue (54) | Flaps on No 1 (15) |
| Trim | One trim actuator, source not read (4) | not read | not read | Trim actuator, source not read (12) | not read | not read | not read |
| Extension and retraction | Centre hydraulic (1) | not read | not read | not read | not read | Green (54) | 5 s, rep. (71) |
| Braking | Electric (6) | Local electro-hydraulic backup (8) | not read | Electric (11) | not read | Green normal, Blue emergency (54) | Hydraulic, No 1 (15) |
| Steering | Centre hydraulic (1) | Local electro-hydraulic backup (8) | not read | not read | not read | Blue (54) | not read |
| Doors | Cargo electric and manual, rep. (72) | Cargo hydraulic, passenger electric, rep. (72) | Lower cargo actuator, rep. (72) | not read | not read | not read | Passenger door manual, rep. (72) |
| Independent sources | 3 hydraulic: engine and electric pumps on left and right, electric on centre, RAT (1, 5, 52) | 2 hydraulic, 2 electrical (8) | 2 hydraulic, electrical (9) | not read | EDP, AC EMP, PTU (13) | 2 hydraulic, each an AC electric pump; an auxiliary DC pump (54) | 2 hydraulic on EDPs, PTU, standby unit; a third DC system, rep. (15, 71) |

### Question 2 — mass and power

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 16 | Hydraulic fluid on an A320 family aircraft: over 200 kg. On a double-deck aircraft, pipes, fittings and brackets can weigh twice the equipment they serve. Neither is net removable mass | S12 | page | published, review |
| 17 | Electric motors: about 1 kg per N·m of motor-shaft torque, an order of magnitude; torque at an A320 aileron drive up to about 200 N·m; nose-wheel steering over 7,000 N·m at the turning tube | S12 | page | published, review |
| 18 | A preloaded roller-screw transmission on a ground rig rated 50 kN: mechanical efficiency 80 to 90 % at full load and 40 to 60 % at 20 % of it (Fig. 12a, read in context); inverter typically above 95 %; actuators work on average below 10 to 30 % of their rated power | S12 | page | published, review; test on a rig |
| 19 | Servovalves of a central system: 0.25 l/min for each servovalve at 210 bar, printed; 15 l/min for 30 flight-control servoactuators, and a permanent loss of 5.25 kW. The figure for each valve and the total do not agree (D4) | S12 | page | published, review; an illustration |
| 20 | A380 EHA: "twice the weight of the adjacent hydraulic actuator"; the saving of the system is called very significant, without a figure. Overall efficiency about 75 % at ambient and about 50 % at −40 °C, at 50 % of maximum power. The units start at −55 °C with no additional heating device; an earlier section had allowed that a permanent heater might be needed for standby units. The aileron EHAs need extra cooling for ISA+35, the planned ventilation to be tested in the final hot-weather campaign | S10 | page, read twice | published, maker; demonstrated in test |
| 21 | Ratios of a conceptual-design method: EHA 2.2, EMA 2.4, hydraulic PCU 3.8 kN/kg; hydraulic power drive unit 4.5 kW/kg; electric motor 1.4 kW/kg; power electronics 2.0 kW/kg (Table 7). Engine-driven pumps 3.20 to 3.80 kW/kg, electric motor pumps 0.70 to 0.76 kW/kg (section 5.2.1). An EMA brake of an A330 study 7.57 kN/kg; electric taxiing about 400 kg on an A320, not established for an installation; the method's Eq. 30 already holds the baseline motor and electronics, as the cross-check reads it | S28 | page | estimated, method |
| 22 | Electric brakes: weight optimisation of up to 141 lb (64 kg) per 787-8 and 244 lb (111 kg) per 787-9, under *Greener Technologies*, with no baseline stated; elsewhere the brochure calls the brake lighter than its competitor's, without a figure; no hydraulic baseline named (Safran brochure, September 2016). An edition of 2018 gives 82 kg per 787-8 and 107 kg per 787-9 in the same passage, again with no reference configuration, as the cross-check reads it (the fetch failed here); a product page gives up to 2,000 landings between overhauls, as reported. Each pair stands with its edition: no range and no installed saving against a hydraulic brake follow | S8 | page; as reported | published, maker's claim |
| 23 | TAIRA: an aileron moved by two EMAs, active-active, for a regional aircraft; equipment delivered to a test bench in 2021; expected saving of 150 kg and 4 % of fuel | S29 | page | projected, EU project |
| 24 | Rig of a nose gear (Doberstein and Thielecke): normal retraction required in under 10 s; a gravity-assisted extension measured at about 25 s and simulated at about 20 s, as the cross-check reads its Fig. 12. The authors found the direct substitution of the gear actuators by EMAs not useful for their geometry, for weight and space, and demonstrated a redesigned kinematics with a dump resistor | S30 | page; in part as reported | published, test on a rig |
| 25 | Reasons delaying power-by-wire for high-power safety-critical actuation: torque density, thermal limits, jamming, lubrication, power management, software, the weight of EMC filters, partial discharge above about 600 V; 10 to 20 years from readiness level 5 to 9, an illustration from the history of EHAs; the 600 V is illustrative and depends on insulation and environment | S12 | page | published, review |

### Question 3 — jam

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 26 | CS 25.671(c)(3): continued safe flight and landing after a jam that fixes a control surface or a pilot control in place by physical interference, at any position normally met, in any phase from take-off to landing, together with additional failures of a combined probability of 1/1000 or less; a conditional assessment, with no allowed rate of jams (as amended by ED Decision 2020/001/R) | S31 | page | published, EASA |
| 27 | AMC 25.671 (ED Decision 2021/015/R): defines a jam; paragraph 7.c allows exceptionally that a jam just before landing be shown extremely improbable, and in-service data with the agreement of EASA. No text specific to EMAs | S31 | page | published, EASA |
| 28 | CS 25.672: warning, counteraction and single failures of stability augmentation and power-operated systems. CS 25.677: trim. CS 25.697 and 25.701: high lift, interconnection and a jammed side. CS 25.671(d), controllability with all engines failed, and CS 25.699, indication of high lift, as the cross-check reads them | S31 | page; as reported | published, EASA |
| 29 | A380: the jam of an EHA can be assessed from the experience of hydraulic actuators and shown extremely improbable when properly by-passed; the probability of a jam of an EMA in a primary flight-control application is difficult to predict and substantiate. No new special conditions were needed for the EHAs; tests showed no external sparks and no skin temperature beyond 200 °C | S10 | page, read twice | published, maker |
| 30 | 787 spoiler EMAs: the review finds an environment assumption of the motor resolver (p. A-6) and a motor brake tested with a laboratory supply in place of the motor control unit (p. A-7). AD 2016-11-17: wiring of the number 4 spoiler EMA chafing on a bracket. The proposal of 28 December 2016 (81 FR 95536, docket FAA-2016-9516) reports in its discussion (p. 95537) that later checks found a similar clearance issue on about 30 % of undelivered airplanes at Boeing, for the EMAs of spoilers 4, 5, 10 and 11, with no sample size: a finding of production, not a rate of service failures; its unsafe condition is chafed wiring as a potential source of ignition in the flammable leakage zone, leading to a fire or an explosion. AD 2017-15-04 (Federal Register 2017-14929, effective 25 August 2017) followed it and requires the affected EMAs to be replaced; AD 2020-02-12 (Federal Register 2020-02202, effective 12 March 2020, docket FAA-2019-0442) supersedes it after a proposal of 2 July 2019 (84 FR 31526), for the EMAs of spoilers 4, 5, 10 and 11, with an estimated 32 work-hours for each EMA replaced, a cost estimate and not a field figure. AD 2018-07-19 (Federal Register 2018-07629, 16 April 2018, effective 21 May 2018): the parking brake and alternate pitch trim module may disengage; replacement and test | S3, S32, S33, S34 | page; extract; page, the proposal of 2016 and AD 2017-15-04 read in issue 0.2.1; page | published, FAA |
| 31 | A jam is not tolerated for numerous safety-critical applications where it causes an active failure at aircraft level, among them primary flight controls, steering and extension and retraction; hence jam-tolerant or jam-resistant designs | S12 | page, read twice | published, review |
| 32 | An aileron EMA of Sagem first flew in January 2011 on an A320 test aircraft; 114 flight hours; readiness level 6 for the equipment by its authors; monitoring aims to detect degradation and anticipate jamming, not to relieve a jam already present | S35 | page; in part as reported | demonstrated in test, maker |
| 33 | US 12,269,582 B1 (Woodward, granted 8 April 2025): a rotary spoiler EMA whose brakes and motor are de-energised on a jam or a loss of power, a one-way bearing letting air loads stow the surface and not deploy it. Ailerons and opposite spoilers appear only in the background, as the burden of a conventional jammed spoiler | S36 | page | applicant's design |
| 34 | Earlier flight tests: an EMA on a C-141A aileron; electric actuators on an F-18 | S37 | extract | demonstrated in test |

### Question 4 — power by phase

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 35 | 90-passenger more-electric regional jet, Table 2, *Estimated Regional Jet Mission Load Profile*: two blocks of design budgets by segment, no unit printed. On the page image, printed p. 4 and p. 16 of the PDF, *Maximum Load* stands above the upper block and *Minimum Load* between the blocks, above the lower one, as the producer of the cross-check read it, locating them by the approach row: 2.05 and 22.44 above, 1.14 and 12.44 below. The text layer, read twice here, prints *Minimum Load* above the upper block and above its repetition (section 6). Maximum Load, flight control: 2.05 at gate, engine start, take-off, cruise, approach and the emergency case with the RAT; 9.09 in taxi-out and taxi-in; 11.14 in climb with the high lift stowing and with the flaps deploying for landing; 0 in ground maintenance, as the cross-check reads it. Electric motor pump: 0, 16.78, 16.78, 22.44, 22.40, 5.56, 22.44, 22.44, 5.56, 16.80, 16.78. Minimum Load, flight control: 0, 0, 5.05, 1.14, 6.18, 1.14, 1.14, 6.18, 1.14, 5.05, 0; pump: 0, 0, 9.33, 12.44, 12.44, 3.11, 12.44, 12.44, 3.11, 9.33, 9.33. Durations: engine start 25 s per engine, taxi 10 min, take-off 1, climb 19, cruise 175, approach 20, flap deploy 3, taxi-in 10. What the pump serves is not stated | S38 | page, read twice; the headings as reported | estimated, Honeywell for NASA |
| 36 | A320-like aircraft of 180 passengers on a round trip, Copenhagen to Stockholm and back: AC actuator power 62.5 kW and flight-control DC power 4 kW, both cruise values; a partial sum of actuator energy of 836,290 kJ; landing gear 1,740 kJ over the whole duration, with intervals of 15 s for extension and for retraction and no count of movements; an efficiency of 0.4 assumed for gear actuation, without reference. Its tables do not agree with each other | S39 | page, read twice | estimated, study |
| 37 | Method for hydraulic pump power from flow and pressure, pump efficiency 85.5 %, with data of SAE AIR5005A; flight controls and gear not treated | S40 | page | estimated, method |
| 38 | Hinge moment T = C_HM · q̄ · A · c, with a friction and efficiency model; applied to a two-seat aircraft | S41 | page | estimated, method |
| 39 | Within each technology, the energy of an aileron between two turn rates, 0.030 and 0.005 rad/s: hydraulic +4.23 %, EMA +1.67 %, EHA +1.54 %; no comparison between technologies, as the cross-check reads the abstract (the thesis could not be fetched here) | S42 | as reported | estimated, thesis |

### Question 5 — electric brakes and gear

Brakes: figures 6, 7, 11, 12, 22. Gear:

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 40 | No transport in service retracts its gear electrically; gear EMAs of low power are in service; the first certification of gear EMAs by EASA was for a VTOL aircraft; smaller aircraft with electric gear actuation: figure 69 | S12 | page | published, review |
| 41 | Liebherr ESTER: an EHA for nose-gear extension, retraction and steering; readiness level 6 for the equipment; an aircraft-representative rig campaign and ground tests planned before an aircraft-level claim | S43 | page; in part as reported | demonstrated in test by its authors |
| 42 | ARMLIGhT (CESA): an EMA main-gear research solution, with an in-flight bench designed for the cabin of an ATR prototype; ASTIB (Politecnico di Torino): electrically actuated gear within a regional iron bird | S44 | extract; as reported | projects |

### Question 6 — method

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 43 | Hinge moment M_a = q̄ · S_f · c_f · C_h; design cases FAR 25.349 for ailerons, 25.255 for elevators, 25.149 and 25.351 for the rudder; spoiler drag coefficient 1.5 to 1.8, 38° in flight at most; trim about 17.5° at about 1°/s; mean hydraulic power of a sinusoidal motion P̄ = (2/π)(ε/η_act)(δ̇_peak/δ̇_max)·P_cp, P_cp the corner power | S28 | page | estimated, method |

### Question 7 — gear energy, and the brakes of the method

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 44 | Landing gear about 3 % of the aircraft's mass, after a survey that puts the nose gear at 0.5 % of it, about 16.7 % of the gear; the method adopts 10 % of the gear for the nose gear, the mean of a detailed breakdown of 8 to 12 %. Retraction time 20 s; mechanical efficiency 0.80; retraction angles. Steering: static nose load 15 % of the weight, a factor of 1.33, ±75° at ±20°/s | S28 | page | estimated, method |
| 45 | The retraction of the main gear of a 238 t design required in 15 s, from a range of 15 to 20 s, leaving time for locks and doors (Li and Fielding, section 2.2; figure 61) | S56 | page | requirement of a study |
| 46 | Brakes of the method: accelerate-stop at maximum take-off mass, 72 m/s and 1.8 m/s²; landing at maximum landing mass, 75 m/s and 3.0 m/s²; power required 0.7 of the corner power | S28 | page | estimated, method |

### Question 9 — certification

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 47 | CS 25.729(c): the gear can be extended after any reasonably probable failure in the normal extension and retraction systems, or the failure of any single source of hydraulic, electric or equivalent energy; (e): position indicator and aural warning | S31 | page | published, EASA |
| 48 | CS 25.735 (ED Decision 2013/033/R): (b)(1) after the failure of a connecting element or the loss of one source of brake energy, a braked roll stopping distance of not more than two times that obtained in determining the landing distance; a parking brake; anti-skid where installed; (f) kinetic energy for a design landing stop at a mean deceleration of at least 3.1 m/s² and an accelerate-stop of at least 1.8 m/s²; an indication of worn brakes; (h) where stored energy is credited for (b)(1), an indication of the usable stored energy, at least six full applications with anti-skid not operating, and a complete stop with anti-skid operating. AMC 25.735 names a charged battery and a hydraulic accumulator as stored energy | S31 | page, read twice | published, EASA |
| 49 | CS 25.745: no single failure gives a hazardous position of the nose wheel; CS 25.1309 applies; towing | S31 | page | published, EASA |
| 50 | 787-8: final special conditions 25-354-SC (effective 29 August 2007, after notice 25-06-15-SC of 12 March 2007), among them the interaction of systems and structures and control surface awareness of the electronic flight control system, amended as 25-354A-SC (76 FR 39763, 7 July 2011, effective 8 August 2011) by a paragraph on sudden engine stoppage — permanent deformation after an engine seizure from a structural failure must not prevent continued safe flight and landing — a structural condition, not one of actuation; final special condition 25-365-SC, operation without normal electrical power, in lieu of 14 CFR 25.1351(d), effective 28 March 2008 | S46 | page | published, FAA |
| 51 | CS 25.1435: hydraulic systems, their design and tests; under (b)(4) the fire-protection requirements apply where a flammable hydraulic fluid is used, as the cross-check reads it | S31 | page, earlier round; as reported | published, EASA |

### Added in issue 0.2.0

| # | Figure | Source | Read | Status |
|---|---|---|---|---|
| 52 | 787: three hydraulic systems at 5,000 psi; engine-driven pumps on the left and right systems; electric motor pumps on left, right and centre; a ram air turbine on the centre. The map of pumps to systems is jumbled in the extraction; the cross-check, reading the slide, gives one engine-driven and one electric pump on each of left and right, and two electric pumps on the centre | S47 | page, jumbled; as reported | published, maker, before certification |
| 53 | 787: listed among Parker's bootstrap reservoirs, pressurised by pump delivery pressure acting on a smaller piston; no bleed air named | S48 | page | published, supplier |
| 54 | ATR 72-212A EI-FCY, Cork, 24 August 2016: Green pump on AC wild bus 2, Blue on bus 1, an auxiliary Blue pump on DC bus 2 that starts by itself under five conditions, among them an engine running and the gear lever down; Green for gear and normal braking, Blue for flaps, ground steering, emergency and propeller brakes. With both generators switched off in a smoke procedure both main pumps were lost: gravity extension, braking on the accumulator, flaps on the auxiliary pump once the gear was down | S49 | page | published, AAIU; demonstrated in service |
| 55 | F-18 research aircraft, left aileron: EMA about 26 lb (11.79 kg); the production actuator of the same maximum load about 17 lb (7.71 kg); about 5 hp (3.73 kW) of maximum output; 30 A at 270 V DC and a transient of 70 A; the EMA called lighter, smaller and simpler than an equivalent EHA | S50 | page | demonstrated in flight test, NASA |
| 56 | RWTH rig: elevator EHSA 8 kg, ±25.5 mm, 30 kN; aileron EHA 10 kg and aileron EMA 15 kg, ±19.1 mm, 43.8 and 44.5 kN | S51 | as reported (fetch failed) | specifications of units tested on a rig |
| 57 | A320 conversion to two electric channels and one central hydraulic system: about 500 kg less hydraulic supply, 107 kg more flight controls, about 390 kg net; pumps, reservoirs, filters, manifolds and accumulators counted, fluid and pipes by routing length; the electrical supply to the power management units left out; 2 kW of steady power per power management unit assumed | S52 | page for the method and boundary; figures as reported | estimated, model |
| 58 | A320neo baseline: EHAs heavier than hydraulic actuators on the primary surfaces; high lift on EMAs lighter than the conventional; no electrical offtake for hydraulic high lift. As reported: flap systems 328.21 against 204.48 kg; flap and slat systems 1.8 to 5.9 kW of maximum electrical power | S53 | page in part; as reported | estimated, model |
| 59 | All-electric flight-control model of a regional aircraft: thirteen surfaces synchronised at 100 m/s and a load factor of 2.5 give about 20 kW of absorbed peak, and a negative peak of comparable size | S54 | page | estimated, model; the coincidence by construction |
| 60 | A 737-800 class model (Chakraborty et al.): electrical phase means of primary and secondary actuation of 1.21/1.22 kW on the ground, 0.46/0.48 in take-off, 1.22/1.26 in climb, 0.99/0.98 in cruise, 4.96/4.92 in turbulent cruise, 1.51/1.53 in descent and 3.48/3.50 in landing; 51 kW of mechanical corner power in a one-engine-inoperative crosswind landing; excitations of 0.30 Hz in descent and landing. Another model uses 0.40 Hz on final approach (Lampl et al.) | S55 | as reported | estimated, models |
| 61 | Li and Fielding: one main leg of 3,767 kg of a 238 t design; retraction calculated at 12.5 s and 275.59 kJ of electrical energy with two motors, at 18.8 s and 248.22 kJ with one; motor maximum output 14.23 and 14.24 kW | S56 | page | estimated, study |
| 62 | FAA, *System Safety Assessments*, Amendment 25-152 (published 27 August 2024, effective 26 September 2024): 25.671(c)(3) asks the jam case with additional failures of a combined probability of 1/1000; (c)(3)(ii) allows jams just before touchdown to be left out where their risk is minimised to the extent practical | S57 | page | published, FAA |
| 63 | AMC 25.671 §7.e.(1)(i): differential engine thrust may not be credited for manoeuvring after a flight-control failure or jam; it may hold lateral and directional trim after the recovery | S31 | page | published, EASA |
| 64 | CS 25.1351(d): unless the loss of normal generated power is shown extremely improbable, an independent high-integrity alternate supply for the services that must run without crew action, for continued controlled flight, and for descent, approach and landing; failures that take both supplies, fires in junction boxes or wire bundles among them, extremely improbable. AMC 25.1351(d) 6.1 gives, as guidance, at least 60 minutes for a source of limited time, at least 30 of them available in IMC, unless a lesser time is shown adequate | S31 | page | published, EASA |
| 65 | Phenom 300EV: triple certification by ANAC, FAA and EASA announced on 25 August 2026, with rudder-by-wire through its electronic controller (read); its rudder actuator an EMA of Liebherr with integral electronics, entry into service planned for 2028 (as reported) | S58, S59 | page; as reported | published, maker and supplier; certified, not in service |
| 66 | A400M: EASA type certificate of 13 March 2013, superseding a restricted type certificate of April 2012 | S60 | page | published, EASA |
| 67 | Certificates and service: Canadian type certificate of the CS100 on 17 December 2015 (read). As reported: 787-8 EASA certificate 26 August 2011; A350-900 EASA 30 September 2014; E190-E2 28 February 2018; A380 2006; ATR 72-212A 1997; DHC-8-402 1999; the first commercial flight of an ANA 787 on 26 October 2011, with the Goodrich brake; the CS100 in service with SWISS on 15 July 2016 | S19, S61 | page; as reported | published, authorities, makers and operators |
| 68 | 787, Warsaw, 2 December 2015: brake control faults on wheels 4 and 8; the operator found an internal failure of one electric brake actuator, which affected the whole controller; earlier cases alike | S62 | as reported | published, investigation |
| 69 | Smaller aircraft with electric gear actuation: the PC-12/47E on affected configurations, with a directive on corrosion under the anti-rotation pad (EASA AD 2022-0245); the Eclipse 500, with uncommanded electric gear retractions traced to analogue circuitry and Hall sensors (SIL 32-0003) | S63 | as reported | published, EASA and maker |
| 70 | A 90-passenger, 45 t regional (Boggero 2018): gear moments 1.6/8.9/8.9 kN·m at about 11 °/s; flight-control stall moments 4.2 kN·m for an aileron, 7.6 for an elevator, 8.2 for the rudder, 4.2 for a spoiler. A 40-seat concept (Fioriti et al., ICAS 2020): 5.58 kW to retract the gear, 0.39 kW to steer, 3.35 kW to brake | S64, S65 | as reported | estimated, studies |
| 71 | Q400: a third hydraulic system with its own DC motor pump for the elevator; normal gear retraction in 5 s against 8 s on the series 200 | S66 | as reported | published, Transport Canada |
| 72 | Doors: 787 forward and aft cargo doors with electric and manual modes of lift and latch (FAA MMEL Rev. 19, 52-34-01 and 52-35-01); Q400 forward passenger door manual, with gas-spring assist; A380 cargo doors hydraulic with electric generation on the ground, passenger doors electric with manual and emergency modes; an A350 lower cargo-door actuator and valve | S67 | as reported | published, authorities and makers |

---

## 4. Derived figures

Generated by `act001_derived_figures.py`; do not edit by hand. Every table is `P3`.

<!-- derived:begin -->

**D1. Design budgets of actuation by segment of a 90-passenger more-electric regional jet** (`P3`, from figure 35). The two blocks of Table 2 in the seven segments that carry a duration; the table prints no unit (kW taken). The blocks are headed *Maximum Load* and *Minimum Load* as printed on the page image, read visually by the producer of the cross-check; the text layer misplaces one heading, and the producer of the report did not see the image. Each budget is held over its segment: the products are budgets times durations and the means are budgets weighted by duration, not measured energies, means or peaks. The study is of another aircraft and does not say what its electric motor pump serves.

| Segment | Minutes | Flight control, Maximum Load, kW | EMP, Maximum Load, kW | Flight control, Minimum Load, kW | EMP, Minimum Load, kW |
|---|---|---|---|---|---|
| Taxi-out, flap deploy | 10 | 9.09 | 16.78 | 5.05 | 9.33 |
| Take-off, lift-off and climb | 1 | 2.05 | 22.44 | 1.14 | 12.44 |
| Climb, high lift and flap stow | 19 | 11.14 | 22.40 | 6.18 | 12.44 |
| Cruise, 35,000 ft | 175 | 2.05 | 5.56 | 1.14 | 3.11 |
| Approach and landing | 20 | 2.05 | 22.44 | 1.14 | 12.44 |
| Flap deploy | 3 | 11.14 | 22.44 | 6.18 | 12.44 |
| Taxi-in | 10 | 9.09 | 16.80 | 5.05 | 9.33 |
| Budget × duration, kWh | 238 | 13.81 | 37.88 | 7.67 | 21.10 |
| Budget weighted by duration, kW | 238 | 3.48 | 9.55 | 1.93 | 5.32 |
| Highest segment over the weighted budget | — | 3.20 | 2.35 | 3.19 | 2.34 |

**D2. Mass for a given load or power, by the ratios of one conceptual-design method** (`P3`, from figure 21). The ratios are the method's; the masses are what they give for 10 kN and for 10 kW, illustrations and no data of any product, installation, speed or readiness.

| Equipment | Ratio, kN/kg | Mass for 10 kN, kg |
|---|---|---|
| Hydraulic power control unit | 3.80 | 2.63 |
| Electro-hydrostatic actuator | 2.20 | 4.55 |
| Electromechanical actuator | 2.40 | 4.17 |
| Electromechanical brake actuator of an A330 study | 7.57 | 1.32 |

| Equipment | Ratio, kW/kg | Mass for 10 kW, kg |
|---|---|---|
| Engine-driven pump | 3.20 to 3.80 | 2.63 to 3.12 |
| Electric motor pump | 0.70 to 0.76 | 13.16 to 14.29 |
| Hydraulic power drive unit | 4.50 | 2.22 |
| Electric motor | 1.40 | 7.14 |
| Power electronics | 2.00 | 5.00 |

**D3. Conversions** (`P3`, from figures 1, 8, 9, 22 and 55).

| From | To |
|---|---|
| 141 lb, the maker's claim of weight optimisation of electric brakes per 787-8, with no baseline stated | 64.0 kg |
| 244 lb, the maker's claim of weight optimisation of electric brakes per 787-9, with no baseline stated | 110.7 kg |
| 26 lb, the F-18 aileron EMA | 11.79 kg |
| 17 lb, the production actuator of the same maximum load | 7.71 kg |
| Their ratio | 1.53 |
| 5 hp of maximum output | 3.73 kW |
| 30 A and a transient of 70 A at 270 V DC | 8.10 kW and 18.90 kW |
| 3,000 psi | 20.68 MPa, 207 bar |
| 5,000 psi | 34.47 MPa, 345 bar |
| 210 bar | 21.0 MPa, 3,046 psi |
| 350 bar | 35.0 MPa, 5,076 psi |
| 350 bar over 210 bar | 1.667 |
| 5,000 psi over 3,000 psi | 1.667 |

**D4. The leakage of servovalves, as printed in a review** (`P3`, from figure 19). The power of a leak is flow times pressure, at the 210 bar the review prints. Its figure for each servovalve and its total for thirty do not agree; both readings are given, and neither is a standby loss measured on an aircraft.

| Reading | Flow, l/min | Power at 210 bar, kW |
|---|---|---|
| 30 servovalves at 0.25 l/min each | 7.50 | 2.625 |
| The total printed for 30, with its 5.25 kW | 15.00 | 5.250 |
| The flow of each valve that the total implies | 0.50 | — |

**D5. The actuation loads of the essential load analysis, as energy, and against D1** (`P3`, from the register, `ELA-EWTW-ESS-001`). Power times seconds times count. They are loads after the loss of normal generation and every one is an assumption; D1 is normal operation of another aircraft. L10 is 35.8 % of the nominal essential load and 48.9 % of the high one; with L09, 43.0 % and 54.7 %.

| Load or event | Low, nominal, high, W | Seconds × count | Energy, low, nominal, high, kJ |
|---|---|---|---|
| L10 power to move the minimum set of surfaces, averaged over descent and approach | 600, 1,500, 5,000 | continuous | — |
| E01 alternate extension of the landing gear | 200, 500, 1,500 | 15 × 1 | 3.0, 7.5, 22.5 |
| E02 wheel braking on the landing roll | 1,500, 3,000, 6,000 | 40 × 1 | 60.0, 120.0, 240.0 |
| E03 high-lift extension | 0, 3,000, 6,000 | 60 × 1 | 0.0, 180.0, 360.0 |
| E04 peaks of surface power above the average of L10 | 1,500, 4,000, 10,000 | 5 × 20 | 150.0, 400.0, 1,000.0 |

| Ratio | Maximum Load | Minimum Load |
|---|---|---|
| L10 nominal (1.5 kW) over the flight control budget of D1 in approach | 0.73 | 1.32 |
| L10 high (5 kW) over the flight control budget of D1 in approach | 2.44 | 4.39 |
| E04 nominal (4 kW) over the flight control budget of D1 with flaps deploying | 0.36 | 0.65 |
| L10 nominal over flight control plus the whole pump of D1 in approach: a lower bound, the pump's share for the surfaces being unknown | 0.061 | 0.110 |

**D6. Landing gear: the shares of a method at the masses of the register, the times on record, and one leg's energy** (`P3`, from figures 24, 44, 45 and 61 and from the register). The method takes the gear at 3 % of the aircraft and adopts 10 % of the gear for the nose gear, after citing a survey's 0.5 % of the aircraft. The masses are the method's shares times the register's masses, not masses of a gear of the eWTW. 44.1 t is the take-off mass of the requirement mission at cruise point P2 of the earlier screening; the working reference of 24 November gives the other three. The round-trip energy of figure 36 counts no movements, so no power is derived from it.

| Mass of the aircraft | Gear, 3 %, kg | Nose gear, 10 % of it, kg | Main gears, kg | Nose gear by the survey's 0.5 %, kg |
|---|---|---|---|---|
| Earlier screening, P2, 44.1 t | 1,323.0 | 132.3 | 1,190.7 | 220.5 |
| Reference of 24 November, nominal, 50.0 t | 1,500.0 | 150.0 | 1,350.0 | 250.0 |
| Reference of 24 November, 2037 baskets, 39.1 t | 1,173.0 | 117.3 | 1,055.7 | 195.5 |
| Reference of 24 November, favourable, 38.2 t | 1,146.0 | 114.6 | 1,031.4 | 191.0 |

| Time on record | Seconds |
|---|---|
| Nose gear of a rig, normal retraction required (ICAS 2012-295) | under 10 |
| Main gear of a 238 t design, retraction required (Li and Fielding) | 15 |
| The same, calculated with two motors | 12.5 |
| The same, calculated with one motor | 18.8 |
| The method of Chakraborty 2015 | 20 |

| One main leg of 3,767 kg of a 238 t design (Li and Fielding) | Energy, kJ | Time, s | Mean electrical power, kW | Energy, kWh |
|---|---|---|---|---|
| Retraction, two motors | 275.59 | 12.5 | 22.05 | 0.0766 |
| Retraction, one motor | 248.22 | 18.8 | 13.20 | 0.0689 |

**D7. The energy the brakes of the whole aircraft turn into heat** (`P3`, from figures 46 and 48 and the register, 44.1 t as in D6). The speeds and decelerations are those of the cases of a method for another aircraft (Table 12) and, for landing, also the 3.1 m/s² at which CS 25.735(f) sets its energy test; all the kinetic energy is put on the brakes, with no reverse thrust and no drag. These are whole-aircraft figures: they set neither the capacity of one brake nor the electrical power of its actuators. The landing mass is not in the register, so the landing case is per tonne.

| Case | Mass | Kinetic energy, MJ | Deceleration, m/s² | Time to stop, s | Mean heat power, MW |
|---|---|---|---|---|---|
| Accelerate-stop, 72 m/s (method) | 44.1 t | 114.3 | 1.8 | 40.0 | 2.86 |
| Landing, 75 m/s, method | per tonne | 2.81 | 3.0 | 25.0 | 0.113 |
| Landing, 75 m/s, CS 25.735(f) | per tonne | 2.81 | 3.1 | 24.2 | 0.116 |

**D8. Efficiencies on two boundaries** (`P3`, from figures 18 and 20). The review's figures are the mechanical efficiency of a roller-screw transmission on a rig, read in context: they give the input at the motor shaft for 1 kW at the rod, and the friction; the motor, the drive and any holding come on top. The A380 figures are overall, for the whole unit at half its maximum power.

| Transmission and condition | Mechanical efficiency | Input at the motor shaft for 1 kW, kW | Friction for 1 kW, kW |
|---|---|---|---|
| Roller screw at full load (Maré, Fig. 12a) | 0.80 to 0.90 | 1.11 to 1.25 | 0.11 to 0.25 |
| Roller screw at 20 % of full load (Maré, Fig. 12a) | 0.40 to 0.60 | 1.67 to 2.50 | 0.67 to 1.50 |

| Unit and condition | Overall efficiency | Electrical input for 1 kW, kW | Losses for 1 kW, kW |
|---|---|---|---|
| A380 EHA at 50 % of maximum power, ambient (van den Bossche) | 0.75 | 1.33 | 0.33 |
| A380 EHA at 50 % of maximum power, -40 °C (van den Bossche) | 0.50 | 2.00 | 1.00 |

<!-- derived:end -->

---

## 5. Footprints of the options, and criteria

### 5.1 Criteria recorded as mandatory, before any preference

Proposed here for `KNU-EWTW-ACT-001-03`, not entered in the register. Each holds for every option and every function unless the line says otherwise. Which actuator must stay powered after the loss of normal generation is for `KNOT-EWTW-ESS-001`; these criteria do not settle it. Each records a failure case and the outcome required, not a solution.

| Proposal | Criterion | From | Plane |
|---|---|---|---|
| J1 | Continued safe flight and landing after a jam of a control surface or pilot control at any position normally met, take-off to landing, with additional failures of a combined probability of 1/1000 or less, conditional on the jam; a jam just before landing shown extremely improbable only by the exception of the guidance | CS 25.671(c)(3), AMC 25.671 §7.c, figures 26, 27 | `P1`; the FAA's touchdown exception (figure 62) differs, and the basis is the authority's |
| J2 | Continued safe flight and landing after the other failures listed in CS 25.671(c); controllability with all engines failed, in flight, approach, flare and on the ground | CS 25.671(c), (d), figures 26, 28 | `P1`; (d) as the cross-check reads it |
| J3 | Warning, counteraction and single-failure cases of stability augmentation and power-operated systems | CS 25.672, figure 28 | `P1` |
| J4 | Trim and high lift: the cases of CS 25.677, 25.697, 25.699 and 25.701, a jammed side and asymmetry included | figure 28 | `P1`; 25.699 as reported |
| J5 | Extension of the gear after any reasonably probable failure of the normal system or the loss of any single energy source; positive locking; position indication and aural warning | CS 25.729(c), (e), figure 47 | `P1` |
| J6 | Braking after the failure of a connecting element or the loss of one source of brake energy: a braked roll of not more than twice that obtained in determining the landing distance; parking brake; anti-skid where installed; the kinetic energy of CS 25.735(f); worn-brake indication; where stored energy is credited, its usable amount indicated, six full applications with anti-skid off and a full stop with anti-skid on | CS 25.735(b), (f), (h), figure 48 | `P1` |
| J7 | Steering: no single failure giving a hazardous position of the nose wheel | CS 25.745(c), figure 49 | `P1` |
| J8 | For A and B, where a fluid is carried, local units included: the hydraulic systems rule, with fire protection where the fluid is flammable | CS 25.1435, figure 51 | `P1`; (b)(4) as reported |
| J9 | Flight controls electrically signalled | ELA assumption A3; model README §3 row 7 | `P2` |
| J10 | The technology allocated function by function; no option ruled for every function by default | model README §3 row 8; the KNOT's question | `P2` |
| J11 | No credit for differential engine thrust to manoeuvre after a failure or jam of the flight controls; trim after recovery only | AMC 25.671 §7.e.(1)(i), figure 63 | `P1` |
| J12 | Unless the loss of normal generation is shown extremely improbable, an independent alternate supply for the services needed without crew action, for continued controlled flight, and for descent, approach and landing | CS 25.1351(d), figure 64 | `P1` |

Not proposed, for want of a reading: system safety (CS 25.1309), the rest of the electrical systems (CS 25.1353 to 25.1365), flammable fluids (CS 25.863), lightning and high-intensity radiated fields (CS 25.1316, 25.1317), doors (CS 25.783), aeroelastic stability where actuator damping is credited (CS 25.629), Amendment 28 and NPA 2026-03. The 787 precedents of figure 50 show that an authority may add special conditions to electric flight control and to operation without normal electrical power (`P1` as a precedent; their reach over the eWTW `P3`).

### 5.2 Footprints by S-ATLAS address

The KNOT gives each option one element at `029` (flag D). Below, the addresses each option touches by function, as the taxonomy stands; nothing here is entered in the register.

| Function | Its house | A — central hydraulics, electric pumps | B — local electro-hydraulic units | C — electromechanical actuators |
|---|---|---|---|---|
| Primary surfaces | `027-120`, `-220`, `-320` *Powered-Actuation*; electrical sections `-130`, `-230`, `-330` | PCUs at the powered sections; power at `029-100`, `-110`, `-120` | EHAs at the powered sections or `027-900-010`; a local loop at `029-900-300` | EMAs at the powered sections or `027-900-010`; controllers `027-900-050`; feeders `029-900-100`, `-700` |
| Spoilers and air brakes | `027-620`, `-650`, `-680` | as above | as above | as above |
| High lift | `027-510`, `-530`, `027-810`, `-830`; no powered section (flag B) | drive units without a house | without a house | without a house |
| Trim | `027-410`, `-430`; no powered section (flag B) | without a house | without a house | without a house |
| Extension and retraction | `032-300`, `-330`, `-340` free fall, `-350` electrical release; `032-310`, `-320` named EMA (flag C) | the neutral parent `032-300`; no detailed child (flag C) | the neutral parent `032-300`; no detailed child | `032-310`, `-320`, `032-900-010` |
| Brakes | `032-400`, `-470`, `-490`; `032-410`, `-440` named electric (flag C) | the neutral parent `032-400`; no detailed child | the neutral parent `032-400`; no detailed child | `032-410`, `-440`, `032-900-030` |
| Steering | `032-500`; `032-520`, `-530` named by technology (flag C) | `032-520` | `032-520` | `032-530`, `032-900-050` |
| Doors | `052` or `032-120`, `-220` (flag E) | 787 cargo doors with electric and manual modes, A380 cargo doors hydraulic, as reported (figure 72) | as reported (figure 72) | as reported (figure 72) |
| Power and its conditioning | `029`, `024` | `029-100` to `-130`; indicating `029-300` to `-330`; EMPs fed from `024`; `068` only if a pump is driven by a turbogenerator | `029-900-100`, `-300`, `-700`; `024` | `029-900-100`, `-500`, `-700`; `027-900-030`, `-070`; `032-900-070`; `024` |

What sources say of the attributes the brief asks, by option. *Part count*: A, the A350's cut of one circuit and of parts (figure 9), the 787's count of PCUs (figure 4); C, the 48 line-replaceable units of an electric braking system (figure 11); B, none found. *Interfaces*: A, pipes to every actuator, fluid, the PTU and the pumps (figures 14 to 16); B and C, power wiring and its separation, on which the 787 had two directives (figure 30), and cooling (figures 9, 20). *Modularity*: none of the sources gives a figure. *Maintenance access*: an authority's estimate of 32 work-hours for each 787 spoiler EMA replaced under a directive, a cost estimate (figure 30); the trim actuator of the A220 lubricated at a shorter interval (figure 12); none for A. *Commonality*: none found. Each of these is an unknown for the eWTW, not a zero.

### 5.3 What can be compared from sources (`P3`, no ranking)

| Attribute | A — central hydraulics, electric pumps | B — local electro-hydraulic units | C — electromechanical actuators |
|---|---|---|---|
| Actuator mass at equal load | 2.63 kg per 10 kN by the method (D2); the F-18's production actuator 7.7 kg (figure 55) | 4.55 kg by the method (D2); twice the hydraulic actuator on the A380 (figure 20); 10 kg on a rig, as reported (figure 56) | 4.17 kg by the method (D2); 11.8 kg against 7.7 kg on the F-18 (figure 55); 15 kg on a rig, as reported (figure 56) |
| What the option carries beside its actuators | Fluid, lines, reservoirs, pumps: over 200 kg of fluid on an A320 (figure 16); electric pumps 13 to 14 kg per 10 kW by the method (D2) | Motors, power electronics and local fluid at each actuator (D2); cooling (figures 9, 20) | Motors and power electronics, without fluid; for brakes, a maker's claim of up to 64 kg of weight optimisation, with no baseline stated (D3) |
| Power drawn | Servovalve leakage, 5.25 kW for 30 by the review's total, half that by its figure for each valve (D4), and the pump's losses | When moving and when holding; 75 % or 50 % overall by temperature (D8) | When moving and when holding; a roller screw 80 to 90 % or 40 to 60 % mechanically, the motor and the drive on top (D8) |
| Heat at the actuator | Carried by the fluid to the system | At the actuator; added cooling at ISA+35 (figure 20) | At the actuator; friction of 0.11 to 1.50 kW for each kW at the rod, the motor and the drive on top (D8) |
| Jam | The rule's case of PCUs; no figure read | Can be shown extremely improbable when by-passed (figure 29) | Hard to predict and substantiate on primary surfaces (figures 29, 31); in service on spoilers only (figure 3) |
| In service on a transport | All primary surfaces read; the ATR 72 on electric pumps alone (figures 14, 54) | Standby or backup on the A380 and the A350 (figures 8, 9) | 787 spoilers (figure 3); brakes of the 787 and the A220 (figures 6, 11) |

---

## 6. Where sources disagree, and what would settle it

| # | Disagreement | Sources | What would settle it |
|---|---|---|---|
| 1 | Which commercial aircraft first braked electrically: Goodrich calls the 787's the world's first; airBaltic says so of the A220's; Parker Meggitt says the A220 is the first model to incorporate *its* Ebrake, and the Ebrake the first to fly with no hydraulic fall-back; in 2008 the trade press wrote that no commercial aircraft yet combined brake-by-wire with electric actuation. By the dates reported, the 787 entered passenger service first, in October 2011, and the CS100 in July 2016 | figures 6, 11, 67 | The order of service between the two is settled as reported; *first* by product or by flight test is not, and unqualified wording is dropped |
| 2 | What drives the 787's hydraulic pumps: assumption 3 of the KNOT says the large pumps are electrical; a trade article says the pressure is made by electrically powered pumps; the maker's presentation shows engine-driven pumps on left and right and electric pumps on all three | figures 2, 52; flag F | Resolved in part by figure 52; an effectivity-controlled diagram would settle the map of pumps |
| 3 | Mass: every pair of actuators read puts the electric one above the hydraulic one (figures 20, 55, 56; D2); the system is said to be lighter, by a figure not given (figure 20), by one circuit fewer (figure 9), by a model that leaves out the electrical supply (figure 57) or by a projection (figure 23); for gear, the substitution is said not useful for one geometry (figure 24). Between the electric actuators, the F-18 paper calls the EMA lighter than an equivalent EHA, while the rig's EMA weighs 15 kg against its EHA's 10 kg | figures 9, 20, 23, 24, 55, 56, 57 | A mass breakdown at the level of the system for one aircraft — actuators, power electronics, wiring, cooling and the hydraulics removed — weighed, from a maker or an authority |
| 4 | The A320-like study's tables do not agree with each other on actuator power and energy | figure 36 | The authors' erratum; until then its figures are read one table at a time |
| 5 | The headings of the blocks of the Honeywell table: the text layer prints *Minimum Load* above the upper block; on the page image *Maximum Load* stands above the upper block and *Minimum Load* above the lower, as the producer of the cross-check read it; every value of the upper block is at least its counterpart in the lower, and above it in 20 of 22 pairs | figure 35 | Settled in issue 0.2.1 by that visual reading of printed page 4, with its locator; the page image was not seen by the producer of this report |
| 6 | The leakage of servovalves: 0.25 l/min for each at 210 bar, against a total of 15 l/min for 30 | figure 19 | The author's correction; until then both readings stand (D4) |
| 7 | Jams just before touchdown: EASA's guidance asks them shown extremely improbable, with in-service data as a last resort; the FAA rule of 2024 allows them left out where their risk is minimised to the extent practical | figures 27, 62 | The authority that sets the eWTW's basis |

---

## 7. Looked for and not found

- A measured mass or draw of an EHA or an EMA against the PCU it replaces, at flight-control size on a transport: only the A380's ratio, a research aircraft's pair and the units of a rig (figures 20, 55, 56).
- A count of the pumps, lines, fluid and reservoirs removed on any aircraft by item, rather than by circuit or by model.
- A text of EASA or the FAA specific to the jam of an EMA on a primary surface: AMC 25.671 has none; a search of the means of compliance for VTOL aircraft returned index pages only; no certification finding was found that credits a jam disconnect on the 787 or the Phenom.
- The power source of the trim actuators of the 787 and the A220, from a primary source.
- The doors of the A220 and the E2.
- The brake technology of the E2 at the wheel.
- Experience of electric brakes in service as a rate: hours, removals, dispatch. One investigation and one maker's claim of landings between overhauls exist (figures 22, 68).
- The retraction energy of a gear of 70 to 130 seats, other than the moments of a study, as reported (figure 70).
- A measured, bounded series of actuation power by phase for the class, in normal or degraded operation.
- A primary source on the aileron linkage of the ATR 72 (rudder and pitch were found, figure 14).

---

## 8. Set aside, used with a notice, and not read

- **Set aside as proprietary.** Two Airbus presentations marked confidential and proprietary that appeared in searches: an A380 flight-controls presentation hosted by a university, and an A350 flight deck and systems briefing on a slide-sharing site. A maker's presentation of 2016 on braking systems marked proprietary and confidential. None is used.
- **Set aside as not primary.** Copies on a document-sharing site of the maker's article on the 787's no-bleed systems, of ATR 42 flight-control notes and of an A380 hydraulic description; quiz sites; two pilot forums. Flag F rests on figures 52 and 53, not on the copy.
- **Used with a notice.** Trade press (figures 1, 2, 11) and makers' claims (figures 4, 6, 11, 13, 22) are reported as what they are; none is taken as measured. Figures marked *as reported* come from another report or from the cross-check of issue 0.1.0 and keep their links in section 10.
- **Not read.** The rules of section 5.1 not proposed; SAE AIR6052 and AIR5005A beyond what figure 37 uses; the means of compliance for VTOL aircraft beyond their index. In this issue: the RWTH thesis (a loading page), the author manuscript of Chakraborty et al. (a link too long for the fetch proxy), the Cooper thesis (closed to the fetch tool) and the page image of the Honeywell table (download refused by the network; its headings are taken from the cross-check's addendum). In issue 0.2.1: the Safran brochure of 2018 (the fetch failed at the site) and the FAA proposal of July 2019 (the AD it led to was read).

---

## 9. Limits of this report

- The fetch tool answers questions on a page and does not return its text: a figure read at *page* level is what the tool reported, checked against the question asked, not against a copy. Figure 18's boundary was read in context.
- Section 10 says which links were not kept in the working notes, and which were taken from another report or the cross-check without being re-opened.
- The Honeywell table prints no unit; kW is taken (D1). The headings of its blocks come from a visual reading of the page by the producer of the cross-check, one lineage with report D; the text layer misplaces one, and the producer of this report did not see the image (section 6). Its aircraft is another, at 90 passengers.
- Every derived figure is a product, a ratio or a conversion of a figure read; none is an estimate of the eWTW, and the masses and speeds of D6 and D7 are the method's, at masses of the register's screening and reference, not the aircraft's.
- The certification texts were read in the Easy Access Rules as published on the day; amendments after the decisions named were not checked.
- The configuration of the main gear (`KNOT-EWTW-MLG-001`) and distributed propulsion (`KNOT-EWTW-PRP-001`) are open, and both change what the gear and the surfaces ask.
- Issue 0.1.0 was cross-checked by the producer of another report, whose 166 numerical comparisons of D1 to D8 matched; this issue applies what the assessment accepted, and is not itself checked.

---

## 10. Sources

Links are given as read. *Link not kept* means the identifier is exact and the link was not kept in the working notes; *as given … not re-opened* means the link comes from report D or the cross-check.

- S1. Aviation Week, *787 Hydraulic System*, undated page. https://aviationweek.com/787-hydraulic-system
- S2. AviationPros, *Electrification and E-Flight Part 4: Boeing Is on the Way to a (More) Electric Future*, undated in the extract. https://www.aviationpros.com/article/12414609/electrification-and-e-flight-part-4-boeing-is-on-the-way-to-a-more-electric-future
- S3. FAA and Boeing, Boeing 787-8 Critical Systems Review Team, *Boeing 787-8 Design, Certification, and Manufacturing Systems Review*, 19 March 2014. https://www.faa.gov/sites/faa.gov/files/about/plans_reports/787_Report_Final.pdf
- S4. Moog Inc., *System Provider for the Boeing 787*, datasheet 500-833, 2017. https://www.moog.com/content/dam/moog/literature/Aircraft/commercial_aftermarket/moog-boeing787-datasheet.pdf
- S5. FAA, AD 2016-07-25, Federal Register 2016-07839, 13 April 2016. https://www.govinfo.gov/content/pkg/FR-2016-04-13/html/2016-07839.htm
- S6. FAA, AD 2023-05-04, Federal Register 2023-07090, 7 April 2023. https://www.govinfo.gov/content/pkg/FR-2023-04-07/html/2023-07090.htm
- S7. FAA, AD 2019-08-05, Federal Register 2019-08916, 2 May 2019. https://www.govinfo.gov/content/pkg/FR-2019-05-02/html/2019-08916.htm
- S8. Safran Landing Systems, the 787 electric brake: the maker's product page on a trade portal, read as an extract in issue 0.1.0, link not kept; *Boeing 787 Dreamliner Electric Brake*, brochure, September 2016, read in issue 0.2.0, https://www.safran-group.com/download/media/2307 · the edition of 2018, as the cross-check dates it, not opened (the fetch failed at the site): https://www.safran-group.com/download/media/2631 · the product page, as given by the cross-check, not opened: https://www.safran-group.com/products-services/boeing-787-dreamliner-electric-brake
- S9. Goodrich (now Collins Aerospace), statement on the 787 electric brake system, link not kept. The cross-check gives a trade-hosted release on its certification, not opened here, and not established as the same text: https://www.airframer.com/news/release/goodrich-completes-boeing-787-electric-braking-system-certification
- S10. D. van den Bossche (Airbus), *The A380 flight control electrohydrostatic actuators, achievements and lessons learnt*, ICAS 2006, paper 7.4.1. https://icas.org/ICAS_ARCHIVE/ICAS2006/PAPERS/048.PDF
- S11. Airbus, *Flight control system: more redundancy to enhance resilience*, story, July 2025. https://www.airbus.com/en/newsroom/stories/2025-07-flight-control-system-more-redundancy-to-enhance-resilience
- S12. J.-C. Maré, *Review and Analysis of the Reasons Delaying the Entry into Service of Power-by-Wire Actuators for High-Power Safety-Critical Applications*, Actuators 10(9), 233, 10 September 2021. https://doi.org/10.3390/act10090233
- S13. Airbus, *Save up to 25 % maintenance costs with the A350*, case study, October 2024. https://www.aircraft.airbus.com/en/newsroom/case-study/2024-10-save-up-to-25-maintenance-costs-with-the-a350
- S14. Liebherr-Aerospace, A400M flight-control actuators, maker's page, link not kept. The cross-check gives a Liebherr release of 2013 on the first A400M delivery, not opened here, and not established as the page read: https://www.liebherr.com/shared/media/corporate/news/news-2013/08/09/liebherr-a400m-first-delivery-201308-en.pdf
- S15. Parker Meggitt, *Braking systems*, maker's page. https://www.parker.com/us/en/industries/aerospace/Aerospace-NextGen-Tech/Braking-systems.html
- S16. The Engineer, *Ebrake contract*, undated in the extract; and *Brake with tradition*, 2008. https://www.theengineer.co.uk/content/news/ebrake-contract · https://theengineer.co.uk/content/news/brake-with-tradition
- S17. FlightGlobal, *Bombardier flight tests all-electric braking system*, undated in the extract. https://www.flightglobal.com/bombardier-flight-tests-all-electric-braking-system/83629.article
- S18. airBaltic, *A220-300 tech innovations*. https://a220.airbaltic.com/en/noise/more-about-tech-innovations
- S19. Transport Canada, *Feedback* 1/2016, notice of the CS100 type certificate; in issue 0.2.0 it replaces the Airbus page of issue 0.1.0 for the date. https://tc.canada.ca/sites/default/files/migrated/feedback_1_2016_en.pdf
- S20. Transport Canada, AD CF-2025-68, 16 December 2025. https://ad.easa.europa.eu/blob/CF-2025-68-E.pdf/AD_CF-2025-68_2, as given by report D, not re-opened.
- S21. FAA, AD 2025-03-05, Federal Register 2025-02646, 14 February 2025, adopting TCCA AD CF-2023-68R1. https://www.govinfo.gov/content/pkg/FR-2025-02-14/pdf/2025-02646.pdf, as given by the cross-check, not re-opened.
- S22. Liebherr-Aerospace, *E-Jet E2 regional aircraft*, and Eaton, *Hydraulic components for E-Jets E2*, makers' pages, links as given by report D, not re-opened: https://www.liebherr.com/en-sg/aerospace-and-transportation-systems/markets/commercial-aircraft/case-studies/e-jet-e2-regional-aircraft-7164392 · https://www.eaton.com/us/en-us/markets/success-stories/hydraulic-components-for-E-Jets-E2-aircraft.html · Embraer, E190-E2 entry into service, link not kept.
- S23. AAIB, Bulletin 8/2010, ATR 72-201, EI-REH, 21 October 2009. https://www.gov.uk/aaib-reports/atr-72-201-ei-reh-21-october-2009, as given by the cross-check, not re-opened.
- S24. AAIB, Special Bulletin S1/2011, ATR 72-202, EI-SLG. https://assets.publishing.service.gov.uk/media/5422f604ed915d1374000591/Special_Bulletin_S1-2011__Ei-SLG.pdf
- S25. ATSB, AO-2014-032, second interim report, ATR 72, VH-FVR, 5 May 2017. https://www.atsb.gov.au/sites/default/files/media/5772731/ao-2014-032-second-interim-report.pdf
- S26. AAIB, Bulletin 7/2019, DHC-8-402, G-JECN. https://assets.publishing.service.gov.uk/media/5f4680178fa8f5362f7feb73/DHC-8-402_Dash_8_G-JECN_07-19.pdf, as given by report D, not re-opened.
- S27. AAIB, Bulletin 11/2020, DHC-8-402, G-FLBE. https://assets.publishing.service.gov.uk/media/5f7ecf1e8fa8f5545807ad7b/DHC-8-402_G-FLBE_11-20.pdf
- S28. I. Chakraborty, *Subsystem architecture sizing and analysis for aircraft conceptual design*, PhD thesis, Georgia Institute of Technology, December 2015. https://core.ac.uk/download/77095958.pdf
- S29. TAIRA, Clean Sky 2 project 738180, CORDIS. https://cordis.europa.eu/project/id/738180
- S30. D. Doberstein and F. Thielecke, ICAS 2012, paper 295, a nose-gear rig of electric actuation. https://www.icas.org/ICAS_ARCHIVE/ICAS2012/PAPERS/295.PDF
- S31. EASA, *Easy Access Rules for Large Aeroplanes (CS-25)*: CS 25.671, 25.672, 25.677, 25.697, 25.701, 25.729, 25.735, 25.745, 25.1351, 25.1435, with AMC 25.671, AMC 25.735 and AMC 25.1351. https://www.easa.europa.eu/en/document-library/easy-access-rules/easy-access-rules-large-aeroplanes-cs-25 · pages read: https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=24 · ?page=25 · ?page=43
- S32. FAA, AD 2016-11-17, Federal Register 2016-12842, 7 June 2016. https://regulations.justia.com/regulations/fedreg/2016/06/07/2016-12842.html
- S33. FAA, AD 2020-02-12, Federal Register 2020-02202, 6 February 2020, docket FAA-2019-0442, superseding AD 2017-15-04, after the proposal of 2 July 2019, 84 FR 31526. https://www.govinfo.gov/content/pkg/FR-2020-02-06/pdf/2020-02202.pdf · FAA, proposal for AD 2017-15-04, 81 FR 95536, 28 December 2016, docket FAA-2016-9516, Federal Register 2016-30419, read in issue 0.2.1: https://www.govinfo.gov/content/pkg/FR-2016-12-28/pdf/2016-30419.pdf · FAA, AD 2017-15-04, Federal Register 2017-14929, 21 July 2017, read in issue 0.2.1: https://www.govinfo.gov/content/pkg/FR-2017-07-21/pdf/2017-14929.pdf · the proposal of 2019, as given by the cross-check, not opened: https://www.govinfo.gov/content/pkg/FR-2019-07-02/pdf/2019-13673.pdf
- S34. FAA, AD 2018-07-19, Federal Register 2018-07629, 16 April 2018, docket FAA-2017-0553. https://www.govinfo.gov/content/pkg/FR-2018-04-16/pdf/2018-07629.pdf, as given by the cross-check, not re-opened.
- S35. Derrien (Sagem), ICAS 2012, paper 291, flight test of an aileron EMA; COVADIS, SAE 2011-01-2729. https://icas.org/ICAS_ARCHIVE/ICAS2012/PAPERS/291.PDF · https://doi.org/10.4271/2011-01-2729, the second as given by the cross-check.
- S36. Woodward, Inc., US 12,269,582 B1, *Electromechanical aircraft spoiler*, granted 8 April 2025. https://patents.google.com/patent/US12269582B1/en
- S37. DTIC ADA176148, C-141A electromechanical actuation flight test; NASA, F-18 Electrically Powered Actuation Design, 2001; links not kept. The cross-check gives a NASA research report on the F-18 EMA, not opened here: https://ntrs.nasa.gov/citations/20010056304
- S38. A. Mak and J. Meier (Honeywell), *Fuel Cell Auxiliary Power Study Volume 1: RASER Task Order 5*, NASA/CR-2007-214461/VOL1, February 2007, Table 2, printed p. 4. https://ntrs.nasa.gov/citations/20070014605 · https://ntrs.nasa.gov/api/citations/20070014605/downloads/20070014605.pdf
- S39. A. Johansson, M. Yildiz and L. Bertling-Tjernberg, *More Electric Airplane: case study Stockholm – Copenhagen*, ICAS 2022, paper 0506. https://www.icas.org/icas_archive/ICAS2022/data/papers/ICAS2022_0506_paper.pdf
- S40. Voth et al., Aerospace 11(12), 958, 2024. https://www.mdpi.com/2226-4310/11/12/958, as given by the cross-check, not re-opened.
- S41. Fu et al., Aerospace 9(6), 290, 2022. https://www.mdpi.com/2226-4310/9/6/290, as given by the cross-check, not re-opened.
- S42. Cooper, PhD thesis, Cranfield University, 2014. https://dspace.lib.cranfield.ac.uk/bitstream/1826/8502/1/Cooper_M_Thesis_2014.pdf, as given by the cross-check; closed to the fetch tool.
- S43. Liebherr-Aerospace, ESTER, ICAS 2024, paper 0146. https://www.icas.org/icas_archive/icas2024/data/papers/icas2024_0146_paper.pdf, as given by the cross-check, not re-opened.
- S44. ARMLIGhT (CESA), CORDIS 298176, and ASTIB (Politecnico di Torino). https://cordis.europa.eu/project/id/298176/reporting · https://www.polito.it/en/research/scenario/research-database?progetto=564%2F2015, as given by the cross-check, not re-opened.
- S45. Withdrawn in issue 0.2.0: the 15 s it carried is the requirement of Li and Fielding (S56).
- S46. FAA, special conditions 25-354-SC for the 787-8, Federal Register 07-3689, 30 July 2007, effective 29 August 2007, after notice 25-06-15-SC; and 25-365-SC, operation without normal electrical power, Federal Register E8-3714, 27 February 2008, effective 28 March 2008. https://www.govinfo.gov/content/pkg/FR-2007-07-30/pdf/07-3689.pdf · https://www.govinfo.gov/content/pkg/FR-2008-02-27/pdf/E8-3714.pdf · amended special conditions 25-354A-SC, 76 FR 39763, Federal Register 2011-16295, 7 July 2011, read in issue 0.2.1: https://www.govinfo.gov/content/pkg/FR-2011-07-07/pdf/2011-16295.pdf
- S47. Boeing, T. Dodt, *Introducing the 787*, ISASI and ESASI Lisbon, 2011, slides 28–29. https://ata-divisions.org/S_TD/pdf/other/IntroducingtheB-787.pdf
- S48. Parker Aerospace, Hydraulic Systems Division, *Bootstrap Reservoirs*, undated. https://www.parker.com/content/dam/Parker-com/Literature/Hydraulic-Systems-Division/HSD-literature-files/HSD_Bootstrap-Reservoir.pdf
- S49. AAIU Ireland, report 2018-020, ATR 72-212A EI-FCY, Cork, 24 August 2016, published 27 December 2018. https://aaiu.ie/sites/default/files/report-attachments/Report%202018-020_0.pdf
- S50. S. C. Jensen, G. D. Jenney, B. Raymond and D. Dawson, *Flight Test Experience With an Electromechanical Actuator on the F-18 Systems Research Aircraft*, NASA H-2425, October 2000. https://ntrs.nasa.gov/api/citations/20010039533/downloads/20010039533.pdf
- S51. T. Röben, *Hybrid Actuation in Primary Flight Control Systems*, RWTH Aachen, 2018, Table 3.3, as given by report D, not opened. https://publications.rwth-aachen.de/record/753456/files/753456.pdf?version=1
- S52. B. Aigner et al., *Assessment of Electromechanical Flight Control Actuators with Regard to Direct Operating Costs*, DLRK 2016. https://www.dglr.de/publikationen/2016/420171.pdf
- S53. C. Cabaleiro de la Hoz, M. Fioriti and L. Boggero, *Performance and Reliability Evaluation of Innovative High-Lift Devices for Aircraft Using Electromechanical Actuators*, Aerospace 11(6), 468, 11 June 2024. https://www.mdpi.com/2226-4310/11/6/468
- S54. F. Schettini, E. Denti, G. Di Rito and R. Galatolo, *Simulation of an All-Electric Flight Control System for the Evaluation of Power Consumption*, ICAS 2014. https://www.icas.org/icas_archive/ICAS2014/data/papers/2014_0897_paper.pdf
- S55. I. Chakraborty, D. Mavris, M. Emeneth and A. Schneegans, *A methodology for vehicle and mission level comparison of More Electric Aircraft subsystem solutions — application to the flight control actuation system*, Proc IMechE Part G, online 2014, https://doi.org/10.1177/0954410014544303; Lampl, Muschkorgel and Hornung, AIAA 2017-3066, https://doi.org/10.2514/6.2017-3066; both as given by report D, not opened.
- S56. W. Li and J. P. Fielding, *Preliminary Study of EMA Landing Gear Actuation*, ICAS 2012, paper 109. https://icas.org/ICAS_ARCHIVE/ICAS2012/PAPERS/109.PDF
- S57. FAA, *System Safety Assessments*, final rule, Amendment 25-152, Federal Register 2024-18511, 27 August 2024. https://www.govinfo.gov/content/pkg/FR-2024-08-27/pdf/2024-18511.pdf
- S58. Embraer, Phenom 300EV triple certification, 25 August 2026. https://embraer.com/media-center?detail=28160&mediatype=NEWS
- S59. Liebherr-Aerospace, electromechanical rudder actuator for the Phenom 300EV, 23 October 2026, as given by report D, not opened. https://www.liebherr.com/fi-fi/n/liebherr-supplies-electromechanical-rudder-actuator-for-phenom-300ev-%E2%80%93-a-milestone-in-civil-aviation-295040-4121348
- S60. EASA, *EASA certifies Airbus A400M*, 13 March 2013. https://www.easa.europa.eu/en/newsroom-and-events/press-releases/easa-certifies-airbus-a400m
- S61. As given by the cross-check and report D, not re-opened: EASA, 787-8 certification, https://www.easa.europa.eu/en/newsroom-and-events/press-releases/boeing-787-8-receives-easa-certification · EASA, A350-900 certification, https://www.easa.europa.eu/en/newsroom-and-events/press-releases/airbus-a350-900-easa-certified · ANA, 26 October 2011, https://www.ana.co.jp/eng/aboutana/press/2011/111026.html · SWISS, 15 July 2016, https://www.swiss.com/corporate/en/media/press-releases-archive/media-release-20160715 · EASA TCDS A.084 (ATR 72), https://www.easa.europa.eu/en/downloads/7358/en · NZ CAA, DHC-8 type acceptance, https://www.caa.govt.nz/assets/aircraft/type-acceptance-reports/Bombardier-DHC-8-Series.pdf · Embraer, E190-E2 certification, https://www.sec.gov/Archives/edgar/data/1355444/000129281418000513/embraerpr4q17_6k.htm
- S62. PKBWL, case 2517/15, Boeing 787, Warsaw, 2 December 2015, as given by report D, not opened. https://www.gov.pl/documents/905843/1047987/2015_2517_RK.pdf
- S63. EASA AD 2022-0245, PC-12/47E, https://ad.easa.europa.eu/ad/2022-0245; Eclipse, SIL 32-0003, https://eclipse.aero/wp-content/uploads/2021/08/SIL-32-0003.pdf; both as given by report D, not opened.
- S64. L. Boggero, *Design techniques to support aircraft systems development in a collaborative MDO environment*, PhD thesis, Politecnico di Torino, 2018, as given by report D, not opened. https://tesidottorato.depositolegale.it/bitstream/20.500.14242/303203/4/BOGGERO_PhD_Thesis.pdf
- S65. M. Fioriti et al., *On-board system architectures for hybrid/all-electric regional aircraft*, ICAS 2020, paper 1258, as given by report D, not opened. https://www.icas.org/ICAS_ARCHIVE/ICAS2020/data/papers/ICAS2020_1258_paper.pdf
- S66. Transport Canada, *Appendix 1 to the Operational Evaluation Report, Bombardier DHC8-400*, as given by report D, not opened. https://tc.canada.ca/en/aviation/commercial-air-services/operational-evaluation-reports/appendix-1-operational-evaluation-report-bombardier-dhc8-400
- S67. As given by report D and the cross-check, not opened: FAA, B-787 MMEL Rev. 19, 20 May 2025, https://www.boeing.com/content/dam/boeing/boeingdotcom/commercial/mmel/B787_Rev_19_5_20_2025.pdf · Latvia TAIIB, DHC-8-400 YL-BAF, 2012, https://www.taiib.gov.lv/en/media/190/download?attachment= · EASA/JAA, A380-800 cabin crew JOEB report, 2007, https://www.easa.europa.eu/sites/default/files/dfu/Airbus_A380_CC_JOEB_report.pdf · ATSB AO-2010-089, A380 VH-OQA, https://www.faa.gov/sites/faa.gov/files/QantasA380_Accident_Report.pdf · Liebherr, A350 lower cargo-door actuator, 20 July 2022, https://www.liebherr.com/shared/media/corporate/news/news-2022/07/20/aer/liebherr-press-release-airbus-lower-cargo-door-actuator-july2022.pdf

---

## 11. What this report adds, and what stays open

**Adds.** An answer to each of the nine questions, in order. Seventy-two figures with source, read level and status, and table T1 by function and aircraft, which is the exit of `KNU-EWTW-ACT-001-01` in draft. Eight derived tables, among them the one load table by phase near this class (D1), the register's L10 and E04 set against it (D5), and one gear leg's energy (D6). Twelve criteria proposed as mandatory (J1 to J12). Footprints by S-ATLAS address for each function and option. Ten flags: A to C on the taxonomy, D and E on the KNOT's footprints and field, F and I on its assumptions, G on the brief, H on the essential-loads analysis, J on the coupling with propulsion.

**Open.**
- Every figure of the eWTW: the actuation loads by function and phase for each option, which `KNU-EWTW-ACT-001-02` is to give and which replace L10 and E04, starting from the minimum set of surfaces after the loss of normal generation.
- The trim actuators of the 787 and the A220.
- The doors the question means, and chapter `052` in the taxonomy field (flag E).
- The rules not read, listed under section 5.1.
- Measured masses and draws of electric actuators against hydraulic ones, and the system mass breakdown of section 6, row 3.
- The order of precedence of the criteria and their thresholds, which the authority is to approve; the KNOT asks the fuel on the scoring mission first.
- The configuration of the main gear and distributed propulsion, through `KNOT-EWTW-MLG-001` and `KNOT-EWTW-PRP-001`.

---

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-28 | First issue |
| 0.2.0 | 2026-11-28 | Corrected after the assessment `RA-KNOT-EWTW-ACT-001_2026-11-28` 0.1.0 and the cross-check of issue 0.1.0. *Safety first*: the A380's cold start without heating, the braked-roll wording of CS 25.735, the common cause of the ATR 72's electric pumps, differential thrust, the alternate electrical supply. Answers 1 to 9 rewritten on the corrected figures. Flags A to H reworded; flags I and J added. Figures 2, 5, 11, 12, 16 to 20, 22, 24, 26, 28 to 33, 35, 36, 39, 41, 42, 44, 45, 48, 50 and 51 rewritten; figures 4, 6, 14, 15, 21, 23, 25 and 40 completed; figures 52 to 72 added; table T1 rebuilt. D1 relabelled as budgets; D3, D4, D6, D7 and D8 corrected (companion 0.2.0). Criteria J1 to J10 reworded, J11 and J12 added. Sections 5.2, 5.3 and 6 to 11 revised; source S45 withdrawn, sources S47 to S67 added |
| 0.2.1 | 2026-11-28 | After the addendum to the cross-check and section 3.12 of the assessment 0.3.0. The Honeywell blocks headed *Maximum Load* and *Minimum Load* as printed, on a visual reading by the producer of the cross-check (answer 4, flag H, figure 35, section 6 row 5, section 9, D1 and D5, companion 0.2.1); Safran's two editions kept apart, with no comparator (answer 2, figure 22); the 30 % read in the FAA proposal of 2016, and the hazard of the chafed wiring added to *Safety first* (figure 30); 25-354A-SC read (figure 50); sources S8, S33 and S46 completed |
