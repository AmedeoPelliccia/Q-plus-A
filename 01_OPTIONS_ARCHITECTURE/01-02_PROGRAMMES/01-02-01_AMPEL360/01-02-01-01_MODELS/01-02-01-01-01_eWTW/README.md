---
status: draft
standard_scope: governance
---

# AMPEL360 eWTW — Electric Wide Tube and Wing

<img width="1672" height="941" alt="image" src="https://github.com/user-attachments/assets/e6c8aae1-54c0-4926-9f8f-33ab7517c78a" />


> The AMPEL360 model of the advanced tube-and-wing class: an airliner of about 100 passengers on an electric / hybrid-electric candidate architecture, defined as one identity system seen through eleven breakdown views.

| Field | Value |
|---|---|
| Node | `01-02-01-01-01_eWTW` |
| Path | `01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW/` |
| Programme | AMPEL360 |
| Class | Advanced tube-and-wing — S-ATLAS [`092`][S-092] |
| Size class | 100 passengers, kept by ruling R2 of [`KNOT-EWTW-NRG-001`][KNOT-REG] ([SBS README][SBS] §6) |
| Propulsion posture | Conventional fuel in a thermal machine that generates electricity, with or without a propulsion battery. Batteries alone are excluded since ruling R2 of 2026-11-14, until a demonstrated pack closes the requirement mission. No hydrogen on board — liquid hydrogen is allocated to the [BWB-Q100][BWB] (architecture authority, 2026-11-07). The chain itself is open (`KNOT-EWTW-PRP-001`) |
| Status | **DRAFT** — concept definition; every identifier `PLANNED`; not a design baseline |
| Version | 0.3.48 |
| Date | 2026-12-15 |
| Owner | Amedeo Pelliccia — GQAOA |
| Lifecycle stage | `LC-A` Conceptual Design, per `02_LIFECYCLE_MODEL` v0.7.1 rev. I — see [§6](#6-lifecycle-baselines-and-the-path-to-first-release) |
| Conventions | [`AMPEL360-PBS-PN-CM-001`][CM-001] Issue 2 · [`AMPEL360-SBS-ID-CM-002`][CM-002] |

The eWTW's breakdown structures live under [`SBS`][SBS] — a federation of views over one identity system. Beside the SBS, the model holds its decisions and their inputs: the [KNOT register][KNOT-REG] and the [architecture relations][REL]. The fleet-level comparison between a conventional airliner and the AMPEL360 hydrogen-electric reference architecture is in the [root README][ROOT-DELTA]; this page states what of that reference the eWTW has **decided**, what it must **integrate** and what it leaves **open** — and where the model stands: what exists on disk, at which lifecycle stage, and which statements elsewhere in the repository still disagree with this page.

Nothing here is a design baseline. A planned part number establishes a controlled identity, not a manufactured component. Every figure in [§1](#1-status-at-a-glance) is derived from `main` at the commit stated and can be regenerated with the commands in [§10](#10-how-to-verify).

---

## Contents

1. [Status at a glance](#1-status-at-a-glance)
2. [Declared, integrated, open](#2-declared-integrated-open)
3. [System decomposition](#3-system-decomposition)
4. [SBS crosswalk — proposed allocations](#4-sbs-crosswalk--proposed-allocations)
5. [Open KNOTs](#5-open-knots)
6. [Lifecycle, baselines and the path to first release](#6-lifecycle-baselines-and-the-path-to-first-release)
7. [Exemplars](#7-exemplars)
8. [Governing documents and tools](#8-governing-documents-and-tools)
9. [Findings](#9-findings)
10. [How to verify](#10-how-to-verify)
11. [Revision history](#11-revision-history)

---

## 1. Status at a glance

Derived from `main` at `279bb700`, 2026-10-12, and unchanged at `e212e121`, 2026-11-07: no SBS record has changed in between, only READMEs.

| View | On `main` |
|---|---|
| PBS | 8 groups, 41 chapters. Chapter [`053`][PBS-053]: 10 sections, **59 assembly stations, 431 part nodes**, every station `PLANNED`; 13 station records declare the Issue 2 schema, none carrying it in full ([F15](#9-findings)), and 46 the Amendment A1 form ([F04](#9-findings)). The other 40 chapters are scaffolds |
| FBS | 13 top-level functions, 74 function nodes; an [allocation matrix][FAM] that allocates 17 stations of `053-000 … 053-300` to `eWTW-FBS-50` at station grain |
| WBS | 117 work nodes; a crosswalk for `EWTW-533001` |
| CBS · RBS · TPMS | For `EWTW-533001`: 16 cost-object rows, no figures · 6 risks `R-533001-01 … 06` · 3 measures — mass 80.3 kg (estimate), part count, interference (target not met) |
| IBS | 2 interface sets, 8 dossiers; an [ICD register][ICD-REG] of 8 rows — 4 identified, 4 awaiting a migration act |
| ReqBS | 5 [requirement candidates][REQ-533001] for `EWTW-533001`; no initial baseline |
| EBS | A derived [evidence index][EBS-IDX] of 11 rows — 4 on disk, 5 cited only (Clarification C1), 2 pending commit (LC-001) |
| LBS | README only |
| TPuBS | No information-architecture subject node and no data module; 19 publication modules, none listing a data module. The publications of chapter `021` were withdrawn on 2026-11-18 and those of section `003-900` on 2026-11-20 ([F24](#9-findings)) |
| Validator | [`tools/sbs_validate.py`][VAL] 0.1.2 — **FAIL, 1 check**: the pilot station's run-record is invalid YAML ([F08](#9-findings)) |

---

## 2. Declared, integrated, open

**Declared so far:**

- the scope (architecture authority, 2026-11-07 and 2026-11-14): **conventional fuel in a thermal machine that generates electricity, with or without a propulsion battery**. Batteries alone are excluded until reopened. No hydrogen is carried; liquid hydrogen is allocated to the [BWB-Q100][BWB];
- the fuselage PBS `053` — ten sections `053-000 … 053-900`, identifiers `PLANNED`;
- the energy-carrier structural provisions `053-900` — bay structure (`053-900-010`), crash protection and containment interface (`053-900-020`), mount and attach fittings (`053-900-030`) and the electric-energy maintenance compartment (`053-900-040`), with load overlays in `053-200` (bay integration) and `053-700` (bay support and crash);
- no auxiliary fuel tank: its footprint is preserved inert (`053-900-050`);
- the pack-bay and belly-fairing architecture — an unpressurised pack bay in the wing-to-fuselage fairing (`053-200-020`, pack-mount rails `EWTW-532002-050`). Where the fairing sits on the fuselage, and the bay with it, is open since 2026-12-11 (`KNOT-EWTW-WVP-001`): the name *belly fairing* does not decide it;
- an **electric, bleedless ECS based on E-packs** — taxonomy homes S-ATLAS [`021-100`][S-021-100] *Air Compression (Electric)* for its compressors and [`021-510`][S-021-510] *Environmental Cooling Unit — Electric* for its cooling; the PBS holds chapter `036` as *Pneumatic — Vacated*;
- tailcone provisions for the Auxiliary Power Module — mounts (`053-400-020`), firewall and thermal provisions (`053-400-030`): a location and a fire boundary, not a technology.

**The one system-level change already identifiable** is the transfer of the ECS power source from the engine's pneumatic domain to the electrical domain. It couples E-pack sizing to generation, distribution, protection and heat rejection — before any propulsion decision is taken.

**Open decisions**, which together gate the preliminary-design baseline: the energy carrier · the propulsion chain · the electrical sources · the role of energy storage · the architecture of essential power · the cruise point · the certification basis · the generation architecture · the location of the fuel · the fuselage section and cabin · the wing planform · the drag polar · the empty mass · auxiliary power and the stand · ice protection · the cooling cycle of the packs · actuation and utility power · the vertical position of the wing — the eighteen configuration decisions registered as KNOTs in [§5](#5-open-knots). The structure of the energy-carrier bay does not determine its content: batteries and conventional fuel tanks would each require a different realisation; cryogenic tanks are out of scope. The pages that called it a battery bay are amended or withdrawn ([F01](#9-findings)).

---

## 3. System decomposition

Status: **D** declared by the model · **I** integration need that follows from what is declared · **O** open decision.

The S-ATLAS column gives taxonomy homes. PBS codes are PBS-local (CM-001 §3.1) and need not coincide: PBS `074` is *Propulsion Power Electronics*, S-ATLAS `074` is *Propulsion Energy Storage Systems* ([F03](#9-findings)). The FBS column names the existing function nodes a system serves, as `eWTW-FBS-<n>`; allocations themselves are recorded in the FBS, not here.

| # | System | S-ATLAS | FBS | To be represented for eWTW | St. |
|---|---|---|---|---|:-:|
| 1 | Airframe | `051–059` | `50` · `10` | Fuselage, wings, empennage, propulsor attachments, doors, floors, compartments, fairings, equipment supports. Energy-carrier provisions, E-pack installation, penetrations, access and mass distribution. The vertical position of the wing is open (`KNOT-EWTW-WVP-001`) | D·I·O |
| 2 | Energy-carrier storage and delivery | `028` · `064` | `30` | Carrier containment, supports, charging or refuelling interfaces, gauging, isolation, links to consumers. **Conventional fuel is carried in every option since ruling R2**, and a propulsion battery in option C only. A bay is declared (`053-900`) and was defined for batteries; where the fuel is carried is not decided | D·O |
| 3 | Propulsion | `061–069` · `071–074` · `076–077` | `20` | Propulsive units, installation, power transmission, control and monitoring. **Electric propulsors in every option since ruling R2**: inverters, motors, optional gearboxes, propellers or fans. They are fed by a thermal machine on conventional fuel that generates electricity, in PBS group `060`, opened with chapter `068`. Distributed or concentrated propulsion is open | D·O |
| 4 | Electrical generation and storage | `024` · `068` · `074` | `30` · `40` | Main sources, conversion, storage, start, energy management. **A turbogenerator (`068`) is a source in every option since ruling R2**; batteries alone left the option set with it, and fuel cells (`075`) with hydrogen. The E-pack creates a significant demand; it does not determine the role of batteries, which is open | D·I·O |
| 5 | Electrical distribution | `024` · `076` · `079` | `40` | Buses, switchgear, converters, protection, harnesses, segregation, essential supplies. E-pack supplies and protection must be allocated now; a propulsion HV network in every option since ruling R2, from the turbogenerators to the electric propulsors | I·O |
| 6 | Thermal management | `021` · `078` | `70-40` · `20-40` · `30-30` | Equipment cooling, heat exchangers, ventilation, liquid loops, air inlets and outlets — integrated with the E-pack installation; a thermal-machine loop in every option since ruling R2, and a propulsion-battery loop in option C only | I·O |
| 7 | Flight controls | `027` · `022` | `60` | Computers, sensors, primary and secondary surfaces, actuators. No model-specific change declared; differential thrust only if distributed propulsion is chosen | O |
| 8 | Actuation and utility power | `029` | `60-50` · `110-20` | Pumps, accumulators, actuators, hydraulic lines, possible EHA and EMA. The electric ECS does not decide the fate of hydraulics — technology allocated function by function (`KNOT-EWTW-ACT-001`) | O |
| 9 | ECS, pressurisation, pneumatics | `021` · `036` | `70-10` · `70-20` | E-packs (`021-510`), electric compressors (`021-100`), air treatment, distribution, recirculation, thermal regulation, cabin pressure. **Bleedless ECS declared**; pack bay in the wing-to-fuselage fairing, whose place on the fuselage is open (`KNOT-EWTW-WVP-001`); any other pneumatic consumer is treated separately. The cooling cycle of the packs is open (`KNOT-EWTW-ECS-001`) | D·O |
| 10 | Ice and rain protection | `030` | `70-30` | Surfaces and inlets, probes and windshield heating, rain removal. Technology open (`KNOT-EWTW-ICE-001`): **a bleedless ECS is not an aircraft without bleed** | O |
| 11 | Landing gear, braking, steering | `032` | `110` · `50-40` | Legs, retraction, wheels, brakes, anti-skid, steering, doors, structural interfaces. Bay and fitting structure defines an integration scope, not the gear design: NLG bay `053-100-020` with NLG fittings `053-800-030`, MLG wheelwell `053-200-030`. The MLG configuration is open (`KNOT-EWTW-MLG-001`) | I·O |
| 12 | Avionics and flight management | `022` · `023` · `031` · `034` · `042` · `046` | `80` · `90` | Navigation, communication, surveillance, guidance, instruments, alerting, systems management; E-pack control and indication now, energy management once the sources are chosen | I·O |
| 13 | Cabin, cargo, equipment | `025` · `033` · `035` · `044` · `050` | `100` | Furnishings, seats, floors, lighting, oxygen, water and waste, holds, evacuation; interfaces with air distribution. Floor structure (`053-700-010 … -050`) and seat tracks (`053-700-060`) carry planned part trees; water and waste has no S-ATLAS chapter yet ([F03](#9-findings)) | I |
| 14 | Protection and emergency | `026` · `047` · `079` | `120` | Fire and smoke detection, source isolation, electrical protection, continuity of essential functions. **Fire protection of the thermal machine and its fuel in every option since ruling R2; thermal-propagation management if propulsion batteries are present (option C)** | I·O |
| 15 | Auxiliary power and ground services | `049` · `012` | `40-50` · `110-40` | External power, auxiliary sources, start, emergency supplies, service interfaces — sized against E-pack demand and the energy configuration. Tailcone mounts and firewall are declared (`053-400-020`, `-030`); the name *Auxiliary Power Module* does not determine its technology, and whether a module is carried is open (`KNOT-EWTW-AUX-001`) | I·O |
| 16 | Diagnostics and maintenance support | `045` | `130` | Monitoring, built-in test, fault recording, access, test points, support equipment — extending to the E-packs and to whatever equipment is selected; TPuBS follows its configuration and effectivity | I |

---

## 4. SBS crosswalk — proposed allocations

The PBS nodes below exist. Stations of `053-000 … 053-300` are already allocated to `eWTW-FBS-50` at station grain; the functions in this table refine that allocation and are proposed, to be formalised in the FBS under CM-002. Interfaces marked **registered** have a row with an identifier in the [ICD register][ICD-REG]; the others are still to be registered in the IBS.

| Domain | FBS function to represent | PBS node | IBS interfaces |
|---|---|---|---|
| `053` forward structure | Support and restrain the radome on the airframe | `eWTW-PBS-053-100-040` (assembly `EWTW-531004-000`) | Dossiers exist in [`eWTW-IBS-531004`][IBS-531004] — lightning protection, weather radar, forward pressure bulkhead, removal envelope, tolerance stack; their register rows await a migration act |
| `053` NLG bay | Bound the bay and carry the loads assigned to its walls | `eWTW-PBS-053-100-020` | **Registered:** `ICD-EWTW-531002-538003` to the NLG fittings (`053-800-030`). To register: surrounding structure, gear envelope, doors, penetrations |
| `053` rear fuselage zone | Carry fuselage loads through the zone — recorded under `eWTW-FBS-50` | `eWTW-PBS-053-300-010` (assembly `EWTW-533001-000`) | **Registered:** `ICD-EWTW-533001-538002` rear pressure bulkhead · `ICD-EWTW-533001-534001` tailcone production join · `ICD-EWTW-533001-021` outflow-valve surround ([dossiers][IBS-533001]) |
| `053` floor | Support the passenger floor and carry its loads | `eWTW-PBS-053-700-020 … -040` (forward, centre, rear) · `-050` (panels) | Beams, panels, side structure, installations |
| `053` seat tracks | Provide seat attachment and load transfer | `eWTW-PBS-053-700-060` | Seats, fasteners, floor, supporting structure |
| `053` pressure bulkheads | Close the pressurised volume and carry pressure loads | `eWTW-PBS-053-800-010` (forward) · `-020` (rear) | **Registered:** rear joint `ICD-EWTW-533001-538002`; forward: radome dossier `eWTW-IBS-531004-538001`. To register: skin, frames, seals, penetrations |
| `053-900` energy-carrier bay | Integrate the energy module and carry its loads in the assigned scenarios | `eWTW-PBS-053-900-010` · crash and containment `-020` · mounts `-030` | Supports, envelopes, access, load paths, system connections — content-dependent until `KNOT-EWTW-NRG-001` closes |
| `021` ECS | Condition and distribute air at the required state | Chapter `eWTW-PBS-021-000` exists as a scaffold — **the E-pack station and its part numbers are still to be realized under it**, realizing S-ATLAS `021-100` and `021-510`; its mount rails already exist in the fairing (`EWTW-532002-050`) | Electrical supply, air, control, installation, exhaust, maintenance |

One distinction is deliberate: a TPuBS node is a publication node. It describes the product; it can never identify an E-pack or give it a part number (CM-001 §9). The link runs from the product, with its configuration and effectivity, to the publication — never the other way round. The publications of chapter `021` were the counter-example, and were withdrawn on 2026-11-18: 210 data modules for a system that has no station yet, and an illustration that PBS notes cited as their authority ([F24](#9-findings), [F01](#9-findings); [withdrawal record][WDR-021]). Those of section `003-900`, which described the charging of an aircraft that stores its energy in batteries alone, followed on 2026-11-20 ([record][WDR-003]). The form that a subject node takes once a product exists is in [`AMPEL360-AMM-INFOCODE-CM-001`][CM-INFOCODE] (proposed).

---

## 5. Open KNOTs

Uncertainty is managed with the KNOT/KNU method, knowledge threads and knowledge units, as in the sibling model [MRTT-Q300][MRTT]. Identifiers and owners are proposed; they take effect when recorded. Each KNOT has a record in the [KNOT register][KNOT-REG], under [`AMPEL360-KNOT-CM-004`][CM-004] (proposed): its options, criteria, rulings with their rationale, and the Knowledge Units (KNUs) — research, analyses and other work — that resolve it. The tables below are views of those records. The [architecture relations][REL] node projects taxonomy and programme relations onto these KNOTs: the candidates for a decision, and a check of what it waits for.

### Configuration decisions

These are LC-B deliverables — *major configuration decisions* in the [lifecycle model][LCM] §3. Each is taken, or explicitly deferred with its rationale, before `REV-B_RELEASED` of any scope it affects. LC-A work proceeds under recorded assumptions, and each assumption names the KNOT that would invalidate it.

**Scope narrowed on 2026-11-07** by the architecture authority: the eWTW is all-electric, or hybrid-electric with conventional fuel, and carries no hydrogen; liquid hydrogen is allocated to the [BWB-Q100][BWB]. `KNOT-EWTW-NRG-001` and `KNOT-EWTW-SRC-001` are narrowed to that scope and stay open within it.

**Scope narrowed again on 2026-11-14** by ruling R2 of `KNOT-EWTW-NRG-001`: the eWTW keeps 100 seats; its requirement mission is 2,000 km, its scoring mission the average stage of about 1,100 km, and a stage of 500 km is a sensitivity; batteries alone are not a candidate until a demonstrated pack closes the requirement mission. The choice left open is between fuel for a turbogenerator alone and fuel with a propulsion battery.

**Deferred on 2026-11-14** by ruling R3 of `KNOT-EWTW-NRG-001` and ruling R1 of `KNOT-EWTW-SRC-001`: conventional fuel carries the mission energy and a turbogenerator is a main source in every option, and the fuel storage and the turbogenerator installation are authorised for definition. The choice that remains was held by three KNOTs and stays in one, `KNOT-EWTW-STO-001`. Ruling R1 was completed the same day. Three KNOTs were opened for what the research exposed: the cruise point, the certification basis, and the location of the fuel. A fourth followed on 2026-11-15, the generation architecture: the number, rating and position of the turbogenerators are not decided by the role of storage. R2 also removes batteries alone from `KNOT-EWTW-SRC-001` and the all-electric chain from `KNOT-EWTW-PRP-001`.

**Convention fixed on 2026-12-05** by ruling R4 of `KNOT-EWTW-NRG-001`: in the screenings the take-off power is a demand, the total mechanical power required at the shafts of the propulsors, 0.20 kW for each kilogram of take-off mass as an assumption, between 0.16 and 0.25. A demand is set against the rating of a component at the same boundary and operating condition. The ruling scores no option and fixes no quantity; take-off on a hot day, from a high field and with one unit lost remain to be computed.

**Seating fixed on 2026-12-06** by ruling R1 of `KNOT-EWTW-FUS-001`: the cabin seats its 100 passengers four abreast, two and two, with one aisle; the cabin width and the cross-section stay open. Liquid hydrogen stays with the [BWB-Q100][BWB], and the wide tube is no longer meant as the ground for tanks of liquid hydrogen: of the two purposes stated on 2026-11-16, comfort stays. The ruling scores and excludes no option. The figures of the working reference were computed at five abreast and stay so until they are computed again.

**Wing height opened on 2026-12-11** by decision of the architecture authority, on the research of `KNOT-EWTW-MLG-001`, which is not in the register yet: no record said where the wing meets the fuselage, and `KNOT-EWTW-WVP-001` asks whether it is low, with its box under the cabin floor, or high, with its box above the cabin. Its record names chapters `053` and `057` and gates the station of the wing-to-fuselage fairing (`053-200-020`): where the fairing sits, with the pack bay in it. The decision is coupled to the main landing gear, and neither depends on the other: one unit of `KNOT-EWTW-MLG-001` draws the four pairings of wing position and gear support, a second compares them, and both choices stay open. No criterion is entered, and no option is scored.

**First comparative study approved on 2026-12-15** by decision of the architecture authority, on a proposal of working assumptions for the 27 KNOTs and on its audit, neither of which is in the register. The study draws and compares one configuration of the eWTW under one working assumption for each KNOT, which each record carries among its assumptions, where it begins *working assumption of the first comparative study*, and each dossier shows. They are assumptions and not rulings: no option is chosen, scored or excluded, no criterion is approved, no KNOT changes its resolution, and each assumption names the KNOT that would invalidate it. In short: four abreast in a cabin 3.00 m wide, tried beside the 2.74 m of the reference type, with the outer shape not taken; a cantilever wing of 40 m of span at aspect ratio 17, as a control, with the brace and the fold assessed apart; the four pairings of wing height and gear support on that planform, the low wing with the gear on the wing drawn first; four turbogenerators on the wing and eight electric propellers, as a packaging case; fuel in the wing box and no propulsion battery; and the restart of a turbogenerator in flight after the loss of all of them as a case with no source on record. The cruise point of ruling R2 stands, and so does criterion `M5` as that ruling approved it: the study gives central estimates of the margin for both wing supports, with the fuel of the scoring mission beside each; the gap is recorded at the concept baseline, and at the release of the preliminary-design baseline the justified upper limit of the margin is at or below −26 %. The *Meanwhile* column below says what the records held before the study and is not rewritten.

| KNOT | Question | Unblocks (§3 rows) | Meanwhile | Proposed owner |
|---|---|---|---|---|
| `KNOT-EWTW-NRG-001` | Energy carrier: batteries, conventional fuel for a thermal machine — or both? Cryogenic hydrogen is out of scope | 2 · 4 · 6 · 14, and the content of `053-900` | Assumed: the carrier is not aft of the rear pressure bulkhead ([`BL-053-300-010-A2`][BL-A2]). `KNOT-MRTT-CMA-001` targets commonality with the eWTW family under an LH₂ baseline — a premise the eWTW no longer offers; to be revisited in the [MRTT-Q300][MRTT] model | `STK_SE` |
| `KNOT-EWTW-PRP-001` | Propulsion chain: all-electric, or hybrid-electric with a thermal machine on conventional fuel; distributed or not? The all-electric chain left with ruling R2 | 3 · 5 · 6 · 7 | The PBS skeleton holds a group for the thermal machine (`060`) beside the electric group ([`070`][PBS-070]) | `STK_SE` |
| `KNOT-EWTW-SRC-001` | Electrical sources: turbogenerators (`068`), batteries (`074`) — alone or combined? Fuel cells (`075`) left the option set with hydrogen | 4 · 5 · 15 | — | `STK_SE` |
| `KNOT-EWTW-STO-001` | Role of energy storage: propulsive energy, buffering for start, transients and peaks, or essential and emergency supply only? | 4 · 6 · 14 | — | `STK_SE` |
| `KNOT-EWTW-ESS-001` | Essential power: which sources, what segregation and what duration keep essential functions available? | 5 · 12 · 14 · 15 | — | `STK_SAF` |
| `KNOT-EWTW-CRZ-001` | Cruise point: which Mach number and which altitude? | 3 · 5 · 9 | Working reference of ruling R2, as an assumption: 360 kt at 31,000 ft. The altitude waits for the sizing of the turbines | `STK_SE` |
| `KNOT-EWTW-CRT-001` | Certification basis: which specification, which special conditions, and which requirements have no text yet for this aircraft? An obligation, not a choice | 3 · 4 · 14 | CS-25 at Amendment 28 and SC E-19 are read at the source; no record declares the basis | `STK_SAF` |
| `KNOT-EWTW-GEN-001` | Generation architecture: how many turbogenerators, of what rating, and where are they installed? | 3 · 4 | Take-off demand of 0.20 kW/kg at the shafts of the propulsors, an assumption at the boundary that ruling R4 of `KNOT-EWTW-NRG-001` fixed: near 8.8 MW on the requirement mission of the mission screening, and 7.83 MW at the working reference with technology set `T1`, 8.97 MW at the shafts of the gas turbines. Against that demand the cruise asks a gas turbine at least 1.47 times as large by two published tables at 30,000 ft and 350 kt, their nearest point, and at least 1.51 times when that result is carried to the working reference, 31,000 ft and 360 kt, by the shape of the rule, a hypothesis. At the slowest candidate point of the screening of the cruise points, by the rule alone, the take-off demand is the larger, by 2 %. Units on record of 0.6 to 1 MW, none flown | `STK_SE` |
| `KNOT-EWTW-FUL-001` | Where is the fuel carried — in the wing, in the fuselage bay, or in both — and what does the energy-carrier bay then hold? | 1 · 2, and the content of `053-900` | Assumed: the carrier is not aft of the rear pressure bulkhead ([`BL-053-300-010-A2`][BL-A2]) | `STK_SE` |
| `KNOT-EWTW-FUS-001` | Fuselage: which cross-section and which length, and what cabin area for 100 passengers? | The fuselage (`053`), and the volume of `053-900` | Ruling R1 of 2026-12-06: four abreast, two and two, with one aisle; the cabin width and the cross-section are open. A first screening sizes four abreast in the cabin of the reference type, 2.74 m wide, with 79 m² of floor; no wider cabin of four abreast is sized. The seating of the working reference of ruling R2, five abreast, is superseded | `STK_SE` |
| `KNOT-EWTW-WNG-001` | Wing: which span, which aspect ratio and which area? | The wing (`057`), and the fuel its box holds | A first screening sizes three wings, of aspect ratio 11.5, 14 and 17; no wing is chosen. Working reference of ruling R2: about 40 m of span in flight | `STK_SE` |
| `KNOT-EWTW-AER-001` | Drag polar: which wetted area, which parasite drag and which lift-to-drag ratio at each cruise point? An obligation, not a choice | The fuel and the carbon dioxide metric of every cruise point | A polar of first order by option, set on one jet and on one turboprop in service, with no second reader | `STK_SE` |
| `KNOT-EWTW-MAS-001` | Empty mass: what does the eWTW weigh empty under each option of its fuselage and of its wing, and which part rests on structural technologies not yet in service? An obligation, not a choice | The fuel of every option | An empty mass of first order by option: 31 to 36 t at nominal values | `STK_SE` |
| `KNOT-EWTW-AUX-001` | Auxiliary power and the stand: what supplies the aircraft on the ground and starts its turbogenerators — the ground alone, a turbogenerator, or an auxiliary power module? | 15 | Tailcone mounts and firewall declared for a module (`053-400-020`, `-030`); its technology is not determined | `STK_SE` |
| `KNOT-EWTW-ICE-001` | Ice protection: how are the wing, the tail, the propellers and the inlets protected with no bleed air — heat, expulsion, boots, or a combination? | 10 | The essential-loads analysis leaves it unsupplied after the loss of the normal sources; no load analysis carries it | `STK_SE` |
| `KNOT-EWTW-ECS-001` | Cooling cycle of the packs: an air cycle fed by the electric compressors, a vapour cycle, or both? | 6 · 9 | Electric packs declared with no cycle; the concept of operations carries no figure of power | `STK_SE` |
| `KNOT-EWTW-ACT-001` | Actuation and utility power: central hydraulics with electric pumps, local electro-hydraulic units, or electromechanical actuators — function by function? | 7 · 8 · 11 | Load L10 of the essential-loads analysis stands for the power of the surfaces whatever the technology | `STK_SE` |
| `KNOT-EWTW-WVP-001` | Vertical position of the wing: low, with its box under the cabin floor, or high, with its box above the cabin? | 1, with the wing (`057`) and the station of the wing-to-fuselage fairing (`053-200-020`) | No record states the height of the wing. The model declares a pack bay in a wing-to-fuselage fairing that it calls a belly fairing, and the mission screening keeps the airframe of the reference type | `STK_SE` |

The architecture-relations projection is a pilot, not an inventory of every eWTW decision. It covers only roles explicitly configured in `programme-relations.yaml`: electric power for propulsion (`KNOT-EWTW-SRC-001`) and essential electrical power (`KNOT-EWTW-ESS-001`). The AUX, ICE, ECS and ACT decisions above are not projected.

The decisions constrain one another. The carrier is the root; sources and propulsion chain are best closed together. Since 2026-11-14 the carrier and the sources are deferred to the role of storage, and the cruise point and the certification basis come before the decisions they feed. The four system decisions opened on 2026-11-24 hang from them. The vertical position of the wing, opened on 2026-12-11, depends on none of them in its record: of its eleven couplings the diagram draws two, to the wing planform and to the fuselage section. Its coupling to the main landing gear is not drawn, because `KNOT-EWTW-MLG-001` is in the table under the diagram; the two are assessed together:

```mermaid
flowchart LR
  EP["Declared: electric bleedless ECS<br/>E-pack demand"]
  NRG["KNOT-EWTW-NRG-001<br/>energy carrier"]
  SRC["KNOT-EWTW-SRC-001<br/>electrical sources"]
  PRP["KNOT-EWTW-PRP-001<br/>propulsion chain"]
  STO["KNOT-EWTW-STO-001<br/>role of storage"]
  ESS["KNOT-EWTW-ESS-001<br/>essential power"]
  CRZ["KNOT-EWTW-CRZ-001<br/>cruise point"]
  CRT["KNOT-EWTW-CRT-001<br/>certification basis"]
  FUL["KNOT-EWTW-FUL-001<br/>fuel location"]
  GEN["KNOT-EWTW-GEN-001<br/>generation architecture"]
  FUS["KNOT-EWTW-FUS-001<br/>fuselage section and cabin"]
  WNG["KNOT-EWTW-WNG-001<br/>wing planform"]
  AER["KNOT-EWTW-AER-001<br/>drag polar"]
  MAS["KNOT-EWTW-MAS-001<br/>empty mass"]
  AUX["KNOT-EWTW-AUX-001<br/>auxiliary power and the stand"]
  ICE["KNOT-EWTW-ICE-001<br/>ice protection"]
  ECS["KNOT-EWTW-ECS-001<br/>cooling cycle of the packs"]
  ACT["KNOT-EWTW-ACT-001<br/>actuation and utility power"]
  WVP["KNOT-EWTW-WVP-001<br/>vertical position of the wing"]
  NRG --> SRC
  NRG --> PRP
  SRC ---|"closed together"| PRP
  SRC --> STO
  SRC --> ESS
  STO --> ESS
  SRC --> AUX
  NRG -.->|"deferred to"| STO
  SRC -.->|"deferred to"| STO
  CRZ --> PRP
  CRZ --> SRC
  CRT --> PRP
  CRT --> STO
  CRT --> ESS
  NRG --> FUL
  STO --> FUL
  CRZ --> FUL
  FUL ---|"coupled"| GEN
  SRC ---|"coupled: turbogenerator ground mode"| AUX
  FUS --> AER
  WNG --> AER
  AER --> CRZ
  FUS --> MAS
  WNG --> MAS
  MAS --> CRZ
  FUS --> FUL
  WNG --> FUL
  FUS ---|"coupled"| WNG
  WNG ---|"coupled"| CRZ
  CRZ --> GEN
  CRT --> GEN
  STO --> GEN
  GEN ---|"closed together"| PRP
  GEN --> ESS
  EP --> SRC
  EP --> ESS
  ESS --> AUX
  GEN --> AUX
  WNG --> ICE
  PRP --> ICE
  CRZ --> ECS
  ECS ---|"coupled"| AUX
  ACT ---|"coupled"| ESS
  WVP ---|"coupled"| WNG
  WVP ---|"coupled"| FUS
```

### Ownership and taxonomy rulings

Recorded as pending in the PBS; each decides where a scope lives.

| KNOT | Question | Recorded at | Proposed owner |
|---|---|---|---|
| `KNOT-EWTW-MLG-001` | MLG configuration: trunnions on wing or on fuselage structure? The `053-200` engine (1.3.2) leaves the support open and stops for review if it finds the earlier wing allocation `ICD-EWTW-532003-057`. The ruling remains due before the depth pass. Coupled since 2026-12-11 to `KNOT-EWTW-WVP-001`: the two choices are drawn in the same schemes, and neither is scored without the other | `053-200-030` | `STK_SE` |
| `KNOT-EWTW-LUG-001` | Wing-attach lugs: fuselage side or `057`? | `053-200-010` | `STK_SE` |
| `KNOT-EWTW-KEL-001` | Keel-beam taxonomy home: extend S-ATLAS `053-600`, or bind to an existing node? The station has no `realizes:`, and the `053-200` engine declares `ICD-EWTW-532003-536009` toward it | `053-600-090` | `STK_CM` |
| `KNOT-EWTW-DFN-001` | Dorsal-fin root fairing: `053` or `055`? | `053-400-040` | `STK_SE` |
| `KNOT-EWTW-TSI-001` | Tail-strike indicator and sensing: which owner? | `053-300-030` | `STK_SE` |
| `KNOT-EWTW-LCM-001` | Lifecycle notation: `LC-A` or `LCS-A` in baseline records; stage-folder names; re-pin when the registry is released | [§6](#6-lifecycle-baselines-and-the-path-to-first-release) | `STK_CM` |

### 3D models and their assembly

One 3D model of record exists: `EWTW-533001-000`, the structure of the rear fuselage zone. Three decisions come before a second model is assembled to it. The first two hold for any next model. The third is specific to the rod set of `053-300-020`.

| KNOT | Question | Recorded at | Proposed owner |
|---|---|---|---|
| `KNOT-EWTW-CAD-001` | 3D model of record: is its source a generator script or a FreeCAD document, and how are station models assembled and identified? The model of record is generated by a CadQuery script; the lifecycle registry expects FreeCAD deliverables in revision folders | `053-300-010`, lifecycle registry §7 | `STK_CM` |
| `KNOT-EWTW-DAT-001` | Datum and master geometry: which reference frame and which envelope do the 3D models of the fuselage stations share, and who owns them? The model of record declares both inside its own request | `053-300-010` | `STK_SE` |
| `KNOT-EWTW-ROD-001` | Rear adjustable rods: what do they connect, and which loads do they carry? The station declares no interface | `053-300-020` | `STK_SE` |

`KNOT-EWTW-CAD-001` and `KNOT-EWTW-DAT-001` are best closed together. By the records, the stations that mate with the model of record are the tailcone (`053-400-010`) and the rear pressure bulkhead (`053-800-020`): station `053-300-010` declares an interface with each, and none with the rods. The rod set has no host until `KNOT-EWTW-ROD-001` is ruled.

**Since 2026-12-14** the research of `KNOT-EWTW-DAT-001` is in its [dossier](01-02-01-01-01-02_KNOT_Knowledge-Node-Register/053_Fuselage/KNOT-EWTW-DAT-001/README.md). It found that the frame which the model of record declares is left-handed, and that its files, read right-handed as their formats define them — X aft and Z up, so that +Y is to starboard — hold the mirror image of what its request describes ([F25](#9-findings)). Nothing has been built from the model, and no second model is to be assembled to it while its frame and its sides are unsettled. The KNOT stays open, with seven mandatory criteria proposed and no option scored.

---

## 6. Lifecycle, baselines and the path to first release

| Item | Statement |
|---|---|
| Controlling model | The constitutional **LC-letter** lifecycle, `LC-A` to `LC-N` |
| Canonical registry | [`02_LIFECYCLE_MODEL/README.md`][LCM] — **v0.7.1, revision I, status draft** (verified 2026-11-07) |
| Stage of this model | `LC-A` Conceptual Design. Nothing is released: no `REV-A_RELEASED` exists for any eWTW scope |
| `LC01`–`LC14` tokens | Not used — the registry excludes that axis. The SBS README still carries `LC01` ([F05](#9-findings)) |
| Integrated baselines | One: [`BL-053-300-010-A2`][BL-A2] — `PROPOSED`, `releasable: false` |
| Stage folders | Pattern `CAD-REVDIR-001` (registry §7) is recommended; its application to SBS artefacts, and the notation of baselines, are proposed in `AMPEL360-SBS-LC-CM-003`, which is not on `main` (`KNOT-EWTW-LCM-001`). No stage directories exist yet |

### Baseline `BL-053-300-010-A2`

Scope `eWTW-PBS-053-300-010`, the rear fuselage zone; supersedes A1. Status `PROPOSED`, `releasable: false`; release decision: none recorded.

- **Gate criteria.** Six of seven are recorded as met, and all six are documentary or allocation criteria: identity bound and concept geometry present (PBS), functions allocated (FBS), interfaces declared (IBS), first estimates recorded (TPMS), risk register opened (RBS), evidence indexed (EBS). They record that artefacts exist and are allocated, not that they are adequate. The seventh, the ReqBS initial set, is missing.
- **Membership.** The record names its members by file path and evidence string; it does not pin them to exact revisions or content hashes. A baseline is a set of exact revisions together with its gate criteria — advancing an artefact makes a gate satisfiable; release is a decision that refers to that set (the principle proposed in CM-003). A2 cannot be released until that set is pinned.
- **Open items.** A measured interference: bracket `EWTW-533001-031` #11 overlaps doubler `EWTW-533001-041` by 34,856.8 mm³ ([`TPM-533001-INTERF`][TPM-533001], risk [`R-533001-06`][RISKS-533001]). The figure equals the volume of one bracket: it is an artefact of two malformed bodies, not a clash ([F23](#9-findings)). The station run-record is invalid YAML. Separately, the verification report flags four NDT plug seats on segment butt joints as INFO for design review ([F11](#9-findings)).

### Path to the first release

1. Repair the run-record at its source: fix the generator's YAML serialization, regenerate the record with the repaired generator, and keep the invalid record as superseded evidence; the validator then passes ([F08](#9-findings)).
2. Author the ReqBS initial set for the station; its five [requirement candidates][REQ-533001] are the starting point.
3. Remove the interference with a geometry revision, re-verified with zero hard interferences ([F09](#9-findings)).
4. Disposition the plug seats against the applicable requirements: redesign, justified acceptance, or an explicitly accepted deferral ([F11](#9-findings)).
5. Pin the membership — every member artefact at an exact revision, commit and content hash — and record the resulting configuration with its closure evidence, so that the release act is a ratification and not only an authorisation (`QPLUS-LC-RATIFY-001`, registry v0.7.1).
6. Record the release decision — act, date, authority — in the baseline record: `REV-A_RELEASED` for the scope.

Committing the LC-001 analysis package ([F10](#9-findings)) is not a gate criterion of A2, but its findings feed `R-533001-05` and a ReqBS candidate, so it belongs before step 2.

### Path to the concept baseline of the aircraft

Proposed on 2026-11-16, at the request of the authority, as the shortest way to the choice of a reference configuration. It is a plan, not a ruling.

The release of a concept baseline asks for a first concept with its first geometry and early proportions, an initial requirements baseline, an initial upgrade watch list, and the readiness level and the assumptions of each immature element ([lifecycle model][LCM], §3 and §13.2). The major configuration decisions are due at the preliminary-design baseline. The concept baseline needs a value for the three that give the aircraft its proportions — the cruise point, the fuselage section and the wing planform — by ruling where the screening separates the options, and as a recorded assumption where it does not.

| Step | Who | What | Exit |
|---|---|---|---|
| 1 | Outside research, in parallel | The three briefs: `KNU-EWTW-FUS-001-01`, `KNU-EWTW-WNG-001-01`, `KNU-EWTW-AER-001-01` | Three reports |
| 2 | Reviewer | The reports arbitrated; the dimensions each option gives to the fuselage and to the wing (`KNU-EWTW-FUS-001-02`, `KNU-EWTW-WNG-001-02`) | Three research records; one record of dimensions (`KNU-EWTW-AER-001-03`) |
| 3 | Reviewer | A polar of first order, checked against a published type, and the screening run once over every combination of section, planform and cruise point (`KNU-EWTW-AER-001-02`), with the empty mass of each option (`KNU-EWTW-MAS-001-02`) | One table: fuel, carbon dioxide metric, installed power and time for each combination |
| 4 | Authority | The criteria. Those of the cruise point approved; the purpose of the wide tube, comfort, stated as a mandatory criterion with a measure and a value; the limit on the span | Criteria `APPROVED` in the three KNOTs |
| 5 | Authority | One act for the cruise point, the section and the planform, which are sized together: the mandatory criteria first, then the north star | A reference configuration. What the table does not separate by more than its margin stays open, with the reference value as an assumption |
| 6 | Authority, with the reviewer | The baseline record of the aircraft scope: dimensions of record, initial requirements, upgrade watch list, the readiness level and the assumptions of each critical element, and the KNOTs left open with the assumption each one carries | `REV-A_RELEASED` for the aircraft scope |

Steps 2 and 3 are one piece of work, and steps 4 and 5 can be one act.

Step 1 was delivered on 2026-11-17, and its three records are in the [KNOT register][KNOT-REG]. They change step 3 in two ways. The screening carries the empty mass each option changes, because the one sized comparison read gives a blended body of 98 seats a better lift-to-drag ratio and a higher fuel burn. And the polar is checked through the fuel of a published mission, because no manufacturer publishes a lift-to-drag ratio with its conditions.

On 2026-11-18 the reviewer completed step 1 by direct research, at the request of the authority: four more records, with no second reader. They give the widths of four, five and six seats abreast, a public method for the polar and for the masses, and a first estimate of what topology optimisation and additive manufacturing would gain. `KNOT-EWTW-MAS-001` now holds the empty mass by option.

Steps 2 and 3 were delivered the same day in a first issue, the [screening of the configurations][CFG]: dimensions by section, a polar and an empty mass by option, and one table over 144 aircraft, with no second reader. It was run against the objective the authority set that day: 26 % below the new-type level of the carbon dioxide standard, and beyond. At nominal values no aircraft is below the level. With the baskets of the ICAO experts for 2037 the best is 18.8 % below. A mechanical drive on the same airframe is about ten points better than the electrical chain. Installed power and time are not in its table, because it does not size the propulsion system; the one record of dimensions (`KNU-EWTW-AER-001-03`) waits for the choices.

The authority then attached the database of EASA of certified carbon dioxide metrics, and the screening carries two of its types as checks in a second issue. A turboprop in service, the ATR 72-212A with PW127XT-M engines, stands 20.3 % below the new-type level, and the A220-100 11.4 % below. The nominal chain of the eWTW has the efficiency the certified turboprop shows, and the objective asks a product of efficiency and lift-to-drag of 5.4 to 5.5: a third more than that turboprop has, and less than the jet has.

On 2026-11-24 the authority took the first part of step 4 and prepared step 5, by [ruling R2](01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/KNOT-EWTW-CRZ-001_ruling-R2_2026-11-24.md) of the cruise point. The ten criteria of the cruise point are approved, two with a modification. A working reference is taken as an assumption: 360 kt at 31,000 ft, the section of five abreast, and a wing of about 40 m of span in flight. With the baskets of 2037 that aircraft stands 27.2 % below the level, and no wing inside code letter C reaches 26 %; with none of the four gains of 2037 granted it stands 2.1 % above ([review record](01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md)). Still open in step 4: the criteria of the section and of the wing, and whether the wing folds or takes code letter D.

On 2026-12-06 the authority fixed the seating, outside the order of the steps, by [ruling R1](01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/KNOT-EWTW-FUS-001_ruling-R1_2026-12-06.md) of the fuselage: four abreast, two and two, with one aisle. It is a decision on the product and not a scoring; the cabin width and the cross-section stay for step 5. The same act withdrew the second purpose of the wide tube, the ground for tanks of liquid hydrogen, so step 4 asks one criterion of the section, comfort, and its row in the table is restated. The working reference keeps its cruise point and its wing. Its seating, five abreast, is superseded, and no cabin width is taken in its place yet.

On 2026-12-15 the authority approved a first comparative study under working assumptions ([§5](#5-open-knots)). It takes a cabin width, a wing and an order of drawing for the four pairings of wing height and gear support, so that one configuration can be drawn and compared. None of them is the reference configuration of step 5, and step 4 stays as it was: the measure and the value of comfort are not stated, and the criteria of the section and of the wing are not approved.

- **Not on this path.** The other KNOTs do not gate the concept baseline. The generation architecture, the role of storage, essential power, the place of the fuel, the propulsion chain beyond the kind of propulsor, the certification basis, and the four system decisions opened on 2026-11-24 — auxiliary power, ice protection, the cooling cycle and actuation — are due at the preliminary-design baseline; each stays open under a recorded assumption that names it. The KNOTs of the rear fuselage stations belong to their own scope.
- **The height of the wing.** `KNOT-EWTW-WVP-001`, opened on 2026-12-11, is due before `REV-B_RELEASED` of any scope it affects, and no record assumes a height meanwhile; `KNOT-EWTW-MLG-001`, to which it is coupled, is due before the `053-200` depth pass is applied. This path was proposed before the KNOT was opened: it does not say whether the reference configuration of step 5 takes a height of the wing, by ruling or as a recorded assumption.
- **What can hold it.** No critical element of the cruise point has a readiness level on record, and the release asks for one. The polar is of first order: where it cannot separate two options, step 5 gives a reference and not a ruling. No baseline record exists for the aircraft scope, and the measure and the value of comfort, the purpose of the wide tube that stays, are the authority's to state, with the cabin width of four abreast. The screening does not meet the objective of 26 % with the options as written. Since ruling R2 the objective gates the preliminary-design baseline through the justified upper limit of the margin; the method that builds that limit is proposed and not ratified.

---

## 7. Exemplars

| Exemplar | What it demonstrates | Where |
|---|---|---|
| Rear fuselage zone `EWTW-533001-000` | The first station carried across the views: concept geometry with its generator source, STEP and GLB exchange files, a verification report, an allocation over the other ten views (revision 3: eight emitted, LBS and TPuBS not yet), an integrated baseline | [node][N-533001] · [verification][VER-533001] · [allocation][ALLOC] · [baseline][BL-A2] |
| Radome attach structure `EWTW-531004-000` | The realized exemplar migrated out of the legacy tree and held under a migration lock; interface dossiers per counterpart, plus station-scoped `-INST` and `-TOL` dossiers | [`eWTW-IBS-531004`][IBS-531004] |
| `ICD-EWTW-531002-538003` | Zonal structure against product-class owner: the NLG bay and the NLG fittings meet at one joint — one interface, never two part numbers | [ICD register][ICD-REG] |
| `complete_PBS-053-*.py` | Fail-closed, growth-only depth passes: read-only preflight, plan identical to apply, identities on disk always win | Repository root |

---

## 8. Governing documents and tools

| Document or tool | Governs | On `main` |
|---|---|---|
| [`AMPEL360-PBS-PN-CM-001`][CM-001] Issue 2 | The assembly station and identity boundary, part-number grammar, handedness and quantity discipline, interface identifiers, executable verification | Yes — the header still reads *PROPOSED — merge constitutes ratification*, and no record names the approval act ([F22](#9-findings)); the §9 example needs correcting ([F12](#9-findings)) |
| CM-001 Clarification C1 (C1.1–C1.7) | Roles, installation references, migration locks, zonal versus product-class ownership, artefact co-location, analysis records, stage folders | **No** — cited by clause in 8 SBS files; the EBS lists it as cited only ([F10](#9-findings)) |
| [`AMPEL360-SBS-ID-CM-002`][CM-002] | Cross-structure identification: derived ids for 1:1 views, sovereign ids with typed references for n:m views, no id space for the EBS | Yes — Issue 1; the header still reads *PROPOSED* ([F22](#9-findings)) |
| `AMPEL360-SBS-LC-CM-003` | Artefact lifecycle in the SBS; integrated baselines `BL-<scope>-<stage><seq>` | **No** — proposed; notation ruling open (`KNOT-EWTW-LCM-001`) |
| [`AMPEL360-KNOT-CM-004`][CM-004] Issue 1 | KNOT and KNU records: kinds, identifiers, fields, rulings and waivers, the research agenda as a view | Yes — *PROPOSED*; its header records the approval act once given |
| [`AMPEL360-REL-CM-005`][CM-005] Issue 1 · [`QPLUS-REL-001`][REL-001] Issue 1 | Architecture relations at programme, model and product level, and between taxonomy nodes; their projection onto the KNOT register | Yes — both *PROPOSED*; the taxonomy relations are held in the model until the taxonomy owner adopts them |
| [`AMPEL360-AMM-INFOCODE-CM-001`][CM-INFOCODE] Issue 1 | The information-code breakdown of a TPuBS subject node, its one-way link to the product, the modification stack and the fork rule | Yes, from the change that carries it — *PROPOSED*: drafted on 2026-11-20 for ratification, with five open points. CM-001 §9 and 13 station records cited it before it had a text |
| [Lifecycle model][LCM] · [C-GROWTH][CGR] | LC-letter stages, release gates, findings; intra-stage execution | Yes — draft v0.7.1 rev. I |
| [`tools/sbs_validate.py`][VAL] 0.1.2 | One exit code over the SBS: protected areas, YAML, placeholder and ghost codes, typed references, taxonomy addresses, self-claims | Yes |
| [`tools/knot_check.py`][KNOT-CHECK] · [`tools/relations_project.py`][REL-TOOL] · [`tools/essential_loads.py`][ELA-TOOL] · [`tools/mission_closure.py`][MSN-TOOL] | The KNOT register against CM-004; the relations against CM-005 and their projection onto the register; the budget of the essential load analysis; the first-order closure of the candidate missions | Yes — each with its tests |
| `complete_PBS-053-000.py` · `-100` · `-200` · `-300` · `migrate_PBS-053-010.py` | Depth passes for chapter `053`; the radome migration | Yes, at the repository root — `-200` not yet applied ([F04](#9-findings)) |

---

## 9. Findings

Places where the repository says two things, or points at something superseded. Classes follow the registry's finding rule (`QPLUS-LC-FINDING-001`) and are proposed; an `F-DEFER` takes effect only when accepted. Editing this page closes none of them. F13–F22 were entered on 2026-11-07 from the PBS README 0.2.1, where they were proposed as N1–N10 in the same order.

| F | Class | Finding | Evidence on `main` | Closes when |
|---|---|---|---|---|
| F01 | `F-WARN` | The energy-carrier bay is called a **battery bay** and the APM an **electric auxiliary module**, while `KNOT-EWTW-NRG-001` and `KNOT-EWTW-SRC-001` are open. Since 2026-11-07 the carrier is batteries, conventional fuel or both: if every branch carries propulsion batteries, the bay label holds and only size and role stay open (`KNOT-EWTW-STO-001`); the APM label stays premature, since in the hybrid branch the module may be thermal. The PBS notes cite a publication illustration as their authority — the inverse of product → publication | The illustration `ICN-EWTW-021000010-001-01` ("BATT BAY (053-900)", note 3), withdrawn on 2026-11-18 with the publications of chapter `021` ([F24](#9-findings)); the chapter `053` README (cross-references, green-native notes); `PBS-053-BREAKDOWN.md`; the READMEs of `053-900-010` and `053-400-020` | The authority declares the content — rows 2, 4, 6 and 14 change status — or rules that propulsion batteries are carried in every branch, which keeps the bay label; otherwise the labels are neutralised: ICN issue 02 and amended PBS notes. **Since 2026-11-14:** ruling R2 declares the content — fuel in every option, a propulsion battery in option C only — and rows 2 to 6 and 14 changed; the bay label does not hold in every branch, and the PBS notes are neutralised (PBS README 0.2.2). **Since 2026-11-18:** the illustration is withdrawn (F24) and no issue 02 is due; the PBS notes no longer name it. **Since 2026-11-20:** the two labels that were left in the chapter `053` README are neutralised. Nothing of the closing condition is outstanding: closed when this is on `main` |
| F02 | `F-WARN` | Derived and summary documents lag the disk | `PBS-053-BREAKDOWN.md` lists 337 part numbers and `PBS-053-REALIZED-TREE.txt` 348 part files — July generator output under the G-ATLAS name — against 431 on disk; the root README cites 55 stations and ~330 part numbers; the chapter `053` README links the legacy `053-010-000` tree deleted in `abf6318e` | Regenerated from disk, or marked superseded |
| F03 | `F-DEFER` | Eleven PBS nodes — eight chapters and three section-grain stubs — record no taxonomy mapping and point to an "Amendment A1 ratification table" that Issue 2 absorbed. The `070` group's PBS-local titles follow a powerplant-style order that S-ATLAS does not; water and waste (`038`) has no S-ATLAS chapter to map to; PBS notes cite `ATA` chapters instead of S-ATLAS addresses | `taxonomyRef` without `chapter` in `038`, `071`, `073`, `074`, `076`, `077`, `078`, `080`, `090-100`, `090-300`, `090-500` | Mapping recorded per CM-001 §3.1 — mandatory before any station is realized under these nodes |
| F04 | `F-WARN` | 46 of 59 station records are still the generator-reconstructed Amendment A1 form | Depth passes applied to `053-000`, `053-100` (except the locked radome station `-040`) and `053-300`; the `053-200` engine plans 40 new nodes (41 → 81) and is not applied | Check the `053-200` engine and its output on a copy under `KNU-EWTW-MLG-001-02`. Before the full pass, resolve the allocations at `-010` (LUG), `-020` (WVP) and `-030` (MLG). Any earlier partial pass requires explicit authority for its scope and timing under the affected KNOTs. Complete the depth passes for `053-200` and `053-400 … 053-900` and the radome migration. Verify that each record carries the Issue 2 station contract ([F15](#9-findings)) — a pass having run is not the evidence |
| F05 | `F-WARN` | Three lifecycle notations | SBS README §6 and §9 say `LC01 Concept Definition`, and §9–§10 still describe an empty SBS; the baseline record says `LCS-A`; the registry names the first stage *Conceptual Design* in §3 and `LC-A_Concept-Design` in §7 | `KNOT-EWTW-LCM-001` ruled; SBS README §6, §9 and §10 rewritten |
| F06 | `F-WARN` | The registry's worked example names the radome by retired identifiers | Registry §18: `eWTW-PBS-10-10-10-10-10`, `PN-eWTW-5310-0001`. The example concerns the radome shell, which has no PBS identity yet; station `eWTW-PBS-053-100-040` (`EWTW-531004-000`) is the attach structure, not the shell. The validator scans the SBS only, so this escapes it | **Closed** at `72039505`, 2026-10-13: registry v0.7.1 rev. I merged, §18 qualified as a historical example with its retired identifiers recorded. The shell's missing identity continues as F14 |
| F07 | `F-WARN` | An FBS function names a solution where the decision is open, and the energy function is classified away from its homes | `eWTW-FBS-30-10` *Store-Electrical-Energy*; `eWTW-FBS-30` classified under `004-900` and `005-900` (airworthiness limitations, inspection intervals) rather than `028` or `074` (`075` left the option set with hydrogen) | Name made solution-neutral with its identifier conserved and classification corrected — or `KNOT-EWTW-NRG-001` closed |
| F08 | `F-BLOCK` | The pilot station's run-record is invalid YAML, and the cause is in its generator: `_y()` neutralises only double quotes — it swaps them for single quotes — and never escapes backslashes, so the backslashes of a Windows path reach a double-quoted YAML scalar raw (`\E` is an illegal escape). The recorded path is also a local one, not repository-relative | `Prompts/Run-record.yaml` in `EWTW-533001-000`, line 26 (blob `efada71f73bb` at `279bb700`) — the validator's only failing check; `_y()` in `CAD/source/EWTW-533001-000_concept.py`, `v0.2.1-concept` | Serialization repaired in the generator — escaped, or emitted by a YAML library, with repository-relative POSIX paths; a new run-record produced by the repaired generator, naming its version and hash; the invalid record superseded, not edited, and cited by blob hash; the C1.5 lowercase rename. Correcting the YAML by hand would leave the defect reproducible |
| F09 | `F-BLOCK` | The geometry of record fails its own interference check — a measured failure | Verification report §D: bracket `EWTW-533001-031` #11 overlaps doubler `EWTW-533001-041` by 34,856.8 mm³; `TPM-533001-INTERF` = 1 against a target of 0; `R-533001-06` | A geometry revision re-verified with zero hard interferences |
| F10 | `F-WARN` | Records produced but not committed | CM-001 Clarification C1; the LC-001 structural analysis package — *cited only* and *pending commit* in the [EBS index][EBS-IDX] | Committed into their homes; the EBS rows become *on disk* |
| F11 | `F-WARN` | Four of twelve NDT plug seats straddle the segment butt joints. The report models them as specified and records them as INFO, flagged for design review; they need a disposition of their own, separate from F09 | Verification report §C and note I-2: seats at 15° + 30°k fall on the butts at 45°, 135°, 225° and 315° | Dispositioned against the applicable requirements — redesign, justified acceptance, or an explicitly accepted deferral (`F-DEFER`) |
| F12 | `F-WARN` | CM-001 §9 illustrates its 1:1 SNS rule with `531004 → 53-10-01`; the rule itself, applied to the station derivation `053-100-040` → CSN `531004`, gives `53-10-04` | CM-001 Issue 2 §9; station `eWTW-PBS-053-100-040`, CSN `531004`. No data module on `main` carries either value yet. The taxonomy's `embraer_origin` fields use `53-10-0x` in another numbering — there `53-10-01` is the forward fuselage skin — so the wrong example also invites a false match | Correction recorded in the governing convention: §9 reads `531004 → 53-10-04`, entered in the CM-001 change record |
| F13 | `F-WARN` | The radome station departs from the CM-001 §4.3 exemplar. On disk `-020` is an `assembly` whose children `-021` / `-022` are `-LH` / `-RH` with `role: "variant"`, the Amendment A1 vocabulary; the exemplar has a set of 2 with UPPER / LOWER members. Installed together or alternatives is a configuration fact, a mirrored pair or a same-side stack a design fact (§4.1): the conflict of texts settles neither | Station `eWTW-PBS-053-100-040`: `PLANNED`, Amendment A1 record; CM-001 §4.3: *realized*; `MIGRATION_LOCKED = {"531004"}` in `complete_PBS-053-100.py` | Hinge disposition established by design evidence; disk and exemplar then reconciled — a governed pass under the lock, or the exemplar amended |
| F14 | `F-WARN` | The radome shell has no PBS identity or part number: station `053-100-040` is the attach structure only. F06 stated this; it stays open after F06's closure | No shell node under `053-100`; registry §18 (shell: no PN yet) | The shell placed in the breakdown — its station or parent, owner, and interfaces with `053-100-040` — not only numbered |
| F15 | `F-WARN` | No station record carries `top_assembly`, `root`, `mic` or `owner`, which the single station schema requires (CM-001 §5), although 13 declare Issue 2. The handshake `realizes ↔ top_assembly` (§2) is not written down: the top assembly is identified by its folder alone, and the owner sits in `pbs-item.yaml`. One Amendment A1 record has no `realizes` | All 59 `station.yaml`; `053-600-090` without `realizes` (`KNOT-EWTW-KEL-001`) | The authority rules whether the fields are written or derived from the folder (CM-001 §5); every station then passes that contract with exactly one resolvable top assembly |
| F16 | `F-WARN` | Citations of Amendment A1 survive outside the historical record | The root and `070` group READMEs cite it; 58 `realizesNote` clauses cite A1.1, now §3.1 — `053-600-090` has none and cites A1.1 in a comment. The PBS README 0.2.1 (N4) says 59 | Active documents cite Issue 2 clauses; historical documents keep theirs |
| F17 | `F-WARN` | Short forms: the validator reads `eWTW-PBS-053` and `eWTW-PBS-053-100` as the `-000` nodes and cites a ruling under CM-002 §3 that CM-002's text does not contain. Without its precedence — a node carrying the code itself wins — four codes name two nodes | `tools/sbs_validate.py` 0.1.2; `eWTW-PBS-010`, `-030` and `-080` (group, or chapter `-000`) and `eWTW-PBS-053-000` (chapter, or section `053-000-000`) | CM-002 states where short forms apply and which reading wins; every reference resolves to exactly one node |
| F18 | `F-DEFER` | The station is defined for physical assemblies — below it, everything is physical (CM-001 §2) — while group `090` holds software, digital-twin and product-passport configuration items | Stubs `090-100`, `090-300`, `090-500`, no stations | CM-001 gives these items a profile of their own, or excludes them from the station rule, before any `090` node is realized |
| F19 | `F-WARN` | CSN domain and capacity: the derivation holds for chapters `0CC`, sections `S00` and subjects `0U0`, which allows nine stations per section; CM-001 states neither the domain nor an extension rule | All 59 CSNs follow the derivation; `053-600` uses all nine subject codes `010`–`090` | CM-001 states the domain, rejects codes outside it, and gives an extension rule that keeps every assigned CSN — before a section needs a tenth station |
| F20 | `F-WARN` | Quantities: CM-001 counts leaves and forbids double counting, but does not say how quantities multiply along repeated occurrences, aggregate by catalog identity or follow effectivity, nor when a group with enumerated children is a set rather than a sub-assembly | CM-001 §4.2, §6 | CM-001 defines the quantity basis, with worked cases: a repeated sub-assembly, a reused catalog part, parts installed together, exclusive alternatives |
| F21 | `F-WARN` | Authority: CM-001 calls both the folder (§5) and the register (§8) SSOT without saying which governs what; it designates no record for revision and effectivity; and `catalog_pn` (§6) is carried by no part record | CM-001 §5, §6, §8; none of the 431 `part.yaml` carries `catalog_pn` | CM-001 states authority per field — identity, row status, revision, effectivity, catalog identity |
| F22 | `F-WARN` | Approval records: CM-001 Issue 2 and CM-002 Issue 1 are on `main`, yet both headers read *PROPOSED — merge constitutes ratification* and no record names the approval act. Approving a convention is a separate act from ratifying a product baseline | CM-001 Issue 2 entered in `8ed1bd59`, 2026-08-22; CM-002 Issue 1 in `546c84a4`, 2026-09-06 | Each header names its approval act — commit, date, authority — and the resulting status |
| F23 | `F-BLOCK` | The artefacts of record of `EWTW-533001-000` come from one run since 2026-11-14, and their records are not closed yet. Up to `v0.2.1-concept` the generator wrote the outflow-valve surround malformed: the doubler `-041` and the frame `-042` were lofts between open polygons lying on the cone, and its rounded-rectangle helper ran out to one sharp corner and back. In the STEP file of that version FreeCAD 1.0.0 shows 119 bodies where the report counts 50, with labels that are not part numbers. The interference recorded against the baseline, 34,856.8 mm³, equals the volume of one bracket and is an artefact of those bodies, and the recorded mass, 80.3 kg, rests on them too. The corrected generator, `v0.2.2-concept`, is on `main` since 2026-11-13. Since 2026-11-14 the STEP file, the preview and the verification report on `main` come from one run of it by the author. They match the sizes and hashes in the new run record; the report gives 25 PASS, 50 bodies of one solid each and no interference; FreeCAD 1.0.0 shows the 50 bodies under their part numbers. Four points remain. The run record of `v0.2.1-concept` is still beside the new one (F08). The new record carries the hash of a copy of the generator with Windows line endings and no final newline: the text of the generator on `main`, in other bytes. It names a model the author no longer uses and a prompt of revision C that is not in the repository. The mass recorded against the baseline, 80.3 kg, rests on the malformed bodies; a verification run of `v0.2.2-concept` gave 83.2 kg at the same density | `CAD/source/EWTW-533001-000_concept.py`; `Prompts/run-record.yaml` at `ad1935ea`, checked against the three files it names; `Prompts/Run-record.yaml`, which names `v0.2.1-concept`; round trips of 2026-11-13 and 2026-11-14 with [`tools/freecad_roundtrip.py`][ROUNDTRIP], in the EBS index | The earlier run record is superseded and the round-trip report committed; the run record names the generator as committed, or the author accepts the difference on record; and `TPM-533001-MASS`, the open item of the baseline and risk `R-533001-06` are updated |
| F24 | `F-WARN` | The publications of chapter `021` came before the product. The tree in the TPuBS held 210 data modules, 149 of them procedures, for a system with no station under `eWTW-PBS-021-000` and a model at `LC-A`. None declared a content class; all 207 requirements read `AUTHORED`, over stubs and unverified modules; 41 of the 50 subject nodes had addresses that the taxonomy does not define; and the modules stated a cryogenic cold sink, a modification effective from a serial number and compressor data with no source | `main` at `fe6e4685`: `021_Air-Conditioning-Environmental-Control/` in the information architecture of the TPuBS, from `53848df1`; measured against `QPLUS-LC-PUBCLASS-001`, CM-001 §9 and ruling R1 of `KNOT-EWTW-NRG-001` in the [withdrawal record][WDR-021] | The tree, its module of the maintenance manual and its rows of the consolidated registers are withdrawn. Asked by the authority on 2026-11-18 and entered with the withdrawal: closed when it is on `main`. Publications of the chapter return in class `P0`, planned on the stations of the product once they exist. **Since 2026-11-20:** the tree of section `003-900` — 37 files, five data modules on ground charging — had the same defects and bound the eWTW to charging alone, against ruling R2; it is withdrawn too ([record][WDR-003]), and the information architecture holds no data module |
| F25 | `F-BLOCK` | The frame that the model of record declares is left-handed, and its files hold the mirror image of what its request describes. The request of `EWTW-533001-000` declares X positive aft, Y positive to aircraft left and Z positive up; STEP and glTF are right-handed, and the files use no reflection. Read so, the splice-ring segment named `SIDE-LH` lies to starboard, the one named `SIDE-RH` to port, and the outflow-valve cutout that the request calls lower-RH lies on the lower left. A mirror keeps lengths, diameters and counts, and the verification of the model, 25 PASS, compares no side. The preview has a separate defect, of unit, which is a matter of `KNOT-EWTW-CAD-001`: it holds millimetres where its format means metres. Nothing has been built from the model. The research of `KNOT-EWTW-DAT-001` sets out three ways out, each an act of the author of the request, and chooses none. The class is proposed: a mirrored model taken as true would carry a wrong side into each later use | Request revision B, sections 1, 4 and 7; the generator `v0.2.2-concept`; the STEP file and the preview of record; [`RESEARCH.md`](01-02-01-01-01-02_KNOT_Knowledge-Node-Register/053_Fuselage/KNOT-EWTW-DAT-001/RESEARCH.md) of `KNOT-EWTW-DAT-001`, section 1, statements 1 to 7; `dat001_step_sides.py`, in the `evidence/` of that dossier, reads the STEP file and gives the side of each labelled body | The author of the request takes a way out; the request, the generator and the files of record agree on the frame and on the sides; and a check of the side of each labelled body passes on the files of record. No second station model is assembled to the first before then |

---

## 10. How to verify

From the repository root:

```bash
SBS="01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW/01-02-01-01-01-01_SBS_System-Breakdown-Structure"
TAX="01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q+ATLANTIDE/000-099_S-ATLAS"

python3 tools/sbs_validate.py --sbs "$SBS" --tax "$TAX"         # at e212e121: RESULT: FAIL (1 failing check(s)) — F08
find "$SBS" -type f -name station.yaml | wc -l                  # 59
find "$SBS" -type f -name part.yaml | wc -l                     # 431
grep -rl --include=station.yaml "Amendment A1" "$SBS" | wc -l   # 46 — F04
python3 complete_PBS-053-200.py --root .                        # plan only, no writes: nodes added=40
```

Every identifier, taxonomy address and link on this page was resolved against `main` at `e212e121` for revision 0.3.0.

The KNOT register and the architecture relations are verified with their own commands, given in the [register][KNOT-REG] and in the [relations node][REL]: `tools/knot_check.py` and `tools/relations_project.py`, each with its tests. The [essential load analysis][ELA] of `KNOT-EWTW-ESS-001` is checked by `tools/essential_loads.py`, and the [candidate missions][MSN] of `KNOT-EWTW-NRG-001` by `tools/mission_closure.py`. The [screening of the configurations][CFG] of `KNOT-EWTW-AER-001` is checked by `tools/configuration_screen.py`, and the [turbogenerator figures][TGF] of `KNOT-EWTW-GEN-001` by `tools/turbogenerator_figures.py`. The [figures of the first budget][FIG] of `KNOT-EWTW-CRZ-001` are drawn and checked by `tools/budget_figures.py`.

---

## 11. Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-09-30 | Declared, integrated, open; system decomposition; SBS crosswalk (`e6117aee`) |
| 0.2.0 | 2026-10-12 | Metadata and contents; status at a glance; declarations completed (five `053-900` stations, vacated auxiliary fuel tank, tailcone APM provisions, E-pack taxonomy home); FBS column; registered interfaces in the crosswalk; open KNOTs; lifecycle and the path to first release; exemplars; governing documents; findings F01–F10; verification commands |
| 0.2.1 | 2026-10-12 | Review refinements: A2 qualified — documentary and allocation criteria, `PROPOSED`, `releasable: false`, membership not pinned; geometry findings separated — F09 measured interference, F11 plug seats for disposition; F08 closed at the generator; F12 against CM-001 §9; path to first release extended to six steps |
| 0.2.2 | 2026-10-13 | Registry re-pinned to Lifecycle Model v0.7.0 (`KNOT-EWTW-LCM-001`); F06 corrected — §18 concerns the radome shell, which has no PBS identity, while `053-100-040` is the attach structure; first-release step 5 aligned with ratification on closure evidence (`QPLUS-LC-RATIFY-001`, registry v0.7.1 pending) |
| 0.3.0 | 2026-11-07 | Scope narrowed by the architecture authority: all-electric, or hybrid-electric with conventional fuel; liquid hydrogen allocated to the BWB-Q100. `KNOT-EWTW-NRG-001` and `-SRC-001` narrowed; the `KNOT-MRTT-CMA-001` premise flagged; §3 rows 3, 4, 6 and 14 and findings F01 and F07 restated. Findings F13–F22 entered from the PBS README 0.2.1 (N1–N10); F03 and F04 restated — eleven nodes, closure on outcome; F06 closed. Registry and conventions re-pinned: v0.7.1 rev. I, approval status of CM-001 and CM-002 |
| 0.3.1 | 2026-11-08 | KNOT register created beside the SBS, under `AMPEL360-KNOT-CM-004` (proposed): the 11 KNOTs of §5 as records, with 31 KNUs and ruling R1 of `KNOT-EWTW-NRG-001`; §5 and §8 point to it |
| 0.3.2 | 2026-11-12 | Architecture relations node created beside the KNOT register, under `AMPEL360-REL-CM-005` and `QPLUS-REL-001` (both proposed): pilot relations and their projection onto `KNOT-EWTW-SRC-001` and `KNOT-EWTW-ESS-001`; the introduction, §5, §8 and §10 point to it; §8 lists the two verification tools |
| 0.3.3 | 2026-11-13 | §5 gains *3D models and their assembly*: `KNOT-EWTW-CAD-001`, `KNOT-EWTW-DAT-001` and `KNOT-EWTW-ROD-001`, recorded in the KNOT register 0.5.0. Finding F23 from the round trip of the model of record through FreeCAD |
| 0.3.4 | 2026-11-13 | F23 restated for the state of `main`: generator `v0.2.2-concept` committed, its outputs not yet. `KNOT-EWTW-ESS-001` has proposed criteria and a first research record (KNOT register 0.6.0) |
| 0.3.5 | 2026-11-14 | `KNOT-EWTW-ESS-001` registers five options and has a first essential load analysis, in which every load figure is an assumption (KNOT register 0.7.0). The architecture relations take a candidate with what it brings for its role (0.2.0). `tools/essential_loads.py` added. F23 restated: the STEP file of `v0.2.2-concept` is on `main` and passes the round trip; three artefacts are still those of `v0.2.1-concept` |
| 0.3.6 | 2026-11-14 | `KNOT-EWTW-NRG-001` has proposed criteria and a research record on the energy carrier (KNOT register 0.8.0). F23 restated: the STEP file, the preview and the verification report on `main` come from one run of `v0.2.2-concept` and match its run record; four points remain |
| 0.3.7 | 2026-11-14 | `KNOT-EWTW-NRG-001` has three candidate missions with a first-order closure test, and proposes the maturity it requires of six critical elements (KNOT register 0.9.0). `tools/mission_closure.py` added |
| 0.3.8 | 2026-11-14 | Ruling R2 of `KNOT-EWTW-NRG-001`: missions with their roles, 100 seats, the final reserve and the required maturity approved; batteries alone excluded until reopened. Size class and propulsion posture restated (KNOT register 0.10.0) |
| 0.3.9 | 2026-11-14 | Consequences of ruling R2 in the product: rows 2 to 6 and 14 of the system table restated; PBS group `060` opened for the thermal machine with chapter `068`; the notes of F01 neutralised in the PBS (PBS README 0.2.2, KNOT register 0.10.1) |
| 0.3.10 | 2026-11-14 | Ruling R1 completed. The energy carrier and the electrical sources deferred to the role of storage, where the one remaining choice stays; fuel storage and turbogenerator installation authorised. Three KNOTs opened: cruise point, certification basis, fuel location (KNOT register 0.11.0) |
| 0.3.11 | 2026-11-14 | Concept of operations of the environmental control system, first issue, in the KNOT register (0.11.1). It carries no figure; its open inputs are the cruise point, the supply at the stand and what is shed on the loss of a turbogenerator |
| 0.3.12 | 2026-11-15 | `KNOT-EWTW-GEN-001` opened for the number, rating and position of the turbogenerators, which the deferral of the electrical sources had left without a decision of their own (KNOT register 0.11.2) |
| 0.3.13 | 2026-11-15 | Cruise point: research record and a first-order screening of four points (KNOT register 0.11.3). The cruise asks about as much electrical power as the take-off; the jet point saves time and costs fuel, cabin compression and insulation margin |
| 0.3.14 | 2026-11-15 | Generation architecture: research record, and the gas turbines in the screening of the cruise points (KNOT register 0.11.4). No turbogenerator of the megawatt class has flown; at a declared first-order rule the cruise, not the take-off, sizes the gas turbines at every candidate point |
| 0.3.15 | 2026-11-15 | Certification basis: research record (KNOT register 0.11.5). The texts are read at the Agency; a turbogenerator used for propulsion falls under the definition of an engine; four gaps have no text. The basis is not declared: the declaration is an act of the authority |
| 0.3.16 | 2026-11-15 | Fuel location: research record (KNOT register 0.11.6). The fuel of the requirement mission exceeds the tanks of the turboprops of the class and is about half the wing of the reference jet; the wing of the eWTW is not defined, so the KNOT now depends on the cruise point. A tank in the fuselage has three costs the rules name and no mass on record |
| 0.3.17 | 2026-11-15 | Cruise point: criteria proposed, with weights (KNOT register 0.11.7). Fuel and installed power carry 0.65, time 0.20; a floor of 360 kt on the cruise speed is proposed as a requirement of the programme. Nothing is scored: the criteria are `PROPOSED` and the maturity is not declared |
| 0.3.18 | 2026-11-15 | Cruise point: three maturity records proposed at the threshold of ruling R2, level 6 at the release of the preliminary-design baseline (KNOT register 0.11.8). Criteria and maturity wait for a ruling of the authority |
| 0.3.19 | 2026-11-16 | North star, by decision of the authority: the more ecological option prevails over time and cost among the options that meet what is never traded (CM-004 rule 19, KNOT register 0.11.9). The criteria of the cruise point are in order, fuel first; two research KNUs ask for the measure of environmental effect and for the floor of service |
| 0.3.20 | 2026-11-16 | Research on the north star of the cruise point (KNOT register 0.11.10): a published metric of fuel in cruise exists and tightens for new types from the end of 2031; the effects other than carbon dioxide point the same way as fuel and cannot be scored; nothing anchors or refutes the floor of 360 kt, which stays a requirement of the programme |
| 0.3.21 | 2026-11-16 | Minimum objective, by decision of the authority: the most stringent of the carbon dioxide requirements in law, today 11 % below the new-type limit of ICAO (KNOT register 0.11.11). At first order and at nominal values the eWTW stands 23 % above it at the propeller points and 39 % at the jet point; the favourable values of the mission screening reach it |
| 0.3.22 | 2026-11-16 | Dimensions of the airframe: three KNOTs opened for the fuselage section and cabin, the wing planform and the drag polar (KNOT register 0.11.13). The architecture lies between a conventional tube-and-wing and a blended wing body, by statement of the authority, and its geometry is not on record; a gain from it has to appear in the polar. The identity table of this README still classes the model as advanced tube-and-wing |
| 0.3.23 | 2026-11-16 | Ruling R1 of the cruise point: its maturity records approved, and the minimum objective applied at the release of the preliminary-design baseline (KNOT register 0.11.14). The authority states that the wide tube is for more comfort and as the ground for an architecture better suited to tanks of liquid hydrogen, on an aircraft far from a blended wing body: the class of the identity table stands. §6 proposes a path to the concept baseline of the aircraft |
| 0.3.24 | 2026-11-17 | Step 1 of the path to the concept baseline delivered: three research records on sections and cabins, wings and span limits, and drag data (KNOT register 0.11.15). Step 3 gains the empty mass by option and a check through fuel |
| 0.3.25 | 2026-11-18 | Research by the reviewer, at the request of the authority: four records on wide sections and hydrogen tanks, wings in service, the method of the polar, and structural mass with additive manufacturing (KNOT register 0.11.16). `KNOT-EWTW-MAS-001` opened for the empty mass by option; the cruise point depends on it |
| 0.3.26 | 2026-11-18 | The technology goals of ICAO, read in its Environmental Reports (KNOT register 0.11.17): the minimum objective on carbon dioxide is the margin of the regional jet of 2017, and the goal of the experts for 2037 is 26 % below the new-type level. The eWTW of the screening reaches it only with every favourable value at once |
| 0.3.27 | 2026-11-18 | The objective, by decision of the authority: 26 % below the new-type level of the carbon dioxide standard, and beyond (KNOT register 0.11.18). Steps 2 and 3 of the path delivered in a first issue, the screening of the configurations: no aircraft meets the objective at nominal values or with the baskets of the ICAO experts for 2037, and the electrical chain costs about ten points against a mechanical drive on the same airframe |
| 0.3.28 | 2026-11-18 | The certified carbon dioxide metrics of EASA, read from the file the authority attached (KNOT register 0.11.19): a turboprop in service stands 20.3 % below the new-type level and the A220-100 11.4 % below. The screening of the configurations carries both as checks; the objective asks a product of efficiency and lift-to-drag between the two |
| 0.3.29 | 2026-11-18 | The publications of chapter `021` withdrawn from the TPuBS, at the request of the authority: 789 files of the information architecture, the module of the maintenance manual and 207 rows of the consolidated requirement list ([record][WDR-021]). Finding F24 entered. F01 restated: the illustration is withdrawn and no issue 02 is due. §1, §2 and §4 follow, and the PBS notes that named the illustration are amended (PBS README 0.2.3). The concept of operations of the environmental control system is corrected at 0.1.2 (KNOT register 0.11.20): the taxonomy does name the air supply without bleed, at `021-900-070` |
| 0.3.30 | 2026-11-20 | Four acts asked by the authority. A section for air compression, `021-100`, added to the taxonomy; §2, §3 and §4 name it, and the concept of operations of the environmental control system binds its fresh-air function to it (0.1.3, KNOT register 0.11.21). The publications of section `003-900` withdrawn from the TPuBS ([record][WDR-003]); F24 and §1 follow. The convention on information codes that CM-001 cites drafted for ratification ([`AMPEL360-AMM-INFOCODE-CM-001`][CM-INFOCODE]); §8 lists it. The two labels of F01 that were left in the PBS neutralised (PBS README 0.2.4): F01 has nothing outstanding |
| 0.3.31 | 2026-11-24 | Ruling R2 of the cruise point: its ten criteria approved, two with a modification, and a working reference taken as an assumption — 360 kt at 31,000 ft, five abreast, about 40 m of span in flight (KNOT register 0.11.24). The objective gates the preliminary-design baseline through the justified upper limit of the margin; the method for that limit is proposed. Path to the concept baseline and the table of §5 updated |
| 0.3.32 | 2026-11-26 | Research on the gas turbine and the turbogenerator returned and reviewed (KNOT register 0.11.25): two published tables of power against altitude and speed, to 30,000 ft, beside the rule of the screening; no engine of 2 to 6 MW in service with a measured cruise efficiency, and no turbogenerator weighed. At the nearest tabulated point the cruise of the working reference still asks more of the gas turbines than its take-off. The figures are kept as data and checked by `tools/turbogenerator_figures.py`. No KNOT changes state |
| 0.3.33 | 2026-11-26 | Four KNOTs opened for systems that §3 lists as open and no KNOT held: auxiliary power and the stand (`AUX`, row 15), ice protection (`ICE`, row 10), the cooling cycle of the packs (`ECS`, rows 6 and 9) and actuation and utility power (`ACT`, rows 7, 8 and 11). Row 9 now reads declared and open: the packs are electric, their cycle is not chosen. §5 table and graph updated; none of the four gates the concept baseline (KNOT register 0.11.26 — 26 KNOTs, 79 KNUs). Written on 2026-11-24 as 0.3.32 and renumbered when the research on the turbogenerator took that number. Amended in review on 2026-11-29: §2 names the seventeen configuration decisions of §5, where it named the first five |
| 0.3.34 | 2026-11-26 | Research on the supply at the stand, the start and auxiliary units returned and reviewed (KNOT register 0.11.27): the rule of the Union assures electricity at the stand at the airports of the TEN-T networks, with an exemption for remote stands at airports under 10,000 commercial flight movements a year, and not conditioned air; the sockets read for the class serve aircraft whose packs are off; nothing was found on the start of a gas turbine of 1 to 5 MW, and no auxiliary unit has an installed mass on record. `KNOT-EWTW-AUX-001` has proposed criteria and a first research record, and its three KNUs are in progress. No KNOT changes state |
| 0.3.35 | 2026-11-27 | Second research record on the supply at the stand, the start and auxiliary units (KNOT register 0.11.28). It corrects the first in nine places: regional jets are metered from about 2 kW to about 13 kW at the gate; the fuel of an auxiliary unit at the stand has two published figures that differ by a factor of about 1.5; the main battery starts the engines of the one regional type read, and a start of a turboprop of 3 MW on batteries is on record, without its power. Two studies put an electric environmental control system on the ground at about 60 kW, for 40 and for 90 passengers; one airport has preconditioned air at its pier stands and at none of its open stands. No criterion is added and no load of the eWTW is given. No KNOT changes state |
| 0.3.36 | 2026-11-27 | Research on ice protection without bleed air returned and reviewed (KNOT register 0.11.29): no aircraft of the class was found that protects wing or tail without engine bleed air, and the jets of the class were not surveyed; the one transport with no bleed air for the cabin heats four slats a wing electrically and anti-ices its engine inlets with ducted hot air; boots fly on a type with the ceiling of the working reference, and no speed at which a boot was shown to shed was found; no power of a wing of the class, and none of the propellers and inlets of a turboprop in service. The means of compliance says with what ice an aircraft is shown after it loses its protection, which bears on assumption A6 of the essential load analysis. `KNOT-EWTW-ICE-001` has eleven mandatory criteria proposed and a first research record; its first KNU is pending review and the other two are in progress. No KNOT changes state |
| 0.3.37 | 2026-11-28 | Research on the cooling cycle of the packs returned and reviewed (KNOT register 0.11.30): the one transport with no bleed air for the cabin keeps air-cycle packs behind its electric compressors; vapour cycles fly as electric cooling units of business aircraft; no transport flies a vapour cycle behind electric compressors, nor the combined cycle as the KNOT schedules it; every coefficient of a pack is calculated. The author ruled the reference of 104 occupants, the loss of one pack in flight as a design case of `LC-A`, and a worksheet of class D for sensitivities. `KNOT-EWTW-ECS-001` has ten mandatory criteria and one tradable proposed; its first KNU is pending review and the other two are in progress. The choice of the cycle stays open; no KNOT changes state |
| 0.3.38 | 2026-11-28 | Research on actuation and utility power returned and reviewed (KNOT register 0.11.31): on the transports read electric actuation stands beside hydraulics; the only primary surfaces in service on electromechanical actuators are two spoiler pairs of the 787; two transports brake electrically and none of the class retracts its gear electrically. The author admitted a worksheet of class D for sensitivities, with `L10` and `E04` unchanged, and the cross-check of one report into the evidence. `KNOT-EWTW-ACT-001` has twelve mandatory criteria and one tradable proposed; its first KNU is pending review and the other two are in progress. The technology of each function stays open; no KNOT changes state |
| 0.3.39 | 2026-11-30 | The ruling on documents with a notice applied to what the model already held (KNOT register 0.11.32): three values of the configuration analysis taken from revision 24 of the Embraer 190 manual stand open; revision 20 and the manual of the E2 are marked notice to be verified. No number changes. Amended in review on 2026-11-30: the configuration analysis, 0.2.1, takes the length of the Embraer 190, the span and area of the E2 and the cabin width from admissible public sources; the seat pitch, the Mach and the reserve of the charts and the usable fuel of the E190-E2 stay open (KNOT register 0.11.32) |
| 0.3.40 | 2026-12-01 | Boundary of the cruise power corrected (KNOT register 0.11.33): what the screening called the power of the gas turbines was the power at the terminals of the generators. At the working reference, 31,000 ft and 360 kt, 5.634 MW at the terminals and 5.808 MW at the shafts, 3.1 % more. Referred to sea level, the 5.808 MW ask 13.19 to 13.22 MW of maximum rated power by the two published tables at 30,000 ft and 350 kt, their nearest point; 13.56 to 13.60 MW when that is carried to 31,000 ft and 360 kt by the shape of the rule, a hypothesis; and 14.61 MW by the rule alone at 31,000 ft and 360 kt. Fuel, margin and metric do not change; the boundary of the take-off power stays open. Amended in review on 2026-12-05: each power referred to sea level names its flight condition, and the cruise is said to size the gas turbines by reading of the take-off figure, on each of the three at the working reference and on two of the three at the slowest candidate point |
| 0.3.41 | 2026-12-01 | Research on drag, the propeller and the electrical chain returned and reviewed (KNOT register 0.11.34): no comparator read at Mach 0.6 or above reaches the propeller efficiency of the screening; a second published model of the ATR 72 disagrees with the drag comparator by more than its stress; the one turboprop of the class converted to a full turboelectric chain is heavier than the stress of the mass line, on a narrower boundary; the heat of the chain has no line. No scenario changes and no KNOT changes state |
| 0.3.42 | 2026-12-04 | Figures of the first budget (KNOT register 0.11.35): the stresses of five lines beside the published values read, the fold method with the range of its data, the mass of heat rejection and the power at four boundaries, drawn and checked by `tools/budget_figures.py` |
| 0.3.43 | 2026-12-06 | Ruling R4 of `KNOT-EWTW-NRG-001` recorded (KNOT register 0.11.36): the take-off power of the screenings is a demand at the shafts of the propulsors, 0.20 kW/kg as an assumption. The mission screening counts each unit at the boundary of its rating, and the turbogenerator figures give the demand by technology set and the size the cruise asks over it, by point and by method. The row of `KNOT-EWTW-GEN-001` tells the result tabulated at 30,000 ft and 350 kt from the one carried to the working reference. Fuel, margin and metric do not change, and no KNOT changes state |
| 0.3.44 | 2026-12-06 | Ruling R1 of `KNOT-EWTW-FUS-001` recorded (KNOT register 0.11.37): four abreast, two and two, with one aisle; the cabin width and the cross-section stay open. Liquid hydrogen stays with the BWB-Q100, and the wide tube is no longer meant as the ground for tanks of liquid hydrogen. Step 4 of the path asks one criterion of the section, comfort. The seating of the working reference is superseded and no cabin width is taken in its place; its figures are those of five abreast until they are computed again. No option is scored or excluded |
| 0.3.45 | 2026-12-12 | `KNOT-EWTW-WVP-001` opened (KNOT register 0.11.38): the vertical position of the wing, low or high, by decision of the authority of 2026-12-11, coupled to `KNOT-EWTW-MLG-001`. Eighteen configuration decisions. §2 and row 9 of §3 say that where the wing-to-fuselage fairing sits is open, and row 1 of §3 takes the open decision; §5 takes a dated paragraph, a row, a node of the diagram with two of its couplings, and the coupling in the row of `KNOT-EWTW-MLG-001`; the path to the concept baseline takes a bullet on the height of the wing. No option is scored or excluded, and no existing KNOT changes state |
| 0.3.46 | 2026-12-13 | §5 and F04 reflect the 053-200 engine 1.3.2 and preserve the MLG deadline. The depth pass remains pending. |
| 0.3.47 | 2026-12-14 | Research on the fuselage datum and on the vertical position of the wing published in the dossiers of `KNOT-EWTW-DAT-001` and `KNOT-EWTW-WVP-001` (KNOT register 0.11.39), each as one consolidated report. The frame that the model of record declares is left-handed, and its files, read right-handed, hold the mirror image of what its request describes: §5 says so and §9 takes finding F25, proposed as `F-BLOCK`; nothing has been built from the model, and no way out is chosen. On the wing both positions stay open: the two published comparisons end on opposite choices, and neither isolates the height of the wing. No option scored, no criterion approved |
| 0.3.48 | 2026-12-15 | First comparative study of `LC-A` approved by decision of the authority: one working assumption for each of the 27 KNOTs, recorded as assumptions in the KNOT register 0.11.40 and stated in §5 and §6. Nothing is ruled: no option chosen, scored or excluded, no criterion approved |

[SBS]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/
[CM-001]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/AMPEL360-PBS-PN-CM-001_Assembly-Station-and-Part-Number-Breakdown.md
[CM-002]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/AMPEL360-SBS-ID-CM-002_Cross-Structure-Identification.md
[PBS-053]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/eWTW-PBS-000_Aircraft-Product/eWTW-PBS-050_Airframe-Structure/eWTW-PBS-053-000_Fuselage-Wide-Tube/
[PBS-070]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/eWTW-PBS-000_Aircraft-Product/eWTW-PBS-070_Electric-Propulsion/
[N-533001]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/eWTW-PBS-000_Aircraft-Product/eWTW-PBS-050_Airframe-Structure/eWTW-PBS-053-000_Fuselage-Wide-Tube/eWTW-PBS-053-300-000_Aft-Fuselage-Structure/eWTW-PBS-053-300-010_Rear-Fuselage-Zone-General/EWTW-533001-000_STRUCTURE-REAR-FUSELAGE-ZONE/
[VER-533001]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/eWTW-PBS-000_Aircraft-Product/eWTW-PBS-050_Airframe-Structure/eWTW-PBS-053-000_Fuselage-Wide-Tube/eWTW-PBS-053-300-000_Aft-Fuselage-Structure/eWTW-PBS-053-300-010_Rear-Fuselage-Zone-General/EWTW-533001-000_STRUCTURE-REAR-FUSELAGE-ZONE/evidence/EWTW-533001-000_concept_verification.txt
[ALLOC]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/PILOT-ALLOCATION_EWTW-533001.yaml
[BL-A2]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/BASELINE-RECORD_BL-053-300-010-A2.yaml
[FAM]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-02_FBS_Functional-Breakdown-Structure/eWTW-FBS-00_Aircraft-Functions/ALLOCATION/functional-allocation-matrix.yaml
[ICD-REG]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-08_IBS_Interface-and-Installation-Breakdown-Structure/ICD-REGISTER.yaml
[IBS-531004]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-08_IBS_Interface-and-Installation-Breakdown-Structure/eWTW-IBS-531004_Radome-Interface-Set/
[IBS-533001]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-08_IBS_Interface-and-Installation-Breakdown-Structure/eWTW-IBS-533001_Rear-Fuselage-Zone-Interface-Set/
[REQ-533001]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-09_ReqBS_Requirements-Breakdown-Structure/eWTW-ReqBS-000_Aircraft-Requirements/REQUIREMENT-CANDIDATES_EWTW-533001.yaml
[TPM-533001]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-10_TPMS_Technical-Performance-Measurement-Structure/eWTW-TPMS-000_Aircraft-Measures/TPM_EWTW-533001.yaml
[RISKS-533001]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-05_RBS_Risk-Breakdown-Structure/eWTW-RBS-000_Aircraft-Risks/RISKS_EWTW-533001.yaml
[EBS-IDX]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-07_EBS_Evidence-Breakdown-Structure/EVIDENCE-INDEX.yaml
[WDR-021]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-11_TPuBS_Technical-Publications-Breakdown-Structure/TPuBS-EWTW-021_withdrawal_2026-11-18.md
[WDR-003]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-11_TPuBS_Technical-Publications-Breakdown-Structure/TPuBS-EWTW-003-900_withdrawal_2026-11-20.md
[CM-INFOCODE]: 01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-11_TPuBS_Technical-Publications-Breakdown-Structure/AMPEL360-AMM-INFOCODE-CM-001_Information-Code-Breakdown-and-Effectivity-Variants.md
[MRTT]: ../01-02-01-01-03_MRTT-Q300/README.md
[BWB]: ../01-02-01-01-02_BWB-Q100/README.md
[KNOT-REG]: 01-02-01-01-01-02_KNOT_Knowledge-Node-Register/README.md
[CM-004]: 01-02-01-01-01-02_KNOT_Knowledge-Node-Register/AMPEL360-KNOT-CM-004_Knowledge-Nodes-and-Units.md
[REL]: 01-02-01-01-01-03_REL_Architecture-Relations/README.md
[CM-005]: 01-02-01-01-01-03_REL_Architecture-Relations/AMPEL360-REL-CM-005_Architecture-Relations.md
[REL-001]: 01-02-01-01-01-03_REL_Architecture-Relations/QPLUS-REL-001_Taxonomy-Relations.md
[KNOT-CHECK]: ../../../../../tools/knot_check.py
[ROUNDTRIP]: ../../../../../tools/freecad_roundtrip.py
[REL-TOOL]: ../../../../../tools/relations_project.py
[ELA-TOOL]: ../../../../../tools/essential_loads.py
[MSN-TOOL]: ../../../../../tools/mission_closure.py
[MSN]: 01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/MSN-EWTW-NRG-001/README.md
[ELA]: 01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/ELA-EWTW-ESS-001/README.md
[CFG]: 01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/CFG-EWTW-AER-001/README.md
[TGF]: 01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/TGF-EWTW-GEN-001/README.md
[FIG]: 01-02-01-01-01-02_KNOT_Knowledge-Node-Register/000_General/evidence/FIG-EWTW-CRZ-001/README.md
[LCM]: ../../../../../02_LIFECYCLE_MODEL/README.md
[CGR]: ../../../../../02_LIFECYCLE_MODEL/C-GROWTH-METHOD-SPEC.md
[VAL]: ../../../../../tools/sbs_validate.py
[ROOT-DELTA]: ../../../../../README.md#architecture-delta--conventional-airliner-vs-ampel360-hydrogen-electric
[S-092]: ../../../../01-03_TECHNOLOGIES/01-03-01_Q+ATLANTIDE/000-099_S-ATLAS/090-099_Type-Specific-Architectures-and-Expansion/092_Advanced-Tube-and-Wing-Class/
[S-021-100]: ../../../../01-03_TECHNOLOGIES/01-03-01_Q+ATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/021_Air-Conditioning-Environmental-Control/021-100_Air-Compression-Electric/
[S-021-510]: ../../../../01-03_TECHNOLOGIES/01-03-01_Q+ATLANTIDE/000-099_S-ATLAS/020-029_Core-Aircraft-Systems/021_Air-Conditioning-Environmental-Control/021-510_Environmental-Cooling-Unit-Electric/
