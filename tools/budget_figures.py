# Generated 2026-12-06 - budget_figures.py (0.1.1)
"""Figures of the first budget of criterion M5 of the eWTW: where the published values read stand against its stresses.

    python3 tools/budget_figures.py <analysis folder> <KNOT register> [--check | --write]

Reads budget-figures.yaml in the analysis folder. It names the working reference, the lines of the budget with the
inputs that a stress and each published value set, the fold method and the heat-rejection relations that the research
records accepted. The tool runs the screening of the configurations, tools/configuration_screen.py, at the working
reference, changes one input at a time and draws:

    F1  the shift of the margin for each published value and for the stress of each line;
    F5  the added mass of a folding tip against the station of its hinge, with the range of the data of the method;
    F6  the mass of heat rejection against the power lost, for each relation, with the losses of the working reference;
    F7  the power of the working reference at its four boundaries, as a Mermaid diagram, with the take-off demand of
        the mission screening at three of them, in words.

The SVG files and the README section between two markers are written by the tool: --check fails when either differs,
--write replaces them. The SVG text is plain and deterministic, so a byte compare is a check. Every figure follows from
the inputs; a published value keeps its source and whether two readers read it. The tool sizes nothing, recommends
no option and states no conformity with any rule. It exits with status 1 on a failure and then prints only its first line.
"""
import copy
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import configuration_screen as cfg  # noqa: E402
import mission_closure as mc  # noqa: E402
import relations_project as rp  # noqa: E402

BEGIN, END = "<!-- budget-figures:begin -->", "<!-- budget-figures:end -->"
READ = {"both": "two readers", "reported": "as reported"}
KINDS = ("measured", "calculated", "statistic", "assumption")
SVG_FILES = {"F1": "F1_stress-against-published.svg", "F5": "F5_fold-increment.svg", "F6": "F6_heat-rejection-mass.svg"}
INK, MUTED, GRID, BAND, TEAL, CORAL = "#1a1a1a", "#666666", "#c2c2c2", "#cfeee3", "#0f6e56", "#d85a30"


# ---------------------------------------------------------------- the screening at the working reference
def load_screening(folder, register):
    """The inputs of the screening of the configurations named by the analysis, or a failure."""
    source = folder.parent / "CFG-EWTW-AER-001"
    bad, _ = cfg.run(source, register)
    if bad:
        return None, "the screening of the configurations fails its own check"
    a = rp.read_yaml(source / "configuration.yaml")[0]["analysis"]
    missions = rp.read_yaml(source.parent / a["missions"] / "missions.yaml")[0]["analysis"]
    points = rp.read_yaml(source.parent / a["cruise_points"] / "cruise-points.yaml")[0]["analysis"]
    return (a, missions, points), None


def solve(a, missions, points, ref_spec):
    """The working reference: one technology set, one section, one braced wing of fixed span and aspect ratio,
    flown at one cruise point moved to the altitude and speed given. The wing loading is iterated to the span."""
    span, aspect = ref_spec["span_m"], ref_spec["aspect_ratio"]
    ref = cfg.reference(a, missions, points["co2_metric"])
    sec = copy.deepcopy(next(s for s in a["sections"] if s["key"] == ref_spec["section"]))
    geom = cfg.section_geometry(cfg.values(a["cabin"]), sec, missions["payload"]["passengers"])
    point = copy.deepcopy(next(p for p in points["points"] if p["key"] == ref_spec["point"]))
    point["altitude_ft"]["value"], point["speed"]["value"] = ref_spec["altitude_ft"], ref_spec["speed_kt"]
    wing = copy.deepcopy(next(w for w in a["wings"] if w["key"] == ref_spec["wing"]))
    wing["aspect_ratio"]["value"], wing["braced"] = aspect, True
    tech = copy.deepcopy(next(t for t in a["technology"] if t["key"] == ref_spec["technology"]))
    area = span * span / aspect
    for _ in range(200):
        case = cfg.evaluate(a, missions, mc.Model(missions, "nominal"), points["co2_metric"], ref, geom, wing, point, tech)
        if abs(case["area"] - area) < 1e-6:
            tv, d = cfg.values(tech), cfg.values(a["drag"])
            eta_p = point["propulsor_efficiency"]["value"] * tv["propulsor_factor"]
            drag = d["cruise_mass_share"] * case["takeoff"] * mc.G / case["ratio"]
            useful = drag * case["tas"] / 1e6
            gen = cfg.values(a["mechanical"])["generator_efficiency"]
            chain = tv["electric_chain_efficiency"]
            case["power"] = {"useful": useful, "propeller": useful / eta_p, "terminals": useful / eta_p / chain,
                             "shafts": useful / eta_p / chain / gen, "eta_p": eta_p, "chain": chain, "generator": gen}
            return case
        wing["loading_kg_m2"]["value"] = case["takeoff"] / area
    return None


