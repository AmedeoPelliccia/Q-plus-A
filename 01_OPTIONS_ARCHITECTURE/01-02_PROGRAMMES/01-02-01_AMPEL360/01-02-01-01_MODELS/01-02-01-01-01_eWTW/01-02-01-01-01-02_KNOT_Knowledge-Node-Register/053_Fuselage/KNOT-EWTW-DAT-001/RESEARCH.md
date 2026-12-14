# `KNOT-EWTW-DAT-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-DAT-001` Fuselage datum and master geometry · [record](KNOT-EWTW-DAT-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-14: the one consolidated report of the research on this KNOT |
| Decisions | [`DECISIONS.md`](DECISIONS.md): the criteria proposed, the determinations and what is open |
| Evidence | [`evidence/`](evidence/): five files that reproduce the measurements of this page. The section *Reproduction* gives the commands, the versions, the tolerances and the results expected |

**How to read.** A section opens with what was learned. Three planes are kept apart. `P1`: a norm, the definition of a format, or established mathematics and engineering. `P2`: a declaration or a doctrine of the programme, the request of the model and CM-004 included. `P3`: a derivation or a reading of this research. A statement of plane 2 or 3 is never given as plane 1. A key in square brackets, as in [S12], is a source of the list at the end, with its address. *Measured* means measured on the files of record by a script of `evidence/`.

**Safety first.** Nothing on this page sizes a structure or ranks an option. One finding bears on the truth of the only 3D model of record, and it comes first: read right-handed, as the formats of its files define them, the file of record of `EWTW-533001-000` is the mirror image of the object that its request describes. A mirrored model taken as true would carry a wrong side into each later use: the place of the outflow valve, of a systems run, of a load case, of a mass item. Nothing has been built from it. No second station model should be assembled to the first while its frame and its sides are unsettled; the field `due` of this KNOT says the same. Second, a datum is not only a drawing convention: it is the origin of the arms of the weight and balance data, and the data sheets read state it or say where it is stated.

## The question

> Datum and master geometry: which reference frame and which envelope do the 3D models of the fuselage stations share, and who owns them?

Unit `KNU-EWTW-DAT-001-01` asks four things: how transport-aircraft programmes define the fuselage reference frame and where its origin lies; what a master geometry, or skeleton model, is; how several part models share parameters and a frame in FreeCAD and in CadQuery, and what breaks when a shared value changes; and what the smallest shared definition is that keeps station models consistent at concept maturity. One station model is on record, [`EWTW-533001-000`][STATION], the rear fuselage zone: the research read its request, its generator and its files before the questions.

## Summary

- **The model of record is mirrored.** Its request declares X aft, Y to the aircraft's left and Z up: a left-handed frame. STEP and glTF are right-handed, and the files use no reflection. Read as their formats define them, the segment named `SIDE-LH` lies to starboard, the one named `SIDE-RH` to port, and the outflow-valve cutout that the request calls lower-RH lies on the lower left. Measured, and reproducible with `evidence/`.
- **Its preview is a thousand times too large.** The preview holds millimetres where glTF means metres. A separate defect, with a known cause and two possible corrections.
- **Three ways out of the mirror exist, and none is chosen.** The names follow the geometry, the geometry follows the names, or another right-handed frame is declared. Each is an act of the author of the request.
- **One of them was tried on solids, outside the repository.** Twelve edits of the generator, governed by one constant, build the mirror image of the model of record: 50 solids of 50, each compared with its namesake. Eleven edits, the rule first written, are not enough: 48 of 50.
- **The practice read gives no rule for the place of a datum**: the manufacturer chooses it. A master geometry holds the outer geometry and the reference elements to which parts tie their location. At concept maturity the smallest shared definition has five parts: a frame convention, a table of interface planes, a placement for each station model, the envelope between two planes, and an exchange test on control points.
- **Seven mandatory criteria are proposed**, and are in the record as `PROPOSED`. They do not separate the three options, and no option is scored.

```mermaid
flowchart LR
  R["Request, revision B<br/>X aft · Y to aircraft left · Z up<br/>a left-handed frame"] --> G["Generator<br/>writes the numbers as declared"]
  G --> F["STEP file and glTF preview<br/>right-handed formats, no reflection"]
  F --> M["Read as the formats define them:<br/>the mirror image of the object<br/>that the request describes"]
  M --> A["(a) the names follow the geometry"]
  M --> B["(b) the geometry follows the names<br/>tried on solids: section 2"]
  M --> C["(c) another right-handed frame:<br/>X forward · Y left · Z up"]
```

## 1. 2026-12-13 — Datum and master-geometry practice, and what the files of `EWTW-533001-000` hold

| | |
|---|---|
| Units | `KNU-EWTW-DAT-001-01`, on the four questions of its brief. It gives `KNU-EWTW-DAT-001-02` the frame and the envelope values on record, with their places, and `KNU-EWTW-DAT-001-03` the definition of a test |
| Accepted | By the authority: the instruction of 2026-12-13 to publish the research of this KNOT in its dossier, and that of 2026-12-14 to publish it as one consolidated report, with what its reviews found integrated and the review documents kept outside the repository. No act of the authority accepts one statement apart from the others, approves a criterion or takes a way out. The section becomes the authority's by the merge of the pull request that carries it (CM-004, rule 20) |
| Read against | Q-plus-A `main` at `bfd66b9246ccdbb098d6ecb7455c108fbd0700f5`: the request, revision B, the generator `v0.2.2-concept`, the STEP file, the glTF preview, the verification report and the run records of [`EWTW-533001-000`][STATION]. External sources read on 2026-12-13, and the glTF specification again on 2026-12-14 |

### What we learned

**The frame on record, and the file of record**

