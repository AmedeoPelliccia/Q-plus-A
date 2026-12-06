# FIG-EWTW-CRZ-001 — Figures of the first budget of criterion `M5` and of its research

**Version:** 0.1.1 · **Date:** 2026-12-06 · **Status:** first issue, amended, proposed
**For:** `KNOT-EWTW-CRZ-001`, the first budget of criterion `M5` in the [review record of 2026-11-24](../KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md), and the research records of 2026-12-01 on [drag](../KNOT-EWTW-AER-001_propeller-aircraft-drag-and-braced-wings_2026-12-01.md), [the propeller](../KNOT-EWTW-PRP-001_propeller-at-the-cruise-point_2026-12-01.md) and [the chain](../KNOT-EWTW-PRP-001_mass-efficiency-and-heat-of-the-chain_2026-12-01.md)
**Input:** [`budget-figures.yaml`](budget-figures.yaml). It runs the [screening of the configurations](../CFG-EWTW-AER-001/README.md) and reads the take-off demand of the [mission screening](../MSN-EWTW-NRG-001/README.md) behind it, which are read and not changed
**Checked by:** [`tools/budget_figures.py`](../../../../../../../../../tools/budget_figures.py)

Four figures, drawn by the tool from the inputs: where the published values read stand against the stresses of the first budget (F1), the added mass of a folding tip against the station of its hinge (F5), the mass of heat rejection against the power lost (F6), and the power of the working reference at its four boundaries (F7). Since issue 0.1.1, of 2026-12-06, the take-off demand of the mission screening is given under F7 in words, at the boundary that ruling R4 of `KNOT-EWTW-NRG-001` fixed. F2 to F4, on the propeller and the span, belong to the estimates of rule 20 and are not drawn here.

This is not a screening. It sizes nothing, it recommends no option, and it states no conformity with any rule. A figure is a picture of numbers the records hold; the records say what was accepted and why.

---

## How to read them

- **One input at a time.** Each point of F1 changes one input of the working reference and shows the shift of the margin. The points are not a distribution, and two points never add.
- **A published value of another aircraft is a transfer, class D.** The boundaries of the studies differ; each record says how.
- **A hollow marker is as reported.** The reviewer did not read that value at its source.
- **F5 is dashed where the method is extrapolated,** outside the stations of its data.
- **F6 holds cruise only.** No relation read covers the hot take-off, which the studies that size their cooling name.

## To run it

