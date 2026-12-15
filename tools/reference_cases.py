# Generated 2026-12-15 - reference_cases.py (0.1.0)
"""Study cases of the eWTW at four abreast at the cruise point of the working reference: the cabin widths, outer shapes and wing supports tried.

    python3 tools/reference_cases.py <analysis folder> <KNOT register> [--check | --write]

Reads reference-cases.yaml in the analysis folder, which may stand in the dossier of its KNOT. It names the folder of the
figures of the first budget, from the register, the seats abreast of the study, a reference as those figures have one, a
list of sections and a list of wing supports, each as changes of the inputs of the screening of the configurations, the
technology sets to run and the control case. The tool runs the solver of the working reference, of
tools/budget_figures.py, once for every section, wing support and technology set, on copies of the inputs of
tools/configuration_screen.py with those changes, and writes one table for each technology set, and the differences
against the control case, into the README between two markers.

It refuses what the screening cannot answer for: a reference that is not of the seats abreast declared or whose point is
not given in knots, a change that addresses another section or is not a positive dimension, a case that the screening
does not size, and a take-off mass beyond the mass up to which the level of the metric applies. It checks that the head
of the page, which is written by hand, carries the identifier, the version and the date of the input. On a failure it
exits with status 1, prints only its first line and leaves the page as it was.

It changes no input of the screening and adds no method: every figure is the screening's, with its limits. It sizes nothing,
it recommends no option and states no conformity with any rule.
"""
import math
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import budget_figures as bf  # noqa: E402
import configuration_screen as cfg  # noqa: E402
import relations_project as rp  # noqa: E402

BEGIN, END = "<!-- reference-cases:begin -->", "<!-- reference-cases:end -->"
REFERENCE = ("section", "wing", "point", "span_m", "aspect_ratio", "altitude_ft", "speed_kt")
MEASURES = ("span_m", "aspect_ratio", "altitude_ft", "speed_kt")
NOTE = "Differences are calculated before rounding. Subtracting the displayed values can give a different last digit."
HEAD = "README.md: the head of the page, which is written by hand, does not carry the identifier, the version and the date of the input"