1. The request of `EWTW-533001-000` declares its frame as X positive aft, Y positive to the aircraft's left, Z positive up, in millimetres, with its origin on the join plane JP, on the centreline (`P2`; request, section 1). Aft, left and up, in that order, form a left-handed triple: on the basis forward, starboard, down the determinant of the declared axes is −1 (`P1` for the mathematics). A left-handed frame and a right-handed one are related by a reflection, which no rotation and no translation replaces.
2. The placement of the STEP format, the coordinate system of the kernel as CadQuery uses it, and glTF 2.0 are right-handed (`P1`; [S10], [S11], [S12], [S18]). Each has a means to hold a reflection, and the files of record use none: the 55 occurrences of the STEP file are all placed by the identity, and no node of the preview is scaled (measured). So the numbers of the files are read as right-handed.
3. In that reading the file of record differs from its labels (`P3` for the reading that joins the formats to the file; measured). The shell narrows toward +X and the lower cutout lies at −Z, as the request says. The splice-ring segment named `SIDE-LH`, `-013`, has the mean of its vertices at Y = +804.5 mm, and `-014`, named `SIDE-RH`, at Y = −804.5 mm. The two parts of the valve surround lie at Y = −593.8 and −587.5 mm, and at Z = −1028.5 and −1017.6 mm. In a right-handed space with X aft and Z up, +Y is the right of the aircraft: the segment named LH lies to starboard, the segment named RH lies to port, and the cutout that the request calls *lower-RH* lies on the lower left.
4. The request is consistent in its own frame, and the generator writes what it was asked to write: a point at (x, r sin φ, r cos φ), with φ from Z+ toward Y+. The mirror appears only when those numbers are read in a right-handed space. It is not a finding on the design.
5. What the mirror does not touch, and what does not see it. A mirror keeps every distance: the length of the envelope, 4500 mm, and its diameters, 2200 mm and 3000 mm, are the same in the object and in its mirror image. The verification report of the model compares counts, the assembly tree, topology, interference and the exported file, 25 PASS and 0 FAIL, and none of its checks compares a side. Across the aircraft the two readings of the cutout centre are 1206.667 mm apart: the centre lies at X = −1200, where the radius of the envelope is 1206.667 mm, and 30° from Z−, so that its lateral offset is half that radius on either side. The unit of the preview is another matter, and a separate defect: the sub-section after these statements.
6. The intent on record is in the request (`P2`): section 7 lists *1 lower-RH outflow-valve structural cutout* in the topology that is to survive a change of parameters; section 4 names the two side segments SIDE-LH and SIDE-RH; and section 3, at D-8, calls the bracket row beside the cutout the RH systems-run row. The part-number convention says that a variant name describes the position as built (`AMPEL360-PBS-PN-CM-001`, section 4.1). The STEP file holds no side name: its bodies carry part numbers, and four butt straps a descriptive name without a side. The side names are in the part records, in the folder names of the PBS and in the request.
7. Three ways out exist, and each is an act of the author of the request, which lies in the PBS. **(a)** The names follow the geometry: Y is declared positive to starboard, the two side segments exchange their names and the cutout becomes lower-LH; the file of record stands. This way changes an item that section 7 of the request lists as design intent. **(b)** The geometry follows the names: Y is declared positive to starboard and the lateral features change side; the files are regenerated. **(c)** Another right-handed frame is declared, X forward, Y left and Z up, and every X of the model changes sign; the object is that of (b). None is recommended here. Section 2 reports a trial of (b) on solids. These three ways are not the options A, B and C of the KNOT: they correct one model, and the options are about what every station model shares.

**The practice read, in the order of the brief**

8. *Question 1, the fuselage reference frame.* In the sources read a transport aircraft has one longitudinal datum, a vertical plane that the manufacturer chooses, and a point along the fuselage is named by its distance aft of it, its station ([S4], [S6]). For the A320 the data sheet of the UK authority places station 0.0 at 2.540 m ahead of the nose, so that every station is positive ([S1]); the FAA handbook names that advantage of a datum ahead of the aircraft ([S5]). For the ATR 42 and 72 the data sheet gives no number and refers to the weight and balance manual ([S2]). Lateral positions are buttock lines, left and right of the plane of symmetry, and heights are water lines ([S6]). Production sections are bounded by stations: a circular gives the four body sections of the 737 by their station numbers, the first starting at 178 and not at zero ([S3], which the FAA cancelled in 2011: a source of history). Three public tools for conceptual geometry use X toward the tail, Y toward the right wing and Z up, a right-handed frame ([S7], [S8], [S9]). No source read makes any of this a rule: the place of the datum is the manufacturer's.
9. Two limits of that reading. Every source describes the frame of the aircraft: none describes a frame of the fuselage that differs from it, while the three options of the record speak of *a fuselage frame*. And four things that the sources name with the words *datum* and *station* can differ, so that where they do their relation has to be stated (`P3`): the frame of the geometry of the aircraft; a frame of the fuselage, if the programme keeps one; the system that names stations, whose identifiers need not be coordinates; and the reference datum of the weight and balance data. The FAA handbook defines an index point apart from the datum: index arms are measured from a point that the manufacturer specifies ([S5], page 9-8).
10. *Question 2, master geometry.* In the vendor documentation read, a skeleton model holds the design intent of an assembly before its parts exist — the product structure, the places of the interfaces, the space each component may claim — and components take reference geometry from it, so that a change of the skeleton changes them; the same documentation warns against copying geometry from a part back into the skeleton ([S13]). The one aerospace paper read on the term describes master geometry as a 3D model of the outer geometry and of the reference elements of the structure, to which part models tie their location, and sets three ways of building a mock-up side by side, the hybrid of bottom-up and top-down being the one it calls most suitable for aircraft ([S14]). A NASA launcher programme reports another economy: each element delivers a light envelope built in its own frame, with a small package for each side of an interface, and the integration team keeps the controlled definition of the interface; its authors report gains of a factor of 10 to 100 in resources and viewing time, and no measurement was read ([S15]).
11. *Question 3, the two tools.* FreeCAD shares values by a spreadsheet alias or, since 1.0, a variable set; by an expression across documents, with stated limits — the master document must be loaded, it must be saved under a name before dependents are made, and renaming it can lose the links; and by a link, which carries its own placement ([S16], [S17]). CadQuery models are Python scripts: a value shared by two models is whatever two scripts import or read, and an assembly places a part by an explicit location or by constraints ([S18]). *What breaks*, sourced: in FreeCAD a cross-document value when the master is not loaded or was renamed, and a reference to a generated face or edge when the model that owns it changes; in CadQuery an explicit location that nobody updated. Not found on any page read, of either tool: a check of one model against another. In both tools two models agree on a shared value only if each takes it from one place, or if a test compares them.
12. *Question 4, the smallest shared definition at concept maturity* (`P3`, a derivation). Five parts, none of which needs the fuselage lines: a frame convention, right-handed, with the unit, the physical direction of each axis, the meaning of LH and RH, and the origin and sense of an angle about the fuselage axis; a table of interface planes; a placement for each station model; the envelope between two planes, as a law with its control values and the status of each; and an exchange test. The test compares, in the fuselage frame, at least four control points that do not lie in one plane, checks the handedness and the unit of each frame and the side of each labelled feature, and compares the two readings of each shared plane. A point carried through a placement and back shows only that a placement is undone by its own inverse, whatever the placement (`P1`): it is no such test. [`evidence/dat001_frames.json`](evidence/dat001_frames.json) holds the frames, the control points and the reference values for the one model on record. What the definition cannot do without is a decision on the axes and on the sides.
13. On the one model on record the position of the join plane along the aircraft and the height of the axis of the envelope are on no record: they stay symbols, `FS_JP` and `WL_AXIS`.

