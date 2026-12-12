# `KNOT-EWTW-ICE-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-ICE-001` Ice protection without bleed air · [record](KNOT-EWTW-ICE-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-12 |
| Kept | Written (CM-004, rule 20). A new round of research adds a dated section. A section is not rewritten: a correction is a later section that names what it supersedes |
| This issue | The first. It registers the one record of research that the register held for this KNOT when its dossier was opened. Assembled by `restructure_knot_dossiers.py` 1.1.0; no statement about the aircraft or about a source is new |
| Accepted by | Each record says in its own header who produced it, who reviewed it and what was accepted. This page adds no acceptance of its own |
| Not done in this issue | No account across the records is written: what was learned is carried record by record, in the words of each. An account of what was learned is a later section, written and accepted as rule 20 says |

**How to read.** One section for each record, oldest first. Between two marks the lines are those of the record: its header, its paragraph on safety where it has one, what it says follows for the eWTW, and its open points. Two things only are changed: the target of a relative link, so that it opens from this folder, and the level of a sub-heading. The record prevails over this page. A later act can supersede what a record derived: each section names the rulings of this KNOT dated on or after the day of its record.

**Safety first.** Nothing on this page ranks an option or sizes a system. Where a record has a paragraph on safety, it is carried first in its section, before what follows for the eWTW.

## 1. 2026-11-27 — Research record — ice protection without bleed air

| | |
|---|---|
| Record | [`KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md`](../evidence/KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md) |
| sha256 of the record | `08d18eb2aef7a1f96b1d3cadf60eeb65421f4f7cd7ac6892b7398299c3924186` |
| Its sections | Accepted content · Status proposed · What follows for the eWTW · Not accepted · Open · Energy comparison, 2026-11-30 |
| Rulings of this KNOT on or after its day | none |

### Header of the record

<!-- carried from 000_General/evidence/KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md, lines 3 to 11: header -->
| | |
|---|---|
| KNOT | `KNOT-EWTW-ICE-001` Ice protection without bleed air |
| Serves | `KNU-EWTW-ICE-001-01`. It gives `-02` its inputs and no load of the eWTW, and `-03` eleven criteria that are not traded, drawn from the rules read |
| Produced by | Three research reports of 2026-11-27 on one brief. **A**: Claude, on the nine questions of the three KNUs, with 83 figures and 59 sources. **B**: relayed by the author, who did not name its producer, on the same nine questions, with 65 addresses and a companion table of 136 rows. **C**: relayed in the same message, with no source. Then an assessment of B and C by the reviewer, who read further sources for it; an audit of that assessment, relayed by the author, whose producer says it wrote report B and whose attachments link to ChatGPT; and a second issue of the assessment, which takes the audit in point by point. None of the six is filed here; report A and the assessment hold the links to the sources |
| Brief | The brief of the three KNUs as the register defines one: `model-context.yaml`, the KNOT and each KNU, as on pull request 75. The reviewer found no issue of the repository that carries it |
| Reviewed by | Claude, 2026-11-27. The reviewer is the producer of report A. For this record the reviewer read again, at its page, the directive of statement 3, and asked the reading tool whether five documents of EASA carry a notice |
| Accepted | Sixty-eight statements: thirty-eight read by two readers, some of them in part, and thirty by the reviewer alone. Fourteen more as reported, and sixteen findings of absence. Proposed, not ratified *Note of 2026-11-30: sixty-seven: statement 29 is withdrawn, and 34, 50, 51 and 53 keep what their other sources give, under the ruling on documents with a notice* |
| Figures | Unit conversions, quotients and speeds in the standard atmosphere, shown where they are used. The scripts of report A and of the assessment print them; no analysis folder holds them yet |
<!-- end of the passage -->

### Safety first

<!-- carried from 000_General/evidence/KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md, line 15: safety first -->
**Safety first.** Nothing here ranks an option or sizes a system. Four points bear on safety before they bear on power. First, with what ice an aeroplane is shown after its ice protection fails is written in the means of compliance: the ice of an unprotected part, or one half of it where the failure is announced and the crew is told to leave icing as soon as possible (statement 55). It is a rule on ice: it gives no time in icing, no power and no endurance. The essential-loads analysis of the register sheds the protection of wing, tail and propulsors when the normal sources are lost; with options A, B and C that protection hangs on the network that was lost, and with option D on a compressor, or on air bled from a turbine that may be the one that failed. Second, holding ice is the ice of a hold of 45 minutes (statement 54). Third, a surface left unprotected is shown harmless with data, whatever its class (statement 47). Fourth, nothing read shows that a boot sheds on a thin leading edge at the speed of the working reference, and nothing read shows that it does not (statements 33 and 34, finding 86).
<!-- end of the passage -->

