# REF-EWTW-FUS-001 — Study cases at four abreast at the cruise point of ruling R2: three sections and two wing supports

**Version:** 0.1.0 · **Date:** 2026-12-15 · **Status:** first issue, proposed; its twelve cases were computed again by a second reader, outside the register
**For:** `KNOT-EWTW-FUS-001`, in `evidence/` of [its dossier](../../README.md), whose [ruling R1](../../../../000_General/evidence/KNOT-EWTW-FUS-001_ruling-R1_2026-12-06.md) fixed four abreast and left the figures of the working reference at five abreast until they are computed again; and for the wing support, which the [review record of 2026-11-24](../../../../000_General/evidence/KNOT-EWTW-CRZ-001_reference-and-interval_2026-11-24.md) leaves open in `KNOT-EWTW-WNG-001`
**Input:** [`reference-cases.yaml`](reference-cases.yaml). It runs the [screening of the configurations](../../../../000_General/evidence/CFG-EWTW-AER-001/README.md) through the solver of the [figures of the first budget](../../../../000_General/evidence/FIG-EWTW-CRZ-001/README.md), which are read and not changed
**Checked by:** [`tools/reference_cases.py`](../../../../../../../../../../tools/reference_cases.py)

Twelve study cases at four abreast at the cruise point of ruling R2 of `KNOT-EWTW-CRZ-001`, 360 kt at 31,000 ft, with a wing of 40 m of span in flight at aspect ratio 17: three sections by two wing supports by two technology sets. The sections are the cabin of the reference type, 2.74 m wide, and a cabin 3.00 m wide with two outer shapes. The wing supports are the brace, with which the working reference has been solved so far, and a cantilever. The results at five abreast in [`FIG-EWTW-CRZ-001`](../../../../000_General/evidence/FIG-EWTW-CRZ-001/README.md) and [`TGF-EWTW-GEN-001`](../../../../000_General/evidence/TGF-EWTW-GEN-001/README.md) remain unchanged. The table is written by the tool from the inputs and fails its check when it differs from them.

This is not a screening and it is not the working reference computed again: it does not choose which case that reference is. It sizes nothing beyond what the screening sizes, it recommends no case, and it states no conformity with any rule.

---

## How to read it

- **Every figure is the screening's.** A case is a list of changes of the inputs of [`CFG-EWTW-AER-001`](../../../../000_General/evidence/CFG-EWTW-AER-001/README.md), by path, and the solver is that of [`FIG-EWTW-CRZ-001`](../../../../000_General/evidence/FIG-EWTW-CRZ-001/README.md). No method is added, and the limits of the screening stand: a polar and an empty mass of first order, with no second reader.
- **The 3.00 m cabin is an input here, not a result.** The study assumption of `KNOT-EWTW-FUS-001` allocates the 3.00 m across seats, aisle, armrests and side clearances. No approved comfort criterion establishes that width: the measure of comfort of the wide tube is the authority's to state, and neither a measure nor a value is approved. The section it sits in is not an option of `KNOT-EWTW-FUS-001`: the ruling left to the authority whether option B is restated or an option is written for a wider tube of four abreast.
- **Two outer shapes, because the screening needs one.** Section `F4` of the screening is 1.113 times as tall as it is wide outside. Carried to a cabin of 3.00 m, that ratio gives a section taller than the circle of the same width. Both are run, and nothing here says which shape the cabin, the floor and the hold ask for.
- **Two inputs of the screening are provisional.** The seat pitch of 0.82 m is an assumption of the screening, and the ratio of 1.113 between the outer height and the outer width of section `F4` is recorded there as provisional. Both are kept as they stand, so that the cases can be reproduced; the results that depend on them remain screening results.
- **The fuselage formula has no term for the pressure load of a wider shell**, as the record of ruling R1 says, and none for a shell that is not circular. The mass of the two wider sections is therefore the less tested figure of each row.
- **The wing formula has no term for stiffness or flutter**, as the review record of 2026-11-24 says. A cantilever of 40 m at aspect ratio 17 and a braced wing differ here by one factor on the mass of the wing and by the wetted area of the brace; the mass of the brace attachments, the loads of the brace in compression and the drag of interference are not in either. The method does not show that the brace pays, and it does not show that the cantilever can be built at this mass.
- **The pods, the height of the wing and the support of the gear are not in the method.** Every row is the same aircraft for a low and for a high wing, and for a gear on the wing or on the fuselage.
- **The metric credits the width of the fuselage.** The carbon dioxide metric divides the fuel flown over a kilometre by a power of a reference geometric factor, and its level rises with the take-off mass. The screening takes that factor as the outer width of the fuselage times the length of the cabin. A wider fuselage can therefore burn more fuel on mission M and stand lower against the level, as the circular section does here beside the cabin of the reference type. Read the fuel beside the margin.
- **The margin is a central estimate.** It is the carbon dioxide metric against the new-type level of 2017 at the same take-off mass, at the nominal values of each technology set, with no budget of uncertainty. Criterion `M5` stands as ruling R2 of `KNOT-EWTW-CRZ-001` approved it: the gap is recorded at the concept baseline, and at the release of the preliminary-design baseline the justified upper limit of the margin is at or below −26 %. The method that builds that limit is proposed and not ratified, and no case here is said to meet or to miss the criterion.
- **Mission L is the requirement mission and mission M the scoring mission** of the [mission screening](../../../../000_General/evidence/MSN-EWTW-NRG-001/README.md). *Wing holds* is the fuel that the wing box holds by the rule of similarity of the screening.

