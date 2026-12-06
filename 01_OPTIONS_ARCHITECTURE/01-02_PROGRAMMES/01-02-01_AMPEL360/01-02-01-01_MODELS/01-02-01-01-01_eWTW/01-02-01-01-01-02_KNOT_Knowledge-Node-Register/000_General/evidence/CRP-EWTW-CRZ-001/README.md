# CRP-EWTW-CRZ-001 — Screening of the candidate cruise points

**Version:** 0.3.2 · **Date:** 2026-12-06 · **Status:** third issue, amended, proposed
**For:** `KNOT-EWTW-CRZ-001`, `KNU-EWTW-CRZ-001-02` Mission screening by cruise point. Its section on the gas turbines also serves `KNU-EWTW-GEN-001-02`, and its section on the carbon dioxide metric `KNU-EWTW-CRZ-001-04`
**Input:** [`cruise-points.yaml`](cruise-points.yaml), and the mission screening [`MSN-EWTW-NRG-001`](../MSN-EWTW-NRG-001/README.md), which is read and not changed
**Checked by:** [`tools/cruise_points.py`](../../../../../../../../../tools/cruise_points.py)

Four candidate cruise points, and what each costs at first order: time, fuel, power, the size of the gas turbines, the carbon dioxide metric, compression of the cabin air and insulation margin. The points come from the [research record](../KNOT-EWTW-CRZ-001_cruise-point_2026-11-15.md) of the cruise point. Two are the maximum cruise of the turboprops of the class in service, one is the point of a design study, one is the Mach of the charts of the reference jet.

This is a screening. It recommends no point and states no conformity with any rule.

*Note of 2026-11-18.* The authority has set the objective at 26 % below the new-type level, and beyond ([record](../KNOT-EWTW-CRZ-001_objective-and-premises_2026-11-18.md)). Item 7 and the section on the metric measure against the former objective, 11 % below. The [screening of the configurations](../CFG-EWTW-AER-001/README.md) gives each point its own polar and each option its own empty mass, and takes the metric at the best lift-to-drag ratio: it replaces items 2 and 7. This screening is kept as issued.

*Note of 2026-11-26.* The research on the gas turbine has returned ([record](../KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md)). Two published tables give the power of turboshaft engines of 5.6 MW against altitude and speed, to 30,000 ft and 350 kt. At 25,000 and 30,000 ft they give 1 to 20 % more than the rule of item 6, when the sea-level figure is the take-off rating; a power referred to sea level has to name its rating, which the rule cannot do. At 30,000 ft and 350 kt the cruise of the working reference of 2026-11-24 still asks more turbine than its take-off. The sheet of point `P2` gives a rating and no altitude, and none was found. The tables are in the [turbogenerator figures](../TGF-EWTW-GEN-001/README.md). This screening is kept as issued.

*Note of 2026-12-01, amended in review on 2026-12-05.* Issue 0.3.1 corrects one boundary. The table of the gas turbines took the power at the terminals of the generators for the power of the gas turbines; it now gives both, and applies the rule to the power at the shafts, with generators at 0.97, an assumption counted with the others. The megawatts of item 6 are at the terminals: at the shafts the cruise referred to sea level is 9.9, 14.3, 15.7 and 26.9 MW, 3.1 % more. The shares of the take-off power in items 3 and 6 read the take-off figure of the mission screening at the terminals of the generators. The records do not settle where it stands: assumption A10 of that screening calls it a shaft power and names no shaft; the same figure counts its motors and its turbogenerators; and its band is the take-off power of two turboprops for each kilogram (limits, below). The tables therefore give each share three times. Read at the shafts of the gas turbines, the shares of item 6 are 112, 163, 178 and 299 %. Read at the shafts of the propulsors they are 98, 142, 156 and 261 %, and those of item 3 are 54, 71, 73 and 99 % where the table had 60, 79, 81 and 111 %. So what items 3 and 6 mean for the sources holds by reading: the cruise sizes the gas turbines at the three faster points on each of the three readings, and at the slowest point on two of them; and at the jet point the cruise asks 99 to 114 % of the take-off power. At the working reference the cruise asks more turbine than the take-off on each reading: the note of 2026-11-26 above holds, and the [record](../KNOT-EWTW-GEN-001_turbogenerator-efficiency-and-altitude_2026-11-26.md) has the figures. Fuel, masses and metric do not change.

