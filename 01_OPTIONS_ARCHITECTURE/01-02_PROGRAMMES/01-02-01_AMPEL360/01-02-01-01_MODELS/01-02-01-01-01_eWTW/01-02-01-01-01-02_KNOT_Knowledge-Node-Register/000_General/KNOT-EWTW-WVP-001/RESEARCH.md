# `KNOT-EWTW-WVP-001` — research

| | |
|---|---|
| KNOT | `KNOT-EWTW-WVP-001` Vertical position of the wing · [record](KNOT-EWTW-WVP-001.yaml) · [dossier](README.md) |
| Page | `RESEARCH.md` of the dossier, issue 0.1.0 of 2026-12-14: the one consolidated report of the research on this KNOT |
| Decisions | [`DECISIONS.md`](DECISIONS.md): the proposals, the determinations and what is open |
| Evidence | None in `evidence/`: the report carries its sources, its inputs and its arithmetic |

**How to read.** Each statement names its source by a key of the list at the end — `F` for aircraft and operating context, `T` for comparative studies, `V` for occurrences, `C` for the certification specification, `X` and `N` for installation and noise — and says whether the source measured, calculated or recorded it. Three planes are kept apart. `P1`: a published provision, a record of an authority or of an investigation, a measurement. `P2`: a declaration or a doctrine of the programme. `P3`: a calculation of a concept study, or a reading of this research. The result of a concept study is plane 3 whoever publishes it. No figure of another aircraft is a figure of the eWTW.

**Safety first.** Nothing on this page ranks a wing position or sizes a system. Three points bear on persons before they bear on mass or energy. First, the exits: two pairs of Type I exits rate 90 seats for the aeroplane, 10 short of the 100 seats of the eWTW, so that a third pair or larger exits are needed whatever the wing (statement 15). Second, the occurrences read show what a wing position meets on the day: a propeller that struck the ground after a gear collapse and entered the cabin, evacuees who turned back from a wing, rear slide-rafts lost to flooding (statement 17). They describe events; none sizes a refuge or predicts an evacuation. Third, among the options that meet what is never traded the more ecological one prevails, so what is never traded comes first: the paragraphs of statement 14 are screens that come before any preference.

## The question

> Where does the wing meet the fuselage: low, with its box under the cabin floor, or high, with its box above the cabin?

Unit `KNU-EWTW-WVP-001-01` asks five things of published sources: which aircraft of 70 to 130 seats carry the wing low and which high, and why; what published comparisons of the two find; what a wing box takes from the centre fuselage; which paragraphs of the certification specification bear differently on the two; and what distributed propulsors and turbogenerators add. The answer serves `KNOT-EWTW-MLG-001`, where the support of the main gear is decided: the two choices are drawn in the same four schemes.

## Summary

- **Both positions are in service in the class**, with turboprops and with jets. No source read isolates the effect of the height of the wing.
- **Two published comparisons exist, both calculated, and they end on opposite choices.** One finds about 3 % more block energy for a high wing with its gear on the body than for a low wing with its gear on the wing: a diagonal of the four schemes. The other finds about 5 % less fuel mass for its high-wing aircraft, which also has another tail and whose gear supports are not stated: its cells cannot be placed. The two percentages are not on one scale.
- **The certification specification gives screens before any preference**: the retention of fuel in an emergency landing, the exits and the means of escape, with their conditions, the clearance of a propeller, landing on water. At 100 seats the exits are a screen for both wings.
- **Three of the five answers are partial**: no manufacturer's reason for a low wing, no figure for what a wing box takes from a cabin or a hold, and no source that compares the two wings paragraph by paragraph.
- **Both options of the record stay open.** The comparison that would separate the height of the wing from the support of the gear is not published: it is the work of `KNU-EWTW-MLG-001-04` and `-05`.

```mermaid
flowchart TB
  subgraph FOUR["The four schemes: height of the wing × support of the main gear"]
    AA["Low wing · gear on the wing<br/>T1, reference"]
    AB["Low wing · gear on the body<br/>no published case"]
    BA["High wing · gear on the wing<br/>no published case"]
    BB["High wing · gear on the body<br/>T1, about 3 % more block energy"]
  end
  AA --- BB
  T2["T2 · low wing against high wing<br/>high wing: gear housed in a ventral fairing<br/>what carries either gear: not stated<br/>the tails differ too"]
  T2 -. "cannot be placed" .-> FOUR
```

