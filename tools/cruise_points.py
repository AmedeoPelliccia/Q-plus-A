# Generated 2026-12-12 - cruise_points.py (0.3.3)
"""Screening of candidate cruise points: speed, time, the missions of option B, cruise power, gas turbines, carbon dioxide metric, cabin and insulation.

    python3 tools/cruise_points.py <analysis folder> <KNOT register> [--check | --write]

Reads cruise-points.yaml in the analysis folder and the mission screening it names, which stays as it is. For each
point it gives the true airspeed in the standard atmosphere, the time at cruise speed on each mission, the mission
of option B flown with the propulsor efficiency of the point, the power in cruise against the take-off power, that
power referred to sea level by the air a gas turbine takes in, the carbon dioxide metric of ICAO against the
minimum objective, the pressure ratio to the cabin and the insulation margin left at that pressure. The take-off
power of the mission screening is a demand at one boundary of the chain, which that screening names with the ruling
that fixed it. By the convention each machine is set against that demand on its own boundary, as the mission
screening carries it there with the storage share and the other loads it states: the motors at the shafts of the
propulsors, the generators at their terminals, the gas turbines at their shafts. The three readings compared before
the ruling are still printed, once for each boundary, and kept for the record: they take the bare figure, and no
input of the take-off moves them. The README of the folder holds the output between two markers: --check fails when it differs, --write
replaces it. Every figure printed follows from the figures of the two inputs, and the output says how many are
assumptions. The tool states no conformity with any rule. It exits with status 1 on a failure and then prints only
its first line.
"""
import copy
import math
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import mission_closure as mc  # noqa: E402
import relations_project as rp  # noqa: E402

BASES = ("assumption", "source", "decision")
SECTIONS = ("id", "version", "date", "knot", "serves", "missions", "option", "cabin_altitude_ft", "gas_turbine", "co2_metric", "points", "insulation")
RULE = "corrected-flow"                                     # the one rule this tool knows for the air a gas turbine takes in
ROLES = ("sensitivity", "scoring", "requirement")          # the missions of the aircraft; a reference is not flown here
BOUNDARIES = tuple(mc.BOUNDARIES.values())                 # where a power of the chain can stand, from the propulsors upstream: the words of the mission screening
MACHINES = {"motors": "propulsor-shafts", "generators": "generator-terminals", "gas turbines": "turbine-shafts"}   # the boundary on which each machine meets the take-off demand
BEGIN, END = "<!-- cruise:begin -->", "<!-- cruise:end -->"
KEY = re.compile(r"P\d")
FT, KT, SHP = 0.3048, 1852 / 3600, 0.745699872             # metres in a foot, metres per second in a knot, kilowatts in a horsepower
GAMMA, R_AIR, CP = 1.4, 287.05287, 1004.7                  # air: ratio of specific heats, gas constant and specific heat, J/(kg K)


def atmosphere(feet):
    """Temperature in K, pressure in Pa and speed of sound in m/s of the standard atmosphere at a pressure altitude."""
    h = feet * FT
    t = 288.15 - 0.0065 * min(h, 11000.0)
    p = 101325.0 * (t / 288.15) ** 5.25588
    if h > 11000.0:
        p *= math.exp(-mc.G * (h - 11000.0) / (R_AIR * t))
    return t, p, math.sqrt(GAMMA * R_AIR * t)


def air_flow(t, pressure, mach):
    """Air through a gas turbine held at one point of its map, against sea level at rest: total pressure over the root of total temperature."""
    t0, p0, _ = atmosphere(0)
    ram = 1 + (GAMMA - 1) / 2 * mach ** 2
    return (pressure / p0) * ram ** (GAMMA / (GAMMA - 1)) / math.sqrt(t / t0 * ram)


def reference_masses(shares, mtom):
    """The three masses at which the carbon dioxide metric takes the specific air range, in kg."""
    high = shares["high_share"] * mtom
    low = shares["low_share"] * mtom + shares["low_factor"] * mtom ** shares["low_exponent"]
    return high, (high + low) / 2, low


def metric_limit(limit, mtom):
    """Greatest carbon dioxide metric permitted for a new type at a maximum take-off mass, kg/km."""
    x = math.log10(mtom)
    return 10 ** (limit["a"] + limit["b"] * x + limit["c"] * x * x)


