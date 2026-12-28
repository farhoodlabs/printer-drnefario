"""A 20 x 20 printed bar that fills the gap above the front or rear 2020 of the ZeroG's bottom ring, where the side
extrusions are 2040 and stand 20 mm taller. Its top is flush with the 2040s' tops.

Each gap takes two pieces, butted end to end in the middle. A piece has 2020-style T-slots in its top, outer and
inner faces and a key underneath that sits in the top slot of the 2020 below. One end is solid for SOLID mm, where a
Hydra stepper mount sits on it, with a through hole where the mount's M5 screw comes down into a T-nut in the 2020:
- front: the solid end goes against the 2040, under the left or right stepper mount; the hole is 20 mm from it
  (the owner's measurements: the mount reaches 40 mm out from the 2040, its screw 20 mm out)
- rear: the solid end goes in the middle, against the vertical 2020 the rear stepper mount is fixed to, which
  stands on the rear 2020 in the middle of the gap; the pieces stop UPRIGHT_GAP / 2 either side of the middle,
  with their holes 30 mm from the middle; ZeroG's rear mount straddles the upright with a 20.5 mm U cut-out and
  screws down 30 mm either side of it
The rear hole position is read from ZeroG's Hydra rear stepper mount (../hydra/Stepper_Mounts/).
Near the other end, END_FROM mm from it, an M3 hole goes from the floor of the top slot down into a second T-nut
in the 2020: an M3 socket head (5.5 mm) passes the slot's 6.2 mm opening and sits on the 5.7 mm floor.

Print it standing on its solid end (the file loads that way), so every slot prints as a straight profile. No
supports:
- the slots start above the solid end, on a floor that faces up
- the through holes are horizontal, so they are teardrops pointing up
- the key is cut away round the hole so a T-nut's neck has room in the 2020's slot; the cut ends in a 45 degree
  ramp at the top
- the edges on the bed are chamfered against elephant's foot

Or, with `lying`, print it lying on its top face (the owner's standing rear pieces came loose near the end). It
then has the top slot only: the side slots would open sideways, with the lip above each opening hanging in the
air, and the owner does not use them on the rear. The top slot opens onto the bed, its floor a 5.7 mm bridge,
and the holes are round and vertical.

Also makes a flat joining plate: four M5 holes on a 20 mm square, for joining the filler to the 2020 below
through their inner slots, and across the front pieces' middle joint.

Axes: u across the bar (0 at the outer face), v up (0 on the 2020's top face), z along it (0 at the solid end).
Usage: python bottom_filler.py front|rear|plate out.stl [lying]"""
import sys
import manifold3d as mf
import numpy as np
import trimesh

KIND = sys.argv[1]
assert KIND in ('front', 'rear', 'plate')

GAP = 457.5                    # between the side 2040s; measured as about 458 by the owner
UPRIGHT_GAP = 20.5             # the rear's middle: room for the vertical 2020, taken as centred
FROM_MIDDLE = UPRIGHT_GAP / 2 if KIND == 'rear' else 0.0
L = GAP / 2 - FROM_MIDDLE      # each gap takes two pieces
SOLID = {'front': 42.0, 'rear': 57.5 + 2 - FROM_MIDDLE}.get(KIND)   # the mounts reach 40 mm along the filler
                                                                     # (front) or 57.5 from the middle (rear)
HOLE_Z = {'front': 20.0, 'rear': 30.0 - FROM_MIDDLE}.get(KIND)
HOLE_D = 5.5                   # M5 clearance
CORNER_R = 1.0
CHAMFER = 0.4

# T-slot, as a 2020's: opening, lip, full width under the lip, then 45 degrees in to the bottom
OPEN, LIP, WIDE, FLAT, BOTTOM = 6.2, 2.0, 10.4, 1.7, 5.7
DEPTH = LIP + FLAT + (WIDE - BOTTOM) / 2
KEY_W, KEY_H = 5.8, 1.5        # under the bar, in the 2020's top slot (6.2 opening)
END_FROM, END_D = 10.0, 3.4   # the M3 hole at the other end: distance from that end, clearance
END_Z = L - END_FROM
NOTCH = 7.0                    # the key stops this far either side of the hole
LYING = len(sys.argv) > 3 and sys.argv[3] == 'lying'

def prism(cs, z0, z1):
    return mf.Manifold.extrude(cs, z1 - z0).translate([0, 0, z0])

def slot(face):
    """The slot's void in (u, v) for the 'top', 'outer' or 'inner' face."""
    s = [(-OPEN / 2, -1), (OPEN / 2, -1), (OPEN / 2, LIP), (WIDE / 2, LIP), (WIDE / 2, LIP + FLAT),
         (BOTTOM / 2, DEPTH), (-BOTTOM / 2, DEPTH), (-WIDE / 2, LIP + FLAT), (-WIDE / 2, LIP), (-OPEN / 2, LIP)]
    if face == 'top':
        pts = [(10 + a, 20 - d) for a, d in s]
    elif face == 'outer':
        pts = [(d, 10 + a) for a, d in s]
    else:
        pts = [(20 - d, 10 - a) for a, d in s]
    cs = mf.CrossSection([pts])
    return cs if cs.area() > 0 else mf.CrossSection([pts[::-1]])

def with_chamfer(cs, z1):
    """A prism from the bed to z1 whose bed edge is chamfered by CHAMFER at 45 degrees."""
    steps = [prism(cs.offset(-CHAMFER * (1 - i / 4), mf.JoinType.Round), CHAMFER * i / 4, CHAMFER * (i + 1) / 4)
             for i in range(4)]
    return mf.Manifold.batch_boolean(steps + [prism(cs, CHAMFER, z1)], mf.OpType.Add)

