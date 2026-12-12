# AMPEL360-KNOT-CM-004 — Knowledge Threads and Knowledge Units

**Issue 1** · Owner: `STK_CM` (proposed) · Authority: AM.PEL · Status: **PROPOSED**
**Approval act:** not yet recorded. On approval, this line names the act: commit or merge, date, authority.

---

## 1. Purpose and scope

This convention governs how the eWTW model records what it must decide or satisfy, and the work that produces the knowledge to do it. It applies to the eWTW [KNOT register](README.md) and, by adoption, to sibling models: the MRTT-Q300 manages its uncertainty with the same method.

## 2. Definitions

**KNOT** — a governing traceability node representing an obligation, a control intent, a decision anchor or an authoritative lifecycle constraint. A KNOT states the problem; it does not solve it. The acronym stands for **KNOwledge Thread**, as the authority fixed it on 2026-11-16; the expansions considered before are withdrawn. Folder and file names that read *Knowledge Node* predate it.

**KNU** — Knowledge Unit: a traceable implementation unit linked to a KNOT. It is the action that produces knowledge toward the KNOT's resolution — research, analysis, test or any other activity — together with what that action delivers. Its class names the delivery: a work item, a controlled artefact, a requirement set, an analysis package, a verification object, an evidence record, or another executable lifecycle unit.

Both definitions come from [AEROSPACEMODEL] (`00_META/glossary/terms.md`, `00_META/schemas/`), restated by the authority on 2026-11-08.

**Class D evidence** identifies an assumption, forecast or numerical estimate controlled by assumptions still awaiting validation for the stated application. Record the conditions, input provenance, uncertainty or missing bounds, and the observation that could validate the value. A replay establishes the calculation at those inputs. Use the result for screening and sensitivity until evidence supports its use for sizing or allocation. This qualifier describes a claim independently of its KNU deliverable type, review state and technology readiness level.

**Research inputs (RIN)** are the admissible source files deposited for a KNOT research record. The eWTW EBS indexes the bundle as `RIN-EWTW-<topic>-<number>`. Its manifest identifies the version or issue when known, provenance, SHA-256 of each deposited file, and any omissions and reasons. Acceptance of a claim and independence of readings are recorded in the assessment.

## 3. Kinds of KNOT

| Kind | Meaning |
|---|---|
| `decision-anchor` | A choice the model must make: a configuration decision, or an ownership or taxonomy ruling |
| `obligation` | Something the model must satisfy, from a regulation, a requirement or a governance rule |
| `control-intent` | A constraint the authority imposes on design or process |
| `lifecycle-constraint` | An authoritative constraint from the lifecycle registry |

## 4. Identifiers

```text
KNOT-<MIC>-<TOPIC>-<NNN>           KNOT-EWTW-NRG-001
KNU-<MIC>-<TOPIC>-<NNN>-<NN>       KNU-EWTW-NRG-001-03
```

A KNU identifier is the identifier of its parent KNOT, prefixed `KNU`, with a two-digit sequence. A KNU has one parent and may serve other KNOTs (`serves`). Identifiers are never reused; a cancelled KNU keeps its number.

Identifiers carry no classification. The S-ATLAS addresses a KNOT applies to are in its `taxonomy` field: the identity stays sovereign and the classification is a reference, as for PBS codes ([`AMPEL360-PBS-PN-CM-001`][CM-001] §3.1, [`AMPEL360-SBS-ID-CM-002`][CM-002]). Classifications change; identifiers do not. A KNOT whose purpose is to decide where a scope lives leaves the field empty until it is ruled.

In AEROSPACEMODEL both identifiers carry an `LC01`–`LC14` code. The Q+ATLANTIDE lifecycle registry excludes that axis, so here the phase is a field (`lifecycle_phase`, LC letters) and not part of the identifier.

## 5. Records

One YAML file per KNOT, named by its identifier, holds the KNOT and its KNUs. The record sits in the dossier of its KNOT, a folder named by the same identifier (rule 20), and dossiers are filed in folders by scope (rule 11). Field names follow the AEROSPACEMODEL schemas where they apply.