### What follows for the eWTW

<!-- carried from 000_General/evidence/KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md, lines 212 to 226: what follows for the eWTW -->
Each point is a derivation of the reviewer and ranks nothing.

- **Safety first: with what ice the aircraft is shown after it loses its protection is written, and the register assumes the loss.** Assumption A6 of `ELA-EWTW-ESS-001` sheds the protection of wing, tail and propulsors when the normal sources are lost. The means of compliance then takes the ice of an unprotected part, or half of it if the failure is announced and the crew leaves icing as soon as possible (statement 55). That is a rule on ice. How long the eWTW may stay in icing with what is left, and on which source, is shown by this KNOT, by `KNOT-EWTW-ESS-001` and by the propulsion together. On two turboprops read, the procedure for an anomaly of a generator, and one event with both alternating-current buses lost, end with leaving icing (statements 41 and 67); their boots take their air from the engines and not from the network that was lost (statements 27 and 30). With options A, B and C the protection is on that network. An eleventh mandatory criterion is proposed from this text.
- **The hold is 45 minutes in the means of compliance** (statement 54): a shape of ice for performance and handling, and a case for the coincidence of packs and ice protection in the load analysis of `KNOT-EWTW-SRC-001`. It is no reserve of electricity. The coupling of the KNOT with `KNOT-EWTW-SRC-001` names holding. The open input `ice-protection` of `CONOPS-EWTW-ECS-001` names climb and descent, and that concept has no phase for a hold. The assessment proposed to close the difference by naming the hold in that input: an error of the reviewer, who had not read the phases of the concept. It is for the owner of the concept.
- **Boots are not excluded by speed on what was read, and they are not shown either.** A type with boots on wing and stabilizer has a ceiling of 31,000 ft and a maximum operating speed at which the air presses 1.6 times as hard as at the cruise point of ruling R2 of `KNOT-EWTW-CRZ-001` (statements 33 and 34); another has boots up to Mach 0.60 (statement 30). The speed of an aircraft is no condition in which its boots were shown to shed. No limit of inflation or of shedding by speed and radius was found (finding 86), and the means of compliance asks a check to the demonstrated dive speed (statement 40). The open questions of option D are a thin leading edge and its air: bled from a turbogenerator at descent idle or after a failure, or from a compressor of which only a patent was read (statement 39). One air flow was read, for 19 seats (statement 26).
- **The cruise altitude of the working reference is at the tip of what Appendix C calls a possible extent, or just above it, and colder than that tip on a standard day** (statement 53). The altitude does not settle whether protection may be off in cruise: the agency proposed in 2019 that safe operation be shown at all altitudes, or a limitation taken. Ruling R2 leaves the altitude to be closed when the turbines are sized.
- **The one transport with no cabin bleed anti-ices its engine inlets with ducted hot air** (statement 3). The inlets of the turbogenerators of the eWTW are protected whatever the option, by the coupling with `KNOT-EWTW-GEN-001`, and what is asked of engines and inlets holds whether or not the aircraft is certified for icing (statement 57). As the model says, a bleedless environmental control is not an aircraft without bleed.
- **The braced wing has a test to start from** (statement 60): ice on the struts cost drag and little lift, the mid span of the wing drove the loss of maximum lift and the outer span the pitch-up. It is a model at low speed and at a low Reynolds number, with no junction, no fold and no propeller ahead of the wing. For `KNOT-EWTW-WNG-001` it is a precedent for the second criterion, that a surface left unprotected is shown harmless with data, and it is not that showing.
- **No aircraft of the class was found that protects wing or tail without engine bleed air, and no power of a wing of the class in service.** The turboprops read have boots, on engine bleed air where the source says (statements 27, 30, 31, 32 and 33); jets of 50 to 100 seats were not surveyed. For cycled electrothermal de-icing the estimates read on other wings give 0.95 to 1.92 kW for each metre of protected edge (statements 6 and 17). The table of report B, built on the settings of a tunnel test at 87 kt (statement 10), has means 2 to 5 times lower than the figures of statement 6: the spread is the finding. A European regional design allocates 37 to 49 kW to its airframe and gives no length (statement 9). Expulsion alone is under 1 kW wherever a source gives a figure (statements 17 and 20), and each is an estimate. None is a load of the eWTW: the protected surfaces of the working reference wait for `KNOT-EWTW-WNG-001` and `KNOT-EWTW-PRP-001`.
- **Propellers and inlets have two figures, both of designs on paper**: 14.68 kW in a concept of 40 seats (statement 45), and 22 to 29 kW for all that is not airframe in a European regional design (statement 9). They are common to every option, and nothing of the eWTW is in them.
- **Whether a means to detect large drops belongs in the product structure waits for the path under CS 25.1420** (statement 49): a decision of `KNOT-EWTW-CRT-001`. Until it is taken, no detector of large drops is common to the options.
- **The table that `KNU-EWTW-ICE-001-02` asks is not here.** Report B offers a method for it, with every input stated: it keeps the mean apart from the peak, the airframe apart from propellers and inlets, and electricity apart from bled air. Five things stand between that method and the table: the protected surfaces of the working reference; unit powers at the speed and the section of the eWTW; the minutes of the scoring mission of 1,100 km, with the hold of 45 minutes as a case; the two documents that the reviewer has not read (statements 73 and 80); and a successor of its file with the two durations of the alternate corrected. *Note of 2026-11-30: the method of report B is kept as a candidate method of class D, as the worksheet of report D was for actuation on 2026-11-28; it sets no figure of the eWTW*
- **Eleven criteria come from the rules read, before any preference.** They are written into the KNOT as proposed with this record: safe operation in the conditions of Appendix C, shown by analysis and by tests (statement 46); an unprotected surface shown harmless with data (statement 47); the ice between cycles, residual, before activation and from runback in the shapes (statements 47 and 54); a means to detect ice and activate the protection (statement 46); a caution that is not waived on probability (statements 46 and 48); the path under CS 25.1420 (statement 49); a load analysis for each source (statement 48); the engines and their inlets (statement 57); shed ice (statements 47 and 57); what is asked of boots (statement 40); and the loss of the normally supplied protection (statement 55). The sixth is rewritten from report A and the eleventh is new. No traded criterion is entered: the three reports and the description of `KNU-EWTW-ICE-001-03` put the fuel loaded on the scoring mission first, and the register asks a margin with a north star, which no source and no decision gives for this KNOT.
- **The third assumption of the KNOT can name its sources**: the wing by the trade press, a university estimate and a NASA paper (statements 1 and 4), the inlets by a directive, which does not say where their air comes from (statement 3).
- **The taxonomy: observations for its owner, and no proposal.** The section-nodes that would receive the function, `030-100` and `030-110`, are titled for anti-icing, while options B, C and D, and option A when cycled, are de-icing. Option D on bled air touches `036` and `065`, which the `taxonomy` of the KNOT does not list, and stands against the title of `036-900-010`. Propeller ice protection has `077-800` and no section-node at `030`. The inlet node `030-200` is named for a propulsion module, and the turbogenerator of the eWTW is at `068`.
<!-- end of the passage -->