**The envelope of record**

14. The request calls the envelope preview context only, and every numerical dimension of the brief a concept envelope assumption (request, sections 1 and 7). It already does more than give context: the request places the brackets and the doubler on the inner shell and asks for the exact conical development of the shell, and the generator takes from the four envelope values the place and the shape of the bodies `-031`, `-041` and `-042` (generator, lines 284 to 289, 308 to 310, 449, 461 to 463 and 508 to 510). The request says that the outside diameter of the ring coincides with the outer mould line at the join plane; the generator holds them as two parameters, `ring_od` 2200.0 and `ghost_r_aft` 1100.0, and none of its assertions compares them (lines 54, 57 and 299 to 306).
15. One parameter has two geometric meanings. The 5 mm of `ghost_wall` is taken along the normal of the cone for the brackets and for the valve surround, and along the radius for the preview shell and for the angle by which a bracket steps aside. With a slope of 400 in 4500, 5 mm along the radius is 4.98036 mm along the normal, and 5 mm along the normal is 5.01971 mm along the radius: the preview shell and the product bodies stand on two surfaces 0.0197 mm apart.
16. Four vertices of each of the twelve brackets lie beyond the surface 5 mm inside the cone, by 0.304 to 0.389 mm. The distance is the sagitta of a flat base 60 mm wide set tangent to that surface along its centre line: on the 48 vertices the measured and the computed values agree to 0.000001 mm (measured with a script that is not among the evidence). It follows from the construction and is no error of offset. The figure alone shows no interference of the product.

**The options, on the findings**

17. The three options of the record vary two things at once: the frame in which a station model is written, and the form of the shared definition of the envelope. One combination is not among them: each station model keeps its frame, under a master surface model. The practice read does not exclude it.
18. Seven mandatory criteria are proposed and are in the record as `PROPOSED`. They do not separate the options: each of A, B and C can be carried out so as to meet all seven, and they say what any ruling has to secure. No measure of environmental effect that separates the options was found, and none is proposed rather than invent one. [`DECISIONS.md`](DECISIONS.md) carries the criteria and the questions of form to the authority.
19. No option of the KNOT has a product footprint: the three change records and models, not parts. The taxonomy holds no origin and no station of any aircraft: the programme declares them. The addresses that would hold what this KNOT decides are `006-200` for the origin, the axes, the reference planes and the stations of the aircraft, `008-200` and `008-300` for the levelling means and the datum as origin of the arms, and `053-300` for the station model on record. Chapter `053` has no node for the reference geometry of the fuselage, where the wing has `057-040`: an observation for S-ATLAS, not a proposal.

### The unit of the preview

- **Defect.** Measured in world coordinates, after the transform of every node, the preview of record spans 4500 units along the axis of the envelope and 4635 overall. glTF reads world units as metres: 4.500 m and 4.635 m are expected. A viewer that follows the specification shows the model a thousand times too large.
- **Cause.** The generator builds in millimetres. The glTF exporter of CadQuery turns the assembly −90° about X, so that Z up becomes Y up, and sets no unit and no scale ([S18], at tag `v2.8.0`): the root node of the preview holds that rotation and no scale (measured); the converter of the kernel applies no conversion when no length unit is given to it ([S19]). The format gives the metre for every linear distance, composes the transform of a node with that of its parent, and reads the positions of a mesh as metres once the global transform of its node is applied; as stored, positions carry no unit ([S12], sections 3.4, 3.5.3, 3.7.2.1 and 3.7.4).
- **Verification.** `evidence/dat001_glb_units.py` composes the node transforms and compares the span of the envelope with its declared length. On the preview of record it fails by a factor of 1000.000. On a copy placed under one parent node with a scale of 0.001 it passes, and on a copy with a scale of 0.000001 it fails, as a thousand times too small: the two copies are controls and are not kept.
- **Correction, listed and not chosen.** A scale of 0.001 at the root node of the scene, or geometry exported in metres. Either is a change of the generator, a matter of `KNOT-EWTW-CAD-001` and of the author of the request. The mirror and the unit are independent: neither correction changes a side.

