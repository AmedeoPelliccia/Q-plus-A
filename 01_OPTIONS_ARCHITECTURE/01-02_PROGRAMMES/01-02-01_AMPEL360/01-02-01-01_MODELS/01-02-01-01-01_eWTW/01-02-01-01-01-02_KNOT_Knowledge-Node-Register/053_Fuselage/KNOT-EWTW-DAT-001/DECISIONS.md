# `KNOT-EWTW-DAT-001` — decisions

| | |
|---|---|
| KNOT | `KNOT-EWTW-DAT-001` Fuselage datum and master geometry · [record](KNOT-EWTW-DAT-001.yaml) · [dossier](README.md) |
| Page | `DECISIONS.md` of the dossier, issue 0.1.0 of 2026-12-14 |
| What it holds | What the record does not (CM-004, rule 20): the acts of the authority on the research and on its evidence that are not rulings, the determinations of an agent, and the questions open for the authority. A ruling is cited here by its identifier and is stated only in the record |

**What is open today.** The [front page](README.md) says from the record whether the options may be scored and what waits for an act of the authority. This page says what the research in [`RESEARCH.md`](RESEARCH.md) puts before the author of the model request and before the authority. Nothing below ranks an option, chooses a way out or approves a criterion.

**Safety first.** The first open point is the frame and the sides of the only 3D model of record (section 5, points R1 and R2). Until it is settled no second station model should be assembled to `EWTW-533001-000`, and no drawing, load case or mass item should take a side from its files.

## 1. Rulings on the question

None. The [record](KNOT-EWTW-DAT-001.yaml) holds no ruling; the options A, B and C are `open`.

## 2. Proposals put to the authority

### 2.1 Seven mandatory criteria, in the record as `PROPOSED`

The record states each text and its source. Approving, changing or rejecting a criterion is an act of the authority. They do not separate the options: each of A, B and C can be carried out so as to meet all seven.

| Id | What it secures |
|---|---|
| `M1` | Every 3D model of record declares its frame, and the frame is right-handed |
| `M2` | A shared frame, placement or envelope value is stated in one controlled record, which a model names and does not restate |
| `M3` | Each station frame is related to the fuselage frame by a recorded rotation and translation, with a determinant of +1; units stated; a value not on record is named |
| `M4` | Before a second station model is assembled, a test on at least four control points that do not lie in one plane, with handedness, unit, side and height; a point carried there and back is not such a test |
| `M5` | Each shared plane is defined once, in an interface record, and both models are checked against it |
| `M6` | LH, RH and the origin and sense of the angle about the axis are defined once, by physical direction |
| `M7` | Each shared value carries its source, owner and status; a shared offset names its surface and its direction; a value that places a body of record is not marked as preview only |

With the seven in the record, `tools/knot_check.py` reports no rule failure. No option may be scored: rule 5 of CM-004 asks approved criteria and a maturity record, and the record has neither.

### 2.2 Five measures that would separate the options, named and not proposed

They are not in the record: the order of traded criteria and their margins belong to the authority (CM-004, rule 19).

- the number of places where one shared value is written;
- what has to exist before a second station model can be built, counted as artefacts and decisions that are not on record today;
- the models that have to be regenerated when the longitudinal origin is ruled or moved;
- the models that have to be regenerated when an envelope value changes, and by which mechanism they learn of it;
- whether the shared record is text under version control, readable by a script and by FreeCAD alike.

### 2.3 Two questions of form

- **North star.** Rule 19 lets no decision anchor be scored without a traded criterion that measures the environmental effect. The three options change how models are kept, not the aircraft: the research found no such measure that separates them, and proposes none rather than invent one. Three ways are open. A north-star criterion can be declared that by its own terms does not separate the options. The criteria can stay mandatory only, as those of `KNOT-EWTW-AUX-001` and `KNOT-EWTW-ICE-001` stand: the KNOT is then not scored, and a ruling can only exclude from scope or defer (rules 5 and 6). Or the kind of the KNOT can become `control-intent`, the kind of `KNOT-EWTW-CAD-001`, with which it is to be closed.
- **Maturity.** Rule 5 asks a maturity record before any scoring. No option names a technology element: the tools are those already in use. No maturity record and no level is proposed.

## 3. Acts of the authority, other than rulings

