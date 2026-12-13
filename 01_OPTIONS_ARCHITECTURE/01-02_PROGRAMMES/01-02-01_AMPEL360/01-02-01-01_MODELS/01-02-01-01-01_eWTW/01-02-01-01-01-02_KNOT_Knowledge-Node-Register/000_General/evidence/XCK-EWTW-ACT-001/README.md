---
status: draft
standard_scope: governance
---

# XCK-EWTW-ACT-001 — Cross-check of report A on actuation, and its addendum

| | |
|---|---|
| KNOT | [`KNOT-EWTW-ACT-001`](../../KNOT-EWTW-ACT-001/KNOT-EWTW-ACT-001.yaml) Actuation and utility power |
| Serves | The review of `KNU-EWTW-ACT-001-01` to `-03`: a second reading of report A against its sources. Not a research record and not a figure of record |
| Version | 0.1.0 · 2026-11-28 |
| Produced by | The producer of report D, which wrote the cross-check and its addendum on 2026-11-28; the author relayed both. Report D's worksheet is beside this folder, in [`PHS-EWTW-ACT-001`](../PHS-EWTW-ACT-001/README.md). D and this cross-check are **one lineage of research**: where they agree, that is one reading, not two. Deposited by Claude, on the ruling of the author of 2026-11-28 |
| State | Admitted into the evidence by the author on 2026-11-28. Not ratified |
| Reviewed in | [Research record of 2026-11-28](../KNOT-EWTW-ACT-001_actuation-and-utility-power_2026-11-28.md); the assessment of the reviewer, issue 0.3.1, sections 3.10 (X1 to X34) and 3.12 (X′1 to X′6) |

**What it is.** The cross-check reads report A in its issue 0.1.0 against the sources it cites, field by field, and corrects it where a source says otherwise. Its addendum withdraws one of its own attributions (X16, the comparator of the brake masses of Safran), records a visual reading of the page of the Honeywell table (X5) and the place in an FAA proposal of the 30 % of undelivered airplanes (X17), and proposes the filing of this folder. Each direct reading keeps its own source, place, reader and date.

**Safety first.** The cross-check brought into the review the braked roll of CS 25.735, the start of the A380 actuators at −55 °C without added heating, the alternate supply of CS 25.1351(d), and, with its addendum, the FAA proposal whose unsafe condition is chafed wiring of spoiler actuators as a potential source of ignition in a flammable leakage zone. Each is carried by the research record with the reading of the reviewer.

## Files

| File | What it is | sha256 |
|---|---|---|
| `eWTW-ACT-001_cross-check-A_2026-11-28.md` | The cross-check of report A 0.1.0, unchanged | `a451f4e5518e4a8da87b27760dd6647746b58f317837123b20e1ee5610991fe8` |
| `act001_crosscheck_A.py` | Its script, unchanged: it compares 166 numerical fields of the derived tables of report A at printed precision | `307479dde097fec8c5a90322d87d5a099f9a172d5bebee2fb8af3aa73b02821c` |
| `eWTW-ACT-001_cross-check-X_source-addendum_2026-11-28.md` | The addendum of the same producer, unchanged | `47cc47132849460761d4758af157967f95683c76536011f30ce6d32a1ac37242` |

None of the three is edited in this register. The two texts keep the web links of their producer; they are deposited documents, not records, and no record of the register takes a link from them without saying so.

## Which issue of report A each check bears on

- **The cross-check and its script bear on report A 0.1.0.** The cross-check states that it reviewed a pasted text whose sha256 begins `c74bfc0a`; the file of issue 0.1.0 begins `5aa47b44`. Run by the reviewer with `python3 -I` from another folder on the file of issue 0.1.0, the script finds the 166 fields equal. On issues 0.2.0 and 0.2.1 it stops at the third derived table, whose rows changed by design.
- **The addendum** bears on the arbitration of report A 0.2.0; it reran no check.
- **Report A 0.2.1,** from which the research record is built, is checked by its companion `act001_derived_figures.py` 0.2.1 (`--check` passes on the file of issue 0.2.1), and by the checks of the assessment, issue 0.3.0 of their script, which hash the three issues of report A. Neither report A nor the assessment is deposited in this register; the research record names their issues.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-28 | Deposited on the ruling of the author: the cross-check, its script and its addendum unchanged, with their hashes and the issue of report A each bears on |