## 1. 2026-12-13 — High and low wings in the class and in published comparisons

| | |
|---|---|
| Units | `KNU-EWTW-WVP-001-01`, on the five questions of its brief; it serves `KNOT-EWTW-MLG-001`. Its screens are material for `KNU-EWTW-WVP-001-02`, and its proposals of method for `KNU-EWTW-MLG-001-04` and `KNU-EWTW-MLG-001-05` |
| Accepted | By the authority: the instruction of 2026-12-13 to publish the research of this KNOT in its dossier, and that of 2026-12-14 to publish it as one consolidated report, with what its reviews found integrated and the review documents kept outside the repository. No act of the authority accepts one statement apart from the others, approves a screen as a criterion or prefers a wing position. The section becomes the authority's by the merge of the pull request that carries it (CM-004, rule 20) |
| Read against | Q-plus-A `main` at `bfd66b9246ccdbb098d6ecb7455c108fbd0700f5`. External sources read on 2026-12-13; T1, T2, F3 and two paragraphs of the specification again on 2026-12-14 |

### What we learned

**Question 1 — aircraft of 70 to 130 seats**

1. Both wing positions are in service in the class, with turboprops and with jets (`P1`, recorded). A sample of six types, chosen and not counted: the BAe ATP, low wing, up to 72 passengers (F1), with a main gear that retracts forward into the nacelle (F2); the ATR 72-600, high wing, 72 seats at a pitch of 0.737 m (29 in) or 78 at 0.711 m (28 in) in the layouts that its manufacturer shows (F3; undated, *notice to be verified*); the DHC-8-402, high wing, 76 seats on the aircraft of the report read, with main legs that retract aft into the nacelle bays (F4); the ERJ 190-300, low wing, 100 or 114 passengers, both layouts with the exit pattern I-III-I (F5); the BAe 146-200, high wing, 95 seats on one operator's aircraft (F6, a release through an agency), with two main legs mounted on the fuselage, inside fairings (F7); and the Boeing 737-524, low wing, 8 and 106 seats on one aircraft, while on a 737-59D the cylinder of the strut is attached to wing structure (F8).
2. Where a gear is stowed and what carries it are two facts, and a source read gives one or the other. Stowage: the nacelle, for the low-wing ATP and for the high-wing DHC-8-402. Mounting: the fuselage, for the high-wing BAe 146-200, and wing structure, for the strut of the low-wing 737-59D. A named bay does not say which member carries the gear.
3. One manufacturer gives reasons for a high wing, and for a smaller type: ATR attributes the high wing of the ATR 42-300 to the diameter of the propeller, to debris from unpaved runways and to the loading of freight (F9; undated, *notice to be verified*). One design study gives a split hold and a longer gear for the low-wing turboprop that it sized (T2, calculated). No reason of a manufacturer for a low wing was read.
4. The field lengths and the noise levels read cannot isolate the height of the wing. An ATR 72-600 fact sheet gives 1,279 m at maximum take-off weight, at sea level in the standard atmosphere, and 1,156 m at its 300 NM condition: manufacturer's figures at two weights (F10; undated, *notice to be verified*).

**Question 2 — what the published comparisons find**