| Record | Fields |
|---|---|
| KNOT | `knot_id`, `title`, `kind`, `taxonomy`, `raised_at`, `question`, `context`, `effectivity`, `obligation_source`, `lifecycle_phase`, `due`, `owner`, `status`, `resolution`, `created_date`, `depends_on`, `closed_with`, `unblocks`, `affects`, `options`, `criteria`, `maturity_required` (every decision anchor), `assumptions`, `couplings`, `rulings`, `reopen_if`, `knus`, `action_plan` (optional) |
| KNU | `knu_id`, `title`, `knu_class`, `description`, `research_brief`, `serves`, `outputs`, `exit`, `owner`, `lifecycle_phase`, `progress`, `created_date`, `start_date`, `end_date`, `evidence_refs`, `condition` (optional) |
| Option | `id`, `text`, `state`, `pbs_footprint` and `by` where applicable |
| Criterion | `id`, `text`, `class`, `source`, `weight`, `threshold`, `state` |
| Maturity | `id`, `element`, `taxonomy`, `options`, `decision`, `required`, `evidence`, `level`, `source`, `state` |
| Reopen condition | `condition`, `reopens`, `by` |
| Ruling | `id`, `date`, `authority`, `statement`, `effect`, `rationale`, `rationale_recorded`, `evidence`, `waiver`, `state`, `record`, `effectivity`, `effects`, `embodied_in` |

**Vocabularies**

| Field | Values |
|---|---|
| `status` (the record) | `DRAFT` · `REVIEW` · `APPROVED` · `SUPERSEDED` · `OBSOLETE` |
| `resolution` (KNOT) | `OPEN` · `RULED` · `DEFERRED` |
| `progress` (KNU) | `NOT_STARTED` · `IN_PROGRESS` · `PENDING_REVIEW` · `DONE` · `CANCELLED` |
| `knu_class` | `WORK_ITEM` · `CONTROLLED_ARTEFACT` · `REQUIREMENT_SET` · `ANALYSIS_PACKAGE` · `VERIFICATION_OBJECT` · `EVIDENCE_RECORD` · `OTHER` |
| option `state` | `open` · `retained` · `rejected` · `excluded` |
| ruling `state` | `PROVISIONAL` · `COMPLETE` |
| criterion `class` | `mandatory` · `tradable` |
| criterion `state` | `PROPOSED` · `APPROVED` |
| maturity `state` | `PROPOSED` · `APPROVED` |

An option is `retained` or `rejected` by scoring it against the declared criteria; it is `excluded` when a ruling removes it from the scope without scoring. A `mandatory` criterion is not traded: an option that fails it is rejected. A `tradable` criterion carries the `weight` and the `threshold` that the authority sets. Where the criteria of a KNOT are applied in order (rule 19), a tradable criterion carries a `precedence`, from 1, in place of a weight; its `threshold` is then the margin, a share of the best value, within which two options are not separated by it; and the one that measures the environmental effect is marked `north_star`. A criterion is declared when the authority has made it `APPROVED`. While any criterion of a decision anchor is `PROPOSED`, rule 5 applies as if none were declared. `raised_at` is the S-ATLAS chapter of the node that recorded the KNOT, or null.

A maturity record declares, for one critical technology element or one integration, the technology readiness level that a decision requires (`QPLUS-LC-DECISION-MATURITY-001`). `element` names it, `taxonomy` is its S-ATLAS address, and `options` lists the options of the KNOT that depend on it. `decision` names the decision the threshold applies to, and `required` is the level, from 1 to 9, on the Q+ATLANTIDE-TRL scale of the taxonomy (`TRL-controlled-vocabulary.yaml`). `evidence` states what the records show today, with its reference. `level` is the level that this evidence supports under the evidence requirements of that scale, or null where no record supports one; it is provisional and never authorises (`QATL-TRL-EVIDENCE-001`). `source` says where the threshold comes from. An option that depends on an element below `required` is retained only with an approved maturation cycle and its fallback, or with the waiver of rule 5. While any maturity record of a decision anchor is `PROPOSED`, rule 5 applies as if none were declared.