# ---------------------------------------------------------------- input rules
def validate(f, screening):
    bad = []
    for key in ("id", "version", "date", "knot", "working_reference", "budget_lines", "fold", "heat"):
        bad += [f"`{key}` is missing"] * (key not in f)
    if bad:
        return bad
    a, missions, points = screening
    ref = f["working_reference"]
    for key in ("technology", "section", "wing", "point", "span_m", "aspect_ratio", "altitude_ft", "speed_kt"):
        bad += [f"working_reference: `{key}` is missing"] * (key not in ref)
    for line in f["budget_lines"] if rp.is_list_of(f["budget_lines"], dict) else []:
        name = line.get("key", "?")
        bad += [f"budget_lines: `{name}` needs a label, a nominal value and a stress"] * (not (rp.has_text(line.get("label")) and rp.has_text(line.get("nominal")) and isinstance(line.get("stress"), dict)))
        entries = [("stress", line.get("stress") or {})] + [("published", p) for p in line.get("published") or []]
        bad += [f"budget_lines: `{name}` has no published value"] * (not line.get("published"))
        for role, e in entries:
            if not (rp.has_text(e.get("label")) and rp.has_text(e.get("source")) and isinstance(e.get("set"), list)):
                bad.append(f"budget_lines: `{name}`: every {role} value has a label, a source and a `set` list")
                continue
            if role == "published" and (e.get("read") not in READ or e.get("kind") not in KINDS):
                bad.append(f"budget_lines: `{name}` {e['label']}: `read` is one of {sorted(READ)} and `kind` one of {list(KINDS)}")
            failure = cfg.changed(a, missions, points, {"set": e["set"]})[3]
            bad += [f"budget_lines: `{name}` {e['label']}: {failure}"] * bool(failure)
    fold = f["fold"]
    ok = all(mc.number(fold.get(k)) for k in ("coefficient", "span_m")) and all(rp.is_list_of(fold.get(k), (int, float)) for k in ("data_stations", "folded_spans_m"))
    bad += ["fold: coefficient, span_m, data_stations and folded_spans_m are numbers"] * (not (ok and rp.has_text(fold.get("source"))))
    rel = f["heat"].get("relations")
    ok = rp.is_list_of(rel, dict) and all(rp.has_text(r.get("label")) and mc.number(r.get("kg_per_kw")) and r.get("read") in READ and rp.has_text(r.get("source")) for r in rel)
    bad += ["heat: every relation has a label, kg_per_kw, read and a source"] * (not (ok and mc.number(f["heat"].get("max_loss_mw"))))
    return bad


# ---------------------------------------------------------------- arithmetic
def compute(f, screening):
    a, missions, points = screening
    ref_spec = f["working_reference"]
    base = solve(a, missions, points, ref_spec)
    if base is None:
        return None, "the working reference gives no aircraft"
    lines = []
    for line in f["budget_lines"]:
        out = {"key": line["key"], "label": line["label"], "nominal": line["nominal"], "values": []}
        for role, e in [("stress", line["stress"])] + [("published", p) for p in line["published"]]:
            b, m, p, _ = cfg.changed(a, missions, points, {"set": e["set"]})
            case = solve(b, m, p, ref_spec)
            if case is None:
                return None, f"`{line['key']}` {e['label']} gives no aircraft"
            out["values"].append({"role": role, "label": e["label"], "shift": 100 * (case["margin"] - base["margin"]),
                                  "read": e.get("read", "both"), "kind": e.get("kind", "assumption"), "source": e["source"]})
        lines.append(out)
    fold = f["fold"]
    half = fold["span_m"] / 2
    stations = [(s, s / 2 / half, fold["coefficient"] * (1 - s / fold["span_m"])) for s in fold["folded_spans_m"]]
    pw = base["power"]
    losses = {"downstream": pw["terminals"] - pw["propeller"], "with generators": pw["shafts"] - pw["propeller"]}
    takeoff = {k: x / 1000 for k, x in mc.takeoff_demand(missions, base["takeoff"], pw["chain"], pw["generator"]).items()}      # MW, from the propulsors upstream
    stated = {"act": missions["takeoff_demand"]["boundary"]["ref"], "at": missions["takeoff_demand"]["boundary"]["value"], "per_kg": missions["parameters"]["takeoff_kw_per_kg"]["nominal"],
              "storage_share": missions["takeoff_demand"]["storage_share"]["value"], "other_loads_kw": missions["takeoff_demand"]["other_loads_kw"]["value"]}
    return {"base": base, "lines": lines, "fold": stations, "losses": losses, "takeoff": takeoff, "stated": stated}, None


