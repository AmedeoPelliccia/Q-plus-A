# `KNOT-EWTW-WVP-001` — decisions

| | |
|---|---|
| KNOT | `KNOT-EWTW-WVP-001` Vertical position of the wing · [record](KNOT-EWTW-WVP-001.yaml) · [dossier](README.md) |
| Page | `DECISIONS.md` of the dossier, issue 0.1.0 of 2026-12-14 |
| What it holds | What the record does not (CM-004, rule 20): the acts of the authority on the research that are not rulings, the determinations of an agent, and the questions open for the authority. A ruling is cited here by its identifier and is stated only in the record |

**What is open today.** The [front page](README.md) says from the record whether the options may be scored and what waits for an act of the authority. This page says what the research in [`RESEARCH.md`](RESEARCH.md) puts before the authority. Nothing below prefers a wing position or approves a criterion.

**Safety first.** Two pairs of Type I exits rate 90 seats for the aeroplane, 10 short of the 100 seats of the eWTW (statement 15 of `RESEARCH.md`). The screens of section 2.2 come before any preference between the two options: among the options that meet what is never traded the more ecological one prevails, so what is never traded comes first.

## 1. Rulings on the question

None. The [record](KNOT-EWTW-WVP-001.yaml) holds no ruling; the options A and B are `open`.

## 2. Proposals put to the authority

### 2.1 Six proposals of method

None is a finding of a source. Each stands or falls by a decision.

| # | Proposal | Beside the record |
|---|---|---|
| P1 | Compare common geometry first, and allow a second pass in which each scheme is sized again | The record of `KNU-EWTW-MLG-001-04` asks one scheme on a common datum and common envelopes; it does not speak of passes |
| P2 | Report the two differences in height, on a gear carried by the wing and on a gear carried by the body, and their interaction; never the diagonal alone | Consistent with the coupling on record, which draws the two choices in the same schemes. Of the two published comparisons one is a diagonal; for the other, the passages read do not say what carries the gear (statement 9 of `RESEARCH.md`) |
| P3 | Report apart the fuel of the scoring mission, the closure of the requirement mission and the sensitivity mission | The record of `KNU-EWTW-MLG-001-05` asks the fuel loaded on the scoring mission |
| P4 | A convention for counting installed instances, distinct designs and interfaces | No record holds one |
| P5 | A candidate frame for the drawings: X aft, Y starboard, Z up. Until `KNOT-EWTW-DAT-001` rules, the drawings stay in a conceptual frame that is labelled as such, and no second model of record is placed | An open question of `KNOT-EWTW-DAT-001`, whose research found the one frame on record to be left-handed. The triple proposed is right-handed |
| P6 | The paragraphs of the certification specification as candidate mandatory screens | For `KNU-EWTW-WVP-001-02`; section 2.2 |

### 2.2 Candidate mandatory screens

They are not criteria and are not in the record: `KNU-EWTW-WVP-001-02` writes the criteria, and the authority approves them. The research gives that unit the paragraphs that a comparison of the two wings has to draw, each with what it asks (statements 14 to 16 of `RESEARCH.md`): emergency landing and the retention of fuel, CS 25.561, 25.721 and 25.963; the fairing below a tank and the packs in it, in the acceptable means to CS 25.981; landing on water and flotation, CS 25.801 and 25.563; the exits and the escape, CS 25.803, 25.807, 25.809 and 25.810; the clearance of a propeller and the failure of a blade, CS 25.925 and 25.905. The basis of certification of the eWTW is a matter of `KNOT-EWTW-CRT-001`; this page declares none.

## 3. Acts of the authority, other than rulings

