# CONOPS-EWTW-ECS-001 — Concept of operations of the environmental control system

**Version:** 0.1.6 · **Date:** 2026-11-30 · **Status:** first issue, proposed
**For:** `KNOT-EWTW-SRC-001`, `KNU-EWTW-SRC-001-01` Electrical load analysis
**Input:** [`conops.yaml`](conops.yaml) · **Checked by:** [`tools/conops_check.py`](../../../../../../../../../tools/conops_check.py)

This document says how the environmental control system of the eWTW is used: in which phases it works, what it does, what supplies it, and what it does when something fails. The authority asked for it on 2026-11-14.

It carries no figure of power, and the tool refuses one. The research found no load profile by phase for an aircraft of this class ([record of the sources](../KNOT-EWTW-SRC-001_sources-and-storage_2026-11-14.md), findings 18 and 19). The profile is ours to build, and this document is its first part: it fixes the phases and the cases for which the load analysis has to give a number.

It states no conformity with any rule.

---

## What it rests on

Three things were already on record:

- **The system is declared.** The model declares an electric system without bleed air, with electric packs in an unpressurised bay of the wing-to-fuselage fairing ([model README](../../../../README.md), section 3, row 9).
- **The source is fixed.** A turbogenerator is a main source in every option since ruling R1 of `KNOT-EWTW-SRC-001`.
- **The essential case is assumed.** The [essential load analysis](../ELA-EWTW-ESS-001/README.md) assumes that the alternate source does not pressurise the cabin and that the aircraft descends.

The rest is proposed here or open. Each statement below says which.

## What is not known yet

Three open inputs decide most of the table, and none is decided in this document:

1. **The cruise altitude and the cabin altitude** (`KNOT-EWTW-CRZ-001`). They set the pressure ratio of the compression.
2. **What supplies the packs at the stand** (`KNOT-EWTW-AUX-001`). External power, an auxiliary power module and a turbogenerator are the candidates.
3. **What is shed when a turbogenerator is lost** (`KNOT-EWTW-GEN-001`). It follows the number of turbogenerators.

*Note of 2026-11-26.* The research on the supply of the stand has returned ([record](../KNOT-EWTW-AUX-001_stand-supply-start-and-auxiliary-units_2026-11-26.md)). It gives no figure for the packs at the stand: what the electric packs of the one transport that has them draw there was not found, and its planning document does not say whether they run on external power. Two rows of the concept meet what was read. For `ground-air`: the regulation of the Union that obliges the airports of the TEN-T networks to supply electricity to stationary aircraft sets nothing for conditioned air, and that transport has ports for conditioned air from the ground. For `stand-without-supply`: the same regulation reaches remote stands at the end of 2029, and airports under 10,000 commercial flight movements a year may be exempted there. Open input `ground-supply` stays open. This document is kept as issued.

*Note of 2026-11-27.* The research on ice protection has returned ([record](../KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md)). It gives no load of the eWTW. For the open input `ice-protection`, which names `climb` and `descent`: the means of compliance takes holding ice as the ice of a hold of 45 minutes (statement 54); one published study of a jet has wing de-ice on in taxi-out, take-off, climb, approach and landing and off in cruise, and one European design keeps ice protection on in every phase (statements 64 and 9); and the coupling of `KNOT-EWTW-ICE-001` with `KNOT-EWTW-SRC-001` names holding with climb and descent. This concept has no phase for a hold, so the input cannot name one: whether the concept takes a hold is for its owner. The altitude of the cruise alone does not settle whether ice protection may be off there (statement 53). Open input `ice-protection` stays open. This document is kept as issued.

*Note of 2026-11-28.* The research on the cooling cycle of the packs has returned ([record](../KNOT-EWTW-ECS-001_cooling-cycle-of-the-packs_2026-11-28.md)). For the case `pack-inoperative`, whose effect sizes a reduced flow without a floor: the means of compliance on ventilation asks that, after a probable failure, the fresh air be not below 0.18 kg per person and minute for any period over five minutes, and admits temporary reductions where the environment stays safe (statement 37). On 2026-11-28 the author took the loss of one pack in flight as a design case of `LC-A` with that floor, registered with `STK_SAF`; the classification of the failure condition stays open until the safety assessment, and dispatch with one pack inoperative is assessed apart. The reference of the system is 104 occupants, 100 passengers and four crew, an assumption of the programme: 0.4333 kg/s of fresh air at the normal minimum and 0.3120 kg/s in that case (statement 38). The functions `ram-air` (`021-250`) and `ground-air` (`021-290`) are the ventilation of the cabin by ram air when the packs do not supply it and the conditioned air from the ground: neither is the circuit that rejects the heat of the packs, which has no address in the taxonomy, a point left to the owner of S-ATLAS. At the stand there is no ram air, and a fan, ground air or a condenser fan takes the heat (statement 32). A worksheet of class D by case of this concept is deposited beside the record, for sensitivities and not for sizing. Open inputs `cooling-cycle` and `power-by-phase` stay open. This document is kept as issued.

