#!/usr/bin/env python3
"""dat001_glb_units.py — the unit of a glTF binary preview, measured in world coordinates.

Evidence of KNOT-EWTW-DAT-001 (KNU-EWTW-DAT-001-01); RESEARCH.md of the dossier gives the commands and the results
expected. Standard library only. It reads a .glb file and writes nothing unless --out is given.

    python3 dat001_glb_units.py --plan  FILE.glb
    python3 dat001_glb_units.py --check FILE.glb --frames dat001_frames.json --model EWTW-533001-000 [--out report.txt]

glTF 2.0 gives the metre as the unit of every linear distance (its section 3.4). The positions that a file stores
carry no unit: they are metres once the global transform of their node is applied (section 3.7.4), and the global
transform of a node is that of its parent times its own (section 3.5.3). So the script composes the transform of
every node from the root of the scene, applies it to the positions as stored, and measures in world coordinates. A
scale at any node of the chain is part of the measure.

What it measures: the node that the frames file names as the envelope of the model (`preview_node`), along the image
of the X axis of the model, and all the meshes together. It compares the span of the envelope with the length that
the frames file declares for it in millimetres, between `x_fwd` and `x_aft`.

What it does not do: it says nothing of the side on which a body lies, and it does not compare a mesh with a solid.
Exit status: 0 the span of the envelope is its declared length in metres, within 1e-5 m; 1 it is not, or the
comparison could not be made; 2 the file could not be read as expected.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import struct
import sys
from pathlib import Path

VERSION = "0.3.0"
TOLERANCE_M = 1e-5
IDENTITY = [[1.0, 0.0, 0.0, 0.0], [0.0, 1.0, 0.0, 0.0], [0.0, 0.0, 1.0, 0.0], [0.0, 0.0, 0.0, 1.0]]


class GlbError(Exception):
    """The file is not in the shape this reader expects."""


def read(path):
    raw = Path(path).read_bytes()
    if len(raw) < 20 or raw[:4] != b"glTF":
        raise GlbError("not a glTF binary file")
    version, length = struct.unpack_from("<II", raw, 4)
    size, kind = struct.unpack_from("<I4s", raw, 12)
    if kind != b"JSON" or 20 + size > len(raw):
        raise GlbError("the first chunk is not the JSON chunk")
    binary, at = b"", 20 + size
    if at + 8 <= len(raw):
        bsize, bkind = struct.unpack_from("<I4s", raw, at)
        if bkind == b"BIN\x00":
            binary = raw[at + 8:at + 8 + bsize]
    return {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "container": version, "declared_bytes": length,
            "json": json.loads(raw[20:20 + size].decode("utf-8")), "bin": binary}


def times(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def local(node):
    """The transform of a node as a 4 x 4 matrix, rows first: its matrix, or translation times rotation times scale."""
    if "matrix" in node:
        m = node["matrix"]                                  # glTF stores a matrix by columns
        return [[float(m[4 * j + i]) for j in range(4)] for i in range(4)]
    tx, ty, tz = node.get("translation", (0.0, 0.0, 0.0))
    x, y, z, w = node.get("rotation", (0.0, 0.0, 0.0, 1.0))
    sx, sy, sz = node.get("scale", (1.0, 1.0, 1.0))
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[r[0][0] * sx, r[0][1] * sy, r[0][2] * sz, tx],
            [r[1][0] * sx, r[1][1] * sy, r[1][2] * sz, ty],
            [r[2][0] * sx, r[2][1] * sy, r[2][2] * sz, tz],
            [0.0, 0.0, 0.0, 1.0]]


def world_transforms(doc):
    """The global transform of every node reached from the roots of the scene: that of its parent times its own."""
    nodes, out = doc["nodes"], {}
    stack = [(r, IDENTITY) for r in doc["scenes"][doc.get("scene", 0)]["nodes"]]
    while stack:
        i, parent = stack.pop()
        if i in out:
            raise GlbError(f"node {i} is reached twice from the roots of the scene")
        out[i] = times(parent, local(nodes[i]))
        stack += [(c, out[i]) for c in nodes[i].get("children", [])]
    return out


def stored(glb, accessor_index, cache):
    """The positions of an accessor as the file stores them."""
    if accessor_index in cache:
        return cache[accessor_index]
    doc = glb["json"]
    acc = doc["accessors"][accessor_index]
    if acc.get("type") != "VEC3" or acc.get("componentType") != 5126 or "sparse" in acc or "bufferView" not in acc:
        raise GlbError(f"accessor {accessor_index} is not a plain array of three floats")
    view = doc["bufferViews"][acc["bufferView"]]
    if view.get("buffer", 0) != 0 or "uri" in doc["buffers"][0]:
        raise GlbError("the positions are not in the binary chunk of the file")
    start, stride, count = view.get("byteOffset", 0) + acc.get("byteOffset", 0), view.get("byteStride", 12), acc["count"]
    if start + stride * (count - 1) + 12 > len(glb["bin"]):
        raise GlbError(f"accessor {accessor_index} runs past the end of the binary chunk")
    if stride == 12:
        flat = struct.unpack_from(f"<{3 * count}f", glb["bin"], start)
        points = [flat[k:k + 3] for k in range(0, 3 * count, 3)]
    else:
        points = [struct.unpack_from("<3f", glb["bin"], start + k * stride) for k in range(count)]
    cache[accessor_index] = points
    return points


def measure(glb):
    """World bounds of all the meshes, and for each node that carries a mesh its world points and its transform."""
    doc = glb["json"]
    transforms, cache, by_node = world_transforms(doc), {}, {}
    low, high, primitives, used = [math.inf] * 3, [-math.inf] * 3, 0, set()
    for i, m in transforms.items():
        node = doc["nodes"][i]
        if "mesh" not in node:
            continue
        points = []
        for primitive in doc["meshes"][node["mesh"]]["primitives"]:
            primitives += 1
            index = primitive["attributes"]["POSITION"]
            used.add(index)
            for x, y, z in stored(glb, index, cache):
                p = (m[0][0] * x + m[0][1] * y + m[0][2] * z + m[0][3],
                     m[1][0] * x + m[1][1] * y + m[1][2] * z + m[1][3],
                     m[2][0] * x + m[2][1] * y + m[2][2] * z + m[2][3])
                points.append(p)
        for p in points:
            for k in range(3):
                low[k], high[k] = min(low[k], p[k]), max(high[k], p[k])
        by_node[i] = (points, m)
    if not by_node:
        raise GlbError("no node of the scene carries a mesh")
    return {"low": low, "high": high, "by_node": by_node, "primitives": primitives,
            "positions": sum(len(cache[k]) for k in used), "transforms": transforms}


def span_along_x(points, m):
    """The span of the points along the image of the X axis of the model, in world units."""
    d = (m[0][0], m[1][0], m[2][0])
    norm = math.sqrt(sum(c * c for c in d))
    if norm == 0.0:
        raise GlbError("a node transform sends the X axis of the model to nothing")
    along = [sum(p[k] * d[k] for k in range(3)) / norm for p in points]
    return max(along) - min(along)


def report(glb, frames=None, model=None):
    doc = glb["json"]
    got = measure(glb)
    low, high = got["low"], got["high"]
    roots = doc["scenes"][doc.get("scene", 0)]["nodes"]
    scaled = [n.get("name", str(i)) for i, n in enumerate(doc["nodes"]) if "scale" in n or "matrix" in n]
    out = [f"dat001_glb_units {VERSION}", f"file sha256 : {glb['sha256']}", f"file bytes  : {glb['bytes']}",
           f"glTF        : container {glb['container']}, asset {doc['asset'].get('version')}, generator {doc['asset'].get('generator')}",
           f"nodes       : {len(doc['nodes'])}, of which {len(got['transforms'])} reached from the scene; meshes {len(doc.get('meshes', []))}",
           f"positions   : {got['positions']} in {got['primitives']} primitives"]
    for r in roots:
        node = doc["nodes"][r]
        moves = {k: node[k] for k in ("rotation", "translation", "scale", "matrix") if k in node}
        out.append(f"scene root  : {node.get('name', r)}, own transform {moves or 'none'}")
    all_points = [p for points, _ in got["by_node"].values() for p in points]
    root_m = got["transforms"][roots[0]]
    out += [f"scaled nodes: {', '.join(scaled) or 'none'}",
            f"world bounds: x {low[0]:.3f} to {high[0]:.3f}, y {low[1]:.3f} to {high[1]:.3f}, z {low[2]:.3f} to {high[2]:.3f}, after the node transforms",
            f"world span  : {span_along_x(all_points, root_m):.3f} world units along the image of the X axis of the model, all meshes; "
            "glTF 2.0 reads world units as metres", ""]
    if frames is None:
        out.append("[INFO] no frames file: the span is not compared with a declared length")
        return "\n".join(out) + "\n", 1
    envelope = frames["models"][model]["envelope"]
    name = envelope.get("preview_node")
    carriers = [i for i in got["by_node"] if doc["nodes"][i].get("name") == name]
    declared_mm = abs(float(envelope["x_aft"]) - float(envelope["x_fwd"]))
    if not name or len(carriers) != 1:
        out.append(f"[DIFFERS] the frames file names the envelope node {name!r}, and {len(carriers)} nodes with a mesh carry that name: no comparison")
        return "\n".join(out) + "\n", 1
    points, m = got["by_node"][carriers[0]]
    span = span_along_x(points, m)
    out.append(f"envelope    : node {name}, {len(points)} positions, spans {span:.6f} world units along the image of the X axis of the model")
    out.append(f"declared    : {declared_mm:.1f} mm between X = {float(envelope['x_fwd']):.1f} and X = {float(envelope['x_aft']):.1f} "
               f"in the frames file, that is {declared_mm / 1000.0:.6f} m")
    good = abs(span - declared_mm / 1000.0) <= TOLERANCE_M
    if good:
        verdict = "the preview is in metres"
    elif abs(span - declared_mm) <= TOLERANCE_M * 1000.0:
        verdict = f"the preview is {span / (declared_mm / 1000.0):.3f} times too large: its world positions are millimetres"
    else:
        verdict = f"the preview is {span / (declared_mm / 1000.0):.6f} times the declared length: neither metres nor millimetres"
    out += ["", f"[{'AGREES' if good else 'DIFFERS'}] unit of the preview: expected {declared_mm / 1000.0:.6f} world units, within {TOLERANCE_M} | "
                f"actual {span:.6f}: {verdict}"]
    return "\n".join(out) + "\n", 0 if good else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--plan", action="store_true", help="say what would be read and compared")
    mode.add_argument("--check", action="store_true", help="read, measure and report")
    parser.add_argument("glb", type=Path)
    parser.add_argument("--frames", type=Path, help="frames file with the envelope to compare with")
    parser.add_argument("--model", help="station model of the frames file whose envelope is compared")
    parser.add_argument("--out", type=Path, help="also write the report to this file")
    args = parser.parse_args(argv)
    try:
        glb = read(args.glb)
        frames = json.loads(args.frames.read_text(encoding="utf-8")) if args.frames else None
        if frames is not None and args.model not in frames["models"]:
            raise GlbError(f"--model names no station model of the frames file: {args.model!r}")
        if args.plan:
            doc = glb["json"]
            print("\n".join([f"dat001_glb_units {VERSION} — plan, nothing is measured", f"file sha256 : {glb['sha256']}",
                             f"to read     : {len(doc['nodes'])} nodes and their transforms, {len(doc.get('meshes', []))} meshes, "
                             f"the positions of the binary chunk, {len(glb['bin'])} bytes",
                             "to compare  : " + (f"the span of the node {frames['models'][args.model]['envelope'].get('preview_node')!r} in world "
                                                 f"coordinates with the length of the envelope of {args.model}, declared in millimetres"
                                                 if frames else "nothing: no frames file")]))
            return 0
        text, status = report(glb, frames, args.model)
    except (GlbError, KeyError, IndexError, TypeError, ValueError, OSError, struct.error) as problem:
        print(f"dat001_glb_units: cannot read the file as expected: {problem!r}", file=sys.stderr)
        return 2
    sys.stdout.write(text)
    if args.out:
        args.out.write_text(text, encoding="utf-8")
    return status


if __name__ == "__main__":
    sys.exit(main())