*Note of 2026-12-06, on ruling R4, amended in review on 2026-12-06.* The boundary is decided. [Ruling R4](../KNOT-EWTW-NRG-001_ruling-R4_2026-12-05.md) of `KNOT-EWTW-NRG-001`, of 2026-12-05, makes the take-off power of the mission screening a demand at the shafts of the propulsors. Issue 0.3.2 reads that from the mission screening, 0.4.0, and sets each machine against the demand on its own boundary, with the storage share and the other loads which that screening states for the take-off: the generators at their terminals, the gas turbines at their shafts, the motors at the shafts of the propulsors. Each table has that comparison in one column, marked as the convention. The three readings of the review are kept beside it, so that their comparison can be made again: they take the bare figure, and nothing stated for the take-off moves them. The mission screening states no storage and no other load, so the column of the convention repeats the first reading and no figure changes. By the convention the shares of item 3 are 54, 71, 73 and 99 %, and those of item 6 are 98, 142, 156 and 261 %. Items 3 and 6 are kept as issued. As first proposed, the issue marked the first reading itself as the convention. That holds only while the generators alone supply the take-off: with 25 % of the demand from storage and 300 kW of other loads at take-off, both of which the mission screening admits, the size the cruise asks of the gas turbines at `P1` is 125 % of their take-off demand, and the first reading still gives 98 %.

---

## What it shows

1. **Time.** On the requirement mission the jet point spends 144 minutes at cruise speed, against 180 at the fastest propeller point in service and 236 at the slowest. These are times at cruise speed, not block times.
2. **Fuel.** The screening can show one difference only, that of the propulsor efficiency. With a fan at 0.76 against a propeller at 0.85, the jet point loads 7,727 kg on the requirement mission against 6,839 kg, 13 % more, and takes off at 45.0 t against 44.1 t. The mission closes at every point at nominal values.
3. **Power: the cruise asks about as much as the take-off.** At the jet point the cruise asks 111 % of the nominal take-off power of the mission screening. At the two fast propeller points it asks about 80 %, and at the slow one 60 %. The check on a published point says the model is low: the Dash 8-400 uses 86 % of its take-off power at maximum cruise, and the model gives 72 % of the cruise power its sheet publishes.
4. **Cabin.** With the cabin at 8,000 ft, the pressure ratio of the compression goes from 1.6 at 20,000 ft to 3.2 at 35,000 ft. The ideal work on each kilogram of outside air goes from 37 to 85 kJ, 2.3 times.
5. **Insulation.** On the specimens measured, the inception voltage of partial discharge left at the cruise altitude is 82 % of its sea-level value at the lowest point and 70 % at the highest.
6. **Gas turbines.** The [research](../KNOT-EWTW-GEN-001_generation-architecture_2026-11-15.md) on the generation architecture gives no fall of power with altitude. The screening therefore states a rule and declares it an assumption: a gas turbine takes in air in proportion to the total pressure over the root of the total temperature, and gives the same work for each kilogram. The air flow at the four points is 56, 50, 47 and 38 % of that at sea level and at rest. The cruise power referred to sea level is then 9.6, 13.9, 15.3 and 26.1 MW, which is 109, 158, 173 and 290 % of the take-off power.
7. **Carbon dioxide metric.** The authority took the most stringent of the carbon dioxide requirements in law as the minimum objective of the aircraft: today 11 % below the new-type limit of ICAO Annex 16, Volume III, which is 0.60 kg/km at the take-off mass of the requirement mission. With an assumed cabin of 75 m², the screening gives 0.73 kg/km at the propeller points and 0.84 at the jet point: 23 % and 39 % above the objective. No point meets it at nominal values. The product of the efficiencies and of the lift-to-drag ratio is 4.02 where 4.92 is needed; the favourable values of the mission screening give 5.89.

**What items 3 and 6 mean for the sources.** At the cruise speeds read, the generators and the motors are sized by the cruise at least as much as by the take-off (item 3). At the rule of item 6 the gas turbines are sized by the cruise at every point. The nine units of 1,000 kW that the mission screening counts for the take-off would give 5.0 MW at the slowest point, where the cruise asks 5.3 MW. A battery that only shaves the take-off peak then removes nothing from the rating of the turbogenerators. That is an input to `KNOT-EWTW-STO-001` and `KNOT-EWTW-GEN-001`, not a ruling on them, and it stands on an assumption.