def teardrop_v(u, z, d, v0, v1):
    """A hole along v at (u, z), its section a teardrop pointing to +z (up when printed), cut flat at the radius."""
    r = d / 2
    a = np.linspace(0, 2 * np.pi, 48, endpoint=False)
    pts = np.vstack([np.c_[r * np.cos(a), r * np.sin(a)], [[r * np.sqrt(2), 0]]])
    cs = mf.CrossSection.hull_points(pts) ^ mf.CrossSection.square([2 * r, 2 * r + 2], True)
    # the section is drawn in (z, u) and extruded along v; a cyclic swap of axes, so the mesh is not mirrored
    m = mf.Manifold.extrude(cs.translate([z, u]), v1 - v0).translate([0, 0, v0])
    return m.warp(lambda p: [p[1], p[2], p[0]])

def hole_v(u, z, d, v0, v1):
    """A round hole along v at (u, z)."""
    return mf.Manifold.cylinder(v1 - v0, d / 2, d / 2, 48).rotate([-90, 0, 0]).translate([u, v0, z])

def bed_chamfered(cs, z0, z1, end0, end1):
    """Lying: a prism of section cs from z0 to z1 whose edges on the bed (the top face, v = 20) are chamfered by
    CHAMFER at 45 degrees, at the ends too where end0 / end1."""
    below = mf.CrossSection.square([40, 30 - CHAMFER]).translate([-10, -10])   # v < 20 - CHAMFER
    steps = [prism(cs ^ below, z0, z1)]
    for i in range(4):
        c = CHAMFER * (1 - i / 4)
        band = mf.CrossSection.square([40, CHAMFER / 4]).translate([-10, 20 - CHAMFER * (i + 1) / 4])
        layer = cs ^ band      # inset sideways only: an offset would move the bed face too
        steps.append(prism(layer.translate([c, 0]) ^ layer.translate([-c, 0]), z0 + c * end0, z1 - c * end1))
    return mf.Manifold.batch_boolean(steps, mf.OpType.Add)

def export(part, path, label):
    mesh = part.to_mesh()
    t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
    if LYING:                  # top face on the bed, the length along x; a rotation, not a mirror
        t.apply_transform([[0, 0, 1, 0], [-1, 0, 0, 0], [0, -1, 0, 0], [0, 0, 0, 1]])
    t.apply_translation(-t.bounds[0])
    t.export(path)
    print(f'{label}: volume {part.volume() / 1000:.1f} cm3, watertight {t.is_watertight}, size {t.extents.round(2).tolist()}')

if KIND == 'plate':
    W, T = 40.0, 5.0           # M5 x 10 into T-nuts: ends 5 mm into either slot
    outline = mf.CrossSection.square([W, W], True)
    outline = outline.offset(-3, mf.JoinType.Round).offset(3, mf.JoinType.Round)
    part = with_chamfer(outline, T)
    holes = [prism(mf.CrossSection.circle(HOLE_D / 2, 48).translate([x, y]), -1, T + 1) for x in (-10, 10)
             for y in (-10, 10)]
    for x in (-10, 10):        # chamfer the holes' mouths on the bed
        for y in (-10, 10):
            for i in range(4):
                holes.append(prism(mf.CrossSection.circle(HOLE_D / 2 + CHAMFER * (1 - i / 4), 48).translate([x, y]),
                                   CHAMFER * i / 4 - (1 if i == 0 else 0), CHAMFER * (i + 1) / 4))
    part -= mf.Manifold.batch_boolean(holes, mf.OpType.Add)
    export(part, sys.argv[2], 'plate')
    sys.exit()

square = mf.CrossSection.square([20, 20]).offset(-CORNER_R, mf.JoinType.Round).offset(CORNER_R, mf.JoinType.Round)
key = mf.CrossSection.square([KEY_W, KEY_H + 0.5]).translate([10 - KEY_W / 2, -KEY_H])
body = square + key
slots = mf.CrossSection.batch_boolean([slot(f) for f in ('top', 'outer', 'inner')], mf.OpType.Add)

if LYING:                       # the top slot only: lying, side slots' upper lips would hang in the air
    part = bed_chamfered(body, 0, SOLID, True, False) + bed_chamfered(body - slot('top'), SOLID, L, False, True)
    part.num_vert()            # evaluate each step: manifold3d 4.0 hangs evaluating this tree all at once
    hole = hole_v
else:
    part = with_chamfer(body, L)
    part -= prism(slots, SOLID, L + 1)
    hole = teardrop_v

part -= hole(10, HOLE_Z, HOLE_D, -KEY_H - 1, 21)
z0, z1 = HOLE_Z - NOTCH, HOLE_Z + NOTCH        # the key's gap, its top end a 45 degree ramp
notch = mf.Manifold.hull_points([[u, v, z] for u in (10 - KEY_W, 10 + KEY_W)
                                  for v, z in ((-KEY_H - 1, z0), (0.01, z0), (0.01, z1), (-KEY_H - 1, z1 + KEY_H + 1.01))])
part -= notch

# the other end: an M3 from the floor of the top slot down into a T-nut in the 2020; the key stops short of it
part -= hole(10, END_Z, END_D, -KEY_H - 1, 15)
part -= mf.Manifold.cube([2 * KEY_W, KEY_H + 1.01, L - END_Z + NOTCH + 1]).translate([10 - KEY_W, -KEY_H - 1, END_Z - NOTCH])

export(part, sys.argv[2], KIND)