`progress` takes the place of the AEROSPACEMODEL `compliance_status`: Q+ATLANTIDE records carry no conformity claims. The AEROSPACEMODEL classes map as follows: `ARTEFACT` and `PROCEDURE` → `CONTROLLED_ARTEFACT`; `RECORD` and `REPORT` → `EVIDENCE_RECORD`; `VALIDATION_OBJECT` → `VERIFICATION_OBJECT`.

**References** are typed, as in [`AMPEL360-SBS-ID-CM-002`][CM-002]: `{view, ref}`, where `view` is an SBS view (`PBS`, `FBS`, `WBS`, `CBS`, `RBS`, `LBS`, `EBS`, `IBS`, `ReqBS`, `TPMS`, `TPuBS`) or `model`, `baseline`, `finding`, `registry`, `taxonomy`. A null `ref` marks an output still to be created: no identifier is invented ahead of its view. `taxonomy` holds S-ATLAS addresses, quoted — chapters such as `'024'` or finer nodes such as `'021-510'`. S-ATLAS is the reference taxonomy, not ATA chapter numbers.

## 6. Rules

1. Every KNOT names at least one obligation source.
2. Every KNU belongs to one parent KNOT through its identifier, and names at least one output and an exit criterion.
3. A KNU in progress carries an evidence reference or a target end date.
4. A KNOT is ruled by its authority on the evidence of its KNUs. A ruling states date, authority, statement, effect, rationale and evidence. A ruling that lacks rationale or evidence is `PROVISIONAL`: it directs the work, but it is not an auditable basis, and no KNOT is `RULED` and no option scored while one of its rulings is provisional. Options not retained stay in the record, with the reason (`QPLUS-LC-MEMORY-001`). A ruling may retain more than one option where it allocates each to a set of functions or of surfaces; it then carries a matrix that links each function or surface to its option, its evidence and its effect on the PBS.
5. A decision anchor declares its criteria and the maturity it requires before any option is scored (`QPLUS-LC-DECISION-MATURITY-001`): while `criteria` or `maturity_required` is empty, no option becomes `retained` or `rejected` and the KNOT is not `RULED`. An exclusion from scope is not a scoring, but its ruling still owes rationale and evidence (rule 4). A ruling below that maturity carries the waiver of the accountable decision authority — deficit, rationale, invalidating condition, risk record, effectivity and duration. An assumption documents a deficit; it never waives one. A threshold that implements a regulatory requirement is never waived.
6. A ruling may narrow the option set without closing the KNOT; the KNOT stays `OPEN`. A ruling may also defer the choice that remains to another KNOT that holds the same choice: the KNOT becomes `DEFERRED`, names that KNOT in `closed_with`, and is ruled by the act that rules it. A deferral scores nothing, so rule 5 is untouched. It may authorise the effects that the remaining options share.
7. A recorded ruling is never rewritten. Missing rationale and evidence may be completed once, by the authority, with the date in `rationale_recorded`; the ruling then becomes `COMPLETE`. Reopen conditions are not ruling fields: they are recorded in the KNOT's `reopen_if`. Append embodiment references under rule 16 when the baseline is ratified. A later ruling supersedes an earlier one and both stay in the record.
8. A ruled KNOT reopens when one of its `reopen_if` conditions is met.
9. The research agenda is a view — the KNUs neither `DONE` nor `CANCELLED`, across all records. It is generated from the records, not kept by hand.
10. No record carries a conformity claim.
11. Records are filed by scope. A KNOT whose `taxonomy` names one S-ATLAS chapter is filed in that chapter's folder, `<CCC>_<Title>/`. A KNOT with an empty `taxonomy` and a `raised_at` chapter is filed under that chapter until it is ruled. Every other KNOT — one that spans several chapters, or belongs to none — is filed in `000_General/`, the folder of S-ATLAS chapter `000` *General*. The folder is a filing place, not identity: a record moves when its scope changes, and its identifier stays. Within the folder of its scope a KNOT has its dossier, `<knot_id>/`, and the record is `<knot_id>/<knot_id>.yaml`; when the scope changes the dossier moves whole (rule 20).
12. The register verification script, `tools/knot_check.py`, checks rules 1–6, 10, 11, 18 and 19, the place of each record in its dossier (rule 20) and the required field shapes and references for rules 14–17; `tools/knot_check_test.py` tests it. `tools/knot_dossier.py` writes the generated pages of the dossiers, fails when a section of `RESEARCH.md` written by hand lacks its form (rule 20) and, with `--check`, when a generated page is missing or differs from its record; `tools/knot_dossier_test.py` tests it. A passing check of both is required for merging a record.
13. A KNOT states its `context` in plain words, and a KNU that needs outside research states its questions in `research_brief`. With the model context of the register, written once, they form a self-contained research prompt. They state only what the model has declared and name no option as preferred.