*Note of 2026-12-05, in review.* The conclusions of the paragraph above are conditional. They read the take-off figure of the mission screening at the terminals of the generators, and no record settles where that figure stands: see the note of 2026-12-01 at the head of this page, amended in review on 2026-12-05.

- **The gas turbines.** At `P1` the cruise referred to sea level is 97.72 % of the take-off when the take-off figure is read at the shafts of the propulsors, 98 % in the table: there the take-off asks slightly more of the gas turbines than the cruise. On the two other readings it is 109 and 112 %, and at `P2`, `P3` and `P4` it is above the take-off on all three. So "sized by the cruise at every point" holds on two readings of three.
- **The generators and the motors.** In the table of the electrical power `P1`, `P2` and `P3` are below the take-off on all three readings, 54 to 84 %, and `P4` crosses 100 % with the boundary: 99, 111 and 114 %. That they are sized by the cruise "at least as much as by the take-off" stands on the jet point, on two readings of three, and on the published point of `P2`, which gives 100, 111 and 114 %.
- **The battery.** That a battery which only shaves the take-off peak removes nothing from the rating of the turbogenerators follows from the first conclusion and is conditional with it: at `P1`, with the take-off figure at the shafts of the propulsors, the take-off is the larger demand. The question stays open for `KNOT-EWTW-STO-001` and `KNOT-EWTW-GEN-001`. *See the note of 2026-12-06 below: by the convention this holds for the rating of the gas turbines, and not for that of the generators.*

*Note of 2026-12-06, on ruling R4, amended in review on 2026-12-06.* With the boundary decided, the three conclusions read as follows by the convention. Each machine is set against the take-off demand on its own boundary, with no storage and no other load at take-off, as the mission screening states them. The conclusions stand on the rule of item 6 and on the efficiencies of the cruise taken at take-off. A hot day, a high field, the loss of a unit, the climb and short-time ratings are not computed. Each share below names its denominator, and each ceiling is of first order: it is no size.

- **The gas turbines.** At their shafts, the size the cruise asks, referred to sea level, is above the take-off demand at `P2`, `P3` and `P4`, at about 142, 156 and 261 % of it, and below it at `P1`, at about 97.7 %. At the slowest point the take-off is the larger demand.
- **The generators and the motors.** At the terminals of the generators, and at the shafts of the propulsors, the cruise of the model is below the take-off demand at every point: about 54.4, 71.2, 73.2 and 99.5 % of it. `P2` has a second figure. With the cruise power of the published point of its comparable in place of that of the model, against the 0.20 kW/kg of this screening at take-off, the cruise is about 99.5 % of the take-off demand.
- **The battery.** The conclusion as issued was for the turbogenerator as a whole, with its gas turbine and its generator both sized by the cruise. By the convention the two come apart, at first order. A battery that supplies part of the take-off lowers the power asked at that moment of the generators and of the gas turbines. It lowers nothing for the motors, which give the whole demand whatever supplies them. What it can take off a rating is another matter, because the larger of the two demands sets the rating. For the gas turbines that is the cruise at `P2`, `P3` and `P4`: there a battery lowers the power at take-off and leaves the rating. At `P1` it is the take-off, and the ceiling is about 2.3 % of the take-off demand of the gas turbines. For the generators it is the take-off at every point, and the ceiling is about 45.6, 28.8, 26.8 and 0.5 % of their take-off demand at the four points of the model, and about 0.5 % at `P2` with the published cruise power. These ceilings are shares of the demand with nothing from storage, and they take one rating for the take-off and for the cruise. The question stays open for `KNOT-EWTW-STO-001` and `KNOT-EWTW-GEN-001`.
- **The count.** The mission screening, 0.4.0, counts ten turbogenerators of 1,000 kW on the requirement mission where it counted nine, as a conditional result. Taken as ten units of 1,000 kW at the terminals at sea level, each held by its gas turbine to the air flow of item 6, they give about 5.57 MW at the slowest point, where the cruise asks 5.33 MW, and nine gave 5.01. At `P2`, `P3` and `P4` the ten give about 5.02, 4.70 and 3.81 MW, where the cruise asks 6.98, 7.17 and 9.94 MW. The count at take-off alone fixes no quantity.