def figure(x, low=None, high=None):
    """A figure is a number with its basis; one read at a source names it."""
    ok = (isinstance(x, dict) and mc.number(x.get("value")) and x.get("basis") in BASES and (x["basis"] != "source" or rp.has_text(x.get("ref"))))
    return ok and (low is None or x["value"] > low) and (high is None or x["value"] < high)


def figures(a):
    co2 = a["co2_metric"]
    out = [a["cabin_altitude_ft"], a["gas_turbine"], a["gas_turbine"]["generator_efficiency"]] + [{"basis": a["insulation"]["basis"]} for _ in a["insulation"]["table"]]
    out += [co2[k] for k in ("cabin_area_m2", "cabin_exponent", "reference_masses", "limit", "objective")] + list(co2["margins"])
    for p in a["points"]:
        out += [p["speed"], p["altitude_ft"], p["propulsor_efficiency"]] + ([p["published"]] if p.get("published") else [])
    return out


def validate(a, knot, missions):
    """Return the failures of a cruise-point analysis against its form, its KNOT and the mission screening it names."""
    bad = [f"missing section {s}" for s in SECTIONS if s not in a]
    if bad:
        return bad
    bad += [f"{f} is not text" for f in ("id", "version") if not rp.has_text(a[f])]
    bad += ["date is not a calendar date"] * (not rp.checked_date(a["date"]))
    bad += [f"{a['serves']} is not a KNU of {a['knot']}"] * (a["serves"] not in [u["knu_id"] for u in knot["knus"]])
    bad += [f"option {a['option']} is not an option of the mission screening"] * (a["option"] != "B")
    bad += ["cabin_altitude_ft is a figure between 0 and 15,000 ft"] * (not figure(a["cabin_altitude_ft"], -1, 15000))
    gas = a["gas_turbine"]
    bad += [f"gas_turbine: the rule is `{RULE}`, an assumption with a note"] * (not (isinstance(gas, dict) and gas.get("rule") == RULE and gas.get("basis") == "assumption" and rp.has_text(gas.get("note"))))
    bad += ["gas_turbine: generator_efficiency is a figure between 0 and 1, from the shaft to the terminals"] * (not (isinstance(gas, dict) and figure(gas.get("generator_efficiency"), 0, 1)))
    co2 = a["co2_metric"]
    sourced = lambda x: isinstance(x, dict) and x.get("basis") == "source" and rp.has_text(x.get("ref"))
    if not (isinstance(co2, dict) and all(k in co2 for k in ("cabin_area_m2", "cabin_exponent", "reference_masses", "limit", "margins", "objective"))):
        return bad + ["co2_metric: it has cabin_area_m2, cabin_exponent, reference_masses, limit, margins and objective"]
    area = co2["cabin_area_m2"]
    bad += ["co2_metric: cabin_area_m2 is an assumption with low, nominal and high in rising order and a note"] * (not (
        isinstance(area, dict) and all(mc.number(area.get(k)) for k in ("low", "nominal", "high")) and 0 < area["low"] < area["nominal"] < area["high"]
        and area.get("basis") == "assumption" and rp.has_text(area.get("note"))))
    bad += ["co2_metric: cabin_exponent is a figure above 0 and below 1"] * (not figure(co2["cabin_exponent"], 0, 1))
    bad += ["co2_metric: reference_masses gives high_share, low_share, low_factor and low_exponent read at a source"] * (not (
        sourced(co2["reference_masses"]) and all(mc.number(co2["reference_masses"].get(k)) and co2["reference_masses"][k] > 0 for k in ("high_share", "low_share", "low_factor", "low_exponent"))))
    bad += ["co2_metric: limit gives a, b, c and up_to_kg read at a source"] * (not (sourced(co2["limit"]) and all(mc.number(co2["limit"].get(k)) for k in ("a", "b", "c", "up_to_kg"))))
    margins = co2["margins"]
    bad += ["co2_metric: each margin has a key, a name and a share below the limit from 0 to under 1, read at a source"] * (not (
        isinstance(margins, list) and margins and all(sourced(m) and rp.has_text(m.get("key")) and rp.has_text(m.get("name")) and mc.number(m.get("below")) and 0 <= m["below"] < 1 for m in margins)
        and len({m["key"] for m in margins}) == len(margins)))
    bad += ["co2_metric: the objective is a decision that names its act"] * (not (isinstance(co2["objective"], dict) and co2["objective"].get("basis") == "decision" and rp.has_text(co2["objective"].get("ref"))))
    if bad:
        return bad
    options = {o["id"] for o in knot["options"]}
    points = a["points"]
    if not (isinstance(points, list) and points and all(isinstance(p, dict) and rp.has_text(p.get("key")) and KEY.fullmatch(p["key"]) and rp.has_text(p.get("name")) for p in points)):
        return bad + ["points: each point has a key P1, P2 ... and a name"]
    keys = [p["key"] for p in points]
    bad += [f"point {k} repeated" for k in sorted(set(keys)) if keys.count(k) > 1]
    for p in points:
        where, speed = f"point {p['key']}", p.get("speed")
        bad += [f"{where}: option {p.get('option')} is not an option of {a['knot']}"] * (p.get("option") not in options)
        if not (figure(speed, 0) and speed.get("unit") in ("kt", "mach") and (speed["unit"] == "kt" or speed["value"] < 1)):
            bad.append(f"{where}: speed is a figure in kt of true airspeed or in mach below 1")
        bad += [f"{where}: altitude_ft is a figure between 0 and 45,000 ft"] * (not figure(p.get("altitude_ft"), -1, 45001))
        bad += [f"{where}: propulsor_efficiency is a figure above 0 and below 1"] * (not figure(p.get("propulsor_efficiency"), 0, 1))
        pub = p.get("published")
        if pub is not None and not (isinstance(pub, dict) and all(mc.number(pub.get(f)) and pub[f] > 0 for f in ("takeoff_kg", "cruise_shp", "takeoff_shp"))
                                    and pub.get("basis") == "source" and rp.has_text(pub.get("ref"))):
            bad.append(f"{where}: published gives takeoff_kg, cruise_shp and takeoff_shp read at a source")
    ins = a["insulation"]
    rows = ins.get("table") if isinstance(ins, dict) else None
    if not (isinstance(rows, list) and len(rows) >= 2 and all(isinstance(r, dict) and mc.number(r.get("mbar")) and mc.number(r.get("kv")) and r["mbar"] > 0 and r["kv"] > 0 for r in rows)
            and ins.get("basis") == "source" and rp.has_text(ins.get("ref"))):
        return bad + ["insulation: a table of at least two rows of mbar and kv, read at a source"]
    pressures = [r["mbar"] for r in rows]
    bad += ["insulation: the rows go from sea level down, by falling pressure"] * (pressures != sorted(pressures, reverse=True) or len(set(pressures)) != len(pressures) or pressures[0] < 1000)
    bad += ["the mission screening has no mission of the aircraft"] * (not [m for m in missions["missions"] if m["role"] in ROLES])
    return bad


