#!/usr/bin/env python3
"""dat001_verify_solids.py — two STEP assemblies compared solid by solid, each solid with its namesake.

Evidence of KNOT-EWTW-DAT-001 (KNU-EWTW-DAT-001-01); RESEARCH.md of the dossier gives the commands and the results
expected. Needs CadQuery 2.8.0, which brings the Open CASCADE kernel. It reads two files and writes nothing.

    python3 dat001_verify_solids.py --plan
    python3 dat001_verify_solids.py --check A.step B.step --relation mirror-y
    python3 dat001_verify_solids.py --check A.step B.step --relation identical

A solid is named by the path of its occurrence in the assembly. A solid of B is compared with the solid of A that has
the same path, never with the nearest one, so that two bodies whose names were exchanged do not pass. --relation says
what B is expected to be: `identical`, the same solids in the same places, or `mirror-y`, the image of A in the plane
Y = 0 of the model.

The checks, with tolerances that are fixed here and are not arguments. Volumes, centres and moments are taken by the
adaptive integration of the kernel at 1e-9.

  S1  paths      both files give the same paths, each met once and with exactly one solid
  S2  volume     |V(B) / V(A) - 1| <= 1e-9
  S3  centre     no more than 1e-6 mm from the centre of mass of B to the image of the centre of A
  S4  inertia    each element of the matrix of inertia of B, about its centre of mass and on axes parallel to those
                 of the model, within 1e-6 of that of the image of A, as a share of the largest element
  S5  common     the volume that B shares with the image of A is within 1e-8 of the volume of A and of the volume of B
  S6  vertices   with `identical` only: the same number of vertices, and none of one farther than 1e-6 mm from a
                 vertex of the other

S6 is not made under `mirror-y`: where a surface is turned, such as a cylinder, the kernel closes it along a seam and
puts vertices on it; the place of that seam belongs to how the solid was built and not to its shape, and a solid and
the image of its namesake can be the same shape with their seams apart.

What it does not do: it compares no surface point by point, so that S2 to S5 together are strong evidence that two
solids are the same shape and not a proof; it uses one kernel, and an error of that kernel would not show; it reads no
preview. Exit status: 0 every check made holds for every path; 1 at least one does not; 2 a file could not be read as
an assembly.
"""
import argparse
import hashlib
import math
import pathlib
import sys

VERSION = "0.1.0"
EPS = 1e-9          # adaptive integration of the kernel
VOLUME = 1e-9       # S2, relative
CENTRE = 1e-6       # S3, mm
INERTIA = 1e-6      # S4, share of the largest element; the kernel integrates second moments less finely than volume
WHOLE = 1e-8        # S5, relative
NEAR = 1e-6         # S6, mm
RELATIONS = {"identical": "the same solids in the same places", "mirror-y": "the image of A in the plane Y = 0"}
WHAT = {"identical": "the same as their namesake of A", "mirror-y": "the image of their namesake of A in the plane Y = 0"}


def plan():
    return [f"dat001_verify_solids {VERSION} — plan, nothing is read or computed",
            "pairing : by the path of the occurrence, one solid of B for one solid of A",
            "relation: " + "; ".join(f"{k}, {v}" for k, v in RELATIONS.items()),
            f"measures: volume, centre of mass and matrix of inertia by the adaptive integration of the kernel at {EPS}",
            "S1  paths      the same paths in both files, each met once and with exactly one solid",
            f"S2  volume     |V(B) / V(A) - 1| <= {VOLUME}",
            f"S3  centre     <= {CENTRE} mm from the centre of mass of B to the image of the centre of A",
            f"S4  inertia    each element of the matrix of inertia about the centre of mass within {INERTIA} of the largest element",
            f"S5  common     the volume shared by B and the image of A within {WHOLE} of the volume of each",
            f"S6  vertices   with `identical` only: the same number, and none farther than {NEAR} mm from a vertex of the other"]


def digest(path):
    return hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest()


def solids_by_path(path):
    """The solids of a STEP assembly by the path of their occurrence, and the paths that are met twice or that do not
    hold exactly one solid."""
    import cadquery as cq
    found, odd = {}, []
    for shape, name, location, _ in cq.Assembly.load(str(path)):
        got = shape.moved(location).Solids()
        if len(got) != 1 or name in found:
            odd.append(name)
        else:
            found[name] = got[0]
    return found, odd


def properties(shape):
    """Volume, centre of mass and matrix of inertia about that centre, on axes parallel to those of the model, by the
    adaptive integration of the kernel."""
    from OCP.BRepGProp import BRepGProp
    from OCP.GProp import GProp_GProps
    props = GProp_GProps()
    BRepGProp.VolumeProperties_s(shape.wrapped, props, EPS, True, False)
    c, m = props.CentreOfMass(), props.MatrixOfInertia()
    return props.Mass(), (c.X(), c.Y(), c.Z()), [[m.Value(i, j) for j in (1, 2, 3)] for i in (1, 2, 3)]


def farthest(points_a, points_b):
    """The greatest distance from a point of one list to the nearest point of the other, both ways."""
    def one_way(ps, qs):
        return max(min(math.dist(p, q) for q in qs) for p in ps)
    return max(one_way(points_a, points_b), one_way(points_b, points_a))