### Limits

- **How the sources were read.** Through a fetch tool, which answers questions on a page and does not return it: a number can be mis-stated by that tool, and a reader who needs a passage opens the source. The list of sources says where a source was read on an extract or on a third party's account.
- **Read twice, and read once.** The measurements of this section on the files of record and the readings of [S1], [S2], [S11], [S12], [S15] and [S18] were made by two independent readers. The other sources were read by one.
- **Not read.** ISO 10303-42, ISO 1151-6 and ISO 16792, which are sold. The airframe handbook `FAA-H-8083-31B`, whose address failed. The doctoral thesis that [S14] cites for the content of a master geometry, W. R. Dolezal, *Success Factors for Digital Mock-ups (DMU) in complex Aerospace Product Development*, Technical University of Munich, 2008: by one reading its section 2.4.4 keeps apart the loft, the geometric references and the interface models. The FreeCAD wiki itself: three of its pages were read on a mirror whose fidelity was not checked. The last pair of station numbers of [S3], on a garbled scan.
- **Excluded.** Two EASA data sheets, `EASA.A.064` and `EASA.A.084`, carry *Proprietary document* in their footer. By the ruling of 2026-11-30 nothing is taken from them: the same items come from the data sheets of the UK authority, marked *OFFICIAL - Public*.
- **Lettered stations: a lead, not a finding.** That stations can have identifiers that are not coordinates, such as 500A to 500D on stretched variants of the 737, rests on a forum and on a figure of the accident docket NTSB DCA19MA143, whose labels were not seen.
- **What the evidence does not measure.** No script here compares a physical length in the STEP file with a declared one, since the envelope is not in the STEP file, and none carries the control points of statement 12 through a placement. What criteria `M3` and `M4` ask is shown on no model.

## 2. 2026-12-13 — Trial of way (b) on the generator of `EWTW-533001-000`

| | |
|---|---|
| Units | `KNU-EWTW-DAT-001-01`: a measurement of one way out on the artefact |
| Accepted | By the authority: the same two instructions as section 1. They admit this account into the dossier and take no way out. The section becomes the authority's by the merge of the pull request that carries it (CM-004, rule 20) |
| Standing | An experiment, authorised by the authority on 2026-12-13 and run outside the repository, the originals untouched. It measures and rules nothing. The patched generator is not a revision of the generator, and its files are not files of record |
| Environment | Python 3.13.18, CadQuery 2.8.0 from PyPI with `cadquery-ocp` 7.9.3.1.1, on Linux: for the trial of 2026-12-13, and for the runs of 2026-12-14 with the files of `evidence/`, from which the figures of this section come. The run record of the model gives Python 3.13.2 and CadQuery 2.8.0 for the file of record |

### What we learned

1. **The environment reproduces the solids of the record, not its bytes.** The generator of record, run as it is, gives the 50 solids of the file of record. Each solid compared with its namesake, the greatest relative difference of volume is 5.029e-12, the greatest distance between centres of mass 2.294e-09 mm, and the greatest distance from a vertex to its namesake's 1.000e-09 mm; the generator's own verification gives the same 25 PASS. The files differ in bytes from those of record. In every pair of runs compared in this environment the preview came out the same byte for byte, and the STEP file did not: its header carries the time of writing, and its presentation styles came in another order. No regeneration made so far has met the digest of the STEP file of record. Whether the writer can be made to give the same bytes was not tested.
2. **Way (b) runs on solids.** In the form in which the angles of the request stand — zero at +Z, growing toward port, in a frame X aft, Y starboard, Z up — twelve edits governed by one constant make the generator build the mirror image of the model of record: 50 solids of 50, each compared with the image of its namesake. [`evidence/dat001_way_b.patch`](evidence/dat001_way_b.patch) holds the twelve edits, 18 lines added and 10 removed; eight of them are geometric. No parameter, no interval and no part number changes, and the generator's own verification gives 25 PASS and 0 FAIL.
3. **Eleven edits are not enough.** Changing the sign wherever a point is placed or a body is turned about X gives eleven edits: 48 solids come out mirrored, and the two of the valve surround, `-041` and `-042`, come out turned about the axis, in the right place and not mirrored. Their volumes are right; they share with the image of their namesake all but 1.404e-04 and 3.332e-04 of their volume, and their centres of mass lie 8.979e-03 and 5.172e-03 mm from where the mirror puts them. The cause is the flat patch from which the surround is rolled onto the shell: it has a circumferential coordinate of its own. A twelfth edit converts it. The rule, complete: the sign changes wherever an angle of the request becomes a position or a turn, and wherever a length is laid around the shell.
4. **Why it matters for the method.** On this design the outline of the surround is symmetric about its centre line, so that the error of the eleven edits is small and lies on the right side of the aircraft: no test of the side sees it, and all 25 checks of the generator stay green. A feature off the centre line would move: by the development function of the generator, a mark 25 mm off the centre line of the patch lands 49.996 mm from where the mirror puts it (`P3`, derived; not reproduced by the evidence). Only a comparison of each solid with its namesake finds it.
5. **The side check passes on the regenerated file.** Every labelled body lies on its declared side: the mean of the vertices of `-013` is at Y = −804.5 mm, to port in the new frame, that of `-014` at +804.5 mm, to starboard, and those of the valve surround at Y = +593.8 and +587.5 mm, low and to starboard. On the file of record the four labelled bodies differ from their names, as section 1 found.
6. **The generator's verification does not see the frame.** Its report is the same for the record, for the unchanged generator and for the patched one, apart from the frame that the patched copy prints, the provenance line, the run time and the last digit of a volume.
7. **The agreement is numerical, on the solids read back from the files.** With the adaptive integration of the kernel at 1e-9, between the file of record and the regenerated file: the greatest relative difference of volume between namesakes is 3.686e-11, the greatest distance from a centre of mass to the image of its namesake's is 3.344e-08 mm, and the volume shared with the image of the namesake is within 3.709e-11 of the volume of each. The default integration of the kernel is not fine enough for this comparison: in the trial the first two measures read 1.922e-06 and 1.071e-04 mm with it (the script of the evidence uses the adaptive integration only).
8. **What way (b) leaves as it is.** The preview of the regenerated model is a thousand times too large, like the preview of record; the wall of the envelope keeps its two meanings; the base of a bracket stays flat against the cone. None of the three depends on the side.
9. **What a release according to way (b) would touch**, listed without a recommendation. The generator: the twelve edits, and two comments that name the lateral axis. The request, revision B: the line that declares Y positive to aircraft left, the line that places the cutout 30° from Z− *toward Y−*, and the sense of its angles, toward port, which carries the model and is not written. The files of record: the STEP file, the preview, the verification report and the run record, with their digests; the three views under `MEDIA` were neither regenerated nor examined. Both run records name a revision C of the request, with its digest *unavailable*, and the request in the repository is revision B, where its change record ends. The generator names a request file of revision C by default and records the digest as unavailable when it finds no such file (lines 921 to 923 and 1041): the two entries may say no more than that. Not searched: records outside the generator and the request, for a statement of a side or of ±Y.

