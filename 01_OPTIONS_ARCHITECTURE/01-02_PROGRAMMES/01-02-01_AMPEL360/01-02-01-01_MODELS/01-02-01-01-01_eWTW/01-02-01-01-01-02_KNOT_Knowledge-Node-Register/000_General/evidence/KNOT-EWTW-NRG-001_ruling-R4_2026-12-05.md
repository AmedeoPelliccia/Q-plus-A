# Decision record — ruling R4 of the energy carrier: the take-off power of the screenings is a demand at the shafts of the propulsors

| | |
|---|---|
| KNOT | `KNOT-EWTW-NRG-001` Energy carrier |
| Ruling | R4, of 2026-12-05 |
| Authority | AM.PEL — architecture authority |
| Given | On 2026-12-05, after the review of the same day: the ratification in Italian, the text of the decision in English. Recorded here by Claude on 2026-12-06 |
| Ratified | By the merge of the pull request that carries this record |

On 2026-12-05 the authority decided where the take-off power of the screenings stands and what it is called: a demand, at the shafts of the propulsors. The coefficient stays an assumption. With the same act the authority decided the seven assumptions of the review of that day. The ruling scores no option and fixes no quantity.

**Safety first.** The ruling fixes a boundary for a figure of first order. It sizes nothing. The cases that size a generation system for safety are not computed in any record: take-off on a hot day, from a high field and with one unit lost, and the climb. No count of units in this change is a quantity of the product.

---

## The decision, as the authority gave it

The text to record, in English as given:

> For LC-A screening, `takeoff_kw_per_kg` denotes the total mechanical power **required at the propulsor input shafts at take-off**, summed over all propulsors and divided by the take-off mass of the case being evaluated. Use 0.20 kW/kg as the nominal screening assumption and 0.16–0.25 kW/kg for sensitivity.
>
> For each technology set, derive generator-terminal demand using that set’s electrical-chain efficiency and turbine-shaft demand using the generator efficiency. State the assumed take-off efficiencies, the contribution of storage and the electrical loads included. Compare demand with each component’s available rating at the same physical boundary and operating condition.

The words that came with it, in Italian as given:

- «Ratifico la convenzione LC-A agli alberi dei propulsori e approvo A1–A7 con l’effettività indicata sotto.»
- «La parola da usare è **domanda**. La potenza *disponibile* si determina dal rating del componente nelle condizioni considerate. Il confine è deciso. Il coefficiente `0,20 kW/kg` conserva `basis: assumption`: il confronto con i bimotori sostiene l’ordine di grandezza, mentre il decollo caldo, in quota e con un’unità persa restano casi da calcolare per l’architettura eWTW.»

The record of the KNOT carries the text of the decision as the statement of the ruling, in the same words, without the marks of emphasis and of code. `LC-A` is the lifecycle phase of the KNOT. *The propulsor input shafts* of the ruling are *the shafts of the propulsors* of the screenings. The words of the authority are transcribed without the links that came with them.

## What was open

- **The figure named no shaft.** Assumption A10 of the [mission screening](MSN-EWTW-NRG-001/README.md), 0.3.0, read: *Take-off shaft power is a fixed power for each kilogram of take-off mass.* The screening counted its motors and its turbogenerators against the same megawatts, so the loss of the electric chain between them was in neither count.
- **Its band is that of two turboprops.** The band, 0.16 to 0.25 kW for each kilogram, comes from the take-off power in shaft horsepower of two turboprops of the class for each kilogram of their maximum take-off mass: 0.16 for one, and 0.23 and 0.26 for the other at normal and at maximum take-off power ([research record of the cruise point](KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md), statements 1 and 2).
- **The records did not settle the boundary.** The review of 2026-12-05 therefore gave each share of the take-off power three times in the [screening of the cruise points](CRP-EWTW-CRZ-001/README.md), 0.3.1: with the figure read at the shafts of the propulsors, at the terminals of the generators and at the shafts of the gas turbines. At the slowest candidate cruise point the cruise referred to sea level was 98, 109 or 112 % of the take-off power by reading, so the conclusion changed with the reading.

## What the ruling fixes, and what it leaves

| | Fixed by the ruling | Left as it stood |
|---|---|---|
| The boundary | The shafts of the propulsors: the total mechanical power required there at take-off, summed over all propulsors | — |
| The word | Demand. What a component can give is its rating at the conditions considered | The ratings on record, 750 kW for a motor and 1,000 kW for a turbogenerator, and their boundaries, which no record documents |
| The coefficient | What it is divided by: the take-off mass of the case being evaluated | Its value: 0.20 kW/kg nominal and 0.16 to 0.25 for sensitivity, `basis: assumption` |
| The method | For each technology set, the demand at the terminals of the generators by the electric chain of that set, and the demand at the shafts of the gas turbines by the generator efficiency. The efficiencies at take-off, the contribution of storage and the loads included are stated. A demand is set against a rating at the same boundary and operating condition | Take-off on a hot day, from a high field and with one unit lost: cases to be computed for the architecture of the eWTW |

## What the analyses state, as the ruling asks