def compare(a, b, relation):
    """The measures of one pair: the solid a of A, the solid b of B."""
    mirror = relation == "mirror-y"
    sign = (1.0, -1.0, 1.0) if mirror else (1.0, 1.0, 1.0)
    send = lambda p: (p[0] * sign[0], p[1] * sign[1], p[2] * sign[2])
    image = a.mirror("XZ") if mirror else a
    va, ca, ia = properties(a)
    vb, cb, ib = properties(b)
    vi, _, ii = properties(image)
    scale = max(abs(x) for row in ia for x in row)
    apart = lambda m: max(abs(m[i][j] - sign[i] * sign[j] * ia[i][j]) for i in range(3) for j in range(3)) / scale
    inertia = apart(ib)
    both = image.intersect(b)
    vc = abs(properties(both)[0]) if both.isValid() and both.Solids() else 0.0
    row = {"volume": abs(vb / va - 1.0), "centre": math.dist(cb, send(ca)), "inertia": inertia,
           "common": max(abs(vc / abs(vi) - 1.0), abs(vc / vb - 1.0)), "image_volume": abs(abs(vi) / va - 1.0),
           "image_inertia": apart(ii)}
    if not mirror:
        pa, pb = [v.toTuple() for v in a.Vertices()], [v.toTuple() for v in b.Vertices()]
        row["counts"] = (len(pa), len(pb))
        row["vertices"] = farthest(pa, pb) if pa and pb else math.inf
    return row


def check(file_a, file_b, relation):
    import cadquery as cq
    out = [f"dat001_verify_solids {VERSION}", f"CadQuery {cq.__version__}",
           f"A sha256 : {digest(file_a)}", f"B sha256 : {digest(file_b)}",
           f"relation : B is expected to be {RELATIONS[relation]}", ""]
    a, a_odd = solids_by_path(file_a)
    b, b_odd = solids_by_path(file_b)
    same = sorted(a) == sorted(b) and not a_odd and not b_odd
    out.append(f"S1 | {'PASS' if same else 'FAIL'} | paths: {len(a)} in A and {len(b)} in B, each with one solid; the same in both: "
               f"{sorted(a) == sorted(b)}; met twice or without exactly one solid: {len(a_odd) + len(b_odd)}")
    if not same:
        only = sorted(set(a) ^ set(b))
        out += [f"   | only in one file: {', '.join(only[:8])}" if only else "   | the paths agree, and some are not usable",
                "", "result | the solids could not be paired"]
        return out, 1
    rows = {name: compare(a[name], b[name], relation) for name in sorted(a)}
    short = lambda name: name.split("/")[-1]
    bad = set()

    def line(cid, label, key, limit, unit):
        worst = max(rows, key=lambda n: rows[n][key])
        failing = sorted(n for n in rows if not rows[n][key] <= limit)
        bad.update(failing)
        out.append(f"{cid} | {'PASS' if not failing else 'FAIL'} | {label}: greatest {rows[worst][key]:.3e}{unit} at {short(worst)}; limit {limit}{unit}"
                   + (f"; over the limit: {', '.join(short(n) for n in failing)}" if failing else ""))

    line("S2", "relative difference of volume", "volume", VOLUME, "")
    line("S3", "centre of mass to the image of its namesake's", "centre", CENTRE, " mm")
    line("S4", "matrix of inertia about the centre of mass, as a share of its largest element", "inertia", INERTIA, "")
    line("S5", "common volume against the volume of each", "common", WHOLE, "")
    if relation == "identical":
        uneven = sorted(n for n in rows if rows[n]["counts"][0] != rows[n]["counts"][1])
        bad.update(uneven)
        line("S6", "vertex to the nearest vertex of its namesake", "vertices", NEAR, " mm")
        if uneven:
            out.append(f"   | FAIL | the number of vertices differs at: {', '.join(short(n) for n in uneven)}")
    else:
        out.append("S6 | not made | vertices are compared with `identical` only: a seam is not a feature of the shape")
    out.append(f"   | INFO | the kernel's own measures of a solid of A and of its image agree within "
               f"{max(rows[n]['image_volume'] for n in rows):.3e} of the volume and {max(rows[n]['image_inertia'] for n in rows):.3e} of the matrix of inertia")
    for name in sorted(bad):
        r = rows[name]
        out.append(f"   | {short(name)}: volume {r['volume']:.3e}; centre {r['centre']:.3e} mm; inertia {r['inertia']:.3e}; common {r['common']:.3e}"
                   + (f"; vertices {r['vertices']:.3e} mm, {r['counts'][0]} and {r['counts'][1]}" if "vertices" in r else ""))
    out += ["", f"result | {len(rows) - len(bad)} of {len(rows)} solids of B are {WHAT[relation]}"
            + (f"; not so: {', '.join(short(n) for n in sorted(bad))}" if bad else "")]
    return out, (1 if bad else 0)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--plan", action="store_true", help="say what would be compared, and compare nothing")
    mode.add_argument("--check", nargs=2, metavar=("A.step", "B.step"), help="compare the solids of B with their namesakes of A")
    ap.add_argument("--relation", choices=sorted(RELATIONS), help="what B is expected to be")
    args = ap.parse_args(argv)
    if args.plan:
        print("\n".join(plan()))
        return 0
    if not args.relation:
        ap.error("--check needs --relation")
    try:
        out, status = check(args.check[0], args.check[1], args.relation)
    except (OSError, ValueError, RuntimeError) as problem:
        print(f"dat001_verify_solids: cannot read the files as assemblies: {problem!r}", file=sys.stderr)
        return 2
    print("\n".join(out))
    return status


if __name__ == "__main__":
    sys.exit(main())