### What it does not show

- **That way (b) is the way to take.** Way (a) keeps the file and changes the names. Way (c) was not run. Nor was the other form of way (b), in which every angle becomes 360° − φ: on a reading of the code it leaves the circumferential coordinate of the patch alone, as the eleven edits do.
- **What the author of the request meant.** The request of revision B describes one object: `-013` is SIDE-LH and `-014` SIDE-RH, the cutout stands 30° from Z− toward Y− with Y positive to aircraft left, it is called lower-RH, and the bracket that may step aside from it is in the RH row. The twelve edits build that object in a right-handed frame; way (a) keeps the file and describes its mirror image. Whether the installation meant is lower right is a statement that only the author can make.
- **How the regenerated file looks in a CAD system.** No person has opened it.

### Limits of the checks

- **One kernel family.** The generator and the comparison of solids both use Open CASCADE. An error common to them would not show. The side check and the unit check use no kernel.
- **Evidence, not proof.** Volume, centre of mass, matrix of inertia and common volume agree for each pair; no surface is compared point by point. The pairing of the 50 solids by path and the greatest distance between centres were found by two independent readers; the other measures by one. The vertices are compared only where the two files hold the same solids in the same places: under a mirror the seam of a turned surface falls elsewhere, though the shape is the same.
- **Two limits of the comparison were set after a first run.** The limit on the common volume was tightened from 1e-5 to 1e-8. The limit on the matrix of inertia was widened from 1e-8 to 1e-6, after two ring segments read 1.196e-08 with their volumes, their centres and their common volumes in agreement. *Reading:* the integration is asked for 1e-9 on the volume and bounds no second moment to that order; the reading explains the figure and was not tested. The other limits were set beforehand.
- **The preview is not compared with the solids.** No script here ties a mesh of a preview to the solid of the same name, or measures the side of a body in a preview.
- **The side check locates a body by its vertices**, which is enough to tell on which side of the plane of symmetry it lies and is not a centre of mass.

## Reproduction

Five files in [`evidence/`](evidence/). The scripts write nothing in the repository unless `--out` names a file there; each has `--plan`, which says what would be read and compared and evaluates nothing, and `--check`.

| File | Version | Needs | What it does |
|---|---|---|---|
| `dat001_frames.json` | 0.3.0 | — | The frames of the model on record as data — declared, as built, and a candidate aircraft frame — with the envelope values, the labelled bodies and their declared sides, the control points and the reference lengths |
| `dat001_step_sides.py` | 0.3.0 | Python 3, standard library | Reads a STEP assembly: counts, placements, the unit of length, the vertices of each named solid. With the frames file, compares the side of each labelled body with the side its label declares |
| `dat001_glb_units.py` | 0.3.0 | Python 3, standard library | Reads a glTF binary file, composes the transform of every node and measures in world coordinates. With the frames file, compares the span of the envelope with its declared length |
| `dat001_way_b.patch` | — | `patch` | The twelve edits of way (b), as a patch of the generator `v0.2.2-concept`, sha256 `63abc359af2e2924eae5915a8510e7f7d681ec7eacd2d6f8d40701b06f6f3543`. To be applied to a copy outside the repository |
| `dat001_verify_solids.py` | 0.1.0 | CadQuery 2.8.0 | Compares two STEP assemblies solid by solid, each with its namesake by the path of its occurrence: volume, centre of mass, matrix of inertia, common volume and, where the solids are expected in the same places, vertices |

**Commands**, from the root of the repository. `STN` is the folder of the station model and `EV` the folder of the evidence.

