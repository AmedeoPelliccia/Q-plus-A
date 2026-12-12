---
status: draft
standard_scope: governance
---

# PHS-EWTW-ACT-001 — Actuation power by function and phase: candidate worksheet of class D

| | |
|---|---|
| KNOT | [`KNOT-EWTW-ACT-001`](../../KNOT-EWTW-ACT-001/KNOT-EWTW-ACT-001.yaml) Actuation and utility power |
| Serves | `KNU-EWTW-ACT-001-02` Actuation loads by function and phase, as a candidate. Not a table that the essential-loads analysis or the load analysis of `KNU-EWTW-SRC-001-01` reads |
| Version | 0.1.0 · 2026-11-28 |
| Produced by | The producer of report D of 2026-11-28, which the author relayed without words. The same producer wrote the cross-check of report A and its addendum, deposited beside this folder in [`XCK-EWTW-ACT-001`](../XCK-EWTW-ACT-001/README.md): one lineage of research. Deposited by Claude, on the ruling of the author of 2026-11-28 |
| Class | D, as its producer labels it: every figure rests on an assumption of the worksheet, none on a measurement of the eWTW |
| State | Candidate calculation, admitted by the author on 2026-11-28. Not a figure of record. Not ratified |
| Reviewed in | [Research record of 2026-11-28](../KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md), section *The worksheet of report D*; the assessment of the reviewer, issue 0.3.1, section 3.8 and tables K3 to K5 |

This folder holds a calculation of the electrical power that the motion of each actuated function draws, window by window, for the three options of `KNOT-EWTW-ACT-001` applied in turn to the same function. It ranks no option.

**What the values describe.** By the ruling of the author, the values of this worksheet describe the **power of motion under the assumptions it declares**: the positive electrical power that the commanded motion of a branch draws at its feeder, with regeneration credited at zero. They leave out standby, pressure compensation and leakage, holding current, control electronics, thermal conditioning and conversion upstream of the feeder. A row with no number is unknown; a row marked `no_scheduled_motion` is a motion increment of zero in that window, not a power of zero for the equipment. **`L10` and `E04` of the essential-loads analysis keep their values** (0.6, 1.5 and 5 kW; 1.5, 4 and 10 kW for 5 s, twenty times).

**Safety first.** The rows of the loss of normal generation keep one aileron, one elevator and one rudder and no flight spoiler. That set and its control authority are not demonstrated: they are an illustration of the producer, not the minimum set of surfaces, which `KNU-EWTW-ACT-001-02` still has to establish. The worksheet credits no differential thrust, and AMC 25.671 §7.e gives it no credit for manoeuvring after a failure or jam of the flight controls.

## What it may be used for

By the ruling of the author of 2026-11-28:

- The research record and the records of `KNOT-EWTW-SRC-001` and `KNOT-EWTW-ESS-001` may cite it **for sensitivities**: how the motion power moves when an assumption of the worksheet moves.
- It is **not used for sizing** and does not replace `L10` or `E04`. That needs the minimum set of surfaces after the loss of normal generation, the loads on the branches that feed them, and the maps of the actuators of each family.

## Files

| File | What it is | sha256 |
|---|---|---|
| `act001_phase_screen.py` | The script of report D, unchanged. Standard library only; it writes the CSV to standard output, or with `--check` compares a CSV byte for byte | `6df4b8b20927e7c618800fec5dfd233ad7fe76d285cf6d0082851e4b7ae15108` |
| `eWTW-ACT-001_phase-screen_2026-11-28.csv` | Its output as relayed, unchanged: 864 rows, 18 windows by options A, B and C by 16 functions or accounting rows, all of class D | `5c13849a44b937d377133b9d09eb85c530a527f8273dbee9bd6955e079333e9f` |

Neither file is edited in this register. A correction is made in a new issue of the producer, or in a calculation of the programme that names this one.

## How to reproduce

From a folder other than this one, so that no file of the folder is imported:

```
python3 -I <this folder>/act001_phase_screen.py --check <this folder>/eWTW-ACT-001_phase-screen_2026-11-28.csv
python3 -I <this folder>/act001_phase_screen.py > out.csv
sha256sum out.csv
```

The first prints that 864 rows verify and replay byte for byte; the hash of the second equals that of the CSV above. Both held on 2026-11-28, with Python 3.13. The script also takes `--hinge-bias` and `--eta-a`, `--eta-b`, `--eta-c`, for sensitivities labelled as such. The review recomputes the rows it checks with formulas of its own and does not run the script for that (assessment, K3).