14. The KNOT declares its effectivity. Each ruling records the effectivity of its own act, including the input baseline where one exists.
15. Each option records the product elements it would affect and their S-ATLAS addresses where known. Its trade study uses consistent part, interface, modularity, maintenance and applicable commonality criteria.
16. A complete ruling records its authorised effects by SBS view. The first ratified baseline that incorporates the effects in each applicable scope is recorded in `embodied_in` when the release act is available.
17. An `affects` reference with `relation: gates` identifies an existing PBS node and the allocation awaiting the decision. The register generates the view of these allocations from active, unresolved records.
18. Each product element in the footprints has a `key`, and one owning KNOT: the only KNOT whose options `create` it. Another KNOT that acts on the same element uses `update`, `populate`, `retire` or `remap`, names the owner in `owner`, and files the element under the owner's S-ATLAS address. Alternative options of one KNOT may create the same element. A turbogenerator in the propulsion or main generation chain is filed under S-ATLAS `068`; `049` applies only to an auxiliary unit detached from the propulsion architecture (architecture authority, 2026-11-12).
19. The north star. The programme builds a more ecological alternative, and each decision anchor says how it measures that. Among the options that meet every mandatory criterion and the required maturity, the tradable criterion that measures the environmental effect comes first: it is marked `north_star` and has `precedence` 1. The other tradable criteria follow in their order of precedence, and each decides only between options that the earlier ones do not separate by more than their margin. A KNOT whose criteria are in order carries no weights. Safety, the certification basis, the requirement mission and the required maturity are never traded against the north star: they are mandatory criteria and maturity records. Where the environmental measure improves without limit as the service gets worse, the KNOT declares a floor of service as a mandatory criterion. Where the measure does not separate the options, the criteria that follow decide. No decision anchor is scored without a north-star criterion.
20. The dossier. Each KNOT has a dossier: a folder named by its identifier, in the folder of its scope (rule 11), that holds the record and the pages a reader needs to follow it. The record stays the only source of the state of the KNOT. `README.md` and `SBS-EFFECTS.md` are generated from the record (rule 12) and are not edited: the first shows the record as a page, the second the footprints, gates, authorised effects and embodiment of rules 15 to 17. After the question, the first says where the decision stands: whether the options may be scored (rule 5) and, apart from that, the maturity on record against the thresholds, since an approved threshold is not a level reached. `RESEARCH.md` and `DECISIONS.md` are written. `RESEARCH.md` holds the research accepted for the KNOT, one dated section for each round; a section is not rewritten, and a correction is a later section that names what it supersedes (`QPLUS-LC-MEMORY-001`). A section written for a new round is headed `## <number>. <date> — <title>`, names in a table the units it serves (`Units`) and the act by which it was accepted (`Accepted`), and opens with what was learned (`### What we learned`); the sections that the first issue of a page carries from records filed before the dossier keep the form of those records. `DECISIONS.md` holds what the record does not: the acts of the authority on the research and on its evidence that are not rulings, the determinations of an agent, and the questions open for the authority; a ruling is cited there by its identifier and stated only in the record. An agent may determine what an approved rule or an approved criterion gives on recorded inputs, and records the rule, the inputs and the result so that the determination can be repeated. It does not approve a criterion, a threshold or a margin, change the state of an option, grant a waiver or admit a document into the evidence: those are acts of the authority. A page of the dossier, like a record, becomes the authority's by the merge that carries it. Evidence that a KNOT produces after its dossier is opened is filed in `evidence/` of the dossier; evidence filed before stays where it is, and the dossier cites it. A file under a folder named `evidence` is an attachment whatever its name: a copy of a record deposited there is not a record of the register, and no tool reads it as one. The lifecycle phase is a field (§4), not a place: the dossier does not move with the phase, and a view by phase is generated from the records.