5. Two studies compare a high wing with a low wing on a regional aircraft. Both are calculated with conceptual design tools; neither is measured (`P3`).
6. *Balack, Atanasov and Zill, 2023* (T1; DLR, tool openAD). On a 70-seat serial hybrid with ten propellers on electric motors and one gas turbine (T3), a high wing with its main gear mounted on the body, in a fairing, uses about 3 % more block energy over 400 NM, 740.8 km, than a low wing with its gear mounted on the wing. The authors decompose the difference: about +3.0 points for the belly fairing, −0.3 for flap effectiveness and a smaller wing, −0.3 for a smaller empennage and gear, and +0.6 for fuselage mass. They declare two limits and their sign: the gear mass of the high-wing aircraft is likely underestimated, since the method does not tell a gear on the body from a gear on the wing, and its fuselage mass is called optimistic. Both corrections would enlarge the penalty of the high wing. The authors choose the low wing, and among its benefits they name better behaviour in a ditching, the gear integrated in the wing, a lighter fuselage and less uncertainty. They say that the low wing is made possible by the small diameter of the distributed propellers; the text of the paper states no diameter.
7. *Schouten, 2018* (T2; a master's thesis of TU Delft, tool Aircraft Design Initiator). Two aircraft sized for 130 passengers and 13,650 kg of payload: RTP1, low wing and conventional tail, and RTP2, high wing and T-tail, whose landing gear is housed in a ventral fairing (its section 6.1.2, printed page 52). Neither that passage nor any other that was read says what structure carries the gear of either aircraft. The thesis says that the gear of the low-wing RTP1 is the heavier, its legs being longer for the clearance of the propellers (section 6.1.3, printed page 53). High less low: maximum take-off mass 46,340 against 47,040 kg, −700 kg; operating empty mass 24,922 against 25,177 kg, −255 kg; total fuel mass 7,800 against 8,200 kg, −400 kg or −4.88 %. The author presents the high wing with engines on the wing as the most promising of his four configurations, for the travel of the centre of gravity, the design of the gear and the layout of the hold, and says that validation with experimental data is still required. The two aircraft also differ in their tails: it is not an experiment on the height of the wing alone.
8. The fuel difference of T2 has five values, by what is compared: −4.88 % on total fuel mass; −4.21 % on the fuel-burn index of the thesis, 1.82 against 1.90; *approximately 5 %* in the author's words; −4.11 % on the mission fuel mass, 7.0 against 7.3 t at the precision printed; and −5.42 % on total fuel less reserve, −390 kg. Its design range has three values in the thesis: 2,955, 2,960 and 3,000 km.
9. The two studies end on opposite choices, and neither isolates the height of the wing. T1 sets a high wing with its gear mounted on the body against a low wing with its gear mounted on the wing: one diagonal of the four schemes, on which the height of the wing and the support of the gear change together. T2 says where the gear of its high-wing aircraft is housed and, in the passages read, not what carries the gear of either aircraft; its two aircraft also differ in their tails: its two cells cannot be placed among the four schemes. Nor are the two results on one scale. T1 compares the block energy of one mission, T2 the fuel mass of two aircraft that were each sized for a design range: their percentages are not to be set against each other.
10. *Jacobs and Ward, 1935* (T4; measured, in a tunnel). In tests of 209 combinations of a wing and a fuselage the largest drags were for low positions with an acute junction on the upper surface, and fillets improved the low-wing case tested. It measures local interference on simplified models, not a mission.
11. No source read measures a mission penalty for each metre of wing height.

**Question 3 — the centre fuselage**

12. No source read answers this question with a figure. What the sources establish is where four of the six aircraft stow or mount their gear (statements 1 and 2), and the split hold of T2. No source read says what a wing box takes from a cabin or from a hold.

**Question 4 — the certification specification**

13. *Edition.* The paragraphs were read at CS-25 Amendment 25 (C1), with two acceptable means at Amendment 21 (C5), and again in the Agency's online publication, revision of January 2023, which runs to Amendment 27 (C7), with the change information of Amendments 26, 27 and 28 (C2 to C4): of the paragraphs used, the change information of Amendment 26 lists CS 25.807 and CS 25.981, that of Amendment 27 none, and that of Amendment 28 CS 25.563 and CS 25.801. Every figure and term agrees between the two readings. CS 25.810 and CS 25.925 were read once more on 2026-12-14 in the online publication, which lists Amendments 25/4, 25/12, 25/13, 25/17 and 25/18 for the first and Amendment 25/18 for the second. The register reads CS-25 at Amendment 28; the consolidated file of that amendment was not opened.
14. *What each text asks* (`P1`; the words are ours, and a reader who applies a paragraph opens it). CS 25.561(b)(3): separate ultimate inertia cases of 3 g upward, 9 g forward, 3 g sideward on the airframe and 4 g sideward on seats and their attachments, 6 g downward and 1.5 g rearward. CS 25.721(a): where the gear fails under overload in take-off or in landing, the failure is not likely to spill enough fuel to be a fire hazard; the overload acts upward and aft, with a side load inward and outward which, where no better analysis is made, goes up to the greater of 20 % of the vertical load and 20 % of the drag load. CS 25.721(b): in a landing on a paved runway with one or more legs not extended, no rupture spills enough fuel to be a hazard: in an impact under control at a descent of 1.52 m/s, at the maximum design landing weight, with the gear fully retracted and, apart, with every other combination of legs not extended; and in sliding, with up to 20° of yaw when the gear is fully retracted and at 0° for the other combinations. CS 25.721(c): where a nacelle is likely to touch the ground, the overload of its pylon or mount, acting mainly upward and, apart, mainly aft, is assessed for a spill of fuel that would be a fire hazard. CS 25.963(d): a tank holds its fuel under a pressure set by a factor K on the head of fuel: 9 forward inside the fuselage contour and 4.5 outside it, 3 and 1.5 sideward, 1.5 aft, 6 down and 3 up. CS 25.801, at Amendment 28: time afloat and trim sufficient for escape are shown after an unplanned landing on water, even where certification for ditching is not sought. CS 25.807: the exits, in statement 15. CS 25.810: a means to assist descent to the ground at every exit of Type A, B or C that is not over the wing, whatever its height, and at any other exit not over the wing that is more than 1.8 m above the ground with the landing gear extended; from each exit over the wing an escape route with a slip-resistant surface, a width and markings; and a means to reach the ground from every Type C exit over the wing, and from the other types where the place at which the escape route ends is more than 1.8 m above the ground with the gear extended — measured, where the route crosses a flap, with the flap in the take-off or in the landing position, whichever is the higher. CS 25.925: unless a smaller clearance is substantiated, at maximum weight, with the most adverse centre of gravity and the most adverse pitch of the propeller, each propeller keeps at least 0.18 m from the ground on an aircraft with a nose wheel and 0.23 m with a tail wheel, the gear statically deflected, in the level take-off attitude or the taxying attitude, whichever is the more critical; and, apart, a positive clearance in the level take-off attitude with the critical tyres completely deflated and the corresponding strut bottomed. The acceptable means to CS 25.981, as changed at Amendment 26, speak of fairings below tanks that have no second barrier against fuel and fumes, and list the packs of the environmental control system among the equipment to examine. The acceptable means to CS 25.963(d) say what *near the fuselage* means for a tank, and treat a wall shared with the pressure boundary as inside, for the portion concerned. The acceptable means to CS 25.905(d) screen at least 5° forward and aft of the plane of rotation of each propeller.
15. *The exits at 100 seats.* CS 25.807(g) rates each type of exit installed on each side of the fuselage: 45 passenger seats for Type I, 55 for Type C, 35 for Type III. For 41 to 110 seats it asks at least two exits on each side, one of them Type I or larger. One exit on each side is a pair, and the figure belongs to the pair, not to each side: FAA AC 25.807-1 says so of the same sentence of the US rule (C8), and the data sheet of the ERJ 190-300 agrees, with exits I-III-I and a rating of 125 (F5). Two pairs of Type I rate 90 seats for the aeroplane, 10 short of the 100 seats of the eWTW; two pairs of Type C rate 110. At 100 seats the pair of Type I needs a third pair, or larger exits. *Reading of this research, `P3`:* an exit over the wing is one way to supply a third pair, and that is where the height of the wing enters this screen.
16. *How the texts bear differently on the two wings* is answered in part: no source read compares the two wings paragraph by paragraph. Three elements were found. The investigation V2 ends with four safety recommendations, 2020-020 to 2020-023, to EASA and to the FAA, on the marking of the escape route from an exit over the wing and on the 1.8 m criterion. T1 names ditching among its reasons for a low wing. And the acceptable means to CS 25.963(d) define *near the fuselage* for engines on the fuselage too, which bears on a thermal source in the rear fuselage.
17. *Three occurrences* (`P1`, recorded by investigations; none is of the eWTW). At Edmonton in 2014 a DHC-8-402 lost the support of its right main gear on landing; a propeller struck the ground, a section of a blade entered the cabin near row 7, and the airstair door was hard to open with the aircraft rolled (V1). At Exeter in 2019, on an ERJ 190-200, some evacuees turned back from the wing and used the rear slides (V2). On the Hudson, flooding of the aft fuselage took the rear slide-rafts of an A320 out of use; the investigation estimates about 64 persons rescued from the forward slide-rafts and about 87 from the wings and the off-wing ramp-slides (V3). The acceptable means to CS 25.801 let the unplanned case assume calm water and no damage, and in V3 the aft fuselage was breached: a guidance and an event that assume different things.

**Question 5 — distributed propulsors and turbogenerators**

18. Three concept studies give geometry, all calculated (`P3`). A 90-seat battery aircraft with a span of 42 m and propellers of 3.7 m keeps about 44 % of its span for flaps (X1). A separate 90-seat redesign with six propellers and a span of 52 m uses 9° of roll clearance at positive pitch, and its dihedral and the height of its propellers drove the length of the legs (X2). A 40-seat study has eight propulsors of about 350 kW and a turbogenerator of 2.8 MW in one nacelle; its range extender was kept in its nacelle to avoid S-duct inlets, long power cables, fuel lines through the cabin and cabin noise (X3).
19. Two tunnel experiments and one flight measurement (`P1`, measured). A propeller at the tip of a wing, turning inboard-up, gave about 15 % less drag than an inboard one at a lift coefficient of 0.5 and a thrust coefficient of 0.12 (X4). On four wings with two eight-bladed propeller models, the rotation that shields the fuselage depends on the height of the wing, inboard-up for a low wing and inboard-down for a high one in that rig, at axial Mach numbers of 0.7 to 0.85 (N1). In an ATR 72, on 3 November 2021, the levels by seats 9D and 9F were 88 dB(A) at take-off and 81 dB(A) in flight (N2). A study of eight propellers projects about 9 dB between pitch and speed schedules, for about 10 % and 7 % of efficiency (N3; calculated).
20. *Arithmetic, `P3`.* One degree of roll moves a point 5, 10 and 20 m from the roll axis by about 0.087, 0.175 and 0.349 m. So an outboard propeller can set the length of a leg when the inboard one clears. The 20 m is half the working span of the programme, used as a lever only: no station of a propulsor of the eWTW is on record.
21. A supplier's case shows access platforms that fit around the gear under the nacelle of a Q400; it gives no labour figure (X5).

### What follows for the eWTW

No ranking. Each line says what the statements above leave the programme with.

- **Both options stay open on this evidence.** No source read isolates the height of the wing (statements 9 and 11). The record's two options are unchanged.
- **The comparison that would separate height from mounting is not published.** It is the one that the coupling of this KNOT to `KNOT-EWTW-MLG-001` asks for: two wing heights crossed with two gear supports, drawn in `KNU-EWTW-MLG-001-04` and compared in `KNU-EWTW-MLG-001-05`. Of the four schemes T1 holds two, on one diagonal; the cells of T2 cannot be placed (statement 9).
- **The nearest published case is T1** (`P3`, a reading), in class and in architecture: a serial hybrid with distributed propellers and one gas turbine, whose missions bracket the scoring mission of the eWTW. Its result is a calculation with two declared limits, not a figure of the eWTW.
- **The exits are a screen for both options at 100 seats** (statement 15).
- **The pack bay is a case to screen, on three facts that no record holds.** The acceptable means to CS 25.981 describe a class of installation: a fairing below a fuel tank, with no second barrier against fuel and fumes, and equipment such as packs inside it. That the pack bay of `eWTW-PBS-053-200-020` may be such a case is a reading of the programme (`P3`). For each arrangement drawn it depends on whether the fairing lies below a tank, whether the packs are in it, and whether a second barrier exists. The text names no aircraft and forbids nothing.
- **The frame of the drawings is a matter of `KNOT-EWTW-DAT-001`.** A right-handed convention, X aft, Y starboard, Z up, is a candidate for them; that KNOT holds the question, and its research found the one frame on record to be left-handed.

### Arithmetic

Inputs, formulas and results of the figures that this page derives. A reader can repeat each on a calculator.

| Figure | Inputs | Formula | Result |
|---|---|---|---|
| Distance of the mission of T1 | 400 NM; 1.852 km to the nautical mile | 400 × 1.852 | 740.8 km |
| Seat pitch of the ATR 72-600 | 29 in and 28 in; 0.0254 m to the inch | 29 × 0.0254; 28 × 0.0254 | 0.7366 m and 0.7112 m |
| T1, sum of the four contributions | +3.0, −0.3, −0.3, +0.6 points | sum | +3.0 points |
| T2, maximum take-off mass | 46,340 and 47,040 kg | high − low | −700 kg |
| T2, operating empty mass | 24,922 and 25,177 kg | high − low | −255 kg |
| T2, total fuel mass | 7,800 and 8,200 kg | (high − low) ÷ low | −400 kg, −4.88 % |
| T2, fuel-burn index | 1.82 and 1.90 | (high − low) ÷ low | −4.21 % |
| T2, mission fuel mass | 7.0 and 7.3 t | (high − low) ÷ low | −4.11 % |
| T2, total fuel less reserve | 7,800 − 990 and 8,200 − 1,000 kg | (high − low) ÷ low | −390 kg, −5.42 % |
| Exits, two pairs of Type I | 45 seats for each pair; 100 seats | 2 × 45; 100 − 90 | 90 seats; 10 short |
| Exits, two pairs of Type C | 55 seats for each pair | 2 × 55 | 110 seats |
| Roll of one degree | arms of 5, 10 and 20 m | arm × sin 1° | 0.087, 0.175 and 0.349 m |

### Not carried, and why

Two items of the sources stay out of the statements. They are kept here because each would matter if confirmed.

| Item | Why it is not carried | What would settle it |
|---|---|---|
| Eight component masses of T2, in kg, low wing then high wing: fuselage 6,555 and 6,874; main wing 3,622 and 3,645; each main gear 688 and 637; nose gear 399 and 370. Their differences sum to +211 kg, against −255 kg of operating empty mass: a residual of −466 kg. If they stand, wing, body and gear alone would reverse the sign of the empty-mass comparison | They come from the text layer of two plots, on printed pages 105 and 111 of the thesis, not from a table, and nobody has looked at the plotted labels | A reader who opens the two pages and reads the labels |
| A propeller diameter of 2.6 m for the aircraft of T1 | The text of the paper states no diameter. Its figure 3 carries a callout of Ø 2.6 m beside a propeller of the high-wing drawing, by one reading | A statement of the authors, or the figure seen by another reader |

### Limits

- **How the sources were read.** Through a fetch service that returns an account of a page and not the page: no page image and no chart was seen, and a number can be mis-stated by such a service. A reader who needs a passage opens the source.
- **Read once.** Most statements were read at their source by two independent readers. Read by one: the limits, the choice and the reasons of the authors of T1 (statement 6); the conclusion of the author of T2 and its mission-fuel column (statements 7 and 8); the reading of the exit rating as a rating of a pair, with its two sources (statement 15); the three elements of statement 16; and the reasons of the last sentence of statement 18.
- **Three answers are partial.** Question 1: no reason of a manufacturer for a low wing. Question 3: no figure for what a wing box takes from a cabin or from a hold. Question 4: no source that sets the two wings side by side paragraph by paragraph, and no occurrence on water of a high-wing type of the class.
- **Not read.** CS 25.863, 25.811, 25.812(g) and (h), 25.994 and 25.901(a) and (b); AMC 20-128A, on the fragments of a rotor; the consolidated file of Amendment 28. No statement above rests on them.
- **Undated sources.** By the ruling of 2026-11-30 a source whose edition is not identified carries *notice to be verified*: the manufacturer's pages F3, F9 and F10, and the brochure of X3. One specification sheet was excluded for its notice, and nothing was taken from it.
- **A sample, not a census.** Six types; type-certificate data sheets state seats for every type of the class, so a census by type is feasible. Whether the unit asks one is the authority's.
- **Leads, found and not read.** None is evidence until read. T. Schouten, M. Hoogreef and R. Vos, *Effect of Propeller Installation on Performance Indicators of Regional Turboprop Aircraft*, AIAA SciTech 2019, <https://doi.org/10.2514/6.2019-1306>, by the author of T2 with his supervisors. F. Nicolosi, S. Corcione, V. Trifari and A. De Marco, *Design and Optimization of a Large Turboprop Aircraft*, Aerospace 8(5), 2021, <https://doi.org/10.3390/aerospace8050132>. T. Mahieu, *Regional Aircraft Design Space Exploration*, master's thesis, TU Delft, 2016. And the final report of the Italian board ANSV on the ATR 72 registered TS-LBB, which ditched off Palermo on 6 August 2005, a high-wing type of the class on water: <https://ansv.it/en/capo-gallo-palermo-sicily-atr-72-registration-marks-ts-lbb/>.

## Sources

External sources, each with its address. The programme's own records are cited where they are used.

| Key | Source | Address |
|---|---|---|
| F1 | UK AAIB, Aircraft Accident Report 1/2007, British Aerospace ATP G-JEMC, section 1.6.2, printed page 14 | <https://assets.publishing.service.gov.uk/media/5422f89840f0b6134600074d/G-JEMC.pdf> |
| F2 | UK AAIB, BAe ATP G-BUUP, Bulletin 9/1998, EW/C97/8/2, description of the main landing gear | <https://assets.publishing.service.gov.uk/media/5422fdb740f0b613460009dd/dft_avsafety_pdf_502437.pdf> |
| F3 | ATR, page of the ATR 72-600, seating layouts; and company profile, aircraft family. Undated | <https://www.atr-aircraft.com/regional-mobility/regional-aircraft/atr-72-600/> · <https://www.atr-aircraft.com/wp-content/uploads/2020/12/Company-Profile-EN.pdf> |
| F4 | Swiss STSB, final report 2245, DHC-8-402 9A-CQC, sections 1.6.1 and 1.6.2.1, page 16 | <https://www.sust.admin.ch/inhalte/AV-berichte/2245_e.pdf> |
| F5 | UK CAA, type-certificate data sheet `UK.TC.A.00071`, issue 10, 28 January 2026, ERJ 190-300, pages 27 and 29 | <https://www.caa.co.uk/Documents/Download/3934/ca692457-336e-4190-840e-cd26cf498935/3880> |
| F6 | Jota Aviation through Emerald Media, *Jota Aviation welcomes its first jet aircraft*, 10 October 2014: a release through an agency | <https://www.emeraldmedia.co.uk/5/news/1337/jota-aviation-welcomes-its-first-jet-aircraft/> |
| F7 | UK AAIB, BAe 146-200 D-AMGL, Bulletin 5/2016, EW/C2015/08/02, printed page 53 | <https://assets.publishing.service.gov.uk/media/5a81ba36e5274a2e8ab55893/AAIB_Bulletin_5-2016.pdf> |
| F8 | US NTSB, docket DCA09MA021, Structures Group factual report, 10 June 2009, page 2; and UK AAIB, Boeing 737-59D G-BVKC, Bulletin 4/2005, EW/C2004/02/03 | <https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=.PDF&FileName=Structures+7+-+Factual+Report+of+Group+Chairman+%28with+5+embedded+photos%29-Master.PDF&ID=40314603> · <https://assets.publishing.service.gov.uk/media/5a7d810f40f0b64fe6c241d5/Bulletin_4-2005.pdf> |
| F9 | ATR, *A history of innovation*, High wings and sawmills. Undated; it speaks of the ATR 42-300 | <https://www.atr-aircraft.com/innovation/a-history-of-innovation/> |
| F10 | ATR, fact sheet of the ATR 72-600, airfield performance, page 2. Undated; manufacturer's values | <https://www.atr-aircraft.com/wp-content/uploads/2020/07/Factsheets_-_ATR_72-600.pdf> |
| T1 | P. Balack, G. Atanasov and T. Zill, *Architectural Trade-offs for a Hybrid-Electric Regional Aircraft*, EUCASS 2023, DOI 10.13009/EUCASS2023-463, section 4.1, pages 3 and 4, figures 3 and 4 | <https://elib.dlr.de/197732/1/EUCASS2023-463.pdf> |
| T2 | T. J. E. Schouten, *Assessment of Conceptual High-Capacity Regional Turbopropeller Aircraft*, master's thesis, TU Delft, April 2018: sections 6.1.2 and 6.1.3, table 6.3, appendices H and I | <https://repository.tudelft.nl/file/File_34be7de6-3057-47de-96e5-83fd9ec53ef3> |
| T3 | R. Schaber, J. Schroeter and F. Armbrüster, *The TELEM Hybrid Electric Propulsion System*, German Aerospace Congress 2024, document 630086, page 1: scope of the project only | <https://www.dglr.de/publikationen/2025/630086.pdf> |
| T4 | E. N. Jacobs and K. E. Ward, *Interference of Wing and Fuselage from Tests of 209 Combinations in the NACA Variable-Density Tunnel*, NACA Report 540, 1935 | <https://ntrs.nasa.gov/api/citations/19930091613/downloads/19930091613_Update.pdf> |
| V1 | TSB of Canada, report A14W0177, right main landing gear collapse, C-GGBF, event of 6 November 2014, published 6 April 2016. Read on the page of the report | <https://tsb.gc.ca/eng/rapports-reports/aviation/2014/a14w0177/a14w0177.asp> |
| V2 | UK AAIB, ERJ 190-200 LR G-FBEJ, AAIB-25591, Bulletin 10/2020, event of 28 February 2019 | <https://assets.publishing.service.gov.uk/media/5f5a01b18fa8f5106c6c425d/ERJ_190-200_LR_G-FBEJ_10-20.pdf> |
| V3 | US NTSB, AAR-10/03, US Airways 1549, Hudson River, 2010, section 2.10.3.1.1, printed page 107 | <https://www.ntsb.gov/investigations/AccidentReports/Reports/AAR1003.pdf> |
| C1 | EASA, CS-25 Amendment 25, 1 July 2020, Book 1 | <https://www.easa.europa.eu/en/downloads/116279/en> |
| C2 | EASA, change information of CS-25 Amendment 26, 22 December 2020: Type III on page 3, AMC 25.981(a) on pages 65 and 66 | <https://www.easa.europa.eu/sites/default/files/dfu/change_information_cs-25_amdt_26.pdf> |
| C3 | EASA, change information of CS-25 Amendment 27, 6 December 2021 | <https://www.easa.europa.eu/sites/default/files/dfu/change_information_-_cs-25_amendment_27.pdf> |
| C4 | EASA, change information of CS-25 Amendment 28, 19 December 2023, pages 6 to 14 and 20 to 23 | <https://www.easa.europa.eu/sites/default/files/dfu/change_information_-_cs-25_amendment_28.pdf> |
| C5 | EASA, CS-25 Amendment 21, 27 March 2018, Book 2: AMC 25.905(d) and AMC 25.963(d) | <https://www.easa.europa.eu/sites/default/files/dfu/CS-25%20Amendment%2021.pdf> |
| C7 | EASA, Easy Access Rules for Large Aeroplanes (CS-25), online publication, revision of January 2023, pages 19, 25, 27, 32 and 33 | <https://www.easa.europa.eu/en/document-library/easy-access-rules/online-publications/easy-access-rules-large-aeroplanes-cs-25?page=27> |
| C8 | FAA, Advisory Circular 25.807-1, *Uniform Distribution of Exits*, 13 August 1990 | <https://www.faa.gov/documentLibrary/media/Advisory_Circular/AC25.807-1.pdf> |
| X1 | D. Keller, N. Bier, R. de Vries and R. E. Wolleswinkel, *Aerodynamic Assessment of a Propeller-Driven, Battery-Electric Large Transport Aircraft with Distributed Propulsion*, EUCASS 2025, pages 4, 5, 8 and 9 | <https://elib.dlr.de/217540/1/EUCASS_FP0280_2506120932.pdf> |
| X2 | R. de Vries et al., *Conceptual Redesign of a 90-Seater Battery-Electric Aircraft*, AIAA 2025, DOI 10.2514/6.2025-3153, figure 5 and section IV.E | <https://elysianaircraft.com/wp-content/uploads/Conceptual-Redesign-of-a-90-Seater-Battery-Electric-Aircraft.pdf> |
| X3 | IMOTHEP consortium, *Getting Hybrid Electric*, final brochure, pages 10 and 11, date not confirmed; and G. Atanasov, DLR, *A Radical Regional Aircraft Concept in IMOTHEP*, 23 July 2025, slide 6 | <https://www.imothep-project.eu/files/IMOTHEP_Final-brochure.pdf> · <https://elib.dlr.de/218995/1/Atanasov_REG-RAD_Lessons_Leaned.pdf> |
| X4 | T. Sinnige et al., *Wingtip-Mounted Propellers*, Journal of Aircraft 56(1), 2019, pages 295 to 312, DOI 10.2514/1.C034978: the abstract | <https://repository.tudelft.nl/record/uuid%3A869c23a3-8b06-4990-a66c-12661272f9bb> |
| X5 | SafeSmart Aviation, *WestJet Encore*: a supplier's account | <https://www.safesmartaviation.com/westjet-encore/> |
| N1 | J. H. Dittmar, NASA, *An Experimental Investigation of Reducing Advanced Turboprop Cabin Noise by Wing Shielding*, NASA-TM-87112, 1986: the abstract | <https://ntrs.nasa.gov/citations/19860015747> |
| N2 | B. Müller et al., *Measurement of Noise and Indoor Climate on Board a Turboprop Airplane Flight*, ICAS 2022-0115, pages 7 and 8 | <https://www.icas.org/icas_archive/ICAS2022/data/papers/ICAS2022_0115_paper.pdf> |
| N3 | G. Margalida et al., *Performance Analysis of Distributed Propellers*, AIAA 2025, DOI 10.2514/6.2025-3086, printed page 9 | <https://pure.tudelft.nl/ws/portalfiles/portal/254668041/margalida-et-al-2025-performance-analysis-of-distributed-propellers-efficiency-and-noise-trade-offs-in-full-electric.pdf> |