| Date | Act | What it does, and what it does not |
|---|---|---|
| 2026-12-11 | The decision to open a KNOT for the height of the wing, on the research of `KNOT-EWTW-MLG-001` | On record, in the field `obligation_source` |
| 2026-12-12 | The scope of the first study: a low wing against a high wing; a mid wing is outside that study, and no ruling excludes it | On record, in the context of the KNOT. The coupling to `KNOT-EWTW-MLG-001` says that the two choices are drawn in the same schemes, `KNU-EWTW-MLG-001-04`, and that neither is scored without the other |
| 2026-12-13 | The authority has the brief of unit `-01` run, and its result reviewed, outside the repository | The unit is in progress from that day (section 4, D1) |
| 2026-12-13 and 2026-12-14 | The instruction to publish the research in this dossier, as one consolidated report with its sources; the documents of its reviews stay outside the repository | The act named in the row *Accepted* of `RESEARCH.md`. It approves no screen and prefers no option; the page becomes the authority's by the merge that carries it |

## 4. Determinations of an agent

CM-004 is on `main` at Issue 1, marked proposed. The determinations below apply its rules as the tools of the register do; each gives its rule, its inputs and its result, so that it can be repeated.

| # | Rule | Inputs | Result |
|---|---|---|---|
| D1 | Rule 3: a KNU in progress carries an evidence reference or a target end date | The third act of section 3; the section of `RESEARCH.md` | `KNU-EWTW-WVP-001-01` is `IN_PROGRESS` from 2026-12-13, with `RESEARCH.md` as its evidence reference |
| D2 | The exit of the unit, as the record states it: *High and low wings of the class and the published trades between them, each statement with its source and with whether it was measured or calculated* | Answers 1, 3 and 4 are partial (statements 3, 12 and 16); eight masses of one study are not confirmed (*Not carried, and why* in `RESEARCH.md`) | The unit is not at its exit. It stays `IN_PROGRESS` and is not set to `PENDING_REVIEW` |
| D3 | Rule 5, as `tools/knot_check.py` applies it: no option is `retained` or `rejected` unless every criterion is `APPROVED` and a maturity record is approved or waived | `criteria`: empty. `maturity_required`: empty | No option changes state. The KNOT stays `OPEN` |

## 5. Open points for the programme and for the authority

### For the authority

1. **A sample or a census.** Question 1 is answered with six types. Data sheets state seats for every type of the class, so a census by type is feasible. Whether the unit asks one is a decision on its scope.
2. **The six proposals of section 2.1.**
3. **The edition of the specification.** The register reads CS-25 at Amendment 28; the paragraphs were read at Amendment 25 and in the online publication of January 2023, with the later change information, and no difference was found (statement 13 of `RESEARCH.md`). Whether the unit reads the consolidated file of Amendment 28 before its statements are used is the authority's.
4. **Three observations for the register, outside the brief.** The fuel-location record of the register cites a specification sheet of the Dash 8-400 of July 2026 with no note under the ruling of 2026-11-30, and this research excluded the January 2025 edition of that sheet for its notice; neither edition was read again. The record of `KNOT-EWTW-MLG-001` and the record of the certification basis give two dates for Amendment 28, 15 and 19 December 2023, which may be the decision and the publication. And the acceptable means to CS 25.801 and the investigation of the landing on the Hudson assume different things about the fuselage.

### For the programme

1. **The plots of the thesis.** Its printed pages 105 and 111: eight masses and one conclusion wait for a reader of the plotted labels (*Not carried, and why* in `RESEARCH.md`).
2. **Paragraphs not read.** CS 25.863, 25.811, 25.812(g) and (h), 25.994 and 25.901(a) and (b); AMC 20-128A; the consolidated file of Amendment 28.
3. **The partial answers.** Question 1: reasons of a manufacturer for a low wing. Question 3: what a wing box takes from a cabin or from a hold, with a figure. Question 4: how each text bears differently on the two wings, with a source; an occurrence on water of a high-wing type of the class.
4. **Four leads, found and not read**, with their references under *Limits* in `RESEARCH.md`. None is evidence until read.
5. **The four schemes.** `KNU-EWTW-MLG-001-04` and `KNU-EWTW-MLG-001-05` have not started. One published study holds two of the four cells, on one diagonal; the cells of the other cannot be placed.
6. **Unit `-02`** has not started.
