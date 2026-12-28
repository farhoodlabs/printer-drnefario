"""relay10a.py DIN_relay.stl out.stl: the Printables 390059 relay holder rebuilt for its own 10 A module (the cheap
single-relay board it was drawn for, about 50 x 26), with M3 hex nuts in place of its 2.0 mm pilots, built as pi.py
builds the Pi holder.

No seller publishes a hole pattern for these modules, and the boards vary, so this keeps the original's: 45 x 20 mm
(holes y 27.5 / 72.5, z 2.5 / 22.5 in DIN_relay.stl), 2.5 mm in from the board's edges. The original's pads are only 5
mm wide at the board (2.5 to 2.7 from the hole), 3 mm high, and the plate is under everything else. Nothing on the
module's underside is known beyond that, so the part under the board stays inside the original's pads: a 5.5 mm boss
(2.75 from the hole), BOSS_H deep, then the 9 mm block that holds the nut, which starts where the original's plate
was. The board stands 5 mm off the plate (the original 3). Lined up on the same board, the only material that is
under the board where the original had none is a 0.25 mm strip on each boss's inner side across the rail (2.75 from
the hole, against the original's 2.5): 4.8 mm3 in all.

The profile and rail fit, plate, nut slots (x 6.4..9.1, open at the nearer end), 3.4 clearance, ABS scale and bosses
(45 degree point toward the bed) are as pi.py; hole to plate end 3.5 and to plate side 4.5 for the nut slots' walls,
so the plate is y 25..79 and the holder 27 long (the original 25 x 50). Screws M3x10.
"""
import sys
import numpy as np, trimesh
from shapely.geometry import Polygon, MultiPoint, box
from shapely.ops import unary_union

HOLES_ACROSS = 45.0   # across the rail (y), the board's long side: the original's
HOLES_ALONG = 20.0    # along the rail (z): the original's
CLEAR = 3.4           # M3 clearance
NUT_W, NUT_T = 5.8, 2.7   # slot for an ISO 4032 M3 hex nut, as relay30a.py
NUT_REACH = 3.35      # slot end past the hole centre
NUT_X = 6.4           # slot x 6.4..9.1: 1.4 of block in front of it, 1.9 of plate behind
BLOCK = 9.0           # nut block, square: 1.6 mm beside the slot
BOSS_R = 2.75         # boss under the board: the original's pads reach 2.5 to 2.7 from the hole
STANDOFF = 5.0        # board underside to the plate (x 7): pad face at x 2
BOSS_H = 3.0          # boss length under the board before the nut block starts: the original's pad height
EDGE = 3.5            # hole centre to plate end (z): 1 mm past the board's edge, for the nut slots
EDGE_Y = 4.5          # hole centre to plate side (y): 1.6 mm of wall beside the outer nut slots
SHRINK_XY = 0.005     # ABS, as the other scripts
SHRINK_Z = 0.0
JAW = 35.05           # rail fit, as relay30a.py
GROOVE = 1.2

src, dst = sys.argv[1], sys.argv[2]
m = trimesh.load(src)
sec = m.section(plane_origin=[0, 0, 12.5], plane_normal=[0, 0, 1])
pts = [e[:, :2] for e in sec.discrete]
assert len(pts) == 1, "expected one closed profile"
profile = Polygon(pts[0]).buffer(0)
# Rail fit, drawn to EN 60715: see relay30a.py.
shift = (68.0 - 32.734) - JAW
xy = np.array(profile.exterior.coords)
xy[xy[:, 1] > 52.0, 1] -= shift
fill = 1.5 - GROOVE
profile = unary_union([Polygon(xy), box(21.5 - fill, 67.165 - shift, 21.55, 68.03 - shift),
                       box(21.5 - fill, 32.70, 21.55, 33.339)])

y0 = 25.0
y1 = y0 + 2 * EDGE_Y + HOLES_ACROSS
length = 2 * EDGE + HOLES_ALONG
body = trimesh.creation.extrude_polygon(unary_union([profile, box(7.0, y0, 11.0, y1)]), length)

x_face = 7.0 - STANDOFF
x_block = x_face + BOSS_H
holes = [(y0 + EDGE_Y + a, EDGE + b) for b in (0.0, HOLES_ALONG) for a in (0.0, HOLES_ACROSS)]
e = EDGE + BLOCK / 2   # block face from the plate end to here in z
parts = [body]
for y, z in holes:
    bed_row = z < length / 2
    # nut block: BLOCK in y; in z BLOCK at its face (x_block), widening at 45 degrees toward the middle to the plate
    d = 7.0 - x_block
    if bed_row:
        sect = [(x_block, 0.0), (x_block, e), (7.0, e + d), (7.0, 0.0)]
    else:
        sect = [(x_block, length), (x_block, length - e), (7.0, length - e - d), (7.0, length)]
    p = trimesh.creation.extrude_polygon(Polygon(sect), BLOCK)
    p.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, y - BLOCK / 2], [0, 1, 0, 0], [0, 0, 0, 1]], float))
    parts.append(p)
    # boss: circle r BOSS_R in (y, z) with a 45 degree point toward -z; to the bed on the bed row, cut at the
    # circle's bottom on the far row
    tip = BOSS_R * np.sqrt(2)
    a = np.radians(np.arange(0, 360, 5.0))
    tear = MultiPoint(list(zip(BOSS_R * np.cos(a), BOSS_R * np.sin(a))) + [(0, -tip)]).convex_hull
    tear = tear.intersection(box(-5, -z if bed_row else -BOSS_R, 5, 5))
    b = trimesh.creation.extrude_polygon(tear, (x_block + 0.2) - x_face)
    # polygon (u, v) = (y, z) offsets, extruded along +x from x_face
    b.apply_transform(np.array([[0, 0, 1, x_face], [1, 0, 0, y], [0, 1, 0, z], [0, 0, 0, 1]], float))
    parts.append(b)
out = trimesh.boolean.union(parts, engine="manifold")
cut = []
for y, z in holes:
    h = 11.6 - (x_face - 0.6)
    c = trimesh.creation.cylinder(radius=CLEAR / 2, height=h, sections=48)
    c.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    c.apply_translation([x_face - 0.6 + h / 2, y, z])
    cut.append(c)
    za, zb = (-1.0, z + NUT_REACH) if z < length / 2 else (z - NUT_REACH, length + 1.0)
    cut.append(trimesh.creation.box(bounds=[[NUT_X, y - NUT_W / 2, za], [NUT_X + NUT_T, y + NUT_W / 2, zb]]))
out = trimesh.boolean.difference([out] + cut, engine="manifold")
out.apply_transform(np.diag([1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_Z), 1]))
out.export(dst)
print("holes (y, z):", [(round(y, 2), round(z, 2)) for y, z in holes], "| plate y %.1f..%.1f, length %.1f, pad face x %.1f"
      % (y0, y1, length, x_face))
print("watertight", out.is_watertight, "bodies", len(out.split(only_watertight=False)), "volume %.1f" % out.volume,
      "bounds", out.bounds.round(2).tolist())