## Limits

- **The propeller points are maximum cruise speeds**, read from the sheets of the manufacturers. A long-range cruise is slower and asks less power. The jet point is the Mach of the charts of the reference type.
- **One lift-to-drag ratio serves every point.** The mission screening sets it for its reference at long-range cruise. The check on point `P2` shows that it is too high at a maximum cruise speed.
- **The mass in cruise is taken as the take-off mass**, so the megawatts are an upper bound.
- **The fall of the power of a gas turbine with altitude is a rule, not a measurement.** The research found none for a turbogenerator. The rule holds the machine at one point of its map, behind an inlet that loses nothing, and keeps the work for each kilogram of air. A real machine gives more work for each kilogram in colder air, runs against limits of speed and temperature, and may have a take-off rating held below what it gives at sea level. The check on `P2` cannot tell these apart.
- **The published point takes a rating as a cruise power.** The sheet of the Dash 8-400 gives the maximum cruise power of its engines as a rating, without the altitude at which it is delivered. Both checks on `P2` take it at 25,000 ft and 360 kt. If the engines give less there, the model is nearer to the published point than the first check says, and the second check gives less than 172 %.
- **The carbon dioxide metric is of first order.** No cabin is on record, so its area is an assumption, 60 to 95 m², which moves the metric by about 5 % either way. The take-off mass of the requirement mission stands for the maximum take-off mass. The fuel in cruise is that of the mission screening at three reference masses, with its one lift-to-drag ratio; the standard lets the applicant choose the altitude and the speed of best range, which the screening does not search for. The exponent of the cabin area is as reported.
- **The climb is not sized.**
- **Fuel differs between points by the propulsor efficiency alone.** Drag, engine efficiency and the terminal phases are those of the mission screening at every point.
- **The work of compression is the ideal work on a kilogram of air.** It is not the power of a system: the air flow and the efficiency of the machine are not in it.
- **The inception voltages are those of twisted pairs of magnet wire**, not of a harness or a machine.
- **The take-off band of the mission screening is that of two turboprops** (research record, what follows). It is not a take-off power of an aircraft that cruises at Mach 0.78.

## The screening

Generated by the tool from the two inputs. Do not edit between the markers.

<!-- cruise:begin -->
CRP-EWTW-CRZ-001 0.3.2 for KNOT-EWTW-CRZ-001: 4 points on 3 missions of MSN-EWTW-NRG-001 0.4.0; 30 figures, 7 of them assumptions; rule failures: none

### Points

| Point | Option | Mach | True airspeed | Altitude | Ambient pressure | Propulsor efficiency | Basis of speed · altitude · efficiency |
|---|---|---|---|---|---|---|---|
| `P1` ATR 72-600 at maximum cruise | A | 0.45 | 275 kt · 509 km/h | 20,000 ft | 466 hPa | 0.85 | source · assumption · assumption |
| `P2` Dash 8-400 at maximum cruise | A | 0.60 | 360 kt · 667 km/h | 25,000 ft | 376 hPa | 0.85 | source · source · assumption |
| `P3` Turboprop design study | C | 0.62 | 370 kt · 685 km/h | 27,000 ft | 344 hPa | 0.85 | source · source · source |
| `P4` Jet of the class | B | 0.78 | 450 kt · 833 km/h | 35,000 ft | 238 hPa | 0.76 | source · assumption · source |

### Time at cruise speed

The stage length divided by the true airspeed, in minutes. It is not a block time: climb, descent and taxi are not in it.

| Point | S, 500 km | M, 1,100 km | L, 2,000 km |
|---|---|---|---|
| `P1` | 59 | 130 | 236 |
| `P2` | 45 | 99 | 180 |
| `P3` | 44 | 96 | 175 |
| `P4` | 36 | 79 | 144 |

### Option B at each point

The mission screening at its nominal values, with the propulsor efficiency of the point in place of its own. Nothing else changes with the point, so the differences below are those of that one figure.