The taxonomy home of the fresh-air compression is section `021-100`, *Air Compression (Electric)*, added to S-ATLAS on 2026-11-20 at the request of the authority. Until then the chapter named the electric compressor only as an interface of the energy-system thermal integration, subject `021-900-070`, which stays as that interface. Issues 0.1.0 and 0.1.1 said that the taxonomy named no node for this compression. That was wrong: the reviewer had not read the subjects of `021-900`.

*Note of 2026-11-30 on holding energy.* The direct scoring mission assumes no extra holding before approach. Fuel loaded includes one 30-minute final reserve at holding speed under [mission ruling R2 as recorded in the mission inputs](../MSN-EWTW-NRG-001/missions.yaml). In a reserve case with exposure to ice, calculate pack energy over the flown hold and the ice-protection increment over the assumed exposure. The separate 45-minute holding-ice case supports the accretion and load-coincidence studies. No time to escape icing after a failure is established here. [Ice research record, statements 54 and 55](../KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md)

## The concept

Generated by the tool from `conops.yaml`. Do not edit between the markers.

<!-- conops:begin -->
CONOPS-EWTW-ECS-001 0.1.6 for KNOT-EWTW-SRC-001: 8 phases, 8 functions, 4 supplies, 7 cases, 8 open inputs; 27 statements — 8 declared, 2 from an analysis, 13 proposed here, 4 open; no figure; rule failures: none

Scope: How the environmental control system of the eWTW is operated, by phase and by failure case. Bound to the functions `eWTW-FBS-70-10` · `eWTW-FBS-70-20` · `eWTW-FBS-70-40`, the PBS nodes `eWTW-PBS-021-000` · `eWTW-PBS-053-200-020` and S-ATLAS `021`. Serves `KNU-EWTW-SRC-001-01`.

### Phases

| Phase | What happens | State | Functions that run | Supplied by | Basis | Source or note |
|---|---|---|---|---|---|---|
| `stand` | At the stand with passengers boarding or leaving | On the ground, doors open, not pressurised | `cooling` · `recirculation` · `distribution` · `equipment-cooling` · `ground-air` | `ground-power` · `auxiliary` · `turbogenerators` | open | Decided by `KNOT-EWTW-AUX-001`. Which of the three supplies the packs at the stand is open input ground-supply |
| `taxi-out` | Start of the turbogenerators and taxi to the runway | On the ground, doors closed, not pressurised | `fresh-air` · `cooling` · `recirculation` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | proposed | — |
| `take-off` | Take-off and initial climb | Pressurising | `fresh-air` · `cooling` · `recirculation` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | proposed | Whether the packs are reduced while the propulsors take the peak of power is open input take-off-load |
| `climb` | Climb to the cruise altitude | Pressurising | `fresh-air` · `cooling` · `recirculation` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | proposed | — |
| `cruise` | Cruise | Pressurised at the cabin altitude | `fresh-air` · `cooling` · `recirculation` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | proposed | The cruise altitude and the cabin altitude are open input cruise-point |
| `hold` | Holding before the approach, at a constant altitude | Pressurised at the cabin altitude of the hold | `fresh-air` · `cooling` · `recirculation` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | declared | Decision of the authority of 2026-11-30. For the direct 1,100 km scoring mission, assume 0 minutes of additional operational holding. Count 30 minutes at holding speed once in fuel loaded for the final reserve (KNOT-EWTW-NRG-001, ruling R2, MSN-EWTW-NRG-001). The packs run during a flown hold. For its electrical energy, apply each load only for its active time and state the icing exposure separately. The 45-minute holding-ice case (KNOT-EWTW-ICE-001 research record, statement 54) sets ice accretion and serves separately to examine coincident pack and ice-protection loads. It adds no holding time to the scoring mission or its final reserve |
| `descent` | Descent and approach | Depressurising to the pressure of the landing field | `fresh-air` · `cooling` · `recirculation` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | proposed | — |
| `taxi-in` | Landing and taxi to the stand | On the ground, doors closed, not pressurised | `fresh-air` · `cooling` · `recirculation` · `distribution` · `equipment-cooling` | `turbogenerators` | proposed | — |

### Functions