### What research can still give

<!-- carried from 000_General/evidence/KNOT-EWTW-ICE-001_ice-protection-without-bleed-air_2026-11-27.md, lines 254 to 265: open, the part before that of the programme and of the authority -->
Research can still give:

- the charts of Appendix C, figures 2 and 5 of the European and of the US text, read by a person: where the possible extent of the intermittent maximum ends (statement 53);
- statements 69 to 82 at a place that the reviewer can read. The article of statement 73 and the note of statement 80 come first: the tool cannot read them, and the author can attach them;
- the conditions of the comparative analysis of CS 25.1420(d), which two readings of the page give differently (statement 49);
- the air flow of the boots of a certified type of 50 to 90 seats, and the power of a compressor in the place of bleed;
- the power of the protection of propellers, spinners and inlets of a turboprop in service;
- a mass of an electrothermal system of a wing;
- the article of the maker of the 787 at the maker (statement 69);
- every figure of this record, read again at its document.

A second reader, the producer of report B, has read the places cited for thirty-eight of the sixty-eight statements; the others have one. That producer is also the auditor of the assessment, and the reviewer is the producer of report A: no reader independent of both has read this record.
<!-- end of the passage -->

The points that the record leaves to the programme and to the authority are in [`DECISIONS.md`](DECISIONS.md).

## Analyses, calculations and deposited inputs

Folders and files of the evidence store that name this KNOT in their title, in their header or in their own name.

| Folder or file | What it says it is |
|---|---|
| [`RIN-EWTW-ICE-001`](../evidence/RIN-EWTW-ICE-001/README.md) | inputs of the research on `KNOT-EWTW-ICE-001` |