| Point | Propulsor efficiency | Take-off mass on S, t | Fuel on S, kg | Take-off mass on M, t | Fuel on M, kg | Take-off mass on L, t | Fuel on L, kg |
|---|---|---|---|---|---|---|---|
| `P1` | 0.85 | 40.3 | 3,066 | 41.8 | 4,535 | 44.1 | 6,839 |
| `P2` | 0.85 | 40.3 | 3,066 | 41.8 | 4,535 | 44.1 | 6,839 |
| `P3` | 0.85 | 40.3 | 3,066 | 41.8 | 4,535 | 44.1 | 6,839 |
| `P4` | 0.76 | 40.7 | 3,446 | 42.4 | 5,107 | 45.0 | 7,727 |

### Power in cruise against take-off

Electrical power at the terminals of the generators for each kilogram of mass, at a lift-to-drag ratio of 15 and an electric chain of 0.90. The take-off power of the screening is 0.20 kW/kg, between 0.16 and 0.25. The megawatts are for the take-off mass of mission L, so they are an upper bound for the cruise. The take-off power of the mission screening is a demand at the shafts of the propulsors (KNOT-EWTW-NRG-001, ruling R4 of 2026-12-05), and the megawatts of the take-off are that demand. At the terminals of the generators it is that demand, less the 0% that storage supplies, divided by the electric chain, plus 0 kW of other electrical loads: the mission screening states both, and takes the efficiencies of the cruise at take-off too. By the convention each machine is set against the demand on its own boundary. The sixth column sets the generators against the demand at their terminals. The motors give the whole demand at the shafts of the propulsors, whatever supplies them: for them the cruise is the share of the seventh column. The last three columns are the three readings compared before the ruling, kept for the record. Each takes the take-off figure as it stands on one boundary, and the cruise on the same one: at the shafts of the propulsors, where the cruise is the power at the terminals times the electric chain; at the terminals of the generators; and at the shafts of the gas turbines, where it is the power at the terminals divided by generators at 0.97. The first of them reads the figure where the ruling puts it.

| Point | Cruise, kW/kg | Cruise, MW | Take-off demand at the shafts of the propulsors, MW | Take-off demand at the terminals of the generators, MW | Cruise against the take-off demand of the generators, at their terminals: the convention | Cruise against take-off, with the take-off figure at the shafts of the propulsors: kept for the record | Cruise against take-off, with the take-off figure at the terminals of the generators: kept for the record | Cruise against take-off, with the take-off figure at the shafts of the gas turbines: kept for the record |
|---|---|---|---|---|---|---|---|---|
| `P1` | 0.121 | 5.3 | 8.8 | 9.8 | 54% | 54% | 60% | 62% |
| `P2` | 0.158 | 7.0 | 8.8 | 9.8 | 71% | 71% | 79% | 82% |
| `P3` | 0.163 | 7.2 | 8.8 | 9.8 | 73% | 73% | 81% | 84% |
| `P4` | 0.221 | 9.9 | 9.0 | 10.0 | 99% | 99% | 111% | 114% |

**Check on a published point, `P2`.** De Havilland Canada, specification sheet of the Dash 8-400, issue 11, two engines at maximum cruise power and at normal take-off power, at the maximum take-off mass: 0.199 kW of shaft power in cruise for each kilogram of take-off mass, 86% of the take-off power of the same engines. At the same speed the model gives 0.142 kW/kg at the shaft, 72% of the published figure: the published point implies a product of lift-to-drag and propulsor efficiency of 9.1, against 12.8 in the model. With the published figure and the electric chain, the cruise of this point asks 0.221 kW/kg at the terminals of the generators: 100%, 111% or 114% of the nominal take-off power, as that figure is read at the shafts of the propulsors, at the terminals of the generators or at the shafts of the gas turbines. By the convention, against the take-off demand of the generators at their terminals, it is 99.5%.

### Gas turbines: the cruise power referred to sea level