```sh
STN="01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW/01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/eWTW-PBS-000_Aircraft-Product/eWTW-PBS-050_Airframe-Structure/eWTW-PBS-053-000_Fuselage-Wide-Tube/eWTW-PBS-053-300-000_Aft-Fuselage-Structure/eWTW-PBS-053-300-010_Rear-Fuselage-Zone-General/EWTW-533001-000_STRUCTURE-REAR-FUSELAGE-ZONE"
EV="01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW/01-02-01-01-01-02_KNOT_Knowledge-Node-Register/053_Fuselage/KNOT-EWTW-DAT-001/evidence"
OUT=/tmp/dat001-way-b

# 1. the sides in the STEP file of record                                   expected: exit 1
python3 -I -B "$EV/dat001_step_sides.py" --check "$STN/CAD/exchange/EWTW-533001-000_concept.step" --frames "$EV/dat001_frames.json"

# 2. the unit of the preview of record                                      expected: exit 1
python3 -I -B "$EV/dat001_glb_units.py" --check "$STN/CAD/Preview/EWTW-533001-000_concept.glb" --frames "$EV/dat001_frames.json" --model EWTW-533001-000

# 3. way (b): a patched copy of the generator, outside the repository      needs CadQuery 2.8.0
mkdir -p "$OUT/b" && cp "$STN/CAD/source/EWTW-533001-000_concept.py" "$OUT/b/"
patch -d "$OUT/b" -p1 < "$EV/dat001_way_b.patch"
sha256sum "$OUT/b/EWTW-533001-000_concept.py"
python3 -I -B "$OUT/b/EWTW-533001-000_concept.py" --out "$OUT/b/out" --layout flat

# 4. the 50 solids of way (b), each against the image of its namesake       expected: exit 0
python3 -I -B "$EV/dat001_verify_solids.py" --check "$STN/CAD/exchange/EWTW-533001-000_concept.step" "$OUT/b/out/EWTW-533001-000_concept.step" --relation mirror-y

# 5. the sides and the unit of the regenerated files                        expected: exit 0, then exit 1
python3 -I -B "$EV/dat001_step_sides.py" --check "$OUT/b/out/EWTW-533001-000_concept.step" --frames "$EV/dat001_frames.json"
python3 -I -B "$EV/dat001_glb_units.py" --check "$OUT/b/out/EWTW-533001-000_concept.glb" --frames "$EV/dat001_frames.json" --model EWTW-533001-000

# 6. control: eleven edits, the twelfth removed                             expected: exit 1, on -041 and -042
mkdir -p "$OUT/eleven" && cp "$OUT/b/EWTW-533001-000_concept.py" "$OUT/eleven/" && sed -i "/v = SIDE \* v/d" "$OUT/eleven/EWTW-533001-000_concept.py"
python3 -I -B "$OUT/eleven/EWTW-533001-000_concept.py" --out "$OUT/eleven/out" --layout flat
python3 -I -B "$EV/dat001_verify_solids.py" --check "$STN/CAD/exchange/EWTW-533001-000_concept.step" "$OUT/eleven/out/EWTW-533001-000_concept.step" --relation mirror-y

# 7. control: the generator of record, unchanged                            expected: exit 0
mkdir -p "$OUT/baseline" && cp "$STN/CAD/source/EWTW-533001-000_concept.py" "$OUT/baseline/"
python3 -I -B "$OUT/baseline/EWTW-533001-000_concept.py" --out "$OUT/baseline/out" --layout flat
python3 -I -B "$EV/dat001_verify_solids.py" --check "$STN/CAD/exchange/EWTW-533001-000_concept.step" "$OUT/baseline/out/EWTW-533001-000_concept.step" --relation identical
```

**Results expected**, as run on 2026-12-14 in the environment of section 2, on a checkout with LF line ends. The lines that matter are given; a run prints more. Steps 1 and 2 need no kernel and give the same lines on any machine. The last digits of steps 4, 6 and 7 can differ with the build of the kernel, and the digest of a regenerated STEP file differs at every run.

*1. The sides in the STEP file of record — exit 1*

```text
entities    : 72843
length unit : MILLI METRE
occurrences : 55, of which 0 placed by a motion other than the identity
solids      : 50
[DIFFERS] EWTW-533001-013 (SPLICE-RING-SEGMENT-SIDE-LH): declared port (LH); lies to starboard (RH), mean Y = +804.5
[DIFFERS] EWTW-533001-014 (SPLICE-RING-SEGMENT-SIDE-RH): declared starboard (RH); lies to port (LH), mean Y = -804.5
[DIFFERS] EWTW-533001-041 (DOUBLER-OUTFLOW-VALVE-CUTOUT, of the lower-RH cutout): declared starboard (RH); lies to port (LH), mean Y = -593.8
[DIFFERS] EWTW-533001-042 (FRAME-SURROUND-OUTFLOW-VALVE, of the lower-RH cutout): declared starboard (RH); lies to port (LH), mean Y = -587.5
[INFO] EWTW-533001-031#: radius of the mean point 1441.4 at mean x -4178.8 and 1130.3 at mean x -678.8; mean of the vertex radii 1441.6 and 1130.6; over 12 bodies both fall as x grows: the shell narrows toward +X
4 labelled bodies differ from the declared side
```

*2. The unit of the preview of record — exit 1*

```text
scaled nodes: none
world bounds: x -4500.000 to 135.000, y -1499.534 to 1499.534, z -1500.000 to 1500.000, after the node transforms
world span  : 4635.000 world units along the image of the X axis of the model, all meshes; glTF 2.0 reads world units as metres
envelope    : node GHOST-CONTEXT-ENVELOPE, 5780 positions, spans 4500.000000 world units along the image of the X axis of the model
declared    : 4500.0 mm between X = -4500.0 and X = 0.0 in the frames file, that is 4.500000 m
[DIFFERS] unit of the preview: expected 4.500000 world units, within 1e-05 | actual 4500.000000: the preview is 1000.000 times too large: its world positions are millimetres
```

*3. Way (b): the patched generator, and the summary line of its own verification — exit 0*

```text
patching file EWTW-533001-000_concept.py
aba10f7132e0acba2756385f05cca934e9f3b45f9ac18edbee7f35a7804f4dcc  /tmp/dat001-way-b/b/EWTW-533001-000_concept.py
 25 PASS | 0 FAIL | 0 WARN | 7 INFO | runtime ... s
```

*4. The 50 solids of way (b) — exit 0*