def inception(rows, mbar):
    """Inception voltage at a pressure as a share of its value at sea level: the measured rows joined by straight lines in the logarithm of the pressure."""
    if mbar >= rows[0]["mbar"]:
        return 1.0
    for hi, lo in zip(rows, rows[1:]):
        if mbar >= lo["mbar"]:
            x = (math.log(mbar) - math.log(lo["mbar"])) / (math.log(hi["mbar"]) - math.log(lo["mbar"]))
            return (lo["kv"] + x * (hi["kv"] - lo["kv"])) / rows[0]["kv"]
    return None                                                                    # below the lowest pressure measured


def on_each_boundary(row):
    """The cruise power of a row on each of BOUNDARIES, in that order, in kW for each kg of take-off mass."""
    return row["propulsors"], row["cruise"], row["turbines"]


def convention(missions):
    """Where the take-off demand of the mission screening stands, in the words of BOUNDARIES, and the act that put it there."""
    stated = missions["takeoff_demand"]["boundary"]
    return mc.BOUNDARIES[stated["value"]], stated["ref"]


def against(row, mass):
    """The cruise over the take-off demand, for each of MACHINES on its own boundary; for the gas turbines the cruise is the size it asks at sea level. None without a mass."""
    if row["demand"] is None:
        return None
    asked = {"motors": row["propulsors"], "generators": row["cruise"], "gas turbines": row["turbines"] / row["air"]}       # kW for each kg of take-off mass
    return {machine: asked[machine] * mass / row["demand"][at] for machine, at in MACHINES.items()}