**Actions in the dossier (rule 20).** The generator writes `ACTIONS.md` when the record has a research launch to plan or an explicit sequence in `action_plan`. For each KNU in an `OPEN` KNOT with a research question, `NOT_STARTED` progress, no start or end date and no evidence references, the first instruction is to launch that unit's research. Show its owner, first question and expected result. If the KNU has a `condition`, show what must happen first. A KNOT can have evidence from an earlier round and still need to launch a different unit. Record the actual start in the KNU when it happens.

The optional plan names each step's `id`, `purpose`, earlier steps in `after`, the condition in `when`, the `action` and the `deliverable`. A step takes its owner and unit progress from its `knu`, or names a responsible role in `owner`. Use `decision-input` for evidence or criteria, `parallel-work` for independent work, `authority-decision` for the hand-off and `implementation` for acting on a ruling. Work within the same decision can use an existing or additional KNU. A separate decision can refer to an existing KNOT or propose a new one. Rule 4 governs the ruling and rule 16 governs authorised SBS effects and their embodiment.

## 7. Lifecycle and memory

Configuration decisions are `LC-B` deliverables (registry §3): a KNOT is worked during `LC-A`, under recorded assumptions. KNUs that develop articles run as scoped maturation cycles (`QPLUS-LC-MATCYCLE-001`), and their exit decisions are recorded in the KNU. Ratified baselines say what the aircraft is in each age (`QPLUS-LC-AGE-001`); the KNOT records say why, and the options not retained keep the memory of what it did not become.

## 8. Effectivity and product definition

**Effectivity.** Each entry is `{model, variants, from_baseline}`. Use the controlled model identifier and the applicable variant IDs. An empty variant list denotes the named model scope covered by the record. Use `from_baseline: null` for a scope in initial definition. When the decision acts on a released configuration, pin the applicable input baseline. A ruling's effectivity is the scope of that act at the time of the decision. Cross-model dependencies remain in `couplings` until the applicable authority determines scope for each model.

**Candidate product structure.** In `pbs_footprint`, record `{action, taxonomy, element, key}` for each identified physical change, with `owner` and `note` where they apply. `taxonomy` is a quoted S-ATLAS address and `element` describes the candidate part or installation. Use `[]` while the footprint is still to be determined. The trade can use common product elements and neutral provisions in the PBS and compare the option-specific elements through their footprints. Reconcile overlapping footprints so a shared element is allocated and counted once. Count parts and interfaces on a common basis. Evaluate replacement boundaries, access, and commonality against the documented configuration and effectivity of the other model. Apply mandatory requirements and maturity criteria before scoring the remaining options.

**Authorised changes.** Each `effects` item is `{view, action, ref, description}`. The actions for effects and footprints are `create`, `update`, `populate`, `retire` and `remap`. Allocate the selected requirements in ReqBS and trace the resulting product and interface changes in PBS and IBS. An effect references the affected object in its view. A `create` can carry `ref: null` pending allocation by that view. Record the implemented object's reference in the implementation evidence and link it back to the KNOT and ruling ID. PBS implementation is an author act, including when an authorised author applies a completion engine. A `PROVISIONAL` ruling carries empty `effects` and `embodied_in` lists.

**Embodiment.** Each `embodied_in` entry is a typed baseline reference `{view: baseline, ref}`. Add it for the first ratified baseline that verifies the resulting configuration in its applicable scope. Use a separate entry for each scope whose first embodiment occurs in a different baseline. Preserve earlier references when adding one. The release act and its evidence remain governed by [QPLUS-LC-RATIFY-001 and QPLUS-LC-AGE-001][LCM].

