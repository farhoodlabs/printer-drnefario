"""A 40 mm fan (4010 by default) on a plate that hangs from a bottom frame extrusion, in two versions.

The plate screws flat against the inside face of the extrusion with two M5 screws into T-nuts and hangs below
it. The fan sits in a recess and blows through a honeycomb grille.
- inward: a DIN rail drop bracket for a 10 mm aluminium rail. The rail runs through a slot near the bottom
  edge, at right angles to the plate; the slot and the drop are the ones on the 5020 fan bracket recut for this
  rail (described in ../README.md; not in this repository): the rail floor is 62 mm below the M5 holes, as on both ZeroG brackets,
  and the bracket ends 2 mm above the bottom panel. The fan is on the face away from the extrusion, the same
  face as the M5 screw heads, just below the extrusion.
- outward: a fan mount only, no rail. The fan is on the face against the extrusion and stands into ZeroG's
  skirt (a tray under the extrusion, open to the bay), halfway between its top and bottom walls; the plate
  stops 2.4 mm below the fan's recess.

Print it flat, the face without the fan recess on the bed (the file loads that way). No supports:
- the outline, slot, grille and holes are straight through, and the fan recess opens upward
- the fan screws' hex nut pockets open on the bed face, with a chamfered mouth so the first layer does not
  close them, and their ceilings are bridged in two 0.2 mm steps (a slot, then a square), so each layer bridges
  a straight span
- the M5 counterbores open upward (inward) or are on the bed face and bridged like the nut pockets (outward)
- every hole and the slot (not the grille's 1.2 mm ribs) have a 0.4 mm chamfer at the bed against elephant's
  foot; the outside edges are chamfered at the bed and rounded on top

Axes: x across the plate, y up it (0 at the inward bracket's bottom edge, 65 below the M5 holes), z through it
(0 on the bed face).
Usage: python drop_bracket_4010.py inward|outward out.stl"""
import sys
import manifold3d as mf
import numpy as np
import trimesh

MOUNT = sys.argv[1]            # inward: fan on the screw heads' face; outward: fan on the extrusion's face
assert MOUNT in ('inward', 'outward')

T = 8.05                       # plate thickness, the rail's grip length; as the 5020 bracket
W_TOP, W_BOT, HEIGHT = 56.0, 50.0, 73.0
CORNER_R = 3.0
EDGE_R = 1.0                   # rounded on the top face, chamfered on the bed

M5_Y, M5_X = 65.0, 20.0        # 8 mm below the top edge, as both ZeroG brackets; 40 mm apart, as ZeroG's plain one
M5_D, M5_CB_D, M5_CB_Z = 5.3, 9.5, 3.0   # clearance, counterbore, plastic clamped under the head (M5 x 10)
EXTRUSION_Y = M5_Y - 10        # the extrusion's bottom face (the screws go into the middle of a 20 mm face)
SKIRT_TOP = M5_Y - 14          # ZeroG's skirt, from its STLs: underside of its top wall
SKIRT_FLOOR = M5_Y - 64        # and top of its bottom wall (the bottom panel's top face is at M5_Y - 67)

# the rail slot, as the recut 5020 bracket: half widths from the centre line, heights above the floor
FLOOR_Y = 3.0                  # 3 mm of plastic under the rail; 62 mm below the M5 holes
DEPTH = 10.50
BASE_HALF, BASE_T = 15.80, 1.90
LEG_IN, LEG_OUT = 12.85, 14.75
FLANGE_HALF, FLANGE_T = 17.75, 2.20
SLOT_R = 0.25

FAN = 40.0                     # fan size
FAN_T = 10.0                   # fan thickness: 10 for a 4010, 20 for a 4020 (sets the screw length only)
OPENING_D = 37.0
if MOUNT == 'inward':          # the opening stops 0.5 below the extrusion's bottom face (fan centre 36)
    FAN_Y = EXTRUSION_Y - 0.5 - OPENING_D / 2
else:                          # halfway up the skirt (fan centre 26)
    FAN_Y = (SKIRT_TOP + SKIRT_FLOOR) / 2
FAN_X = 0.0
FAN_HOLES = 32.0               # 40 mm fans' screw spacing
RECESS = 0.6                   # clearance round the fan in its recess
RECESS_DEPTH = 2.0
GRILLE_T, CELL, RIB = 2.0, 6.0, 1.2      # honeycomb: thickness, cell across flats, rib width
NUT_AF, NUT_T = 5.7, 3.0       # M3 nut pocket (5.5 across flats, 2.4 thick) from the bed face
SCREW_D = 3.4
LAYER = 0.2                    # the bridging steps over the nut pockets assume this layer height
CHAMFER = 0.4                  # at the bed, on every hole

def rounded(cs, r):
    return cs.offset(r, mf.JoinType.Round).offset(-2 * r, mf.JoinType.Round).offset(r, mf.JoinType.Round)

def prism(cs, z0, z1):
    return mf.Manifold.extrude(cs, z1 - z0).translate([0, 0, z0])

def with_chamfer(cs, z1):
    """A hole straight through from the bed to z1, opened by CHAMFER at the bed at 45 degrees."""
    steps = [prism(cs.offset(CHAMFER * (1 - i / 4), mf.JoinType.Round), CHAMFER * i / 4 - (1 if i == 0 else 0),
                   CHAMFER * (i + 1) / 4) for i in range(4)]
    return mf.Manifold.batch_boolean(steps + [prism(cs, 0, z1)], mf.OpType.Add)