def listed(items):
    """A, B and C."""
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def compute(a, missions):
    """One row of results for each point. Masses in kg, power in kW for each kg of take-off mass, speed in m/s."""
    base = mc.Model(missions, "nominal")
    flown = [m for m in missions["missions"] if m["role"] in ROLES]
    requirement = next((m for m in flown if m["role"] == "requirement"), flown[-1])
    _, cabin, _ = atmosphere(a["cabin_altitude_ft"]["value"])
    out = []
    for p in a["points"]:
        t, pressure, sound = atmosphere(p["altitude_ft"]["value"])
        v = p["speed"]["value"] * (KT if p["speed"]["unit"] == "kt" else sound)
        b = copy.deepcopy(missions)
        b["parameters"]["propulsor_efficiency"]["nominal"] = p["propulsor_efficiency"]["value"]
        model = mc.Model(b, "nominal")
        flights = {}
        for m in flown:
            mass = model.option_b(m)
            flights[m["key"]] = {"minutes": m["range_km"] * 1000 / v / 60, "mass": mass, "closes": model.closes(mass),
                                 "fuel": None if mass is None else mass * model.fuel_fraction(model.equivalent_km(m))}
        shaft = mc.G * v / (base.p["lift_to_drag"] * p["propulsor_efficiency"]["value"]) / 1000          # at the propulsor shaft
        row = {"point": p, "mach": v / sound, "tas": v, "pressure": pressure, "flights": flights, "requirement": requirement["key"], "propulsors": shaft,
               "cruise": shaft / base.p["electric_chain_efficiency"], "takeoff": base.p["takeoff_kw_per_kg"], "air": air_flow(t, pressure, v / sound),
               "turbines": shaft / base.p["electric_chain_efficiency"] / a["gas_turbine"]["generator_efficiency"]["value"],            # at the shafts of the gas turbines
               "ratio": max(cabin / pressure, 1.0), "work": CP * t * (max(cabin / pressure, 1.0) ** ((GAMMA - 1) / GAMMA) - 1) / 1000,
               "inception": inception(a["insulation"]["table"], pressure / 100)}
        co2, mtom = a["co2_metric"], flights[requirement["key"]]["mass"]                      # the take-off mass of the requirement mission stands for the maximum
        row["demand"] = None if mtom is None else mc.takeoff_demand(                          # kW on each boundary, with the storage share and the other loads the mission screening states
            missions, mtom, base.p["electric_chain_efficiency"], a["gas_turbine"]["generator_efficiency"]["value"])
        row["against"] = against(row, mtom)
        if mtom is not None and mtom <= co2["limit"]["up_to_kg"]:
            per_km = model.per_km_fuel * sum(reference_masses(co2["reference_masses"], mtom)) / 3      # kg of fuel for each km: the average of 1/SAR
            limit = metric_limit(co2["limit"], mtom)
            objective = limit * (1 - max(m["below"] for m in co2["margins"]))
            metric = {k: per_km / co2["cabin_area_m2"][k] ** co2["cabin_exponent"]["value"] for k in ("low", "nominal", "high")}
            row["co2"] = {"mtom": mtom, "per_km": per_km, "metric": metric, "limit": limit, "objective": objective,
                          "product": model.product_b, "needed": model.product_b * metric["nominal"] / objective}
        pub = p.get("published")
        if pub:
            per_kg = pub["cruise_shp"] * SHP / pub["takeoff_kg"]
            row["published"] = {"per_kg": per_kg, "model": shaft, "product": mc.G * v / (1000 * per_kg), "share": pub["cruise_shp"] / pub["takeoff_shp"],
                                "cruise": per_kg / base.p["electric_chain_efficiency"], "sea_level_shp": pub["cruise_shp"] / row["air"],
                                "against": None if row["demand"] is None else per_kg / base.p["electric_chain_efficiency"] * mtom / row["demand"]["generator-terminals"]}
        out.append(row)
    return out