```text
S1 | PASS | paths: 50 in A and 50 in B, each with one solid; the same in both: True; met twice or without exactly one solid: 0
S2 | PASS | relative difference of volume: greatest 3.686e-11 at EWTW-533001-031#05; limit 1e-09
S3 | PASS | centre of mass to the image of its namesake's: greatest 3.344e-08 mm at EWTW-533001-014; limit 1e-06 mm
S4 | PASS | matrix of inertia about the centre of mass, as a share of its largest element: greatest 1.196e-08 at EWTW-533001-014; limit 1e-06
S5 | PASS | common volume against the volume of each: greatest 3.709e-11 at EWTW-533001-031#05; limit 1e-08
S6 | not made | vertices are compared with `identical` only: a seam is not a feature of the shape
   | INFO | the kernel's own measures of a solid of A and of its image agree within 1.776e-15 of the volume and 1.578e-11 of the matrix of inertia
result | 50 of 50 solids of B are the image of their namesake of A in the plane Y = 0
```

*5. The sides of the regenerated STEP file — exit 0; the unit of the regenerated preview — exit 1*

```text
[AGREES] EWTW-533001-013 (SPLICE-RING-SEGMENT-SIDE-LH): declared port (LH); lies to port (LH), mean Y = -804.5
[AGREES] EWTW-533001-014 (SPLICE-RING-SEGMENT-SIDE-RH): declared starboard (RH); lies to starboard (RH), mean Y = +804.5
[AGREES] EWTW-533001-041 (DOUBLER-OUTFLOW-VALVE-CUTOUT, of the lower-RH cutout): declared starboard (RH); lies to starboard (RH), mean Y = +593.8
[AGREES] EWTW-533001-042 (FRAME-SURROUND-OUTFLOW-VALVE, of the lower-RH cutout): declared starboard (RH); lies to starboard (RH), mean Y = +587.5
every labelled body lies on its declared side
envelope    : node GHOST-CONTEXT-ENVELOPE, 5782 positions, spans 4500.000000 world units along the image of the X axis of the model
[DIFFERS] unit of the preview: expected 4.500000 world units, within 1e-05 | actual 4500.000000: the preview is 1000.000 times too large: its world positions are millimetres
```

*6. Control, eleven edits — exit 1*

```text
S1 | PASS | paths: 50 in A and 50 in B, each with one solid; the same in both: True; met twice or without exactly one solid: 0
S2 | PASS | relative difference of volume: greatest 3.686e-11 at EWTW-533001-031#05; limit 1e-09
S3 | FAIL | centre of mass to the image of its namesake's: greatest 8.979e-03 mm at EWTW-533001-041; limit 1e-06 mm; over the limit: EWTW-533001-041, EWTW-533001-042
S4 | FAIL | matrix of inertia about the centre of mass, as a share of its largest element: greatest 1.204e-04 at EWTW-533001-042; limit 1e-06; over the limit: EWTW-533001-041, EWTW-533001-042
S5 | FAIL | common volume against the volume of each: greatest 3.332e-04 at EWTW-533001-042; limit 1e-08; over the limit: EWTW-533001-041, EWTW-533001-042
S6 | not made | vertices are compared with `identical` only: a seam is not a feature of the shape
   | INFO | the kernel's own measures of a solid of A and of its image agree within 1.776e-15 of the volume and 1.578e-11 of the matrix of inertia
   | EWTW-533001-041: volume 1.885e-11; centre 8.979e-03 mm; inertia 4.883e-05; common 1.404e-04
   | EWTW-533001-042: volume 2.823e-12; centre 5.172e-03 mm; inertia 1.204e-04; common 3.332e-04
result | 48 of 50 solids of B are the image of their namesake of A in the plane Y = 0; not so: EWTW-533001-041, EWTW-533001-042
```

*7. Control, the generator of record unchanged — exit 0*

```text
S1 | PASS | paths: 50 in A and 50 in B, each with one solid; the same in both: True; met twice or without exactly one solid: 0
S2 | PASS | relative difference of volume: greatest 5.029e-12 at EWTW-533001-041; limit 1e-09
S3 | PASS | centre of mass to the image of its namesake's: greatest 2.294e-09 mm at EWTW-533001-041; limit 1e-06 mm
S4 | PASS | matrix of inertia about the centre of mass, as a share of its largest element: greatest 3.200e-12 at EWTW-533001-041; limit 1e-06
S5 | PASS | common volume against the volume of each: greatest 5.007e-12 at EWTW-533001-041; limit 1e-08
S6 | PASS | vertex to the nearest vertex of its namesake: greatest 1.000e-09 mm at EWTW-533001-042; limit 1e-06 mm
   | INFO | the kernel's own measures of a solid of A and of its image agree within 0.000e+00 of the volume and 0.000e+00 of the matrix of inertia
result | 50 of 50 solids of B are the same as their namesake of A
```

**Tolerances**, fixed in `dat001_verify_solids.py` and `dat001_glb_units.py`.

| Check | Limit |
|---|---|
| Integration of volume, centre of mass and matrix of inertia | The adaptive integration of the kernel at 1e-9 |
| S2, volume of a solid against its namesake | 1e-9, relative |
| S3, centre of mass against the image of its namesake's | 1e-6 mm |
| S4, matrix of inertia about the centre of mass | 1e-6 of its largest element |
| S5, volume shared with the image of the namesake | within 1e-8 of the volume of each |
| S6, vertices, where the solids are expected in the same places | 1e-6 mm, and the same number |
| Span of the envelope in the preview | 1e-5 m |

## Sources