From the repository root, with `REG` set as in the [register](../../../README.md#how-to-verify):

```bash
python3 tools/budget_figures.py "$REG/000_General/evidence/FIG-EWTW-CRZ-001" "$REG" --check
python3 tools/budget_figures_test.py
```

## Figures

Written by the tool. Do not edit between the markers, nor the SVG files.

<!-- budget-figures:begin -->
FIG-EWTW-CRZ-001 0.1.1 for KNOT-EWTW-CRZ-001: 5 lines of the budget, 22 values, 3 heat relations; working reference at 5.808042 MW on the turbine shafts; rule failures: none

### F7 · The power of the working reference at its four boundaries

Technology set T1, section F5, braced wing WC of 40 m and aspect ratio 17, at 31,000 ft and 360 kt, by the screening of the configurations.

```mermaid
flowchart LR
  S["Turbine shafts<br/>5.808 MW"] -->|"generator 0.97 · −0.174 MW"| T["Generator terminals<br/>5.634 MW"]
  T -->|"chain 0.90 · −0.563 MW"| P["Propeller shafts<br/>5.070 MW"]
  P -->|"propeller 0.85 · −0.761 MW"| U["Useful power<br/>4.310 MW"]
```

The take-off demand of the mission screening stands at the shafts of the propulsors, here the propeller shafts (KNOT-EWTW-NRG-001, ruling R4 of 2026-12-05). At 0.20 kW for each kilogram of the take-off mass of this case, 39,138.5 kg, it is 7.828 MW there. At the generator terminals it is that demand, less the 0% that storage supplies, divided by the chain, plus 0 kW of other electrical loads: 8.697 MW. At the turbine shafts, through the generator, it is 8.966 MW. The efficiencies are those of the diagram, which is the cruise. The take-off is not drawn.

### F1 · Stress of the first budget against the published values

![F1](F1_stress-against-published.svg)

Each value changes one input of the working reference. A published value of another aircraft is a transfer, class D, and the boundaries of the studies differ: see each record.

| Line | Value | Role | Shift of the margin, points | Kind | Read | Source |
|---|---|---|---|---|---|---|
| Propeller efficiency at Mach 0.61 (0.85) | 0.80 | stress | +5.0 | — | — | Review record of 2026-11-24, first budget |
| Propeller efficiency at Mach 0.61 (0.85) | 0.83 | published | +1.9 | calculated | as reported | Record of the propeller of 2026-12-01, statement 5 |
| Propeller efficiency at Mach 0.61 (0.85) | 0.81 | published | +3.9 | measured | as reported | Record of the propeller of 2026-12-01, statement 7, moderate loading |
| Propeller efficiency at Mach 0.61 (0.85) | 0.745 | published | +11.3 | measured | as reported | Record of the propeller of 2026-12-01, statement 7, high loading, Mach 0.70 |
| Propeller efficiency at Mach 0.61 (0.85) | 0.71 | published | +15.9 | measured | as reported | Record of the propeller of 2026-12-01, statement 7, high loading, Mach 0.60 |
| Drag of a propeller aircraft (15.74) | +1/4 of the excess | stress | +2.8 | — | — | Review record of 2026-11-24, first budget |
| Drag of a propeller aircraft (15.74) | 15.74 | published | +0.0 | statistic | two readers | Record of drag of 2026-12-01, statement 1 |
| Drag of a propeller aircraft (15.74) | 18.8 | published | -13.7 | calculated | as reported | Record of drag of 2026-12-01, statement 2 |
| Mass of the propulsion system (1.45) | 2.27 | stress | +4.4 | — | — | Review record of 2026-11-24, first budget |
| Mass of the propulsion system (1.45) | 1.02 | published | -2.0 | calculated | two readers | Record of the chain of 2026-12-01, statement 11 |
| Mass of the propulsion system (1.45) | 2.02 | published | +3.0 | calculated | two readers | Record of the chain of 2026-12-01, statement 9 |
| Mass of the propulsion system (1.45) | 3.39 | published | +11.8 | calculated | two readers | Record of the chain of 2026-12-01, statement 10, narrower boundary |
| Mass of the propulsion system (1.45) | 3.48 | published | +12.5 | calculated | two readers | Record of the chain of 2026-12-01, statement 10, narrower boundary |
| Electrical chain from the terminals (0.90) | 0.88 | stress | +1.8 | — | — | Review record of 2026-11-24, first budget |
| Electrical chain from the terminals (0.90) | 0.92 | published | -1.7 | assumption | two readers | Configuration screening, note on the chain: the study of Perullo and others |
| Electrical chain from the terminals (0.90) | 0.938 | published | -3.2 | assumption | two readers | Record of the chain of 2026-12-01, statement 13, without its generator |
| Relief of the brace on the wing mass (23 %) | 0 % | stress | +1.7 | — | — | Review record of 2026-11-24, first budget |
| Relief of the brace on the wing mass (23 %) | 18 % | published | +0.4 | calculated | two readers | Record of drag of 2026-12-01, statements 7 and 8, unmatched fidelity |
| Relief of the brace on the wing mass (23 %) | 20.8 % | published | +0.2 | calculated | two readers | Record of drag of 2026-12-01, statement 7, on the sum of its table |
| Relief of the brace on the wing mass (23 %) | 24 % | published | -0.1 | calculated | two readers | Record of drag of 2026-12-01, statement 9, against aspect ratio 12 |
| Relief of the brace on the wing mass (23 %) | 33.5 % | published | -0.7 | calculated | two readers | Record of drag of 2026-12-01, statement 7, on its printed total |
| Relief of the brace on the wing mass (23 %) | 45 % | published | -1.5 | calculated | two readers | Record of drag of 2026-12-01, statement 9, against the same aspect ratio |

### F5 · Added mass of a folding tip

![F5](F5_fold-increment.svg)

The fitted method gives the added mass as 0.659 times one minus the station of the hinge over the half-span. Its data are at 0.32, 0.48, 0.64 of the half-span. Source: Record of drag of 2026-12-01, statements 12 and 23.

| Span on the ground | Station of the hinge | Added mass over wing mass | Within the data |
|---|---|---|---|
| 35 m | 0.8750 | 8.24 % | no: extrapolated |
| 35.8 m | 0.8950 | 6.92 % | no: extrapolated |
| 35.9 m | 0.8975 | 6.75 % | no: extrapolated |

### F6 · Mass of heat rejection

![F6](F6_heat-rejection-mass.svg)

| Relation | kg/kW | Read | Source | Mass at downstream, kg | Mass at with generators, kg |
|---|---|---|---|---|---|
| Heat pipes to skin panels, ratio of an earlier NASA design | 0.266 | two readers | Record of the chain of 2026-12-01, statement 14 | 150 | 196 |
| Liquid to air, water-glycol coolant, nominal case | 0.359 | two readers | Record of the chain of 2026-12-01, statement 15 | 202 | 265 |
| Liquid to air, dielectric coolant, nominal case | 0.461 | two readers | Record of the chain of 2026-12-01, statement 15 | 260 | 340 |

Losses at the working reference: downstream, 0.563 MW; with generators, 0.738 MW. These relations are cruise correlations; the studies that size their cooling name the hot take-off.
<!-- budget-figures:end -->