A gas turbine held at one point of its map takes in air in proportion to the total pressure at its inlet and to the inverse of the square root of the total temperature. The second column is that air flow at the cruise point against the flow at sea level and at rest, in the standard atmosphere, behind an inlet that loses nothing. The cruise power at the terminals of the generators is that of the section above; the gas turbines give it through generators at 0.97, so their shafts carry it divided by that. The power at the shafts divided by the air flow is the power at sea level of machines that give the same work for each kilogram of air at both conditions. That rule is an assumption of this screening, of first order. It is not the fall of power of a machine, and none is on record for a turbogenerator. The take-off demand stands at the shafts of the propulsors. By the convention the gas turbines are set against the demand at their own shafts: the demand at the terminals of the generators, which the section above gives, divided by generators at 0.97. The sixth column gives that demand, and the seventh sets the power at sea level against it. The last three columns are the three readings compared before the ruling, kept for the record, each at the shafts of the gas turbines: the take-off figure is carried there with the efficiencies of the cruise, from the shafts of the propulsors, through the electric chain and the generators; from the terminals of the generators, through the generators; and as it is given, at the shafts of the gas turbines. The first of them is the convention when the generators alone supply the take-off and carry no other load.

| Point | Air flow against sea level at rest | Cruise at the terminals, MW | Cruise at the shafts of the gas turbines, MW | Those shafts referred to sea level, MW | Take-off demand at the shafts of the gas turbines, MW | Referred to sea level against the take-off demand of the gas turbines, at their shafts: the convention | Against take-off power, with the take-off figure at the shafts of the propulsors: kept for the record | Against take-off power, with the take-off figure at the terminals of the generators: kept for the record | Against take-off power, with the take-off figure at the shafts of the gas turbines: kept for the record |
|---|---|---|---|---|---|---|---|---|---|
| `P1` | 56% | 5.3 | 5.5 | 9.9 | 10.1 | 98% | 98% | 109% | 112% |
| `P2` | 50% | 7.0 | 7.2 | 14.3 | 10.1 | 142% | 142% | 158% | 163% |
| `P3` | 47% | 7.2 | 7.4 | 15.7 | 10.1 | 156% | 156% | 173% | 178% |
| `P4` | 38% | 9.9 | 10.3 | 26.9 | 10.3 | 261% | 261% | 290% | 299% |

By the convention the cruise referred to sea level is below the take-off demand of the gas turbines, at their shafts, at `P1`, 97.7%, and above it at `P2`, `P3` and `P4`. The rule refers the cruise to sea level at rest on a standard day. A hot day, a high field and the loss of a unit are not in the comparison.

**The same rule on the published point, `P2`.** The sheet rates its engines at 7,894 shp at maximum cruise. If they give it at this point, where the air flow is 50% of that at sea level, the rule above makes them machines of 15,734 shp at sea level and at rest, 172% of the take-off power the sheet gives. The sheet does not say at what altitude the rating is given, nor how much of the difference is a take-off rating held below what the engines give at sea level.

### Carbon dioxide metric against the minimum objective

The metric of ICAO Annex 16, Volume III, is the fuel for each kilometre in cruise, averaged over three reference masses, divided by the area of the cabin to the power 0.24. The screening takes the take-off mass of the requirement mission as the maximum take-off mass, and the fuel of its own cruise, which is of first order and has one lift-to-drag ratio for every point. No cabin is on record, so the metric is given for three cabin areas; they are an assumption. The minimum objective is the most stringent of the limits below, by decision of the authority.

| Limit | Below the new-type limit | Source |
|---|---|---|
| New-type limit of ICAO Annex 16, Volume III, first edition | 0% | Research record of the environmental measure, 2026-11-16, statement 1 |
| Standard adopted by ICAO in March 2026, small aeroplanes, new types from 31 December 2031 | 3% | Research record of the environmental measure, 2026-11-16, statement 2 |
| Standard adopted by ICAO in March 2026, large aeroplanes, new types from 31 December 2031 | 10% | Research record of the environmental measure, 2026-11-16, statement 2 |
| EU taxonomy, take-off mass above 5.7 t and up to 60 t — the most stringent | 11% | Research record of the environmental measure, 2026-11-16, statement 3 |

| Point | Take-off mass, t | Fuel in cruise, kg/km | Metric at 60, 75 and 95 m², kg/km | New-type limit, kg/km | Minimum objective, kg/km | Metric against the objective, at 75 m² | Efficiency times lift-to-drag: has, needs |
|---|---|---|---|---|---|---|---|
| `P1` | 44.1 | 2.06 | 0.77, 0.73 and 0.69 | 0.67 | 0.60 | 123% | 4.02, 4.92 |
| `P2` | 44.1 | 2.06 | 0.77, 0.73 and 0.69 | 0.67 | 0.60 | 123% | 4.02, 4.92 |
| `P3` | 44.1 | 2.06 | 0.77, 0.73 and 0.69 | 0.67 | 0.60 | 123% | 4.02, 4.92 |
| `P4` | 45.0 | 2.36 | 0.88, 0.84 and 0.79 | 0.68 | 0.60 | 139% | 3.59, 4.98 |