| To be stated | As the analyses state it | Basis |
|---|---|---|
| The efficiencies at take-off | Those of the cruise: the electric chain of each technology set, 0.90 or 0.93, and generators at 0.97 | Assumption |
| The contribution of storage | None: the generators supply all the demand | Assumption. Whether a battery takes the peaks is the question of `KNOT-EWTW-STO-001` |
| The electrical loads included | None beyond propulsion | Assumption. The loads of the systems are not in the screenings |
| The boundary of the rating of a motor | The shafts of the propulsors | Assumption |
| The boundary of the rating of a turbogenerator | The terminals of the generators | Assumption |

These are the conditions under which the authority confirmed the values below: «Con tutta la domanda propulsiva a carico della generazione, rendimento del generatore `0,97` e rendimenti di catena del rispettivo set applicati anche al decollo, confermo».

## The demand by technology set

At the working reference of ruling R2 of `KNOT-EWTW-CRZ-001`, 31,000 ft and 360 kt, by the [turbogenerator figures](TGF-EWTW-GEN-001/README.md), 0.2.0:

| Technology set | Take-off mass | Electric chain | Demand at the shafts of the propulsors | Demand at the terminals of the generators | Demand at the shafts of the gas turbines |
|---|---|---|---|---|---|
| `T0` Nominal chain, airframe technology of the reference | 50,025.9 kg | 0.90 | 10.01 MW | 11.12 MW | 11.46 MW |
| `T1` Baskets of the ICAO experts for 2037 | 39,138.5 kg | 0.90 | 7.83 MW | 8.70 MW | 8.97 MW |
| `T2` Favourable chain and composite airframe | 38,205.7 kg | 0.93 | 7.64 MW | 8.22 MW | 8.47 MW |

The research brief of 2026-11-24 gave 7.9 to 10.0 MW at take-off, with no boundary. Its upper end equals the demand of `T0` at the shafts of the propulsors to one decimal, and its lower end is nearest to that of `T1`, which it does not reproduce: two technology sets, not an interval for one aircraft. The authority: «Il **7,9 MW** resta attribuito al brief storico con origine aperta. Il valore T1 riproducibile è **7,83 MW**.» The figure is kept in the input of the turbogenerator figures as a historic one and enters no result.

## The size the cruise asks, over the take-off demand

The authority named the quantity, «rapporto tra taglia richiesta dalla crociera e domanda al decollo», «indicando sempre punto e metodo». It is the maximum rated power at sea level that the cruise of a technology set asks, over the take-off demand of the same set, both at the shafts of the gas turbines.

| Technology set | By the two published tables, at 30,000 ft and 350 kt | The same carried to 31,000 ft and 360 kt by the shape of the rule, a hypothesis | By the rule alone, at 31,000 ft and 360 kt |
|---|---|---|---|
| `T0` | 1.44 | 1.48 | 1.60 |
| `T1` | 1.47 | 1.51 | 1.63 |
| `T2` | 1.44 | 1.48 | 1.60 |

The first two columns give the lower of the two tables. The authority: «I rapporti minimi **1,47 per T1** e **1,44 per T0** sono corretti confrontando crociera e decollo **dello stesso set**, quando la taglia richiesta dalla crociera si ricava dalle tabelle a **30.000 ft e 350 KTAS**. Trasferendo quei dati a **31.000 ft e 360 KTAS** con la legge ipotizzata, i rapporti diventano **1,51 per T1** e **1,48 per T0**.» With the demand at 0.25 kW for each kilogram, the unfavourable end of its band, the lowest ratio by the tables is 1.15. The ratio is not a margin: it sets two demands side by side at sea level on a standard day, with every unit running and the efficiencies of the cruise.

## The counts, as conditional results

| Mission | Demand at the shafts of the propulsors | Demand at the terminals of the generators | Motors of 750 kW | Turbogenerators of 1,000 kW | Turbogenerators in issue 0.3.0 |
|---|---|---|---|---|---|
| S | 8.1 MW | 9.0 MW | 11 | 9 | 9 |
| M | 8.4 MW | 9.3 MW | 12 | 10 | 9 |
| L | 8.8 MW | 9.8 MW | 12 | 10 | 9 |

The authority: «Si ottengono **11/12/12 motori** e **9/10/10 turbogeneratori** se i 750 kW sono disponibili al confine meccanico adottato per il motore e i 1.000 kW ai morsetti del turbogeneratore. Autorizzo a registrare questi conteggi come **risultati condizionali**. I confini dei due rating restano da documentare prima di fissare quantità nel PBS.»

The mission screening, 0.4.0, prints the counts with that condition, and no quantity enters the product breakdown on them.

## Effectivity

- **From this act the reading at the shafts of the propulsors is the convention for new calculations.** The mission screening, 0.4.0, names the boundary in assumption A10 and in its input, and its tool fails if this ruling is not complete in the record of the KNOT.
- **The three readings stay on record.** The screening of the cruise points, 0.3.2, keeps them in both tables, marks the one at the shafts of the propulsors as the convention, and says under the table of the gas turbines where the cruise referred to sea level is below the take-off demand: at the slowest point, 98 %, and not at the three others, 142, 156 and 261 %.
- **Records dated before this act are kept as issued.** Where they say that the take-off power names no boundary, or give a result by reading, they describe the state before the ruling: the two records of the generation architecture, the review record of 2026-11-24 of the cruise point, the record of the chain of 2026-12-01, and the dated notes of the two READMEs.