def render(a, missions, rows):
    def tonnes(x):
        return "none" if x["mass"] is None else f"{x['mass'] / 1000:.1f}" + ("" if x["closes"] else " over")

    par, keys, gen = missions["parameters"], list(rows[0]["flights"]), a["gas_turbine"]["generator_efficiency"]["value"]
    band = [par["takeoff_kw_per_kg"][s] for s in mc.SETS]
    agreed, act = convention(missions)
    stated = missions["takeoff_demand"]
    share = lambda r, machine: "—" if r["against"] is None else f"{r['against'][machine]:.0%}"
    lines = ["### Points", "", "| Point | Option | Mach | True airspeed | Altitude | Ambient pressure | Propulsor efficiency | Basis of speed · altitude · efficiency |", "|---|---|---|---|---|---|---|---|"]
    lines += [f"| `{r['point']['key']}` {r['point']['name']} | {r['point']['option']} | {r['mach']:.2f} | {r['tas'] / KT:.0f} kt · {r['tas'] * 3.6:.0f} km/h | "
              f"{r['point']['altitude_ft']['value']:,.0f} ft | {r['pressure'] / 100:.0f} hPa | {r['point']['propulsor_efficiency']['value']:.2f} | "
              f"{r['point']['speed']['basis']} · {r['point']['altitude_ft']['basis']} · {r['point']['propulsor_efficiency']['basis']} |" for r in rows]
    lines += ["", "### Time at cruise speed", "", "The stage length divided by the true airspeed, in minutes. It is not a block time: climb, descent and taxi are not in it.", "",
              "| Point | " + " | ".join(f"{m['key']}, {m['range_km']:,.0f} km" for m in missions["missions"] if m["key"] in keys) + " |", "|---|" + "---|" * len(keys)]
    lines += [f"| `{r['point']['key']}` | " + " | ".join(f"{r['flights'][k]['minutes']:.0f}" for k in keys) + " |" for r in rows]
    lines += ["", f"### Option {a['option']} at each point", "",
              "The mission screening at its nominal values, with the propulsor efficiency of the point in place of its own. Nothing else changes with the point, so the differences below are those of that one figure.", "",
              "| Point | Propulsor efficiency | " + " | ".join(f"Take-off mass on {k}, t | Fuel on {k}, kg" for k in keys) + " |", "|---|---|" + "---|---|" * len(keys)]
    lines += [f"| `{r['point']['key']}` | {r['point']['propulsor_efficiency']['value']:.2f} | "
              + " | ".join(f"{tonnes(r['flights'][k])} | " + ("—" if r["flights"][k]["fuel"] is None else f"{r['flights'][k]['fuel']:,.0f}") for k in keys) + " |" for r in rows]
    lines += ["", "### Power in cruise against take-off", "",
              f"Electrical power at the terminals of the generators for each kilogram of mass, at a lift-to-drag ratio of {par['lift_to_drag']['nominal']:g} and an electric chain of "
              f"{par['electric_chain_efficiency']['nominal']:.2f}. The take-off power of the screening is {band[1]:.2f} kW/kg, between {min(band):.2f} and {max(band):.2f}. "
              f"The megawatts are for the take-off mass of mission {rows[0]['requirement']}, so they are an upper bound for the cruise. "
              f"The take-off power of the mission screening is a demand at {agreed} ({act}), and the megawatts of the take-off are that demand. "
              f"At {BOUNDARIES[1]} it is that demand, less the {stated['storage_share']['value']:.0%} that storage supplies, divided by the electric chain, plus "
              f"{stated['other_loads_kw']['value']:g} kW of other electrical loads: the mission screening states both, and takes the efficiencies of the cruise at take-off too. "
              f"By the convention each machine is set against the demand on its own boundary. The sixth column sets the generators against the demand at their terminals. "
              f"The motors give the whole demand at {BOUNDARIES[0]}, whatever supplies them: for them the cruise is the share of the seventh column. "
              "The last three columns are the three readings compared before the ruling, kept for the record. Each takes the take-off figure as it stands on one boundary, and the cruise on the same one: "
              f"at {BOUNDARIES[0]}, where the cruise is the power at the terminals times the electric chain; at {BOUNDARIES[1]}; and at {BOUNDARIES[2]}, where it is the power at the terminals "
              f"divided by generators at {gen:.2f}. The first of them reads the figure where the ruling puts it.", "",
              f"| Point | Cruise, kW/kg | Cruise, MW | Take-off demand at {agreed}, MW | Take-off demand at {BOUNDARIES[1]}, MW | "
              "Cruise against the take-off demand of the generators, at their terminals: the convention | "
              + " | ".join(f"Cruise against take-off, with the take-off figure at {b}: kept for the record" for b in BOUNDARIES) + " |",
              "|---|---|---|---|---|---|" + "---|" * len(BOUNDARIES)]
    for r in rows:
        mass = r["flights"][r["requirement"]]["mass"]
        mw = ("—", "—", "—") if mass is None else (f"{r['cruise'] * mass / 1000:.1f}", f"{r['demand']['propulsor-shafts'] / 1000:.1f}", f"{r['demand']['generator-terminals'] / 1000:.1f}")
        lines.append(f"| `{r['point']['key']}` | {r['cruise']:.3f} | {mw[0]} | {mw[1]} | {mw[2]} | {share(r, 'generators')} | " + " | ".join(f"{x / r['takeoff']:.0%}" for x in on_each_boundary(r)) + " |")
    for r in rows:
        if "published" in r:
            q, p = r["published"], r["point"]
            lines += ["", f"**Check on a published point, `{p['key']}`.** {p['published']['ref']}: {q['per_kg']:.3f} kW of shaft power in cruise for each kilogram of take-off mass, "
                      f"{q['share']:.0%} of the take-off power of the same engines. At the same speed the model gives {q['model']:.3f} kW/kg at the shaft, {q['model'] / q['per_kg']:.0%} of the published figure: "
                      f"the published point implies a product of lift-to-drag and propulsor efficiency of {q['product']:.1f}, against {par['lift_to_drag']['nominal'] * p['propulsor_efficiency']['value']:.1f} in the model. "
                      f"With the published figure and the electric chain, the cruise of this point asks {q['cruise']:.3f} kW/kg at the terminals of the generators: "
                      + ", ".join(f"{x / r['takeoff']:.0%}" for x in (q["per_kg"], q["cruise"])) + f" or {q['cruise'] / gen / r['takeoff']:.0%} of the nominal take-off power, "
                      f"as that figure is read at {BOUNDARIES[0]}, at {BOUNDARIES[1]} or at {BOUNDARIES[2]}. By the convention, against the take-off demand of the generators at their terminals, it is "
                      + ("not computed" if q["against"] is None else f"{q['against']:.1%}") + "."]
    lines += ["", "### Gas turbines: the cruise power referred to sea level", "",
              "A gas turbine held at one point of its map takes in air in proportion to the total pressure at its inlet and to the inverse of the square root of the total temperature. "
              "The second column is that air flow at the cruise point against the flow at sea level and at rest, in the standard atmosphere, behind an inlet that loses nothing. "
              f"The cruise power at the terminals of the generators is that of the section above; the gas turbines give it through generators at {gen:.2f}, "
              "so their shafts carry it divided by that. The power at the shafts divided by the air flow is the power at sea level of machines that give the same work for each kilogram of air at both conditions. "
              "That rule is an assumption of this screening, of first order. It is not the fall of power of a machine, and none is on record for a turbogenerator. "
              f"The take-off demand stands at {agreed}. By the convention the gas turbines are set against the demand at their own shafts: the demand at {BOUNDARIES[1]}, "
              f"which the section above gives, divided by generators at {gen:.2f}. The sixth column gives that demand, and the seventh sets the power at sea level against it. "
              "The last three columns are the three readings compared before the ruling, kept for the record, each at the shafts of the gas turbines: the take-off figure is carried there "
              f"with the efficiencies of the cruise, from {BOUNDARIES[0]}, through the electric chain and the generators; from {BOUNDARIES[1]}, through the generators; and as it is given, "
              f"at {BOUNDARIES[2]}. The first of them is the convention when the generators alone supply the take-off and carry no other load.", "",
              "| Point | Air flow against sea level at rest | Cruise at the terminals, MW | Cruise at the shafts of the gas turbines, MW | Those shafts referred to sea level, MW | "
              f"Take-off demand at {BOUNDARIES[2]}, MW | Referred to sea level against the take-off demand of the gas turbines, at their shafts: the convention | "
              + " | ".join(f"Against take-off power, with the take-off figure at {b}: kept for the record" for b in BOUNDARIES) + " |", "|---|---|---|---|---|---|---|" + "---|" * len(BOUNDARIES)]
    for r in rows:
        mass = r["flights"][r["requirement"]]["mass"]
        mw = ("—", "—", "—", "—") if mass is None else (f"{r['cruise'] * mass / 1000:.1f}", f"{r['turbines'] * mass / 1000:.1f}", f"{r['turbines'] / r['air'] * mass / 1000:.1f}",
                                                        f"{r['demand']['turbine-shafts'] / 1000:.1f}")
        lines.append(f"| `{r['point']['key']}` | {r['air']:.0%} | {mw[0]} | {mw[1]} | {mw[2]} | {mw[3]} | {share(r, 'gas turbines')} | "
                     + " | ".join(f"{x / r['air'] / r['takeoff']:.0%}" for x in on_each_boundary(r)) + " |")
    size = {r["point"]["key"]: r["against"]["gas turbines"] for r in rows if r["against"] is not None}
    below, above = [f"`{k}`, {x:.1%}," for k, x in size.items() if x < 1], [f"`{k}`" for k, x in size.items() if x >= 1]
    lines += ["", "By the convention the cruise referred to sea level is below the take-off demand of the gas turbines, at their shafts, at " + (listed(below) if below else "no point,") + " and above it at "
              + (listed(above) if above else "no point") + ". The rule refers the cruise to sea level at rest on a standard day. "
              "A hot day, a high field and the loss of a unit are not in the comparison."]
    for r in rows:
        if "published" in r:
            q, pub = r["published"], r["point"]["published"]
            lines += ["", f"**The same rule on the published point, `{r['point']['key']}`.** The sheet rates its engines at {pub['cruise_shp']:,.0f} shp at maximum cruise. "
                      f"If they give it at this point, where the air flow is {r['air']:.0%} of that at sea level, the rule above makes them machines of {q['sea_level_shp']:,.0f} shp at sea level and at rest, "
                      f"{q['sea_level_shp'] / pub['takeoff_shp']:.0%} of the take-off power the sheet gives. The sheet does not say at what altitude the rating is given, "
                      "nor how much of the difference is a take-off rating held below what the engines give at sea level."]
    co2 = a["co2_metric"]
    area, most = co2["cabin_area_m2"], max(co2["margins"], key=lambda m: m["below"])
    favourable = math.prod(missions["parameters"][k]["favourable"] for k in ("turbogenerator_efficiency", "electric_chain_efficiency", "propulsor_efficiency", "lift_to_drag"))
    lines += ["", "### Carbon dioxide metric against the minimum objective", "",
              "The metric of ICAO Annex 16, Volume III, is the fuel for each kilometre in cruise, averaged over three reference masses, divided by the area of the cabin "
              f"to the power {co2['cabin_exponent']['value']:g}. The screening takes the take-off mass of the requirement mission as the maximum take-off mass, and the fuel of its own cruise, "
              "which is of first order and has one lift-to-drag ratio for every point. No cabin is on record, so the metric is given for three cabin areas; they are an assumption. "
              "The minimum objective is the most stringent of the limits below, by decision of the authority.", "",
              "| Limit | Below the new-type limit | Source |", "|---|---|---|"]
    lines += [f"| {m['name']}" + (" — the most stringent" if m is most else "") + f" | {m['below']:.0%} | {m['ref']} |" for m in co2["margins"]]
    lines += ["", f"| Point | Take-off mass, t | Fuel in cruise, kg/km | Metric at {area['low']:g}, {area['nominal']:g} and {area['high']:g} m², kg/km | New-type limit, kg/km | Minimum objective, kg/km | "
              f"Metric against the objective, at {area['nominal']:g} m² | Efficiency times lift-to-drag: has, needs |", "|---|---|---|---|---|---|---|---|"]
    met = []
    for r in rows:
        c = r.get("co2")
        if c is None:
            lines.append(f"| `{r['point']['key']}` | — | — | — | — | — | the requirement mission does not close, or the mass is beyond the formula | — |")
            continue
        met += [r["point"]["key"]] * (c["metric"]["nominal"] <= c["objective"])
        lines.append(f"| `{r['point']['key']}` | {c['mtom'] / 1000:.1f} | {c['per_km']:.2f} | {c['metric']['low']:.2f}, {c['metric']['nominal']:.2f} and {c['metric']['high']:.2f} | {c['limit']:.2f} | {c['objective']:.2f} | "
                     f"{c['metric']['nominal'] / c['objective']:.0%} | {c['product']:.2f}, {c['needed']:.2f} |")
    lines += ["", "Points that meet the minimum objective at the nominal cabin area: " + (", ".join(f"`{k}`" for k in met) or "none") + ". "
              "The last column is the product of the efficiencies from the fuel to the propulsor and of the lift-to-drag ratio: what the screening has at its nominal values with the propulsor of the point, "
              f"and what the objective needs. The mission screening has {favourable:.2f} at its favourable values."]
    lines += ["", "### Cabin and insulation", "",
              f"Pressure ratio from the ambient pressure to a cabin at {a['cabin_altitude_ft']['value']:,.0f} ft, the ideal work to compress a kilogram of outside air through it, "
              "and the inception voltage of partial discharge left at the ambient pressure, as a share of its value at sea level on the specimens measured.", "",
              "| Point | Pressure ratio | Ideal work, kJ/kg of air | Inception voltage against sea level |", "|---|---|---|---|"]
    lines += [f"| `{r['point']['key']}` | {r['ratio']:.2f} | {r['work']:.0f} | " + ("below the pressures measured" if r["inception"] is None else f"{r['inception']:.0%}") + " |" for r in rows]
    return lines