| Key | What it is | S-ATLAS | Basis | Source or note |
|---|---|---|---|---|
| `fresh-air` | Take outside air and compress it to cabin pressure, with electric compressors | `021-100` Air Compression Electric | declared | model README, section 3, row 9: a bleedless system with electric compressors. The section was added to the taxonomy on 2026-11-20, at the request of the authority. The interface of the compressors with the energy system stays at 021-900-070 |
| `cooling` | Cool and dry the air for the cabin in the electric packs | `021-510` Environmental Cooling Unit Electric | declared | model README, section 3, row 9: E-packs, in an unpressurised bay of the wing-to-fuselage fairing |
| `recirculation` | Recirculate cabin air | `021-240` Recirculation | declared | model README, section 3, row 9 |
| `distribution` | Distribute the air and hold the temperature of each zone | `021-200` Distribution | declared | model README, section 3, row 9 |
| `pressure-control` | Hold the cabin pressure with the outflow valve and its controller | `021-300` Pressurization Control | declared | model README, section 3, row 9; function eWTW-FBS-70-10 |
| `equipment-cooling` | Ventilate and cool the avionics and the equipment bays | `021-260` Avionics Compartment Ventilation | declared | model README, section 3, row 6 |
| `ram-air` | Ventilate the cabin with ram air when the packs do not supply it | `021-250` Ram Air Ventilation | proposed | The taxonomy names the function; the model does not declare it for the eWTW |
| `ground-air` | Take conditioned air from a unit on the ground | `021-290` Low Pressure Ground Supply | proposed | The taxonomy names the function; the model does not declare it for the eWTW |

### Supplies

| Key | What it is | S-ATLAS | Basis | Source or note |
|---|---|---|---|---|
| `turbogenerators` | The turbogenerators, the main source in every option | `068` Turbogenerators and Power Offtakes | declared | ruling R1 of KNOT-EWTW-SRC-001, 2026-11-14 |
| `ground-power` | External electrical power at the stand | `012` Servicing | proposed | model README, section 3, row 15 names external power and sizes the ground services against the demand of the packs |
| `auxiliary` | The auxiliary power module | `049` Auxiliary Power Module | open | Decided by `KNOT-EWTW-AUX-001`. Its technology is not determined. KNOT-EWTW-AUX-001 holds it since 2026-11-24, and it is also option D of KNOT-EWTW-ESS-001 |
| `essential` | The essential network on its alternate source | `024` Electrical Power | assumption | ELA-EWTW-ESS-001 0.1.0 |

### Cases

| Case | Kind | What happens | Response | Kept | Supplied by | Shed | Basis | Source or note |
|---|---|---|---|---|---|---|---|---|
| `pack-inoperative` | degraded | One pack does not work | The other pack supplies the cabin at a reduced flow. The altitude that flow can hold is to be sized | `fresh-air` · `cooling` · `recirculation` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | — | proposed | The one sizing of an electric system read covers the failure of a pack (research record of the sources, statement 3) |
| `turbogenerator-lost` | degraded | One turbogenerator does not work | Open. What is shed, and whether the packs are among it, depends on how many turbogenerators there are and on what survives a failure | `pressure-control` · `equipment-cooling` | `turbogenerators` | — | open | Decided by `KNOT-EWTW-GEN-001` |
| `normal-generation-lost` | emergency | All normal electrical generation is lost and the essential network is on its alternate source | The packs are shed. The alternate source does not pressurise the cabin and the aircraft descends to an altitude where pressurisation is not needed. The control of cabin pressure and the cooling of the essential avionics stay supplied | `pressure-control` · `equipment-cooling` | `essential` | `fresh-air` · `cooling` · `recirculation` · `distribution` | assumption | ELA-EWTW-ESS-001 0.1.0, assumptions A4 and A5, loads L16 and L19 |
| `packs-off-in-flight` | degraded | Both packs are off in flight | Ram air ventilates the cabin, at an altitude where pressurisation is not needed | `ram-air` · `pressure-control` · `equipment-cooling` | `turbogenerators` | `fresh-air` · `cooling` · `recirculation` | proposed | — |
| `cabin-pressure-lost` | emergency | The cabin loses its pressure | Emergency descent. Oxygen is released for the occupants. The packs keep supplying if they work | `fresh-air` · `cooling` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | — | proposed | The load analysis assumes that oxygen needs no electrical power once released (assumption A5) |
| `smoke` | emergency | Smoke in the cabin or in the air supply | The pack concerned is isolated and recirculation stops. The cabin is ventilated with outside air | `fresh-air` · `distribution` · `pressure-control` · `equipment-cooling` | `turbogenerators` | `recirculation` | proposed | — |
| `stand-without-supply` | ground | At the stand with no supply from the ground | Open. The auxiliary power module or a turbogenerator supplies the packs, or the cabin is not conditioned | `equipment-cooling` | `auxiliary` · `turbogenerators` | — | open | Decided by `KNOT-EWTW-AUX-001` |