| Key | Source | Address | How read |
|---|---|---|---|
| S1 | UK Civil Aviation Authority, type-certificate data sheet `UK.TC.A.00010`, Airbus A318, A319, A320, A321, Issue 7, 10 November 2026, marked *OFFICIAL - Public*: page 48 | <https://www.caa.co.uk/Documents/Download/3934/ca692457-336e-4190-840e-cd26cf498935/4023> | The section of the A320 |
| S2 | UK Civil Aviation Authority, type-certificate data sheet `UK.TC.A.00159`, ATR 42 and ATR 72, Issue 1, 18 March 2026, marked *OFFICIAL - Public*: pages 20 and 37 | <https://www.caa.co.uk/Documents/Download/3934/ca692457-336e-4190-840e-cd26cf498935/3925> | Whole |
| S3 | FAA, Advisory Circular AC 20-83, *Maintenance Inspection Notes for Boeing B-737 Series Aircraft*, 1973, reprint of 1977. Cancelled on 20 December 2011 | <https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC%2020-83.pdf> | A scan; the last pair of station numbers is garbled |
| S4 | FAA, *Weight and Balance*, FAA-P-8740-05, Aviation Safety Program, 1995 | <https://www.faasafety.gov/gslac/ALC/libview_normal.aspx?id=6861> | Page |
| S5 | FAA, *Aircraft Weight and Balance Handbook*, FAA-H-8083-1B: pages 2-2 and 9-8 | <https://www.faa.gov/sites/faa.gov/files/regulations_policies/handbooks_manuals/aviation/FAA-H-8083-1.pdf> | Page |
| S6 | *Aircraft Location Numbering Systems*, aircraftsystemstech.com, undated, consulted 2026-12-13 | <https://www.aircraftsystemstech.com/p/location-numbering-systems-even-on.html> | A third party's account; it names no FAA edition |
| S7 | German Aerospace Center (DLR), CPACS documentation, element `cpacs`, coordinate systems, undated, consulted 2026-12-13 | <https://dlr-sl.github.io/CPACS/html/89b6a288-0944-bd56-a1ef-8d3c8e48ad95.htm> | Page |
| S8 | JSBSim Reference Manual, *Frames of Reference* | <https://jsbsim-team.github.io/jsbsim-reference-manual/user/concepts/frames-of-reference> | Page |
| S9 | OpenVSP discussion group, two answers on the axes of the tool | <https://groups.google.com/g/openvsp/c/WFEGsZ5hRWs> · <https://groups.google.com/g/openvsp/c/686xWJGFxhk> | Extracts; a forum, not the documentation of the tool |
| S10 | STEP Tools, EXPRESS listing of the merged application-protocol schema: function `build_axes`, entity `axis2_placement_3d`. The normative text, ISO 10303-42, was not read | <https://downloads.steptools.com/docs/stp_aim/html/t_build_axes.html> · <https://steptools.com/docs/stp_aim/html/t_axis2_placement_3d.html> | Page and extract |
| S11 | Open CASCADE Technology, reference manual, classes `gp_Ax2` and `gp_Ax3`, as the manual in force gives them, version 8.0.2; the file of record was written by version 7.9 | <https://occt3d.com/dev/doc/refman/html/classgp___ax3.html> · <https://dev.opencascade.org/doc/occt-7.9.0/refman/html/classgp___ax2.html> | Page |
| S12 | The Khronos Group, *glTF 2.0 Specification*, version 2.0.1, 11 October 2021: sections 3.4, 3.5.3, 3.7.2.1 and 3.7.4 | <https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html> | Page, in two parts |
| S13 | PTC, Creo Plus help, Assembly Design, Top Down Design, undated, consulted 2026-12-13: *About Skeleton Models in Top-Down Design* and two pages on copying geometry | <https://support.ptc.com/help/creo/creo_plus/usascii/assembly/asm/About_Skeleton_Models_in_Top-Down_Design.html> | Page; the two others as extracts |
| S14 | G. Şenaltun and C. Cangelir, Turkish Aerospace Industries, *DMU Management – Product Structure and Master Geometry Correlation*, 20th ISPE International Conference on Concurrent Engineering, IOS Press, 2013, pages 353 to 360 | <https://doi.org/10.3233/978-1-61499-302-5-353> | The publisher's PDF |
| S15 | J. W. Redmon, M. C. Shirley and P. S. Kinard, *A Large-Scale Design Integration Approach Developed in Conjunction with the Ares Launch Vehicle Program*, NASA Technical Reports Server, document 20120004009 | <https://ntrs.nasa.gov/api/citations/20120004009/downloads/20120004009.pdf> | Page |
| S16 | FreeCAD documentation: *Expressions*, *Std VarSet*, *Std LinkMake*, on a mirror of the wiki, undated, consulted 2026-12-13; *Topological naming problem* on the wiki | <https://reqrefusion.github.io/FreeCAD-Documentation-html/wiki/Expressions.html> · <https://wiki.freecad.org/Topological_naming_problem/en> | A mirror whose fidelity was not checked; the last as an extract |
| S17 | FreeCAD project, release pages of versions 1.0 and 1.1, the second dated 24 March 2026 | <https://freecad.github.io/Website/download/releases/1-1/> | Page |
| S18 | CadQuery documentation, edition *latest*, consulted 2026-12-13: *Assemblies*, *CadQuery Concepts*, *Selectors Reference*; and the source of its assembly exporters at tag `v2.8.0`, function `exportGLTF` | <https://cadquery.readthedocs.io/en/latest/assy.html> · <https://github.com/CadQuery/cadquery/blob/v2.8.0/cadquery/occ_impl/exporters/assembly.py> | Page |
| S19 | Open CASCADE Technology, reference manual, class `RWMesh_CoordinateSystemConverter` | <https://dev.opencascade.org/doc/refman/html/class_r_w_mesh___coordinate_system_converter.html> | Page |

[STATION]: ../../../01-02-01-01-01-01_SBS_System-Breakdown-Structure/01-02-01-01-01-01-01_PBS_Product-Breakdown-Structure/eWTW-PBS-000_Aircraft-Product/eWTW-PBS-050_Airframe-Structure/eWTW-PBS-053-000_Fuselage-Wide-Tube/eWTW-PBS-053-300-000_Aft-Fuselage-Structure/eWTW-PBS-053-300-010_Rear-Fuselage-Zone-General/EWTW-533001-000_STRUCTURE-REAR-FUSELAGE-ZONE