def run(folder, register, mode=None):
    """Return (failures, output lines). mode is None, "check" or "write" for the generated section of the README."""
    folder, register = pathlib.Path(folder), pathlib.Path(register)
    doc, failure = rp.read_yaml(folder / "cruise-points.yaml")
    bad, a, missions = ([failure] if failure else []), None, None
    if not bad and not (isinstance(doc, dict) and isinstance(doc.get("analysis"), dict)):
        bad.append("cruise-points.yaml: the top-level key is `analysis`")
    if not bad:
        a = doc["analysis"]
        found = [p for p in rp.record_files(register) if p.stem == a.get("knot")] if rp.has_text(a.get("knot")) else []
        record, failure = rp.read_yaml(found[0]) if len(found) == 1 else (None, f"{a.get('knot')}: expected in one file of the register, found in {len(found)}")
        if failure or not (isinstance(record, dict) and isinstance(record.get("knot"), dict)):
            bad.append(failure or f"{found[0].name}: the top-level key is `knot`")
        elif not rp.has_text(a.get("missions")) or not (folder.parent / a["missions"] / "missions.yaml").is_file():
            bad.append("missions names the folder of a mission screening beside this one")
        else:
            source = folder.parent / a["missions"]
            failures, _ = mc.run(source, register)
            bad += [f"the mission screening {a['missions']} fails its own check"] * bool(failures)
            if not bad:
                missions = rp.read_yaml(source / "missions.yaml")[0]["analysis"]
                bad += validate(a, record["knot"], missions)
    head, body = "cruise points; rule failures: ", []
    if not bad:
        counted = figures(a)
        assumed = sum(1 for x in counted if x["basis"] == "assumption")
        flown = [m for m in missions["missions"] if m["role"] in ROLES]
        head = (f"{a['id']} {a['version']} for {a['knot']}: {len(a['points'])} points on {len(flown)} missions of {missions['id']} {missions['version']}; "
                f"{len(counted)} figures, {assumed} of them assumptions; rule failures: ")
        body = [rp.safe(line) for line in [""] + render(a, missions, compute(a, missions))]
        if mode:
            failure = rp.generated_section(folder / "README.md", "\n".join([rp.safe(head) + "none"] + body), mode == "write", BEGIN, END)
            bad += [failure] if failure else []
    bad = [rp.safe(b) for b in bad]
    return bad, [rp.safe(head) + (str(bad) if bad else "none")] + ([] if bad else body)


def main(argv):
    paths, flags = [x for x in argv[1:] if not x.startswith("--")], [x for x in argv[1:] if x.startswith("--")]
    if len(paths) != 2 or len(flags) > 1 or not set(flags) <= {"--check", "--write"}:
        print(__doc__.strip().splitlines()[2], file=sys.stderr)
        return 2
    bad, lines = run(*paths, mode=flags[0][2:] if flags else None)
    print("\n".join(lines))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
