"""Recuts the DIN rail slot of the 5020 fan drop bracket for a 10 mm aluminium rail.

usage: rail_slot.py <Aluminium DIN-DropBracket_x2_5020_FAN v104.stl> <out.stl>

The slot is a through cut in a flat plate. The old slot is filled, then a new one is cut on the same floor, so
the bracket's outline and the 3 mm under the rail stay as they were. Needs numpy, shapely and manifold3d.
"""
import struct
import sys

import numpy as np
from manifold3d import CrossSection, Manifold, Mesh, OpType
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

# The slot in the original file, measured from it (mm, file coordinates: x across the rail, y up the bracket).
FLOOR_Y = -33.50          # face the rail's base sits on
OLD_TOP_Y = -26.00        # top of the old flange slots, 7.5 mm above the floor
OLD_HALF_WIDTH = 17.60
PLATE_Z = 8.05            # plate thickness

# The new slot, as half widths from the centre line and heights above the floor.
DEPTH = 10.50             # rail measured 10.37 mm; IDEC lists 10.49 mm for its aluminium rail
BASE_HALF = 15.80         # 31.1 to 31.2 mm base on AutomationDirect's drawing
BASE_T = 1.90
LEG_IN = 12.85            # 26.0 mm between the legs on that drawing
LEG_OUT = 14.75           # 1.5 mm legs on that drawing
FLANGE_HALF = 17.75       # 35.0 mm overall
FLANGE_T = 2.20           # flanges 1.0 mm at the tip and about 1.5 mm at the root; room for a 10.0 mm rail too
CORNER_R = 0.25

BOTTOM_CHAMFER = (0.25, 0.40)   # width, height: the original slot's first-layer relief
TOP_ROUND = 0.45                # radius of the original slot's top edge
STEP = 0.05


def read_stl(path):
    raw = open(path, "rb").read()
    n = struct.unpack("<I", raw[80:84])[0]
    assert len(raw) == 84 + 50 * n, "not a binary STL"
    tri = np.frombuffer(raw, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), count=n, offset=84)
    pts = tri["v"].astype(np.float64).reshape(-1, 3)
    verts, index = np.unique(np.round(pts, 4), axis=0, return_inverse=True)
    return Manifold(Mesh(vert_properties=verts.astype(np.float32), tri_verts=index.reshape(-1, 3).astype(np.uint32)))


def write_stl(path, solid, title):
    mesh = solid.to_mesh()
    v = np.asarray(mesh.vert_properties, dtype=np.float64)[:, :3][np.asarray(mesh.tri_verts)]
    normal = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])
    length = np.linalg.norm(normal, axis=1)
    normal[length > 0] /= length[length > 0][:, None]
    out = np.zeros(len(v), dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    out["n"], out["v"] = normal, v
    with open(path, "wb") as f:
        f.write(title.encode("ascii")[:80].ljust(80))
        f.write(struct.pack("<I", len(v)))
        f.write(out.tobytes())


def old_slot(solid):
    """The slot's outline halfway through the plate."""
    for ring in solid.slice(PLATE_Z / 2).to_polygons():
        p = Polygon(np.asarray(ring))
        if not p.exterior.is_ccw and p.contains(Polygon(box(-1, FLOOR_Y + 0.2, 1, FLOOR_Y + 0.6))):
            b = p.bounds
            want = (-OLD_HALF_WIDTH, FLOOR_Y, OLD_HALF_WIDTH, OLD_TOP_Y)
            assert max(abs(a - w) for a, w in zip(b, want)) < 0.05, "slot is not where this script expects: %s" % (b,)
            return p
    raise SystemExit("no rail slot found")


def new_slot():
    parts = [box(-BASE_HALF, 0, BASE_HALF, BASE_T)]
    for side in (1, -1):
        legs = box(LEG_IN, BASE_T / 2, LEG_OUT, DEPTH)
        flange = box(LEG_IN, DEPTH - FLANGE_T, FLANGE_HALF, DEPTH)
        for b in (legs, flange):
            x0, y0, x1, y1 = b.bounds
            parts.append(box(min(side * x0, side * x1), y0, max(side * x0, side * x1), y1))
    outline = unary_union(parts)
    outline = outline.buffer(-CORNER_R, quad_segs=8).buffer(2 * CORNER_R, quad_segs=8).buffer(-CORNER_R, quad_segs=8)
    return Polygon([(x, y + FLOOR_Y) for x, y in outline.exterior.coords])


def prism(outline, z0, z1):
    ring = np.asarray(outline.exterior.coords)[:-1]
    if not outline.exterior.is_ccw:
        ring = ring[::-1]
    return Manifold.extrude(CrossSection([ring]), z1 - z0).translate((0, 0, z0))


def relief(z):
    """How far the slot's edge is set back at height z, as on the original."""
    w, h = BOTTOM_CHAMFER
    if z < h:
        return w * (1 - max(z, 0) / h)
    start = PLATE_Z - TOP_ROUND
    if z > start:
        return TOP_ROUND - (TOP_ROUND ** 2 - min(z - start, TOP_ROUND) ** 2) ** 0.5
    return 0.0


def cutter(outline):
    """The new slot with the original's edge reliefs, built from thin slabs."""
    w, h = BOTTOM_CHAMFER
    levels = [-1.0] + list(np.arange(0, h + 1e-9, STEP)) + list(np.arange(PLATE_Z - TOP_ROUND, PLATE_Z + 1e-9, STEP)) + [PLATE_Z + 1.0]
    slabs = []
    for z0, z1 in zip(levels[:-1], levels[1:]):
        grow = max(relief(z0), relief(z1))
        slabs.append(prism(outline.buffer(grow, quad_segs=6) if grow > 1e-6 else outline, z0, z1))
    return Manifold.batch_boolean(slabs, OpType.Add)


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    part = read_stl(src)
    filled = part + prism(old_slot(part).buffer(0.5), 0, PLATE_Z)
    out = filled - cutter(new_slot())
    write_stl(dst, out, "DIN drop bracket, 5020 fan, v104: slot recut for a 35 x 10.5 mm aluminium rail")
    print("volume %.2f -> %.2f cm3, %d triangles" % (part.volume() / 1000, out.volume() / 1000, out.num_tri()))
