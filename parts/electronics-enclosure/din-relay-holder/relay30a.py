"""relay30a.py in.stl out.stl: Printables 390059 DIN rail relay holder, rebuilt for a 30 A relay module (Songle SLA-05VDC-SL-C).

The original (DIN_relay.stl) is a DIN clip profile drawn in x/y and extruded 25 mm along z (the rail's direction,
and the print's up). The board plate is x 7..11, y 25..75; the board sits on four 3 mm pads (x 4..7) with 2.0 mm
pilot holes on a 45 x 20 mm pattern (y 27.5 / 72.5, z 2.5 / 22.5); the pads' inner sides are 45 degree chamfers.
Here the clip profile is kept as it is and only extruded longer, and the plate is stretched for the new board:
the long side across the rail as before, the plate starting at the same y 25 so it stays clear of the release tab
(y 13..19), which moves toward the plate when the clip is levered off.

Screws: M3x8 through the board into ISO 4032 M3 hex nuts (5.5 across flats, 2.4 thick), not self-tapped into the
pads. The original's pilots run sideways in the print, so a screw cut into them spreads the layers apart, and a
5 mm pad leaves only about 1.25 mm round an M3. Each hole is 3.4 clearance through a 9 mm pad and the plate, and its
nut sits in a slot across pad and plate (x 6.4..9.1), flats on the slot's sides so it can't turn, open at the
nearer end of the holder: slide the nut in, then drive the screw.
"""
import sys
import numpy as np, trimesh
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

# The module's hole pattern as published for the 72 x 40 mm board (Sainapse: 66.5 x 34.5; TopHomer and alexnld:
# 66.6 x 34.3), the midpoint of the two, which the owner confirmed. 66 x 34 measured and 67 x 35 both missed.
HOLES_ACROSS = 66.55  # across the rail (y)
HOLES_ALONG = 34.4    # along the rail (z)
# ABS shrink, compensated in the print orientation (on its side: x and y on the bed, z up). Overture's ABS data
# sheets (v2.1, v5.1) give no shrink figure; 0.5 % in XY is a starting value inside ABS's usual 0.4-0.7 %, and Z
# is left alone. Measure a print (s = 1 - measured / drawn) and put the result here. Not for PLA; and not together
# with the slicer's own shrinkage setting.
SHRINK_XY = 0.005
SHRINK_Z = 0.0
JAW = 35.05           # flange edge to flange edge, as printed: EN 60715's 35.0 + 0.05 (original 35.27)
GROOVE = 1.2          # flange front to the hook lips, as printed: the 1.0 flange + 0.2 (original 1.5)
CLEAR = 3.4           # M3 clearance, through pad and plate
NUT_W, NUT_T = 5.8, 2.7   # slot for an ISO 4032 M3 hex nut (5.5 across flats, 2.4 thick), flats on the slot's sides
NUT_REACH = 3.35      # slot end past the hole centre: half the nut's 6.35 across corners, plus 0.15
NUT_X = 6.4           # slot x 6.4..9.1, across pad (x 4..7) and plate (x 7..11): 2.4 on the board side, 1.9 behind
BOSS = 9.0            # pad face, square: 1.6 mm beside the slot
EDGE = 3.5            # hole centre to plate end (z): the pad stays inside the plate
EDGE_Y = 4.5          # hole centre to plate side (y): 1.6 mm of wall beside the outer nut slots
PAD = 3.0             # board standoff, as the original

src, dst = sys.argv[1], sys.argv[2]
m = trimesh.load(src)
sec = m.section(plane_origin=[0, 0, 12.5], plane_normal=[0, 0, 1])
pts = [e[:, :2] for e in sec.discrete]
assert len(pts) == 1, "expected one closed profile"
profile = Polygon(pts[0]).buffer(0)
# Rail fit, drawn to EN 60715 (35 mm wide, 1.0 mm flanges, which the owner's aluminium rail matches at the
# flanges). The original's jaw is 35.27 across the flange edges and its groove 1.5 deep; with the ABS scale that
# printed 0.27 loose across the rail and 0.5 front to back. Close the jaw by moving everything above y 52 (the fixed
# hook's side, between the centre prongs, where the profile's edges run straight along y) down, and fill the
# groove from the lip side (lip faces x 21.5, top y 67.165..68.0, bottom y 32.734..33.339; seat face x 20).
shift = (68.0 - 32.734) - JAW
xy = np.array(profile.exterior.coords)
xy[xy[:, 1] > 52.0, 1] -= shift
fill = 1.5 - GROOVE
profile = unary_union([Polygon(xy), box(21.5 - fill, 67.165 - shift, 21.55, 68.03 - shift),
                       box(21.5 - fill, 32.70, 21.55, 33.339)])

y0 = 25.0
y1 = y0 + 2 * EDGE_Y + HOLES_ACROSS
length = 2 * EDGE + HOLES_ALONG
shape = unary_union([profile, box(7.0, y0, 11.0, y1)])
body = trimesh.creation.extrude_polygon(shape, length)

hy = (y0 + EDGE_Y, y1 - EDGE_Y)
hz = (EDGE, length - EDGE)
x_face = 7.0 - PAD
e = EDGE + BOSS / 2   # pad face from the plate end to here in z
parts = [body]
for y in hy:
    for z in hz:
        # pad: BOSS in y; in z BOSS at its face (x 4), widening at 45 degrees toward the middle to the plate (x 7)
        bed_side = z < length / 2
        if bed_side:
            sect = [(x_face, 0.0), (x_face, e), (7.0, e + PAD), (7.0, 0.0)]
        else:
            sect = [(x_face, length), (x_face, length - e), (7.0, length - e - PAD), (7.0, length)]
        p = trimesh.creation.extrude_polygon(Polygon(sect), BOSS)   # local (X, Y, Z) = (x, z, y - (y - BOSS/2))
        T = np.array([[1, 0, 0, 0], [0, 0, 1, y - BOSS / 2], [0, 1, 0, 0], [0, 0, 0, 1]], float)
        p.apply_transform(T)
        parts.append(p)
out = trimesh.boolean.union(parts, engine="manifold")
cut = []
for y in hy:
    for z in hz:
        c = trimesh.creation.cylinder(radius=CLEAR / 2, height=11.6 - (x_face - 0.6), sections=48)
        c.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
        c.apply_translation([(x_face - 0.6 + 11.6) / 2, y, z])   # x 3.4..11.6: through pad and plate
        cut.append(c)
        # nut slot, open at the nearer end of the holder (on the bed for the bed-side row, at the top for the other)
        za, zb = (-1.0, z + NUT_REACH) if z < length / 2 else (z - NUT_REACH, length + 1.0)
        cut.append(trimesh.creation.box(bounds=[[NUT_X, y - NUT_W / 2, za], [NUT_X + NUT_T, y + NUT_W / 2, zb]]))
out = trimesh.boolean.difference([out] + cut, engine="manifold")
out.apply_transform(np.diag([1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_Z), 1]))
out.export(dst)
print("holes y", [round(y, 3) for y in hy], "z", [round(z, 3) for z in hz], "| plate y %.1f..%.2f, length %.1f | drawn for ABS: x, y x %.4f, z x %.4f" % (y0, y1, length, 1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_Z)))
print("watertight", out.is_watertight, "bodies", len(out.split(only_watertight=False)), "volume %.1f" % out.volume, "bounds", out.bounds.round(2).tolist())