# ---------------------------------------------------------------- SVG, written as plain text
def num(x):
    return f"{x:.1f}".rstrip("0").rstrip(".") if abs(x - round(x, 1)) < 1e-9 else f"{x:.2f}"


def svg(width, height, body, title):
    head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
            f'font-family="sans-serif" font-size="12" role="img">\n<title>{title}</title>\n'
            f'<rect x="0" y="0" width="{width}" height="{height}" fill="#ffffff"/>\n')
    return head + "\n".join(body) + "\n</svg>\n"


def text(x, y, s, anchor="start", size=12, fill=INK):
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return (f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" font-size="{size}" fill="{fill}" '
            f'stroke="#ffffff" stroke-width="3" paint-order="stroke">{s}</text>')


def figure_f1(r):
    shifts = [v["shift"] for line in r["lines"] for v in line["values"]]
    lo, hi = min(-1.0, min(shifts)), max(1.0, max(shifts))
    lo, hi = 5 * (int(lo // 5)), 5 * (int(-(-hi // 5)))
    x0, x1, row, top = 230.0, 690.0, 64.0, 50.0
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    height = top + row * len(r["lines"]) + 70
    body = [f'<line x1="{X(0):.1f}" y1="{top - 18:.1f}" x2="{X(0):.1f}" y2="{top + row * len(r["lines"]):.1f}" stroke="{MUTED}" stroke-dasharray="4 4"/>',
            text(X(0), top - 24, "nominal value of the budget", "middle", 11, MUTED)]
    for i, line in enumerate(r["lines"]):
        y = top + 26 + row * i
        body.append(text(12, y + 4, f"{line['label']} ({line['nominal']})", size=12))
        pub = [v for v in line["values"] if v["role"] == "published"]
        a, b = min(v["shift"] for v in pub), max(v["shift"] for v in pub)
        body.append(f'<rect x="{X(a):.1f}" y="{y - 5:.1f}" width="{max(X(b) - X(a), 1):.1f}" height="10" rx="4" fill="{BAND}"/>')
        placed = []
        for v in sorted(pub, key=lambda v: v["shift"]):
            fill = TEAL if v["read"] == "both" else "#ffffff"
            body.append(f'<circle cx="{X(v["shift"]):.1f}" cy="{y:.1f}" r="5" fill="{fill}" stroke="{TEAL}" stroke-width="2"/>')
            if not placed or X(v["shift"]) - placed[-1] > 34:
                body.append(text(X(v["shift"]), y - 11, v["label"], "middle", 11, MUTED))
                placed.append(X(v["shift"]))
        s = next(v for v in line["values"] if v["role"] == "stress")
        cx = X(s["shift"])
        body.append(f'<path d="M {cx:.1f} {y - 7:.1f} L {cx + 7:.1f} {y:.1f} L {cx:.1f} {y + 7:.1f} L {cx - 7:.1f} {y:.1f} Z" fill="{CORAL}"/>')
        body.append(text(cx, y + 21, s["label"], "middle", 11, CORAL))
    axis = top + row * len(r["lines"]) + 4
    body.append(f'<line x1="{x0:.1f}" y1="{axis:.1f}" x2="{x1:.1f}" y2="{axis:.1f}" stroke="{GRID}"/>')
    for t in range(lo, hi + 1, 5):
        body.append(text(X(t), axis + 16, ("+" if t > 0 else "") + str(t).replace("-", "−"), "middle", 11, MUTED))
    body.append(text((x0 + x1) / 2, axis + 34, "shift of the margin, points: one input at a time; positive is unfavourable", "middle", 11, MUTED))
    ly = axis + 54
    body += [f'<circle cx="236" cy="{ly - 4:.1f}" r="5" fill="{TEAL}" stroke="{TEAL}" stroke-width="2"/>', text(246, ly, "published, two readers", size=11, fill=MUTED),
             f'<circle cx="400" cy="{ly - 4:.1f}" r="5" fill="#ffffff" stroke="{TEAL}" stroke-width="2"/>', text(410, ly, "published, as reported", size=11, fill=MUTED),
             f'<path d="M 560 {ly - 11:.1f} L 567 {ly - 4:.1f} L 560 {ly + 3:.1f} L 553 {ly - 4:.1f} Z" fill="{CORAL}"/>', text(572, ly, "stress of the budget", size=11, fill=MUTED)]
    return svg(700, height, body, "F1 - shift of the margin: stress of the first budget against published values")


def figure_f5(r, fold):
    x0, x1, y0, y1 = 70.0, 660.0, 290.0, 40.0
    ymax = 0.7
    X = lambda s: x0 + s * (x1 - x0)
    Y = lambda v: y0 - v / ymax * (y0 - y1)
    lo, hi = min(fold["data_stations"]), max(fold["data_stations"])
    k = fold["coefficient"]
    body = [f'<rect x="{X(lo):.1f}" y="{y1:.1f}" width="{X(hi) - X(lo):.1f}" height="{y0 - y1:.1f}" fill="{BAND}"/>',
            text((X(lo) + X(hi)) / 2, y1 + 16, "range of the data of the method", "middle", 11, TEAL)]
    for t in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7):
        body += [f'<line x1="{x0:.1f}" y1="{Y(t):.1f}" x2="{x1:.1f}" y2="{Y(t):.1f}" stroke="#eeeeee"/>', text(x0 - 8, Y(t) + 4, f"{t:.1f}", "end", 11, MUTED)]
    for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        body.append(text(X(t), y0 + 18, f"{t:.1f}", "middle", 11, MUTED))
    body.append(f'<line x1="{X(lo):.1f}" y1="{Y(k * (1 - lo)):.1f}" x2="{X(hi):.1f}" y2="{Y(k * (1 - hi)):.1f}" stroke="{INK}" stroke-width="2"/>')
    body.append(f'<line x1="{X(0):.1f}" y1="{Y(k):.1f}" x2="{X(lo):.1f}" y2="{Y(k * (1 - lo)):.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    body.append(f'<line x1="{X(hi):.1f}" y1="{Y(k * (1 - hi)):.1f}" x2="{X(1):.1f}" y2="{Y(0):.1f}" stroke="{INK}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    body.append(text(X(0.66), Y(0.56), "eWTW hinges, by span on the ground:", "start", 11, CORAL))
    for i, (span, station, inc) in enumerate(r["fold"]):
        body.append(f'<path d="M {X(station):.1f} {Y(inc) - 6:.1f} L {X(station) + 6:.1f} {Y(inc):.1f} L {X(station):.1f} {Y(inc) + 6:.1f} L {X(station) - 6:.1f} {Y(inc):.1f} Z" fill="{CORAL}"/>')
        body.append(text(X(0.66) + 10, Y(0.56) + 16 * (i + 1), f"{num(span)} m: station {station:.4f}, {100 * inc:.2f} %", "start", 11, CORAL))
    body += [f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y0:.1f}" stroke="{GRID}"/>',
             text((x0 + x1) / 2, y0 + 38, "station of the hinge over the half-span", "middle", 11, MUTED),
             text(16, (y0 + y1) / 2, "added mass / wing mass", "middle", 11, MUTED).replace("<text", f'<text transform="rotate(-90 16 {(y0 + y1) / 2:.1f})"'),
             text(x1, y0 + 56, "solid: the fit within its data; dashed: extrapolated", "end", 11, MUTED)]
    return svg(680, 360, body, "F5 - added mass of a folding tip against the station of its hinge")


def figure_f6(r, heat):
    x0, x1, y0, y1 = 70.0, 660.0, 280.0, 40.0
    xmax = heat["max_loss_mw"]
    ymax = 100 * int(-(-max(rel["kg_per_kw"] for rel in heat["relations"]) * xmax * 1000 // 100))
    X = lambda v: x0 + v / xmax * (x1 - x0)
    Y = lambda v: y0 - v / ymax * (y0 - y1)
    body = []
    for t in range(0, ymax + 1, 100):
        body += [f'<line x1="{x0:.1f}" y1="{Y(t):.1f}" x2="{x1:.1f}" y2="{Y(t):.1f}" stroke="#eeeeee"/>', text(x0 - 8, Y(t) + 4, str(t), "end", 11, MUTED)]
    steps = int(round(xmax / 0.2))
    for i in range(steps + 1):
        body.append(text(X(0.2 * i), y0 + 18, f"{0.2 * i:.1f}", "middle", 11, MUTED))
    for name, loss in r["losses"].items():
        body.append(f'<line x1="{X(loss):.1f}" y1="{y1:.1f}" x2="{X(loss):.1f}" y2="{y0:.1f}" stroke="{CORAL}" stroke-dasharray="4 4"/>')
    names = list(r["losses"].items())
    body.append(text(X(names[0][1]) - 6, y1 + 12, f"cruise, {names[0][0]}: {names[0][1]:.3f} MW", "end", 11, CORAL))
    body.append(text(X(names[1][1]) + 6, y1 + 12, f"{names[1][0]}: {names[1][1]:.3f} MW", "start", 11, CORAL))
    dashes = ("", ' stroke-dasharray="7 4"', ' stroke-dasharray="2 3"')
    for i, rel in enumerate(heat["relations"]):
        body.append(f'<line x1="{X(0):.1f}" y1="{Y(0):.1f}" x2="{X(xmax):.1f}" y2="{Y(rel["kg_per_kw"] * xmax * 1000):.1f}" stroke="{TEAL}" stroke-width="2"{dashes[i % 3]}/>')
        body.append(text(X(xmax) - 4, Y(rel["kg_per_kw"] * xmax * 1000) - 8, f"{rel['kg_per_kw']:.3f} kg/kW", "end", 11, TEAL))
    body += [f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y0:.1f}" stroke="{GRID}"/>',
             text((x0 + x1) / 2, y0 + 38, "power lost and rejected as heat, MW", "middle", 11, MUTED),
             text(16, (y0 + y1) / 2, "mass, kg", "middle", 11, MUTED).replace("<text", f'<text transform="rotate(-90 16 {(y0 + y1) / 2:.1f})"'),
             text(x1, y0 + 56, "cruise only: no relation read covers the hot take-off", "end", 11, MUTED)]
    return svg(680, 350, body, "F6 - mass of heat rejection against the power lost")


# ---------------------------------------------------------------- README section
def render(f, r):
    pw, lines = r["base"]["power"], []
    ref = f["working_reference"]
    lines += ["### F7 · The power of the working reference at its four boundaries", "",
              f"Technology set {ref['technology']}, section {ref['section']}, braced wing {ref['wing']} of {num(ref['span_m'])} m and aspect ratio {ref['aspect_ratio']}, "
              f"at {ref['altitude_ft']:,} ft and {ref['speed_kt']} kt, by the screening of the configurations.", "",
              "```mermaid", "flowchart LR",
              f'  S["Turbine shafts<br/>{pw["shafts"]:.3f} MW"] -->|"generator {pw["generator"]:.2f} · −{pw["shafts"] - pw["terminals"]:.3f} MW"| T["Generator terminals<br/>{pw["terminals"]:.3f} MW"]',
              f'  T -->|"chain {pw["chain"]:.2f} · −{pw["terminals"] - pw["propeller"]:.3f} MW"| P["Propeller shafts<br/>{pw["propeller"]:.3f} MW"]',
              f'  P -->|"propeller {pw["eta_p"]:.2f} · −{pw["propeller"] - pw["useful"]:.3f} MW"| U["Useful power<br/>{pw["useful"]:.3f} MW"]',
              "```", "",
              f"The take-off demand of the mission screening stands at {mc.BOUNDARIES[r['stated']['at']]}, here the propeller shafts ({r['stated']['act']}). "
              f"At {r['stated']['per_kg']:.2f} kW for each kilogram of the take-off mass of this case, {r['base']['takeoff']:,.1f} kg, it is {r['takeoff']['propulsor-shafts']:.3f} MW there. "
              f"At the generator terminals it is that demand, less the {r['stated']['storage_share']:.0%} that storage supplies, divided by the chain, plus {r['stated']['other_loads_kw']:g} kW "
              f"of other electrical loads: {r['takeoff']['generator-terminals']:.3f} MW. At the turbine shafts, through the generator, it is {r['takeoff']['turbine-shafts']:.3f} MW. "
              "The efficiencies are those of the diagram, which is the cruise. The take-off is not drawn.", ""]
    lines += ["### F1 · Stress of the first budget against the published values", "",
              f"![F1]({SVG_FILES['F1']})", "",
              "Each value changes one input of the working reference. A published value of another aircraft is a transfer, class D, "
              "and the boundaries of the studies differ: see each record.", "",
              "| Line | Value | Role | Shift of the margin, points | Kind | Read | Source |", "|---|---|---|---|---|---|---|"]
    for line in r["lines"]:
        for v in line["values"]:
            lines.append(f"| {line['label']} ({line['nominal']}) | {v['label']} | {v['role']} | {v['shift']:+.1f} | "
                         f"{v['kind'] if v['role'] == 'published' else '—'} | {READ.get(v['read'], '—') if v['role'] == 'published' else '—'} | {v['source']} |")
    fold = f["fold"]
    lines += ["", "### F5 · Added mass of a folding tip", "", f"![F5]({SVG_FILES['F5']})", "",
              f"The fitted method gives the added mass as {fold['coefficient']} times one minus the station of the hinge over the half-span. "
              f"Its data are at {', '.join(num(s) for s in fold['data_stations'])} of the half-span. Source: {fold['source']}.", "",
              "| Span on the ground | Station of the hinge | Added mass over wing mass | Within the data |", "|---|---|---|---|"]
    hi = max(fold["data_stations"])
    for span, station, inc in r["fold"]:
        lines.append(f"| {num(span)} m | {station:.4f} | {100 * inc:.2f} % | {'yes' if station <= hi else 'no: extrapolated'} |")
    lines += ["", "### F6 · Mass of heat rejection", "", f"![F6]({SVG_FILES['F6']})", "",
              "| Relation | kg/kW | Read | Source | " + " | ".join(f"Mass at {k}, kg" for k in r["losses"]) + " |",
              "|---|---|---|---|" + "---|" * len(r["losses"])]
    for rel in f["heat"]["relations"]:
        lines.append(f"| {rel['label']} | {rel['kg_per_kw']:.3f} | {READ[rel['read']]} | {rel['source']} | "
                     + " | ".join(f"{rel['kg_per_kw'] * loss * 1000:.0f}" for loss in r["losses"].values()) + " |")
    lines += ["", "Losses at the working reference: " + "; ".join(f"{k}, {v:.3f} MW" for k, v in r["losses"].items())
              + ". These relations are cruise correlations; the studies that size their cooling name the hot take-off."]
    return lines


def figures_svg(f, r):
    return {SVG_FILES["F1"]: figure_f1(r), SVG_FILES["F5"]: figure_f5(r, f["fold"]), SVG_FILES["F6"]: figure_f6(r, f["heat"])}


def run(folder, register, mode=None):
    """Return (failures, output lines). mode is None, "check" or "write" for the README section and the SVG files."""
    folder, register = pathlib.Path(folder), pathlib.Path(register)
    doc, failure = rp.read_yaml(folder / "budget-figures.yaml")
    bad, f, r = ([failure] if failure else []), None, None
    if not bad and not (isinstance(doc, dict) and isinstance(doc.get("analysis"), dict)):
        bad.append("budget-figures.yaml: the top-level key is `analysis`")
    screening = None
    if not bad:
        f = doc["analysis"]
        screening, failure = load_screening(folder, register)
        bad += [failure] if failure else []
    if not bad:
        bad += validate(f, screening)
    if not bad:
        r, failure = compute(f, screening)
        bad += [failure] if failure else []
    head = "budget figures; rule failures: "
    lines = []
    if not bad:
        n = sum(len(line["values"]) for line in r["lines"])
        head = (f"{f['id']} {f['version']} for {f['knot']}: {len(r['lines'])} lines of the budget, {n} values, "
                f"{len(f['heat']['relations'])} heat relations; working reference at {r['base']['power']['shafts']:.6f} MW on the turbine shafts; rule failures: ")
        lines = [rp.safe(x) for x in [""] + render(f, r)]
        if mode:
            failure = rp.generated_section(folder / "README.md", "\n".join([rp.safe(head) + "none"] + lines), mode == "write", BEGIN, END)
            bad += [failure] if failure else []
            for name, content in figures_svg(f, r).items():
                path = folder / name
                current = path.read_text(encoding="utf-8") if path.is_file() else None
                if current != content:
                    if mode == "write":
                        path.write_text(content, encoding="utf-8")
                    else:
                        bad.append(f"{name}: differs from the output; run again with --write")
    bad = [rp.safe(b) for b in bad]
    return bad, [rp.safe(head) + (str(bad) if bad else "none")] + ([] if bad else lines)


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
