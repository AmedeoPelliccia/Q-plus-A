#!/usr/bin/env python3
"""dat001_step_sides.py — where the named bodies of a STEP assembly lie, read from the file itself.

Evidence of KNOT-EWTW-DAT-001 (KNU-EWTW-DAT-001-01); RESEARCH.md of the dossier gives the commands and the results
expected. Standard library only.

It reads an ISO 10303-21 file as Open CASCADE writes an assembly (AP214 or AP242): products, their usage
occurrences, the placement of each occurrence and the vertices of each solid. For every occurrence that carries a
solid it prints the number of vertices, their mean and their bounds in the coordinates of the root product.
It changes nothing and writes nothing unless --out is given.

    python3 dat001_step_sides.py --plan  FILE.step
    python3 dat001_step_sides.py --check FILE.step [--frames dat001_frames.json] [--out report.txt]

--plan  says what would be read and checked, and reads only the header and the counts.
--check reads the geometry and, with --frames, compares the side on which each labelled body lies with the side
        its label declares, in the frame of the model as built (see the frames file).

What it does not do: it does not evaluate surfaces or curves. A body is located by its vertices only, which is
enough to tell on which side of a plane of symmetry it lies, and is not a centre of mass. Of a group of bodies
that the frames file names it gives two radii about the X axis of the root product: that of the mean point of
the vertices of a body, and the mean of the radii of its vertices. The two differ, and neither is the radius of
a surface.
Exit status: 0 the check ran and every comparison it made agrees; 1 at least one disagrees; 2 the file could not
be read as expected.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
from pathlib import Path

VERSION = "0.3.0"
STATEMENT = re.compile(r"#(\d+)\s*=\s*(.*?);\s*(?=#\d+\s*=|\Z)", re.S)
IDENTITY = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0), (0.0, 0.0, 0.0))  # X, Y, Z, origin


class StepError(Exception):
    """The file is not in the shape this reader expects."""


def tokens(text):
    """The arguments of one entity as nested lists: ('ref', n), ('str', s), ('enum', s), numbers, None for $ and *,
    and ('typed', name, [args]) for a typed value or a part of a complex entity."""
    pos, n = 0, len(text)

    def value():
        nonlocal pos
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            raise StepError("unexpected end of an entity")
        c = text[pos]
        if c == "(":
            pos += 1
            items = []
            while True:
                while pos < n and text[pos].isspace():
                    pos += 1
                if pos < n and text[pos] == ")":
                    pos += 1
                    return items
                items.append(value())
                while pos < n and text[pos].isspace():
                    pos += 1
                if pos < n and text[pos] == ",":
                    pos += 1
        if c == "'":
            end = pos + 1
            while True:
                end = text.index("'", end)
                if text[end:end + 2] == "''":
                    end += 2
                    continue
                break
            s = text[pos + 1:end].replace("''", "'")
            pos = end + 1
            return ("str", s)
        if c == "#":
            m = re.compile(r"#(\d+)").match(text, pos)
            pos = m.end()
            return ("ref", int(m.group(1)))
        if c in "$*":
            pos += 1
            return None
        if c == ".":
            end = text.index(".", pos + 1)
            s = text[pos + 1:end]
            pos = end + 1
            return ("enum", s)
        m = re.compile(r"[+-]?\d+\.?\d*(?:[eE][+-]?\d+)?").match(text, pos)
        if m and m.end() > pos:
            pos = m.end()
            s = m.group(0)
            return float(s)
        m = re.compile(r"[A-Z_][A-Z_0-9]*").match(text, pos)
        if not m:
            raise StepError(f"cannot read an argument at: {text[pos:pos + 40]!r}")
        pos = m.end()
        name = m.group(0)
        while pos < n and text[pos].isspace():
            pos += 1
        if pos < n and text[pos] == "(":
            return ("typed", name, value())
        return ("enum", name)

    out = []
    while pos < n:
        while pos < n and text[pos].isspace():
            pos += 1
        if pos >= n:
            break
        out.append(value())
    return out


def read(path):
    """{id: (type, args)}; a complex entity has type '(' and args a list of ('typed', name, args)."""
    raw = Path(path).read_bytes()
    text = raw.decode("utf-8")
    if not text.startswith("ISO-10303-21;"):
        raise StepError("not an ISO 10303-21 file")
    head, sep, data = text.partition("DATA;")
    if not sep:
        raise StepError("no DATA section")
    data = data.rsplit("ENDSEC;", 1)[0]
    entities = {}
    for m in STATEMENT.finditer(data):
        body = " ".join(m.group(2).split())
        if body.startswith("("):
            entities[int(m.group(1))] = ("(", tokens(body[1:-1].strip()))
        else:
            name, _, rest = body.partition("(")
            entities[int(m.group(1))] = (name.strip(), tokens("(" + rest)[0])
    schema = re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']*)'", head)
    processor = re.search(r"FILE_NAME\s*\((.*?)\)\s*;", head, re.S)
    return {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "schema": schema.group(1) if schema else None,
            "file_name": " ".join(processor.group(1).split()) if processor else None, "entities": entities}


def ref(v):
    if not (isinstance(v, tuple) and v[0] == "ref"):
        raise StepError(f"a reference was expected, not {v!r}")
    return v[1]


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def unit(a):
    m = math.sqrt(sum(x * x for x in a))
    if m == 0.0:
        raise StepError("a direction of zero length")
    return tuple(x / m for x in a)


def placement(entities, pid):
    """AXIS2_PLACEMENT_3D as (X, Y, Z, origin). Z is the axis, X the reference direction made perpendicular to it,
    and Y = Z x X: the placement of STEP is right-handed by construction (function build_axes)."""
    kind, a = entities[pid]
    if kind != "AXIS2_PLACEMENT_3D":
        raise StepError(f"#{pid} is {kind}, not AXIS2_PLACEMENT_3D")
    origin = tuple(entities[ref(a[1])][1][1])
    z = unit(tuple(entities[ref(a[2])][1][1])) if a[2] is not None else (0.0, 0.0, 1.0)
    r = tuple(entities[ref(a[3])][1][1]) if a[3] is not None else (1.0, 0.0, 0.0)
    d = sum(p * q for p, q in zip(r, z))
    x = unit(tuple(p - d * q for p, q in zip(r, z)))
    return (x, cross(z, x), z, origin)


def near(p, q, tol=1e-9):
    return all(abs(a - b) <= tol for u, v in zip(p, q) for a, b in zip(u, v))


def to_parent(child, parent):
    """The motion that carries coordinates in the child representation into the parent one, for an item-defined
    transformation whose first item is the placement in the child and whose second is the placement in the parent."""
    cx, cy, cz, co = child
    px, py, pz, po = parent

    def move(p):
        d = tuple(a - b for a, b in zip(p, co))
        local = (sum(a * b for a, b in zip(d, cx)), sum(a * b for a, b in zip(d, cy)), sum(a * b for a, b in zip(d, cz)))
        return tuple(po[i] + local[0] * px[i] + local[1] * py[i] + local[2] * pz[i] for i in range(3))
    return move


def structure(doc):
    """Products, occurrences and the vertices of each solid, in the coordinates of the root product."""
    e = doc["entities"]
    by = {}
    for i, (kind, a) in e.items():
        by.setdefault(kind, []).append(i)
    product_of_pd = {}
    for i in by.get("PRODUCT_DEFINITION", []):
        formation = ref(e[i][1][2])
        product_of_pd[i] = e[ref(e[formation][1][2])][1][0][1]
    shape_owner = {i: ref(e[i][1][2]) for i in by.get("PRODUCT_DEFINITION_SHAPE", [])}
    rep_of_pd, occurrence_of_shape = {}, {}
    for i in by.get("SHAPE_DEFINITION_REPRESENTATION", []):
        owner = shape_owner[ref(e[i][1][0])]
        if e[owner][0] == "PRODUCT_DEFINITION":
            rep_of_pd[owner] = ref(e[i][1][1])
    for shape, owner in shape_owner.items():
        if e[owner][0] == "NEXT_ASSEMBLY_USAGE_OCCURRENCE":
            occurrence_of_shape[shape] = owner
    moves, not_identity = {}, 0
    for i in by.get("CONTEXT_DEPENDENT_SHAPE_REPRESENTATION", []):
        relation, shape = ref(e[i][1][0]), ref(e[i][1][1])
        parts = {p[1]: p[2] for p in e[relation][1] if isinstance(p, tuple) and p[0] == "typed"}
        transformation = ref(parts["REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION"][0])
        first, second = (placement(e, ref(v)) for v in e[transformation][1][2:4])
        if not (near(first, IDENTITY) and near(second, IDENTITY)):
            not_identity += 1
        moves[occurrence_of_shape[shape]] = to_parent(first, second)
    children = {}
    for i in by.get("NEXT_ASSEMBLY_USAGE_OCCURRENCE", []):
        a = e[i][1]
        children.setdefault(ref(a[3]), []).append((i, a[1][1] if a[1] else "", ref(a[4])))
    used = {c for group in children.values() for _, _, c in group}
    roots = [pd for pd in product_of_pd if pd not in used]
    if len(roots) != 1:
        raise StepError(f"{len(roots)} root products, one was expected")

    def vertices(rep):
        seen, stack, points = set(), [rep], []
        while stack:
            i = stack.pop()
            if i in seen:
                continue
            seen.add(i)
            kind, a = e[i]
            if kind == "VERTEX_POINT":
                points.append(tuple(e[ref(a[1])][1][1]))
                continue
            flat = [a]
            while flat:
                v = flat.pop()
                if isinstance(v, list):
                    flat.extend(v)
                elif isinstance(v, tuple) and v[0] == "ref":
                    stack.append(v[1])
                elif isinstance(v, tuple) and v[0] == "typed":
                    flat.append(v[2])
        return points

    bodies = []

    def walk(pd, name, chain):
        rep = rep_of_pd.get(pd)
        if rep is not None and e[rep][0] == "ADVANCED_BREP_SHAPE_REPRESENTATION":
            points = vertices(rep)
            for move in reversed(chain):
                points = [move(p) for p in points]
            bodies.append({"name": name, "product": product_of_pd[pd], "points": points})
        for occurrence, label, child in children.get(pd, []):
            walk(child, label or product_of_pd[child], chain + [moves[occurrence]])

    walk(roots[0], product_of_pd[roots[0]], [])
    units = sorted({p[1] for i in by.get("(", []) for p in e[i][1]
                    if isinstance(p, tuple) and p[0] == "typed" and p[1] == "SI_UNIT" and ("enum", "METRE") in p[2]
                    for p in [("u", (p[2][0][1] + " " if p[2][0] else "") + "METRE")]})
    return {"root": product_of_pd[roots[0]], "bodies": bodies, "occurrences": len(moves), "not_identity": not_identity,
            "length_units": units}


def summary(body):
    pts = body["points"]
    n = len(pts)
    mean = tuple(sum(p[i] for p in pts) / n for i in range(3))
    low = tuple(min(p[i] for p in pts) for i in range(3))
    high = tuple(max(p[i] for p in pts) for i in range(3))
    return n, mean, low, high


def radii(points):
    """Two radii of a set of points about the X axis: that of their mean point, and the mean of their own radii.
    The first is the smaller unless every point lies in one half-plane that ends on the axis."""
    n = len(points)
    mean_y, mean_z = sum(p[1] for p in points) / n, sum(p[2] for p in points) / n
    return math.hypot(mean_y, mean_z), sum(math.hypot(p[1], p[2]) for p in points) / n


def side_axis(frames, frame_id):
    """The coordinate axis of the frame, with its sign, that points to starboard, from the physical directions the
    frames file declares for its axes. None if no axis of the frame is lateral."""
    axes = frames["frames"][frame_id]["axes"]
    for index, letter in enumerate("XYZ"):
        if axes[letter] in ("starboard", "port"):
            return index, 1.0 if axes[letter] == "starboard" else -1.0
    return None


def report(doc, model, frames=None):
    out = [f"dat001_step_sides {VERSION}", f"file sha256 : {doc['sha256']}", f"file bytes  : {doc['bytes']}",
           f"schema      : {doc['schema']}", f"written by  : {doc['file_name']}", f"entities    : {len(doc['entities'])}", f"length unit : {', '.join(model['length_units']) or 'not found'}",
           f"root product: {model['root']}", f"occurrences : {model['occurrences']}, of which {model['not_identity']} placed by a motion other than the identity",
           f"solids      : {len(model['bodies'])}", "",
           f"{'occurrence':<32}{'vertices':>9}  {'mean x':>10}{'mean y':>10}{'mean z':>10}   {'y min':>9}{'y max':>9}"]
    rows = {}
    for body in sorted(model["bodies"], key=lambda b: b["name"]):
        n, mean, low, high = summary(body)
        rows[body["name"]] = (n, mean, low, high)
        out.append(f"{body['name']:<32}{n:>9}  {mean[0]:>10.1f}{mean[1]:>10.1f}{mean[2]:>10.1f}   {low[1]:>9.1f}{high[1]:>9.1f}")
    disagree = 0
    if frames is not None:
        check = frames["artefact_check"]
        axis = side_axis(frames, check["frame_as_built"])
        out += ["", f"Sides, in the frame `{check['frame_as_built']}` of the frames file "
                    f"({', '.join(k + ' ' + v for k, v in frames['frames'][check['frame_as_built']]['axes'].items())}):"]
        if axis is None:
            raise StepError("the frame as built declares no lateral axis")
        index, sign = axis
        for item in check["labelled_bodies"]:
            names = [name for name in rows if name == item["occurrence"] or name.startswith(item["occurrence"] + "#")]
            if not names:
                out.append(f"[MISSING] {item['occurrence']}: no such occurrence in the file")
                disagree += 1
                continue
            for name in names:
                n, mean, low, high = rows[name]
                starboard = sign * mean[index]
                lies = "starboard (RH)" if starboard > 0 else "port (LH)" if starboard < 0 else "on the plane of symmetry"
                declared = {"LH": "port (LH)", "RH": "starboard (RH)"}[item["declared_side"]]
                same = lies == declared
                disagree += not same
                out.append(f"[{'AGREES' if same else 'DIFFERS'}] {name} ({item['label']}): declared {declared}; "
                           f"lies to {lies}, mean {'XYZ'[index]} = {mean[index]:+.1f}")
        points = {body["name"]: body["points"] for body in model["bodies"]}
        for group in check.get("taper", []):
            members = sorted((rows[name][1][0], name) + radii(points[name]) for name in rows
                             if name.startswith(group["occurrence_prefix"]))
            if len(members) >= 2:
                first, last = members[0], members[-1]
                later = [(a, b) for a in members for b in members if b[0] > a[0] + 1e-6]
                falls = all(b[k] < a[k] for a, b in later for k in (2, 3))
                grows = all(b[k] > a[k] for a, b in later for k in (2, 3))
                trend = ("both fall as x grows: the shell narrows toward +X" if falls else
                         "both grow with x: the shell narrows toward -X" if grows else "they do not change one way with x")
                out.append(f"[INFO] {group['occurrence_prefix']}: radius of the mean point {first[2]:.1f} at mean x {first[0]:.1f} and "
                           f"{last[2]:.1f} at mean x {last[0]:.1f}; mean of the vertex radii {first[3]:.1f} and {last[3]:.1f}; "
                           f"over {len(members)} bodies {trend}")
        out.append("")
        out.append(f"{disagree} labelled {'body differs' if disagree == 1 else 'bodies differ'} from the declared side"
                   if disagree else "every labelled body lies on its declared side")
    return "\n".join(out) + "\n", disagree


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--plan", action="store_true", help="say what would be read and checked")
    mode.add_argument("--check", action="store_true", help="read the geometry and report")
    parser.add_argument("step", type=Path)
    parser.add_argument("--frames", type=Path, help="frames file with the labelled bodies to compare")
    parser.add_argument("--out", type=Path, help="also write the report to this file")
    args = parser.parse_args(argv)
    try:
        doc = read(args.step)
        frames = json.loads(args.frames.read_text(encoding="utf-8")) if args.frames else None
        if args.plan:
            kinds = {}
            for kind, _ in doc["entities"].values():
                kinds[kind] = kinds.get(kind, 0) + 1
            lines = [f"dat001_step_sides {VERSION} — plan, nothing is evaluated", f"file sha256 : {doc['sha256']}",
                     f"schema      : {doc['schema']}",
                     f"to read     : {kinds.get('PRODUCT', 0)} products, {kinds.get('NEXT_ASSEMBLY_USAGE_OCCURRENCE', 0)} occurrences, "
                     f"{kinds.get('MANIFOLD_SOLID_BREP', 0)} solids, {kinds.get('VERTEX_POINT', 0)} vertices",
                     "to report   : for each occurrence with a solid, the mean and the bounds of its vertices in root coordinates"]
            if frames:
                check = frames["artefact_check"]
                lines.append(f"to compare  : {len(check['labelled_bodies'])} labelled bodies with their declared side, "
                             f"in the frame `{check['frame_as_built']}`")
            print("\n".join(lines))
            return 0
        text, disagree = report(doc, structure(doc), frames)
    except (StepError, KeyError, ValueError, OSError, UnicodeDecodeError) as problem:
        print(f"dat001_step_sides: cannot read the file as expected: {problem!r}", file=sys.stderr)
        return 2
    sys.stdout.write(text)
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    return 1 if disagree else 0


if __name__ == "__main__":
    sys.exit(main())