### Open inputs

| Input | What is missing | Blocks | Decided by |
|---|---|---|---|
| `cruise-point` | The cruise altitude and the cabin altitude. They set the pressure ratio of the fresh-air compression and the altitude that a reduced flow can hold | `climb` · `cruise` · `pack-inoperative` | `KNOT-EWTW-CRZ-001` |
| `ground-supply` | What supplies the packs at the stand. External power, the auxiliary power module and a turbogenerator are the candidates, and the technology of the module is not determined | `stand` · `stand-without-supply` · `auxiliary` | `KNOT-EWTW-AUX-001` |
| `shed-policy` | What is shed on the loss of one turbogenerator, and in which order. It follows the number of turbogenerators | `turbogenerator-lost` | `KNOT-EWTW-GEN-001` |
| `take-off-load` | Whether the packs are reduced or stopped while the propulsors take the peak of power at take-off. It is the same peak a buffer battery would shave | `take-off` | `KNOT-EWTW-STO-001` |
| `energy-system-cooling` | Whether this system also cools a propulsion battery or other energy equipment. The taxonomy keeps a node for it, 021-900, and one study on record cools the battery through it | `take-off` · `cruise` · `cooling` | `KNOT-EWTW-STO-001` |
| `ice-protection` | How wings and inlets are protected from ice without bleed air, and whether that load falls in the same phases as the packs | `climb` · `hold` · `descent` | `KNOT-EWTW-ICE-001` |
| `cooling-cycle` | Which cycle cools the air in the packs. It sets the power they draw, the ram air they take, and whether the compressors run at the stand | `stand` · `cruise` · `cooling` | `KNOT-EWTW-ECS-001` |
| `power-by-phase` | The electrical power of each function in each phase. This document carries none | `stand` · `taxi-out` · `take-off` · `climb` · `cruise` · `hold` · `descent` · `taxi-in` | `KNOT-EWTW-SRC-001` |
<!-- conops:end -->

## How to verify

From the repository root:

```bash
TAX="01_OPTIONS_ARCHITECTURE/01-03_TECHNOLOGIES/01-03-01_Q+ATLANTIDE/000-099_S-ATLAS"
REG="01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW/01-02-01-01-01-02_KNOT_Knowledge-Node-Register"
python3 tools/conops_check.py "$REG/000_General/evidence/CONOPS-EWTW-ECS-001" "$REG" "$TAX" --check
python3 tools/conops_check_test.py
```

The tool checks that every function, supply, phase and case names its basis; that what is declared or assumed names its source; that what is open names the KNOT that decides it, or the authority; that every reference resolves, to the register, to the taxonomy and to the function and product trees; and that the input holds no number.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-14 | First issue: seven phases, eight functions, four supplies, seven cases, eight open inputs. No figure |
| 0.1.1 | 2026-11-15 | What is shed on the loss of a turbogenerator is decided by `KNOT-EWTW-GEN-001`, opened for the number, rating and position of the turbogenerators |
| 0.1.2 | 2026-11-18 | Corrected: the taxonomy does name the air supply without bleed, at `021-900-070`. The function `fresh-air` is bound to `021-900`, and the open input on its taxonomy home is restated. Found while the publications of chapter `021` were reviewed |
| 0.1.3 | 2026-11-20 | The function `fresh-air` is bound to `021-100`, the section for air compression that the authority asked to add to the taxonomy. The open input on its taxonomy home is closed by it: seven open inputs are left |
| 0.1.4 | 2026-11-24 | Three open inputs name the KNOT that now holds them. What supplies the packs at the stand is decided by `KNOT-EWTW-AUX-001`, and so are the three statements on the auxiliary power module and on the stand. How wings and inlets are protected from ice is decided by `KNOT-EWTW-ICE-001`. A new open input, the cooling cycle of the packs, is decided by `KNOT-EWTW-ECS-001`: eight open inputs, none left to the authority |
| 0.1.5 | 2026-11-30 | A phase of hold, by decision of the authority: the packs run as in cruise, on the turbogenerators. The open inputs `ice-protection` and `power-by-phase` block it. The 45 minutes of the means of compliance set the case of ice accretion and no duration of the mission; the duration for the energy is an assumption still to be made |
| 0.1.6 | 2026-11-30 | Holding energy on the direct scoring mission uses zero additional holding and one 30-minute final reserve. The 45-minute holding-ice case is assessed separately. Ice exposure is stated for each operating case |