## Assumptions

Read from the script and from report D; each is an assumption of the worksheet, `P3` for the register.

| Assumption | Value in the worksheet |
|---|---|
| Windows | 18: stand, check of the surfaces, taxi-out, take-off, climb at 15,000 ft, cruise at FL 310 and 360 kt, descent, initial and final approach, rollout, rejected take-off, taxi-in, a hold of 45 min, a go-around, and four of the loss of normal generation. Their durations are windows of integration, not a mission validated for the 1,100 km |
| Air | ISA density at every point |
| Surfaces | Counts and stall moments of a 90-passenger regional (Boggero, as reported): two ailerons of 4.2 kN·m, two elevators of 7.6, one rudder of 8.2, four flight spoilers of 4.2; travels of 25°, 25°, 30° and 45°, assumed |
| Hinge load | A linear spring, H = Href (q/q*)(δ/δmax + b), with q* = 12 kPa and bias b = 0 by default |
| Excitation | Sinusoids of another study (Lampl et al., as reported): 0.2 Hz in cruise, 0.3 Hz in descent and initial approach, 0.4 Hz in take-off, climb and final approach, with the amplitudes of its table; the final excitation continued on the rollout |
| Option A | A constant-pressure servo with an electric pump that follows its flow: stall torque times rate, whatever the hinge load; no accumulator, standby or leakage |
| Options B and C | Positive work only, dissipated when overrunning; the same efficiency of 0.70 for all three families, so B equals C on every row |
| Gear | Three legs at once, the moments of the 90-passenger study (1.6 kN·m nose, 8.9 kN·m each main), quarter-turn strokes of 13 s, a resisting torque of 0.2 Href; doors, locks and steering apart |
| High lift | Lampl's fit, 1,196.9 W times the mass in tonnes to the power 0.5551, at 44.1 t, with a stroke of 20 s at 45 % of loading |
| Steering | 8.5 kN·m of the 90-passenger study; two sweeps of 30° of 8 s at half that torque |
| Loss of normal generation | One aileron, one elevator and one rudder, no flight spoiler; 25 min of descent and 5 of approach; twenty pulses of 5 s of the final excitation at the pressure of descent |
| Scope | Motion increments at the feeder; regeneration credited at zero; unknowns left blank |

## Limits

- The figures follow from the assumptions above; they are not figures of the eWTW.
- Option A meters capacity, not load: it is independent of the dynamic pressure, equal in take-off and climb, and 37 to 111 times option B in the subtotals of the moving surfaces. Its standby and leakage are left out.
- Options B and C are equal by construction: the result is a property of the law of the worksheet, not of the hardware. A bias of 0.20 raises the cruise subtotal of B and C from 0.105 to 0.264 kW and leaves A unchanged.
- The surface subtotal is synchronised by construction and overlaps the four rows of the surfaces: it is never added to them.
- The low extension of B and C counts supplied positive work only; the potential energy removed has still to be dissipated safely, failures included.
- The read-across to `L10` and `E04` puts B and C below the low values of the register and A near the nominal ones; the producer itself says that neither sets a figure of the eWTW.

## Recomputed by the review

| Quantity | Recomputed | Worksheet |
|---|---|---|
| Rows; by status | 864; motion 162, no scheduled motion 438, unquantified 219, overlapping subtotals 45 | the same |
| Rows of motion and subtotals within 0.2 % | 207 of 207 | — |
| Cruise, subtotal of the surfaces, kW mean / peak: A; B and C | 3.90 / 6.13; 0.105 / 0.34 | the same |
| Final approach, the same: A; B and C | 20.03 / 31.46; 0.475 / 1.51 | the same |
| Gear retraction, one stroke: A; B or C, Wh | 14.511; 10.117 | 14.51; 10.12 |
| High lift, one stroke, B or C: mean, peak kW; energy Wh | 6.295, 9.888; 34.973 | 6.30, 9.89; 34.97 |
| Loss of normal generation, baseline of motion over 30 min: A; B and C, kW | 4.189; 0.102 | the same |
| The same, mean increment in a pulse: A; B and C, kW | 7.219; 0.523 | the same |
| The same, energy of the twenty pulses: A; B and C, kWh | 0.2005; 0.0145 | 0.201; 0.0145 |

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-28 | Deposited on the ruling of the author: the script and the CSV of report D unchanged, with their hashes, assumptions, limits and use |