| Date | Act | What it does, and what it does not |
|---|---|---|
| 2026-12-13 | The start of unit `KNU-EWTW-DAT-001-01` | The record takes the date as `start_date` (section 4, D1) |
| 2026-12-13 | The authorisation of a trial: CadQuery 2.8.0 in an isolated environment, and `EWTW-533001-000` regenerated as an experiment according to way (b), outside the repository, the originals untouched | Section 2 of `RESEARCH.md` reports it. It authorises no file of record and no revision of the generator |
| 2026-12-13 and 2026-12-14 | The instruction to publish the research in this dossier, as one consolidated report with the files needed to reproduce it; the documents of its reviews stay outside the repository | The act named in the rows *Accepted* of `RESEARCH.md`. It approves no criterion, takes no way out of the mirror and answers none of the points of section 5; the pages become the authority's by the merge that carries them |

## 4. Determinations of an agent

CM-004 is on `main` at Issue 1, marked proposed. The determinations below apply its rules as the tools of the register do; each gives its rule, its inputs and its result, so that it can be repeated.

| # | Rule | Inputs | Result |
|---|---|---|---|
| D1 | Rule 3: a KNU in progress carries an evidence reference or a target end date | The first act of section 3; the two sections of `RESEARCH.md` | `KNU-EWTW-DAT-001-01` is `IN_PROGRESS` from 2026-12-13, with `RESEARCH.md` as its evidence reference |
| D2 | The exit of the unit, as the record states it: *Criteria declared in this record before the options are compared; ruling proposal with rationale* | Seven criteria in the record, all `PROPOSED`. No ruling proposal exists: the research rules of the register ask a report to recommend no option | The unit is not at its exit. It stays `IN_PROGRESS` and is not set to `PENDING_REVIEW` |
| D3 | Rule 5, as `tools/knot_check.py` applies it: no option is `retained` or `rejected` unless every criterion is `APPROVED` and a maturity record is approved or waived | `criteria`: seven, none approved. `maturity_required`: empty | No option changes state. The KNOT stays `OPEN` |
| D4 | Rule 11: a KNOT is filed by its scope | `taxonomy: ['053']`, unchanged | The dossier stays in `053_Fuselage/`. If the authority adds chapter `006` (point A7), the dossier moves whole to `000_General/` |

## 5. Open points for the programme and for the authority

### For the author of the model request, in the PBS

| # | Point | What the research gives |
|---|---|---|
| R1 | The frame of `EWTW-533001-000` and the side of its lateral features: way (a), way (b), way (c), or another | Statement 7 of section 1 of `RESEARCH.md` sets out the three. Section 2 measures one form of (b) on solids and lists what a release according to it would touch. Way (a) changes an item that section 7 of the request lists as design intent |
| R2 | The intent of the request, and its revision | The request of revision B describes a cutout on the lower right and a segment `-013` on the left. Both run records name a revision C, with its digest *unavailable*; the request on `main` is revision B, and its change record ends at B. The generator names a request file of revision C by default and records the digest as unavailable when it finds none, so the two entries may say no more than that. If a revision C exists outside the repository, its frame was not read |
| R3 | The sense of the angles of the request | The request gives its angles *from Z+* and leaves their sense to be read from the names of the side segments. Under way (b) that sense, toward port, carries the model |
| R4 | The standing of the envelope: context for the preview, or the reference geometry of the bodies that take their place and their shape from it; and an assertion that ties the ring to the envelope at the join plane | Statements 14 and 15 of section 1 |
| R5 | The base of a bracket: flat on the conical skin, where it touches along a line; a base that follows the skin; or a declared allowance | Statement 16 of section 1. The figure alone shows no interference |
| R6 | The unit of the preview: a scale of 0.001 at the root of its scene, or geometry exported in metres | The sub-section *The unit of the preview* of section 1 of `RESEARCH.md`, and its section *Reproduction*. A matter of `KNOT-EWTW-CAD-001` as much as of the request |

### For the authority

The column *A candidate answer* lists one answer that the research met for each question. It is listed and not recommended; the last column says what it meets in the register and decides nothing.