Points that meet the minimum objective at the nominal cabin area: none. The last column is the product of the efficiencies from the fuel to the propulsor and of the lift-to-drag ratio: what the screening has at its nominal values with the propulsor of the point, and what the objective needs. The mission screening has 5.89 at its favourable values.

### Cabin and insulation

Pressure ratio from the ambient pressure to a cabin at 8,000 ft, the ideal work to compress a kilogram of outside air through it, and the inception voltage of partial discharge left at the ambient pressure, as a share of its value at sea level on the specimens measured.

| Point | Pressure ratio | Ideal work, kJ/kg of air | Inception voltage against sea level |
|---|---|---|---|
| `P1` | 1.62 | 37 | 82% |
| `P2` | 2.00 | 53 | 78% |
| `P3` | 2.19 | 59 | 77% |
| `P4` | 3.16 | 85 | 70% |
<!-- cruise:end -->

## How to verify

From the repository root:

```bash
REG="01_OPTIONS_ARCHITECTURE/01-02_PROGRAMMES/01-02-01_AMPEL360/01-02-01-01_MODELS/01-02-01-01-01_eWTW/01-02-01-01-01-02_KNOT_Knowledge-Node-Register"
python3 tools/cruise_points.py "$REG/000_General/evidence/CRP-EWTW-CRZ-001" "$REG" --check
python3 tools/cruise_points_test.py
```

The tool first runs the mission screening through its own check. Its tests compare the standard atmosphere with the published table, and compute by hand the speed, the time, the mission at the jet point, the cruise power, the published point, the air flow of a gas turbine, the power referred to sea level, the shares of the take-off power on its three readings, each machine set against the demand on its own boundary by the convention, the turn of the slowest point when storage and other loads are stated for the take-off, the carbon dioxide metric with its limit and its objective, the compression and the interpolation of the inception voltage.

## Revision history

| Version | Date | Change |
|---|---|---|
| 0.1.0 | 2026-11-15 | First issue: four points on the three missions of the eWTW. 19 figures, 4 of them assumptions |
| 0.2.0 | 2026-11-15 | Gas turbines: a declared rule for the air a machine takes in, and the cruise power referred to sea level, for `KNU-EWTW-GEN-001-02`. The published point is said to take a rating as a cruise power. 20 figures, 5 of them assumptions |
| 0.3.0 | 2026-11-16 | The carbon dioxide metric of ICAO Annex 16, Volume III, at first order with an assumed cabin area, against the minimum objective decided by the authority, for `KNU-EWTW-CRZ-001-04`. 29 figures, 6 of them assumptions |
| 0.3.1 | 2026-12-01 | Gas turbines: the table gives the cruise power at the terminals of the generators and at the shafts of the gas turbines, and applies the rule to the power at the shafts; the generator efficiency, 0.97, is a declared assumption. Amended in review on 2026-12-05: that efficiency is counted among the figures, each share of the take-off power is given for the three boundaries its figure can stand at, and a dated note under what items 3 and 6 mean for the sources says that its conclusions are conditional on that boundary. 30 figures, 7 of them assumptions |
| 0.3.2 | 2026-12-06 | With ruling R4 of `KNOT-EWTW-NRG-001`: the take-off power is a demand at the shafts of the propulsors, read from the mission screening, 0.4.0. That reading is marked as the convention in both tables, and the two others are kept for the record. A sentence under the table of the gas turbines names the points where the cruise referred to sea level is below the take-off demand. A dated note at the head, and one under what items 3 and 6 mean for the sources. Amended in review on 2026-12-06: the convention has its own column in each table, where each machine is set against the take-off demand on its own boundary as the mission screening states it, and the three readings are kept beside it; the note under what items 3 and 6 mean for the sources tells the power asked at take-off from the rating, names the denominator of each share and gives its ceilings as approximate. No figure changes: 30 figures, 7 of them assumptions |