## The cases

<!-- reference-cases:begin -->
REF-EWTW-FUS-001 0.1.0 for KNOT-EWTW-FUS-001: 3 sections and 2 wing supports at 2 technology sets, 12 cases; rule failures: none

Reference: section `F4`, of 4 abreast, wing `WC` at 40 m of span in flight and aspect ratio 17, point `P2` moved to 360 kt at 31,000 ft. Control case: `S274` with `CA`.

| Key | Section or wing support | Changes of the inputs of the screening |
|---|---|---|
| `S274` | Cabin 2.74 m wide, the cabin of the reference type; outer height 1.113 times the outer width, as section `F4` | none |
| `S300` | Cabin 3.00 m wide; outer height 1.113 times the outer width, as section `F4` | `sections.F4.cabin_width_m` = 3 |
| `S300C` | Cabin 3.00 m wide; circular outer section | `sections.F4.cabin_width_m` = 3; `sections.F4.height_ratio` = 1 |
| `BR` | Braced wing, as the working reference is solved in `FIG-EWTW-CRZ-001` | none |
| `CA` | Cantilever wing: no relief of the wing mass from a brace, and no wetted area of a brace | `mass.braced_factor` = 1; `drag.brace_wetted_share` = 0 |

### Technology set `T0`

| Section | Wing | Outer width × height, m | Length, m | Take-off mass, kg | Empty mass, kg | Wing, kg | Fuselage, kg | Fuel on L, kg | Wing holds, kg | Fuel on M, kg | Margin to the new-type level | Lift-to-drag in cruise | Cruise power at the turbine shafts, MW |
|---|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| `S274` | `BR` | 3.01 × 3.35 | 36.63 | 51,356 | 34,414 | 4,907 | 5,689 | 7,442 | 9,642 | 4,945 | +2.33 % | 16.15 | 7.394 |
| `S274` | `CA` | 3.01 × 3.35 | 36.63 | 53,608 | 36,678 | 6,601 | 5,689 | 7,430 | 9,642 | 4,943 | +1.78 % | 16.94 | 7.356 |
| `S300` | `BR` | 3.27 × 3.64 | 36.74 | 52,250 | 34,978 | 4,951 | 5,986 | 7,772 | 9,642 | 5,160 | +4.85 % | 15.70 | 7.739 |
| `S300` | `CA` | 3.27 × 3.64 | 36.74 | 54,540 | 37,267 | 6,660 | 5,986 | 7,774 | 9,642 | 5,168 | +4.43 % | 16.44 | 7.713 |
| `S300C` | `BR` | 3.27 × 3.27 | 36.33 | 51,435 | 34,444 | 4,910 | 5,689 | 7,491 | 9,642 | 4,977 | +1.40 % | 16.06 | 7.446 |
| `S300C` | `CA` | 3.27 × 3.27 | 36.33 | 53,695 | 36,711 | 6,605 | 5,689 | 7,484 | 9,642 | 4,978 | +0.91 % | 16.84 | 7.413 |