| # | Question | A candidate answer | Beside the record |
|---|---|---|---|
| A1 | Is the *fuselage frame* of options A to C the frame of the aircraft? | One aircraft reference; local frames allowed with proper rigid placements and declared units | No source read has two frames. Taken as the decision of the KNOT, the answer would choose among the options before a criterion is approved (rule 5). Taken as a working reference it has a precedent, ruling R2 of `KNOT-EWTW-CRZ-001` |
| A2 | The axes of that frame, by physical direction, right-handed | X aft, Y starboard, Z up | The triple is right-handed. It is the convention of the three public tools read, and the one in which the numbers of the file of record stand as they are |
| A3 | The origin along X | The join plane stays local; `FS_JP` symbolic until controlled | Consistent with criteria `M2` and `M7` |
| A4 | The vertical origin | The axis of the envelope stays local; `WL_AXIS` symbolic; the relation to the weight and balance datum and to any index point recorded | FAA-H-8083-1B defines the index point apart from the datum, on its page 9-8 |
| A5 | The meaning of LH and RH, and the origin and sense of the angle about the axis | Sides as seen facing forward; the physical intent of the request kept if its author confirms it; one conversion for every angle | This is the form of way (b) that the trial ran. It depends on the author's confirmation, which no record holds |
| A6 | The criteria, the traded ones and their order, the north star and the maturity record, or the kind of the KNOT | Criteria recorded as proposed; the decision anchor kept open | Done for the seven mandatory criteria. The rest is section 2.2 and 2.3 |
| A7 | Whether the `taxonomy` of the KNOT names chapter `006`, and who owns the frame and the table of planes | `STK_SE` stays; `053` kept; if the reference becomes the aircraft's, add `006` | Rule 11 then files the dossier in `000_General/`. The titles of the groups of chapter `006` change in pull request 17 of S-ATLAS, which is not merged |
| A8 | Whether the axes, the sides and the vertical origin are settled before the drawings of `KNOT-EWTW-WVP-001` and of `KNU-EWTW-MLG-001-04` | Concept sketches in the common convention, with symbolic references and labelled as conceptual; no installation coordinates yet | Depends on A2. The research on the wing position carries that convention as a candidate |
| A9 | The option set: the three options vary two things at once, and one combination is not among them | Two questions in the KNOT, frame and envelope authority; add the combination of local frames with a master surface | A fourth option is an edit of the record, by the authority |
| A10 | Whether the assembly of a second station model waits until the frame and the side of the first are settled | The CAD decision before a second station is authored, this decision before it is assembled | Consistent with the two due dates on record |
| A11 | The order of the checks of unit `-03`: a check before assembly, against references that are independent of the model, and the verification of two models afterwards | A decision of the authority gives their order | Unit `-03` exits when its check runs on `EWTW-533001-000` placed with a second station model, and the KNOT is due before a second station model is assembled. Rule 4 rules a KNOT on the evidence of its KNUs and does not say on all of them |

### For the programme

1. **Checks not made.** The side of each labelled body in a preview, measured in world coordinates; a comparison of each mesh of a preview with the solid of the same name; a physical length in the STEP file, set against a declared one; a feature off the centre line of the valve patch, as a test of side that does not need the solids of record. `RESEARCH.md` says what the five files of `evidence/` do check.
2. **A second kernel.** Every comparison of solids rests on Open CASCADE.
3. **Sources still to read.** The airframe handbook `FAA-H-8083-31B`, whose address failed; the last pair of station numbers of the 737 on a clean copy; the thesis behind the paper on master geometry, and one account of a master geometry from an aircraft manufacturer; the FreeCAD wiki itself; a primary source for stations whose identifiers are not coordinates. ISO 10303-42, ISO 1151-6 and ISO 16792 are sold: whether the programme needs their text is the authority's.
4. **Ways not run.** Way (c), and the form of way (b) in which every angle becomes 360° − φ.
5. **Units `-02` and `-03`** have not started.

### Seen on the way, for `KNOT-EWTW-CAD-001`

Outside the brief of this KNOT; each is one line for the owner of that one.

- The glTF preview of record holds millimetres where its format means metres: a viewer that follows the specification reads it a thousand times too large (point R6).
- `Prompts/Run-record.yaml` and `Prompts/run-record.yaml` differ only by the case of one letter: a checkout on a file system that ignores case cannot hold both.
- The run record of 2026-11-14 names the preview as `CAD/preview/…`; the folder on `main` is `CAD/Preview/`.
- The digest of the generator in the run record of 2026-11-14 is that of the file on `main` with its line ends as CR LF and its last line not ended. The record names the generator `EWTW-533001-000_concept.py.PY`; the file on `main` is `EWTW-533001-000_concept.py`.
- The run record of 2026-09-06 gives the path of the generator with a folder of the machine that ran it.
- No regeneration made so far has met the digest of the STEP file of record. The digests of record stay, for provenance. *Reading:* as things stand, a check of the model against its source cannot rest on a digest of the STEP file.