## The seven assumptions of the review of 2026-12-05

The review of pull request 89 ended with seven assumptions of the reviewer, put to the authority in a note outside the repository, `EWTW-RVW-ARB-001`. The authority decided each. The second column is the assumption as the reviewer put it, and the third the decision, in the words of the authority.

| | Assumption of the reviewer | Decision of the authority |
|---|---|---|
| A1 | No new version for the fixes of the review: the amendment is recorded in row 0.11.33 of the register, row 0.3.40 of the model and row 0.3.1 of the screening of the cruise points | «**Approvata per il riesame della #89.** Le righe 0.11.33, 0.3.40 e 0.3.1 documentano l’emendamento alla proposta in revisione. La convenzione sul decollo avrà un proprio atto datato nella nuova PR.» |
| A2 | The tool also prints the reading at the shafts of the propulsors, which the audit had not asked for | «**Approvata.** La lettura agli alberi dei propulsori rende esplicita l’interpretazione sostenuta da A10 e mostra il cambio di esito a P1.» |
| A3 | The three readings hold for the table of the electrical power too | «**Approvata.** Lo stesso valore di decollo entra in entrambe le tabelle. Le tre letture vanno conservate in entrambe per rendere riproducibile il confronto storico.» |
| A4 | An amended note carries both dates, *Note of 2026-12-01, amended in review on 2026-12-05*; a new note carries *Note of 2026-12-05* | «**Approvata.** La doppia data identifica l’origine di una nota emendata. La sola data del 5 dicembre identifica un’annotazione introdotta quel giorno.» |
| A5 | The cell of `KNOT-EWTW-GEN-001` in the table of the configuration decisions of the model README is qualified, though the first commit had not touched it | «**Approvata.** La cella *What is on record* è un punto d’ingresso al KNOT. Deve distinguere il risultato tabulato a 30.000 ft e 350 KTAS da quello trasferito al riferimento eWTW.» |
| A6 | The assumption of `KNOT-EWTW-GEN-001` on *every candidate cruise point* takes a note, and its text goes between quotes in the YAML | «**Approvata.** La nota qualifica correttamente *every candidate cruise point*. Gli apici YAML sono appropriati e il valore deve continuare a essere letto come un’unica stringa.» |
| A7 | No reading is chosen, and none is marked as preferred, in any record | «**Approvata per lo stato storico di #89 e #90.** Le tre letture restano a verbale. Dall’atto che recepisce questa ratifica, la lettura agli alberi dei propulsori diventa la convenzione per i nuovi calcoli.» |

On A5: the column of that cell is headed *Meanwhile*. The note of the reviewer called it *What is on record*, a name that no file of the repository holds, and the words of the authority keep it. The cell now tells the result tabulated at 30,000 ft and 350 kt from the one carried to the working reference, as the decision asks.

## What this ruling does not do

- It scores and excludes no option, and it changes the state of no KNOT and of no KNU. `KNOT-EWTW-NRG-001` stays deferred to `KNOT-EWTW-STO-001` by ruling R3.
- It fixes no number of propulsors, of motors or of turbogenerators, and no rating. Those are the questions of `KNOT-EWTW-PRP-001` and of `KNOT-EWTW-GEN-001`.
- It does not change the coefficient, and it does not make it more than an assumption.
- It does not settle whether a battery takes the take-off peak. By the convention, at first order and with the generators alone on the take-off, the take-off is the larger demand of the gas turbines at the slowest candidate cruise point and the cruise at the three others; for the generators and the motors the take-off is the larger demand at every point. A battery lowers the power asked of the gas turbines at take-off wherever it supplies part of it, and their rating only where the take-off sets it.
- It approves no criterion and sets no readiness level.

## Checked before recording

- `tools/mission_closure.py` 0.4.0 takes this ruling alone as the act behind the boundary: it fails when its input names another act, or when the record of the KNOT does not hold this ruling, complete and with the date the input gives. Its tests remove the ruling, make it provisional, change its date, and name the ruling of another KNOT and another complete ruling of this one, and each is refused.
- `tools/cruise_points.py` 0.3.2 sets each machine against the demand on its own boundary, as the mission screening states it. A test gives a quarter of the demand to storage and 300 kW of other loads to the generators at take-off, and the larger demand of the gas turbines at the slowest point passes from the take-off to the cruise.
- `tools/knot_check.py` accepts the register with the ruling, and reports no provisional ruling.
- The values that the authority confirmed are those the tools give from the inputs on record: the three rows of the demand by technology set, the four ratios, and the two triples of counts. The tests of `tools/turbogenerator_figures.py` and of `tools/mission_closure.py` compute them again by hand.
- A test computes again the mass, the electric chain and the cruise power of each technology set by the screening of the configurations.