def figure(x):
    """A finite number, and not a truth value."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def load(f, register):
    """The inputs of the screening, read as the figures of the first budget read them, or a failure.

    The analysis names the folder of those figures from the register, so it does not have to stand beside them."""
    name = f.get("first_budget")
    home = pathlib.Path(register) / name if rp.has_text(name) and ".." not in pathlib.PurePosixPath(name).parts and not pathlib.PurePosixPath(name).is_absolute() else None
    if home is None or not (home / "budget-figures.yaml").is_file():
        return None, "first_budget: the folder of the figures of the first budget, from the register"
    return bf.load_screening(home, register)


# ---------------------------------------------------------------- input rules
def validate(f, screening, register):
    bad = []
    for key in ("id", "version", "date", "knot", "first_budget", "abreast", "reference", "technology", "sections", "supports", "control"):
        bad += [f"`{key}` is missing"] * (key not in f)
    if bad:
        return bad
    a, _, points = screening
    if not any(p.stem == f["knot"] for p in rp.record_files(pathlib.Path(register))):
        bad.append(f"knot: `{f['knot']}` has no record in the register")
    ref = f["reference"] if isinstance(f["reference"], dict) else {}
    bad += [f"reference: `{key}` is missing" for key in REFERENCE if key not in ref]
    bad += [f"reference: `{key}` is a finite number above zero" for key in MEASURES if key in ref and not (figure(ref[key]) and ref[key] > 0)]
    for name, key, known in (("section", "sections", a["sections"]), ("wing", "wings", a["wings"]), ("point", "points", points["points"])):
        if name in ref and ref[name] not in [x["key"] for x in known]:
            bad.append(f"reference: `{ref[name]}` is not one of the {key} of the screening")
    section = next((s for s in a["sections"] if s["key"] == ref.get("section")), None)
    if not (isinstance(f["abreast"], int) and not isinstance(f["abreast"], bool) and f["abreast"] > 0):
        bad.append("abreast: the seats abreast of the study, a whole number above zero")
    elif section is not None and section.get("abreast") != f["abreast"]:
        bad.append(f"reference: section `{section['key']}` seats {section.get('abreast')} abreast, and the study is of {f['abreast']} abreast")
    point = next((p for p in points["points"] if p["key"] == ref.get("point")), None)
    if point is not None and point["speed"].get("unit") != "kt":
        bad.append(f"reference: point `{point['key']}` gives its speed in {point['speed'].get('unit')}, and the reference gives it in knots")
    sets = [t["key"] for t in a["technology"]]
    if not (rp.is_list_of(f["technology"], str) and f["technology"]) or len(set(f["technology"])) != len(f["technology"]):
        bad.append("technology: a list of technology sets, each named once")
    else:
        bad += [f"technology: `{t}` is not a technology set of the screening" for t in f["technology"] if t not in sets]
    own = f"sections.{ref.get('section')}."
    for group in ("sections", "supports"):
        items = f[group] if rp.is_list_of(f[group], dict) and f[group] else None
        if items is None:
            bad.append(f"{group}: a list of cases, at least one")
            continue
        keys = [x.get("key") for x in items]
        bad += [f"{group}: the keys are text and each is used once"] * (not all(rp.has_text(k) for k in keys) or len(set(keys)) != len(keys))
        for x in items:
            name, changes = x.get("key", "?"), x.get("set")
            if not (rp.has_text(x.get("label")) and isinstance(changes, list)):
                bad.append(f"{group}: `{name}` needs a label and a list of changes, which may be empty")
            elif not all(isinstance(s, dict) and rp.has_text(s.get("path")) and figure(s.get("value")) for s in changes):
                bad.append(f"{group}: `{name}`: every change names a path and a finite value")
            elif group == "sections" and not all(s["path"].startswith(own) and s["value"] > 0 for s in changes):
                bad.append(f"sections: `{name}`: every change addresses section `{ref.get('section')}` of the screening, which the reference names, and has a value above zero")
            elif group == "supports" and not all(not s["path"].startswith("sections.") and s["value"] >= 0 for s in changes):
                bad.append(f"supports: `{name}`: no change addresses a section, and none has a negative value")
    control = f["control"] if isinstance(f["control"], dict) else {}
    for group, name in (("sections", "section"), ("supports", "support")):
        if rp.is_list_of(f[group], dict) and control.get(name) not in [x.get("key") for x in f[group]]:
            bad.append(f"control: `{name}` names one of the {group}")
    return bad


# ---------------------------------------------------------------- the cases
def sound(case):
    """Every figure that the page prints is a finite number above zero, but the margin, which is only finite."""
    printed = [case.get(k) for k in ("takeoff", "empty", "loaded", "holds", "scoring", "ratio")]
    printed += [case.get("masses", {}).get("wing"), case.get("masses", {}).get("fuselage"), case.get("power", {}).get("shafts")]
    return all(figure(x) and x > 0 for x in printed) and figure(case.get("margin"))


def compute(f, screening):
    """Every section with every wing support at every technology set, and the failures, one for each case that the screening does not answer."""
    a, missions, points = screening
    limit = points["co2_metric"]["limit"]["up_to_kg"]
    rows, bad = [], []
    for sec in f["sections"]:
        for sup in f["supports"]:
            name = f"{sec['key']} with {sup['key']}"
            a2, m2, p2, failure = cfg.changed(a, missions, points, {"set": list(sec["set"]) + list(sup["set"])})
            if failure:
                bad.append(f"{name}: {failure}")
                continue
            try:
                section = next(s for s in a2["sections"] if s["key"] == f["reference"]["section"])
                geom = cfg.section_geometry(cfg.values(a2["cabin"]), section, m2["payload"]["passengers"])
                if not all(figure(geom.get(k)) and geom[k] > 0 for k in ("outer", "height", "length", "cabin")):
                    bad.append(f"{name}: the section has not a width, a height, a length and a cabin above zero")
                    continue
                for tech in f["technology"]:
                    case = bf.solve(a2, m2, p2, dict(f["reference"], technology=tech))
                    if case is None:
                        bad.append(f"{name} at {tech}: the wing loading does not settle on the span")
                    elif figure(case.get("takeoff")) and case["takeoff"] > limit:
                        bad.append(f"{name} at {tech}: the take-off mass, {case['takeoff']:,.0f} kg, is beyond the {limit:,.0f} kg up to which the level of the metric applies")
                    elif not case.get("converged"):
                        bad.append(f"{name} at {tech}: the sizing of the screening does not converge")
                    elif not sound(case):
                        bad.append(f"{name} at {tech}: a figure of the result is not a finite number above zero")
                    else:
                        rows.append({"section": sec["key"], "support": sup["key"], "technology": tech, "geom": geom, "case": case})
            except (ArithmeticError, ValueError) as error:
                bad.append(f"{name}: the screening cannot be solved for these inputs ({type(error).__name__})")
    return (None, bad) if bad else ({"rows": rows}, [])


def find(r, section, support, technology):
    return next(x for x in r["rows"] if (x["section"], x["support"], x["technology"]) == (section, support, technology))


def kg(x):
    return f"{x:,.0f}"


def signed(x, decimals=2, unit=""):
    return ("+" if x > 0 else "−" if x < 0 else "") + f"{abs(x):,.{decimals}f}{unit}"


def render(f, r):
    ref, control = f["reference"], (f["control"]["section"], f["control"]["support"])
    lines = [f"Reference: section `{ref['section']}`, of {f['abreast']} abreast, wing `{ref['wing']}` at {ref['span_m']:g} m of span in flight and aspect ratio {ref['aspect_ratio']:g}, "
             f"point `{ref['point']}` moved to {ref['speed_kt']:g} kt at {ref['altitude_ft']:,.0f} ft. Control case: `{control[0]}` with `{control[1]}`.", "",
             "| Key | Section or wing support | Changes of the inputs of the screening |", "|---|---|---|"]
    for group in ("sections", "supports"):
        for x in f[group]:
            changes = "; ".join(f"`{s['path']}` = {s['value']:g}" for s in x["set"]) or "none"
            lines.append(f"| `{x['key']}` | {x['label']} | {changes} |")
    for tech in f["technology"]:
        base = find(r, *control, tech)["case"]
        lines += ["", f"### Technology set `{tech}`", "",
                  "| Section | Wing | Outer width × height, m | Length, m | Take-off mass, kg | Empty mass, kg | Wing, kg | Fuselage, kg "
                  "| Fuel on L, kg | Wing holds, kg | Fuel on M, kg | Margin to the new-type level | Lift-to-drag in cruise | Cruise power at the turbine shafts, MW |",
                  "|---|---|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|"]
        for x in (y for y in r["rows"] if y["technology"] == tech):
            c, g = x["case"], x["geom"]
            lines.append(f"| `{x['section']}` | `{x['support']}` | {g['outer']:.2f} × {g['height']:.2f} | {g['length']:.2f} | {kg(c['takeoff'])} | {kg(c['empty'])} "
                         f"| {kg(c['masses']['wing'])} | {kg(c['masses']['fuselage'])} | {kg(c['loaded'])} | {kg(c['holds'])} | {kg(c['scoring'])} "
                         f"| {signed(100 * c['margin'], unit=' %')} | {c['ratio']:.2f} | {c['power']['shafts']:.3f} |")
        lines += ["", f"Against the control case, at `{tech}`:", "",
                  "| Section | Wing | Margin, points | Fuel on M, kg | Take-off mass, kg | Empty mass, kg |", "|---|---|--:|--:|--:|--:|"]
        for x in (y for y in r["rows"] if y["technology"] == tech and (y["section"], y["support"]) != control):
            c = x["case"]
            lines.append(f"| `{x['section']}` | `{x['support']}` | {signed(100 * (c['margin'] - base['margin']))} | {signed(c['scoring'] - base['scoring'], 0)} "
                         f"| {signed(c['takeoff'] - base['takeoff'], 0)} | {signed(c['empty'] - base['empty'], 0)} |")
    return lines + ["", NOTE]


def headed(folder, f):
    """Whether the head of the page carries the identifier, the version and the date of the input."""
    page = folder / "README.md"
    text = page.read_text(encoding="utf-8") if page.is_file() else ""
    return text.startswith(f"# {f['id']} ") and f"**Version:** {f['version']} · **Date:** {f['date']} ·" in text


# ---------------------------------------------------------------- run
def run(folder, register, mode=None):
    """Return (failures, output lines). mode is None, "check" or "write" for the generated section of the README."""
    folder, register = pathlib.Path(folder), pathlib.Path(register)
    doc, failure = rp.read_yaml(folder / "reference-cases.yaml")
    bad, f, r = ([failure] if failure else []), None, None
    if not bad and not (isinstance(doc, dict) and isinstance(doc.get("analysis"), dict)):
        bad.append("reference-cases.yaml: the top-level key is `analysis`")
    screening = None
    if not bad:
        f = doc["analysis"]
        screening, failure = load(f, register)
        bad += [failure] if failure else []
    if not bad:
        bad += validate(f, screening, register)
    if not bad:
        r, failures = compute(f, screening)
        bad += failures
    head, lines = "reference cases; rule failures: ", []
    if not bad:
        head = (f"{f['id']} {f['version']} for {f['knot']}: {len(f['sections'])} sections and {len(f['supports'])} wing supports "
                f"at {len(f['technology'])} technology sets, {len(r['rows'])} cases; rule failures: ")
        lines = [rp.safe(x) for x in [""] + render(f, r)]
        if mode and not headed(folder, f):
            bad.append(HEAD)
        elif mode:
            failure = rp.generated_section(folder / "README.md", "\n".join([rp.safe(head) + "none"] + lines), mode == "write", BEGIN, END)
            bad += [failure] if failure else []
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
