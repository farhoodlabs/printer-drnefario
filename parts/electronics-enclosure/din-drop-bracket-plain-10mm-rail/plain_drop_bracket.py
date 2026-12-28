"""Recuts ZeroG's plain DIN drop bracket (DIN-DropBracket_x4.stl) for the owner's 10 mm aluminium DIN rail.

usage: plain_drop_bracket.py <DIN-DropBracket_x4.stl> <out.stl>

The new rail slot is the one cut into the 5020 fan bracket and drawn on the 4010 fan bracket, on the same floor
(62 mm below the M5 holes), so all three hold the rail at the same height. Three things change:
- the slot: the old one is filled and the new one cut, with the original's edge reliefs
- the window: the deeper rail's flanges would reach its bottom edge, so its lower end is raised 3 mm, which keeps
  the original's 3 mm of plastic above the rail
- the tube on the screw-head face, which stands inside the rail's channel, loses 0.5 mm at its lower end so it
  stays 0.2 mm clear of the slot's base channel, as on the original
Everything else is ZeroG's mesh. Needs numpy, shapely and manifold3d.

File coordinates: x across the rail, y up the bracket (0 at the M5 holes), z through it (0 on the extrusion's
face, which prints on the bed).
"""
import struct
import sys

import numpy as np
from manifold3d import CrossSection, Manifold, Mesh, OpType
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

# The original, measured from it (mm).
PLATE_Z = 8.05            # plate thickness; the tube stands on top of it
FLOOR_Y = -62.00          # face the rail's base sits on
OLD_SLOT = (-19.0, -62.0, 19.0, -54.5)
OLD_WINDOW = (-10.331, -51.5, 10.331, -10.0)

# The new slot, as the recut 5020 bracket: half widths from the centre line, heights above the floor.
DEPTH = 10.50             # rail measured 10.37 mm; IDEC lists 10.49 mm for its aluminium rail
BASE_HALF = 15.80         # 31.1 to 31.2 mm base on AutomationDirect's drawing
BASE_T = 1.90
LEG_IN = 12.85            # 26.0 mm between the legs on that drawing
LEG_OUT = 14.75           # 1.5 mm legs on that drawing
FLANGE_HALF = 17.75       # 35.0 mm overall
FLANGE_T = 2.20           # flanges 1.0 mm at the tip and about 1.5 mm at the root; room for a 10.0 mm rail too
CORNER_R = 0.25

WINDOW_RAISE = 3.0        # window bottom 3 mm above the rail, as on the original
WINDOW_KEEP_Y = -44.0     # the window is the original's above this; below it the raised copy is narrower
WINDOW_R = 3.0            # rounds the corner where the raised bottom meets the original sides
TUBE_GAP = 0.2            # tube's lower end above the slot's base channel, as on the original

# The original's edge reliefs on every hole.
CHAMFER = 0.5             # 45 degrees at the bed
TOP_ROUND = 1.0           # radius on the top face
LEAD_IN = (0.2, 3.0)      # slot only: it widens 0.2 mm over the top 3 mm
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


def hole(solid, want, name):
    """The hole whose outline at mid-plate has these bounds."""
    for ring in solid.slice(PLATE_Z / 2).to_polygons():
        p = Polygon(np.asarray(ring))
        if not p.exterior.is_ccw and max(abs(a - w) for a, w in zip(p.bounds, want)) < 0.05:
            return p
    raise SystemExit("no %s where this script expects one" % name)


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


def new_window(old):
    """The window with its lower end moved up: the original's own bottom, raised, inside the original's sides."""
    raised = Polygon([(x, y + WINDOW_RAISE) for x, y in old.exterior.coords])
    x0, y0, x1, y1 = old.bounds
    lower, upper = box(x0 - 1, y0 - 1, x1 + 1, WINDOW_KEEP_Y), box(x0 - 1, WINDOW_KEEP_Y, x1 + 1, y1 + 1)
    bottom = old.intersection(raised).intersection(lower)
    bottom = bottom.buffer(WINDOW_R, quad_segs=16).buffer(-WINDOW_R, quad_segs=16).intersection(old).intersection(lower)
    return unary_union([bottom, old.intersection(upper)])


def prism(outline, z0, z1):
    solids = []
    for p in getattr(outline, "geoms", [outline]):
        ring = np.asarray(p.exterior.coords)[:-1]
        if not p.exterior.is_ccw:
            ring = ring[::-1]
        solids.append(Manifold.extrude(CrossSection([ring]), z1 - z0).translate((0, 0, z0)))
    return Manifold.batch_boolean(solids, OpType.Add)


def relief(z, lead_in):
    """How far a hole's edge is set back at height z, as on the original."""
    if z < CHAMFER:
        return CHAMFER - max(z, 0)
    grow = 0.0
    start = PLATE_Z - TOP_ROUND
    if z > start:
        grow = TOP_ROUND - (TOP_ROUND ** 2 - min(z - start, TOP_ROUND) ** 2) ** 0.5
    if lead_in:
        widen, height = LEAD_IN
        grow += widen * min(max(z - (PLATE_Z - height), 0), height) / height
    return grow


def cutter(outline, lead_in):
    """A through cut of this outline with the original's edge reliefs, built from thin slabs."""
    levels = [-1.0] + list(np.arange(0, CHAMFER + 1e-9, STEP))
    if lead_in:
        levels += list(np.arange(PLATE_Z - LEAD_IN[1], PLATE_Z - TOP_ROUND, 2 * STEP))
    levels += list(np.arange(PLATE_Z - TOP_ROUND, PLATE_Z + 1e-9, STEP)) + [PLATE_Z + 1.0]
    slabs = []
    for z0, z1 in zip(levels[:-1], levels[1:]):
        grow = relief((z0 + z1) / 2, lead_in)
        slabs.append(prism(outline.buffer(grow, quad_segs=6) if grow > 1e-6 else outline, z0, z1))
    return Manifold.batch_boolean(slabs, OpType.Add)


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    part = read_stl(src)
    above = Manifold.cube([200, 200, 50]).translate((-100, -150, PLATE_Z))
    plate, tube = part - above, part ^ above
    tube_bottom = FLOOR_Y + BASE_T + TUBE_GAP
    tube = tube - Manifold.cube([200, 100, 50]).translate((-100, tube_bottom - 100, 0))

    slot_old, window_old = hole(part, OLD_SLOT, "rail slot"), hole(part, OLD_WINDOW, "window")
    window = new_window(window_old)
    removed = window_old.difference(window)
    removed = unary_union([p for p in getattr(removed, "geoms", [removed]) if p.area > 0.01])
    window_fill = removed.buffer(TOP_ROUND + 0.2)
    plate = plate + prism(slot_old.buffer(TOP_ROUND + LEAD_IN[0] + 0.1), 0, PLATE_Z) + prism(window_fill, 0, PLATE_Z)
    plate = plate - cutter(new_slot(), True) - (cutter(window, False) ^ prism(window_fill, -2, PLATE_Z + 2))
    out = plate + tube

    write_stl(dst, out, "ZeroG DIN drop bracket: slot recut for a 35 x 10.5 mm aluminium rail")
    print("volume %.2f -> %.2f cm3, %d triangles, genus %d -> %d" % (
        part.volume() / 1000, out.volume() / 1000, out.num_tri(), part.genus(), out.genus()))