Against the control case, at `T0`:

| Section | Wing | Margin, points | Fuel on M, kg | Take-off mass, kg | Empty mass, kg |
|---|---|--:|--:|--:|--:|
| `S274` | `BR` | +0.55 | +2 | −2,253 | −2,265 |
| `S300` | `BR` | +3.07 | +217 | −1,359 | −1,701 |
| `S300` | `CA` | +2.65 | +225 | +932 | +588 |
| `S300C` | `BR` | −0.38 | +34 | −2,173 | −2,234 |
| `S300C` | `CA` | −0.86 | +35 | +87 | +33 |

### Technology set `T1`

| Section | Wing | Outer width × height, m | Length, m | Take-off mass, kg | Empty mass, kg | Wing, kg | Fuselage, kg | Fuel on L, kg | Wing holds, kg | Fuel on M, kg | Margin to the new-type level | Lift-to-drag in cruise | Cruise power at the turbine shafts, MW |
|---|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| `S274` | `BR` | 3.01 × 3.35 | 36.63 | 40,138 | 25,287 | 3,794 | 5,177 | 5,352 | 9,642 | 3,564 | −27.10 % | 15.89 | 5.872 |
| `S274` | `CA` | 3.01 × 3.35 | 36.63 | 41,560 | 26,798 | 5,076 | 5,177 | 5,262 | 9,642 | 3,509 | −27.84 % | 16.80 | 5.751 |
| `S300` | `BR` | 3.27 × 3.64 | 36.74 | 40,766 | 25,685 | 3,824 | 5,447 | 5,581 | 9,642 | 3,714 | −25.39 % | 15.45 | 6.135 |
| `S300` | `CA` | 3.27 × 3.64 | 36.74 | 42,207 | 27,210 | 5,116 | 5,447 | 5,498 | 9,642 | 3,663 | −26.04 % | 16.30 | 6.021 |
| `S300C` | `BR` | 3.27 × 3.27 | 36.33 | 40,191 | 25,303 | 3,795 | 5,177 | 5,388 | 9,642 | 3,587 | −27.77 % | 15.80 | 5.913 |
| `S300C` | `CA` | 3.27 × 3.27 | 36.33 | 41,616 | 26,816 | 5,077 | 5,177 | 5,300 | 9,642 | 3,534 | −28.47 % | 16.70 | 5.796 |

Against the control case, at `T1`:

| Section | Wing | Margin, points | Fuel on M, kg | Take-off mass, kg | Empty mass, kg |
|---|---|--:|--:|--:|--:|
| `S274` | `BR` | +0.74 | +56 | −1,421 | −1,511 |
| `S300` | `BR` | +2.45 | +206 | −793 | −1,112 |
| `S300` | `CA` | +1.80 | +155 | +648 | +412 |
| `S300C` | `BR` | +0.07 | +79 | −1,369 | −1,495 |
| `S300C` | `CA` | −0.62 | +25 | +56 | +18 |

Differences are calculated before rounding. Subtracting the displayed values can give a different last digit.
<!-- reference-cases:end -->

## What stays open

- Which case is the working reference at four abreast: the cabin width, the outer shape and the wing support are not chosen, and the figures of [`FIG-EWTW-CRZ-001`](../../../../000_General/evidence/FIG-EWTW-CRZ-001/README.md) and of [`TGF-EWTW-GEN-001`](../../../../000_General/evidence/TGF-EWTW-GEN-001/README.md) stay those of five abreast.
- The measure and the value of comfort, with the cabin width they give.
- The budget of uncertainty of each case. The first budget of 2026-11-24 was drawn on the braced wing of five abreast, and one of its five lines is the relief of the brace, which a cantilever does not have.
- One solver for the working reference: this analysis reaches a cantilever by two changes of the inputs, because the solver of the figures of the first budget takes the brace as given.

## How to verify

From the repository root, with `REG` set as in the [register](../../../../README.md):

```bash
python3 tools/reference_cases.py "$REG/053_Fuselage/KNOT-EWTW-FUS-001/evidence/REF-EWTW-FUS-001" "$REG" --check
python3 tools/reference_cases_test.py
```