**Pending PBS allocation.** A gate is a typed `affects` entry `{view: PBS, ref, relation: gates, note}`. Use the existing canonical PBS identifier and state the pending allocation in `note`. The view includes active KNOTs with `OPEN` or `DEFERRED` resolution. The note identifies the portion of the node to which the gate applies.

## Change record

| Issue | Content |
|---|---|
| 1 | Definitions from AEROSPACEMODEL as restated on 2026-11-08; kinds; identifier grammar without `LC01`–`LC14` and without classification, S-ATLAS addresses in the `taxonomy` field; record fields and vocabularies; provisional rulings; scoring gate; filing by scope; research briefs, effectivity, product footprints, ruling effects and embodiment, and PBS gates. Rules 1–18. The fields `effectivity`, `effects` and `embodied_in` were added to the recorded ruling R1 of `KNOT-EWTW-NRG-001` with empty values when they were introduced: a schema migration of a provisional ruling while this issue is proposed, not a rewriting under rule 7 |
| 1, revision of 2026-11-13 | The criterion record with its two classes and its two states; a criterion that is only proposed does not open the gate of rule 5 |
| 1, revision of 2026-11-14 | The maturity record: the level a decision requires of each critical element on the Q+ATLANTIDE-TRL scale, the evidence on record and the level it supports; a maturity record that is only proposed does not open the gate of rule 5. The reopen condition names what it reopens and the ruling that set it |
| 1, second revision of 2026-11-14 | Rule 6: a ruling may defer the choice that remains to another KNOT that holds the same choice. The KNOT is `DEFERRED`, names the other in `closed_with`, and is ruled with it. Found when rulings R1 and R2 of `KNOT-EWTW-NRG-001` left three KNOTs with one open choice. `tools/knot_check.py` 0.1.5 checks it, and prints the obligations with no chapter |
| 1, revision of 2026-11-16 | Rule 19, the north star: by decision of the authority the more ecological option prevails over time and cost among the options that meet what is never traded. The criterion record gains `precedence` and `north_star`, and the `threshold` of an ordered criterion is its margin. A floor of service is a mandatory criterion. `tools/knot_check.py` 0.1.6 checks the order, and that no decision anchor is scored without a north-star criterion |
| 1, revision of 2026-11-30 | Rule 4: a ruling may retain more than one option, each allocated to a set of functions or of surfaces, with a matrix of function, option, evidence and effect on the PBS (decision of the authority) |
| 1, second revision of 2026-11-30 | Define Class D for research claims and the eWTW RIN prefix for deposited inputs |
| 1, second revision of 2026-11-16 | The acronym is fixed by the authority: KNOT stands for Knowledge Thread. No rule changes. Folder and file names keep the earlier words |
| 1, revision of 2026-12-12 | Rule 20, the dossier, on the structure the authority approved on 2026-12-12: each KNOT has a folder named by its identifier that holds the record, two generated pages and two written ones. Filing by scope applies to the dossier (rule 11), and the phase stays a field. The limit between a determination of an agent and an act of the authority. Evidence produced after a dossier is opened is filed in it; evidence filed before is not moved; what is under an `evidence` folder is an attachment and never a record. The form of a research section written for a new round. `tools/knot_check.py` 0.1.7 checks the place of the record; `tools/knot_dossier.py` 0.1.0 writes and checks the generated pages and reads that form; `tools/relations_project.py` 0.4.1 says in one place what a record file is, and the analysis tools ask it |
| 1, proposed supplement of 2026-12-12 | Rule 20 adds the research launch action and the MLG pilot for an explicit sequence of steps. |

[AEROSPACEMODEL]: https://github.com/AmedeoPelliccia/AEROSPACEMODEL
[CM-001]: ../01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/AMPEL360-PBS-PN-CM-001_Assembly-Station-and-Part-Number-Breakdown.md
[CM-002]: ../01-02-01-01-01-01_SBS_System-Breakdown-Structure/AMPEL360-SBS-ID-CM-002_Cross-Structure-Identification.md
[LCM]: ../../../../../../02_LIFECYCLE_MODEL/README.md