def kernel(r):
    """Rounds the top edges and chamfers the bed edges at 45 degrees."""
    s = mf.Manifold.sphere(r, 24).to_mesh().vert_properties[:, :3]
    return mf.Manifold.hull_points(np.vstack([s[s[:, 2] >= -1e-9], [[0, 0, -r]]]))

def hexagon(af, angle):
    """A hexagon with one flat facing `angle` (degrees)."""
    r = af / np.sqrt(3)
    a = np.radians(angle + 30 + 60 * np.arange(6))
    return mf.CrossSection([np.c_[r * np.cos(a), r * np.sin(a)]])

def bridged(pocket, hole_d, slot_len, angle, centre, z):
    """A pocket from the bed to z, then the round hole on through, with the pocket's ceiling bridged in two LAYER
    steps: a slot as wide as the hole along `angle`, then a square."""
    slot = mf.CrossSection.square([slot_len, hole_d], True).rotate(angle)
    square = mf.CrossSection.square([hole_d, hole_d], True).rotate(angle)
    return [with_chamfer(pocket.translate(centre), z),
            prism((slot ^ pocket).translate(centre), z - 0.01, z + LAYER),
            prism(square.translate(centre), z + LAYER - 0.01, z + 2 * LAYER),
            prism(mf.CrossSection.circle(hole_d / 2, 48).translate(centre), z + 2 * LAYER - 0.01, T + 1)]

def rail_slot():
    half = [mf.CrossSection.square([BASE_HALF, BASE_T]),
            mf.CrossSection.square([LEG_OUT - LEG_IN, DEPTH - BASE_T / 2]).translate([LEG_IN, BASE_T / 2]),
            mf.CrossSection.square([FLANGE_HALF - LEG_IN, FLANGE_T]).translate([LEG_IN, DEPTH - FLANGE_T])]
    half = mf.CrossSection.batch_boolean(half, mf.OpType.Add)
    both = half + half.mirror([1, 0])
    both = both.offset(-SLOT_R, mf.JoinType.Round).offset(2 * SLOT_R, mf.JoinType.Round).offset(-SLOT_R, mf.JoinType.Round)
    return both.translate([0, FLOOR_Y])

def honeycomb(r):
    pitch = CELL + RIB
    cells = []
    for j in range(-6, 7):
        for i in range(-6, 7):
            x, y = i * pitch * np.sqrt(3) / 2, (j + (i % 2) / 2) * pitch
            if np.hypot(x, y) < r + pitch:
                cells.append(hexagon(CELL, 90).translate([x, y]))
    return mf.CrossSection.batch_boolean(cells, mf.OpType.Add) ^ mf.CrossSection.circle(r, 128)

# plate
if MOUNT == 'inward':          # down to the rail
    bottom, half = 0.0, W_BOT / 2
else:                          # 2.4 mm of plate round the fan's recess
    bottom, half = FAN_Y - FAN / 2 - RECESS - 2.4, FAN / 2 + RECESS + 2.4
outline = rounded(mf.CrossSection([[(-half, bottom), (half, bottom), (W_TOP / 2, HEIGHT), (-W_TOP / 2, HEIGHT)]]),
                  CORNER_R)
part = prism(outline.offset(-EDGE_R, mf.JoinType.Round), EDGE_R, T - EDGE_R).minkowski_sum(kernel(EDGE_R))

cuts = []
for x in (-M5_X, M5_X):
    if MOUNT == 'inward':      # the heads are on the top face, the extrusion on the bed
        cuts.append(with_chamfer(mf.CrossSection.circle(M5_D / 2, 48).translate([x, M5_Y]), T + 1))
        cuts.append(prism(mf.CrossSection.circle(M5_CB_D / 2, 64).translate([x, M5_Y]), M5_CB_Z, T + 1))
    else:                      # the heads are on the bed face; the counterbore ends on a layer, 3.05 clamped
        cuts += bridged(mf.CrossSection.circle(M5_CB_D / 2, 64), M5_D, M5_CB_D + 1, 0, [x, M5_Y], 5.0)
if MOUNT == 'inward':
    cuts.append(with_chamfer(rail_slot(), T + 1))

# fan: recess, opening, grille
recess = rounded(mf.CrossSection.square([FAN + 2 * RECESS] * 2, True), 2.0).translate([FAN_X, FAN_Y])
cuts.append(prism(recess, T - RECESS_DEPTH, T + 1))
cuts.append(prism(mf.CrossSection.circle(OPENING_D / 2, 128).translate([FAN_X, FAN_Y]), GRILLE_T, T))
cuts.append(prism(honeycomb(OPENING_D / 2).translate([FAN_X, FAN_Y]), -1, GRILLE_T + 0.01))   # ribs too thin to chamfer

# fan screws: nut pockets from the bed with a flat toward the fan's middle, bridged in two steps, then the hole
for sx in (-1, 1):
    for sy in (-1, 1):
        hx, hy = FAN_X + sx * FAN_HOLES / 2, FAN_Y + sy * FAN_HOLES / 2
        toward = np.degrees(np.arctan2(-sy, -sx))
        cuts += bridged(hexagon(NUT_AF, toward), SCREW_D, NUT_AF + 1, toward, [hx, hy], NUT_T)

part -= mf.Manifold.batch_boolean(cuts, mf.OpType.Add)

mesh = part.to_mesh()
t = trimesh.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts)
t.export(sys.argv[2])
head = T - RECESS_DEPTH + FAN_T   # the fan screws' heads; the nut sits against the pocket's ceiling
print(f'{MOUNT}: volume {part.volume() / 1000:.1f} cm3, watertight {t.is_watertight}, size {t.extents.round(2).tolist()}, '
      f'fan screws M3 x {head - (NUT_T - 2.4):.1f} to {head:.1f} long')
