"""2020 extrusion mount for the common lever-switch endstop board (27 x 13 mm PCB, two 3 mm holes 20 mm apart).

The board lies across the extrusion on its long axis, holes side by side, switch facing along the extrusion and
connector pointing up. The mount is an L: an upright plate the board screws to and a foot as wide as the
extrusion that lies on its face. Above the foot the plate widens to reach the board's holes. A key
under the foot sits in the slot and one countersunk M3 screw into a T-nut holds it (its head drops down a channel
in the back of the plate), so it slides along the slot to set where the switch triggers. A 45-degree gusset ties
the foot to the plate. The board's ends sit on two pads that hold it clear of the plate, so the solder joints in
its middle square do not touch, and it screws through them into two M3 hex nuts sunk in the back of the plate.

Print it upside down, standing on the top of the plate (the file loads that way). Then it needs no supports:
- every face that points down while printing is 45 degrees or steeper: the gusset, the countersink, the edge
  chamfers
- the edges on the bed and the other downward edges are chamfered at 45 degrees; the rest are rounded
- the horizontal holes are teardrops pointing up and cut flat at the radius, and the nut pockets' tops are short
  bridges
- the vertical holes, the pads and the key print as plain walls

Axes while modelling: x across the extrusion face, y along the extrusion (the board faces -y), z up from the face.
Usage: python endstop_mount.py out.stl"""
import sys
import manifold3d as mf
import numpy as np
import trimesh

W = 20.0               # foot width, the extrusion's
PLATE_W = 29.0         # plate width where it carries the board
PLATE_T = 5.0          # upright plate
FOOT_T = 4.0           # foot on the extrusion
FOOT_L = 10.0          # foot length along the extrusion, including the plate
EDGE_R = 1.0           # radius on the outside edges, chamfer on those that point down when printed
SWITCH_Z = 8.0         # the switch body's lower edge above the extrusion face
SWITCH_HALF = 2.9      # the switch body (5.8 mm) is centred on the line through the board's holes
HOLE_Z = SWITCH_Z + SWITCH_HALF
HOLE_PITCH = 20.0      # board hole spacing
PAD_H = 2.5            # the board's ends sit on pads this proud, which clears its solder joints
SQUARE = 7.0           # the solder joints are all within 6.5 of the board's middle; the pads start outside that
NUT_AF, NUT_DEPTH = 5.7, 3.5      # M3 hex nut (5.5 across flats, 2.4 thick) pocket in the back of the plate;
                                  # this deep, an M3 x 8 ends flush with the nut's far face
KEY_W, KEY_H = 5.8, 1.5           # fits the 6 mm slot of 2020
SCREW_Y = 6.5          # the foot is too short for the screw head behind the plate, so it sits in a channel
HEAD_D = 6.4           # cut into the plate's back face, open at the top for the hex key; countersunk M3 (90 degrees)
H = HOLE_Z + 5.0
WING_Z = HOLE_Z - 3.5  # the plate is full width from the bottom of the board up, and widens from the foot's top

def along_x(cs, x0, x1):
    """Extrude a (y, z) section from x0 to x1."""
    return mf.Manifold.extrude(cs, x1 - x0).warp(lambda p: [p[2] + x0, p[0], p[1]])

def along_y(cs, y0, y1):
    """Extrude an (x, z) section from y0 to y1."""
    return mf.Manifold.extrude(cs, y1 - y0).rotate([90, 0, 0]).translate([0, y1, 0])

def teardrop(d, seg=48):
    """A hole's (x, z) section drawn to a 45-degree point toward -z (up when printed) and cut flat at the radius."""
    r = d / 2
    a = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    pts = np.vstack([np.c_[r * np.cos(a), r * np.sin(a)], [[0, -r * np.sqrt(2)]]])
    return mf.CrossSection.hull_points(pts) ^ mf.CrossSection.square([2 * r + 2, 2 * r], True)

def kernel(r):
    """Rounds every edge it is rolled over, except those that point down when printed (+z), which it chamfers."""
    s = mf.Manifold.sphere(r, 24).to_mesh().vert_properties[:, :3]
    return mf.Manifold.hull_points(np.vstack([s[s[:, 2] <= 1e-9], [[0, 0, r]]]))

# the L, seen from the side: plate, foot, and a 45-degree gusset between them
profile = mf.CrossSection([[(0, 0), (FOOT_L, 0), (FOOT_L, FOOT_T), (PLATE_T, FOOT_T + FOOT_L - PLATE_T),
                            (PLATE_T, H), (0, H)]])
# seen from the front: as wide as the extrusion at the foot, widening to the plate's width (this faces up when printed)
a, b = W / 2, PLATE_W / 2
sides = mf.CrossSection([[(-a, -1), (a, -1), (a, FOOT_T), (b, WING_Z), (b, H + 1), (-b, H + 1),
                          (-b, WING_Z), (-a, FOOT_T)]])
core = (along_x(profile.offset(-EDGE_R, mf.JoinType.Miter), -b + EDGE_R, b - EDGE_R)
        ^ along_y(sides.offset(-EDGE_R, mf.JoinType.Miter), -1, FOOT_L + 1))
# pads under the board's ends, from the bottom of its strip (7 mm tall, centred on the holes) to the plate's top
pad = mf.CrossSection.square([b - SQUARE, H - HOLE_Z + 3.5]).translate([SQUARE, HOLE_Z - 3.5])
pad = along_y(pad.offset(-EDGE_R, mf.JoinType.Miter), -PAD_H + EDGE_R, 2)
core += pad + pad.mirror([1, 0, 0])
body = core.minkowski_sum(kernel(EDGE_R))

part = body + mf.Manifold.cube([KEY_W, FOOT_L - 2, KEY_H + 0.5]).translate([-KEY_W / 2, 1, -KEY_H])
for x in (-HOLE_PITCH / 2, HOLE_PITCH / 2):
    nut = mf.Manifold.cylinder(NUT_DEPTH + 1, NUT_AF / np.sqrt(3), NUT_AF / np.sqrt(3), 6)   # corners on x,
    part -= nut.rotate([-90, 0, 0]).translate([x, PLATE_T - NUT_DEPTH, HOLE_Z])           # flats top and bottom
    part -= along_y(teardrop(3.4).translate([x, HOLE_Z]), -PAD_H - 1, PLATE_T + 1)
sink = (HEAD_D - 3.4) / 2
part -= mf.Manifold.cylinder(FOOT_T + KEY_H + 2, 1.7, 1.7, 48).translate([0, SCREW_Y, -KEY_H - 1])
part -= mf.Manifold.cylinder(sink, 1.7, HEAD_D / 2, 48).translate([0, SCREW_Y, FOOT_T - sink])
part -= mf.Manifold.cylinder(H, HEAD_D / 2, HEAD_D / 2, 48).translate([0, SCREW_Y, FOOT_T])

mesh = part.to_mesh()
t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
t.apply_transform(trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0]))   # upside down for printing
t.apply_translation(-t.bounds[0])
t.export(sys.argv[1])
print(f'volume {part.volume():.0f} mm3, watertight {t.is_watertight}, size {t.extents.round(1).tolist()}')
