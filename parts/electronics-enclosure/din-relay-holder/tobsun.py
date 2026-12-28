"""tobsun.py DIN_relay.stl out.stl: the Printables 390059 relay holder rebuilt for a TOBSUN EA50-5V DC-DC converter
(24 -> 5 V for the Pi), the way relay30a.py and utoc.py rebuild it.

The original (DIN_relay.stl) is a DIN clip profile drawn in x/y and extruded 25 mm along z (the rail's direction,
and the print's up); its board plate is x 7..11, y 25..75. Here the profile is kept as it is and extruded over the
converter's two hole rows plus 5 mm (31.3), and the plate is stretched across the rail for the ear-to-ear width,
from the same y 25 so it stays clear of the release tab (y 13..19). So the converter's long side (ear to ear) runs
across the rail, as the relays' and the UTOC's do, and its terminal block faces along the rail, past the holder's
z = 0 end. The converter sits on four pads built like the 30 A holder's (9 mm square, 45 degree chamfers on the
inner sides): M3x8 through its slots into M3 hex nuts, in slots across pad and plate (x 6.4..9.1) that open at the
nearer end of the holder; 3.4 clearance through pad and plate. See relay30a.py for why not self-tapping.

Converter, from the BakedBean3D 3d-printer-hardware-database record tobsun_ea50_5v (psu/tobsun.yaml, medium
confidence: another owner's calipers, and the screw axes of the CC BY bracket Printables 420640; Tobsun publishes
no drawing): metal case 45.8 x 50 x 20.15 with the 4-way terminal block 7.0 past one end; M3 slots in two rows
26.3 apart along the case: the terminal-end pair 42.0 apart, 2.5 in from that end of the case, and the side ears
57.0 apart, 3.5 outside the case's sides, 63.73 tip to tip. The bracket seats it on 2 mm bosses, so the ears are at
the case's bottom face; the pads here are 3 mm, as the original's.
"""
import sys
import numpy as np, trimesh
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

ROW_PITCH = 26.3      # along the rail (z): terminal-end row to side-ear row
END_PAIR = 42.0       # across the rail (y): the terminal-end slots
EAR_PAIR = 57.0       # across the rail (y): the side ears
CLEAR = 3.4           # M3 clearance, through pad and plate
NUT_W, NUT_T = 5.8, 2.7   # slot for an ISO 4032 M3 hex nut, as relay30a.py
NUT_REACH = 3.35      # slot end past the hole centre
NUT_X = 6.4           # slot x 6.4..9.1, across pad (x 4..7) and plate (x 7..11)
BOSS = 9.0            # pad face, square: 1.6 mm beside the slot
EDGE = 3.5            # hole centre to plate end (z): the pad stays inside the plate
EDGE_Y = 4.5          # hole centre to plate side (y): 1.6 mm of wall beside the outer nut slots
PAD = 3.0             # standoff, as the original
# ABS shrink, compensated in the print orientation (on its side: x and y on the bed, z up); see relay30a.py
SHRINK_XY = 0.005
SHRINK_Z = 0.0
JAW = 35.05           # rail fit, as relay30a.py
GROOVE = 1.2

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
y1 = y0 + 2 * EDGE_Y + EAR_PAIR
yc = (y0 + y1) / 2                       # the converter's centre line across the rail
length = 2 * EDGE + ROW_PITCH
body = trimesh.creation.extrude_polygon(unary_union([profile, box(7.0, y0, 11.0, y1)]), length)

x_face = 7.0 - PAD
holes = [(yc + s * END_PAIR / 2, EDGE) for s in (-1, 1)] + [(yc + s * EAR_PAIR / 2, length - EDGE) for s in (-1, 1)]
e = EDGE + BOSS / 2   # pad face from the plate end to here in z
parts = [body]
for y, z in holes:
    # pad: BOSS in y; in z BOSS at its face, widening at 45 degrees toward the middle to the plate (x 7)
    if z < length / 2:
        sect = [(x_face, 0.0), (x_face, e), (7.0, e + PAD), (7.0, 0.0)]
    else:
        sect = [(x_face, length), (x_face, length - e), (7.0, length - e - PAD), (7.0, length)]
    p = trimesh.creation.extrude_polygon(Polygon(sect), BOSS)
    p.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, y - BOSS / 2], [0, 1, 0, 0], [0, 0, 0, 1]], float))
    parts.append(p)
out = trimesh.boolean.union(parts, engine="manifold")
cut = []
for y, z in holes:
    h = 11.6 - (x_face - 0.6)
    c = trimesh.creation.cylinder(radius=CLEAR / 2, height=h, sections=48)
    c.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    c.apply_translation([x_face - 0.6 + h / 2, y, z])     # through pad and plate
    cut.append(c)
    # nut slot, open at the nearer end of the holder (on the bed for the bed-side row, at the top for the other)
    za, zb = (-1.0, z + NUT_REACH) if z < length / 2 else (z - NUT_REACH, length + 1.0)
    cut.append(trimesh.creation.box(bounds=[[NUT_X, y - NUT_W / 2, za], [NUT_X + NUT_T, y + NUT_W / 2, zb]]))
out = trimesh.boolean.difference([out] + cut, engine="manifold")
out.apply_transform(np.diag([1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_Z), 1]))
out.export(dst)
print("holes (y, z):", [(round(y, 2), round(z, 2)) for y, z in holes], "| plate y %.1f..%.1f, centre %.1f, length %.1f"
      % (y0, y1, yc, length))
print("watertight", out.is_watertight, "bodies", len(out.split(only_watertight=False)), "volume %.1f" % out.volume, "bounds", out.bounds.round(2).tolist())
