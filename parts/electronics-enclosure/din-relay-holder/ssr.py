"""ssr.py DIN_relay.stl out.stl HEIGHT [fans]: the Printables 390059 clip carrying a puck SSR (the Inkbird SSR-25DA/40DA
format) on a 40 x 40 heatsink of HEIGHT mm (10 or 20), the heatsink between the SSR's metal base and the holder.

The SSR, from the format's published outlines (Fotek SSR-DA datasheet p. 05: 62 x 45 x 22.5, holes 47.0 apart, one
4.8 round and one slot; Meishuo SSR-DA: 62 x 45 x 23.5, holes 48 apart, 4.5): a 62 x 45 body with two M4 holes on its
long centre line, 47 to 48 apart, through the metal base in the notches at its ends. With a 40 x 40 heatsink under the
middle of the base, the screws pass 3.5 to 4 mm outside the heatsink's edges, so they run beside it, past its whole
height, into M4 hex nuts in the holder's plate. The screws clamp the SSR base onto the heatsink and the heatsink's fin
tips onto the plate: the heatsink is the spacer. Beside it, a post round each screw stops 0.5 short of the SSR's base,
so overtightening can't bend the base's ends round the heatsink's edges, and guides the screw.

Layout, as the other holders: the clip profile (rail fit drawn to EN 60715, as relay30a.py) extruded along the rail
(z) for the SSR's 45 mm width; the SSR's long side across the rail, the plate from y 25 (clear of the release tab) to
87, centre y 56. The plate is 6 thick here (x 5..11; the original's 4, x 7..11, built up on the front) for the nut
slots. The heatsink sits in the middle, its fins against the plate's face (x 5), located by four low corner lugs;
the space round it is open on all four sides, so the fins can run either way. Running them along the rail keeps the
posts out of the airflow.

Nuts: ISO 4032 M4 (7 across flats, 3.2 thick) in 7.3 x 3.5 slots in the plate (x 6.5..10.0: 1.5 in front, 1.0
behind), running across the rail from the hole out to the plate's side and open there, flats against the slot's
sides. Holes: 4.5 clearance, slotted 0.5 across the rail for 47 to 48 mm centres. Screws: M4 x (HEIGHT + 10), so M4 x
20 on a 10 mm heatsink and M4 x 30 on a 20, with a 3 mm SSR base: they end 1 mm behind the plate.

With "fans" (meant for the 20 mm heatsink): a shroud on the holder's z = length end carrying two 2510 fans side by
side, pushing air into the fin channels along the rail. Seen from the SSR's side with the release tab down, that end
is on the right, and the fans' intakes face right. Fans, from the 2510 format's published drawing (Sofasco sD2510:
25.55 square max, 10.8 thick max, holes 20.2 apart, 3.0, opening 24.2): side by side they are 51 x 25.5 against the
heatsink's 40 x 20 fin opening. The shroud is a plain block the size of the two fan frames (0.5 round them),
straight-sided from the fan face down to just above the SSR's side. Inside, each fan has its own funnel from its
round opening to its half of the fin ends, 6.7 mm from the heatsink's end to the fan face so the air spreads past the
fans' hubs before it reaches the fins; the wall between the funnels carries on down between the fin ends. Beside
the fin ends the shroud is two side walls between the plate and the SSR's base, which closes the front there. The
clip and plate run on to the fan face (holder 52 long), and the plate is the shroud's back wall; the fans stand 10.8
past the end. Fan screws: M3 x 14 into 2.6 mm pilots at the fans' corners, 5.5 deep, in solid block (1.85 mm of wall
round each), vertical in the print, so the screw cuts across the layers. Hex nuts don't fit there: the fans' holes
are only 2 mm outside their air opening, and a nut would break into the airway. The solid round the pilots takes
about 2 % off each fan's opening, at the corners.

Print on its side like the others; the fan version fan end down (its STL is exported standing that way, turned half
a turn about x, so it is the same part, not a mirror image). That way the shroud builds up from the fan deck, with
every funnel wall leaning in at 45 degrees or less, and the deck the fans sit on is the bed face. The posts stand out
from the plate's face, so each has a 45 degree underside down to the plate, toward the bed (the fan end, in the fan
version).
"""
import sys
import numpy as np, trimesh
from shapely.geometry import Polygon, Point, box
from shapely.ops import unary_union

HS = 40.0             # heatsink, square
HS_GAP = 0.25         # heatsink pocket clearance each side
SSR_L, SSR_W = 62.0, 45.0
PITCH = (47.0, 48.0)  # SSR hole centres, published range
CLEAR = 4.5           # M4 clearance
NUT_W, NUT_T = 7.3, 3.5   # ISO 4032 M4: 7 across flats, 3.2 thick
NUT_X = 6.5           # slot x 6.5..10.0
FACE = 5.0            # plate face (heatsink fins rest here); plate x 5..11
POST_W = 10.0         # post width along the rail (z)
POST_OUT = 4.0        # post beyond the hole centre, outward (y)
POST_SHORT = 0.5      # post top below the SSR's base
LUG_H, LUG_T, LUG_L = 2.0, 1.2, 5.0   # heatsink corner lugs: height off the plate, thickness, leg length
SHRINK_XY = 0.005     # ABS, as the other scripts
SHRINK_Z = 0.0
JAW = 35.05           # rail fit, as relay30a.py
GROOVE = 1.2

src, dst, H = sys.argv[1], sys.argv[2], float(sys.argv[3])
FANS = len(sys.argv) > 4 and sys.argv[4] == "fans"
FAN_W, FAN_T = 25.55, 10.8   # 2510 frame, published maxima
FAN_PITCH = 20.2      # hole spacing
FAN_OPEN = 24.2       # air opening
SHROUD_GAP = 6.7      # heatsink end (pocket edge) + SSR clearance to the fan face: z 45.3 to 52
SHROUD_WALL = 1.4
DECK = 1.2            # deck under the fans
PILOT, PILOT_D, BOSS_RF = 2.6, 5.5, 3.2   # M3 self-tapping pilots, depth, boss radius
m = trimesh.load(src)
sec = m.section(plane_origin=[0, 0, 12.5], plane_normal=[0, 0, 1])
pts = [e[:, :2] for e in sec.discrete]
assert len(pts) == 1, "expected one closed profile"
profile = Polygon(pts[0]).buffer(0)
shift = (68.0 - 32.734) - JAW
xy = np.array(profile.exterior.coords)
xy[xy[:, 1] > 52.0, 1] -= shift
fill = 1.5 - GROOVE
profile = unary_union([Polygon(xy), box(21.5 - fill, 67.165 - shift, 21.55, 68.03 - shift),
                       box(21.5 - fill, 32.70, 21.55, 33.339)])

y0 = 25.0
y1 = y0 + SSR_L
yc = (y0 + y1) / 2
zc = SSR_W / 2
z_ssr = SSR_W + 0.3                      # clear of the SSR's side (45 max)
z_fan = z_ssr + SHROUD_GAP               # fan face
length = z_fan if FANS else SSR_W        # with fans: the holder ends at the fan face, which prints on the bed
body = trimesh.creation.extrude_polygon(unary_union([profile, box(FACE, y0, 11.0, y1)]), length)
parts = [body]

hs_lo, hs_hi = yc - HS / 2 - HS_GAP, yc + HS / 2 + HS_GAP          # heatsink pocket, y
hz_lo, hz_hi = zc - HS / 2 - HS_GAP, zc + HS / 2 + HS_GAP          # and z
half = (PITCH[1] - PITCH[0]) / 4                                   # slot half-length, each side of the mean
holes = [yc - sum(PITCH) / 4, yc + sum(PITCH) / 4]
x_top = FACE - (H - POST_SHORT)                                    # post top
for yh in holes:
    inner, outer = (hs_lo, yh - POST_OUT) if yh < yc else (hs_hi, yh + POST_OUT)
    ya, yb = min(inner, outer), max(inner, outer)
    # post section in (x, z): top face flat at z_hi; underside at 45 degrees from the post top down to the plate
    z_lo, z_hi = zc - POST_W / 2, zc + POST_W / 2
    d = FACE - x_top
    if FANS:    # printed fan end (z = length) down: the 45 degree side faces that way
        sect = Polygon([(x_top, z_lo), (x_top, z_hi), (FACE + 0.01, z_hi + d), (FACE + 0.01, z_lo)]).intersection(box(-50, 0, 50, length))
    else:
        sect = Polygon([(x_top, z_lo), (x_top, z_hi), (FACE + 0.01, z_hi), (FACE + 0.01, z_lo - d)]).intersection(box(-50, 0, 50, length))
    p = trimesh.creation.extrude_polygon(sect, yb - ya)
    # polygon (u, v) = (x, z), extruded along +y from ya
    p.apply_transform(np.array([[1, 0, 0, 0], [0, 0, 1, ya], [0, 1, 0, 0], [0, 0, 0, 1]], float))
    p.fix_normals()     # the (x, z, y) mapping is a reflection; put the faces' winding back outward
    parts.append(p)
# heatsink corner lugs, L-shaped, outside the pocket
for zs, zsgn in ((hz_lo, -1), (hz_hi, 1)):
    for ys, ysgn in ((hs_lo, -1), (hs_hi, 1)):
        yb_ = (ys + ysgn * LUG_T, ys - ysgn * (LUG_L - LUG_T))
        zb_ = (zs + zsgn * LUG_T, zs)
        legs = [box(min(yb_), min(zb_), max(yb_), max(zb_)),
                box(min(ys, ys + ysgn * LUG_T), min(zs + zsgn * LUG_T, zs - zsgn * (LUG_L - LUG_T)),
                    max(ys, ys + ysgn * LUG_T), max(zs + zsgn * LUG_T, zs - zsgn * (LUG_L - LUG_T)))]
        lug = trimesh.creation.extrude_polygon(unary_union(legs), LUG_H + 0.01)
        # polygon (u, v) = (y, z), extruded along +x from FACE - LUG_H
        lug.apply_transform(np.array([[0, 0, 1, FACE - LUG_H], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1]], float))
        parts.append(lug)
if FANS:
    hull = lambda pts: trimesh.convex.convex_hull(np.array(pts, float))
    rect = lambda x0, x1, ya, yb, z: [(x0, ya, z), (x0, yb, z), (x1, ya, z), (x1, yb, z)]
    xb = FACE - H                                                  # SSR base / heatsink top
    xfc = FACE - FAN_W - 0.2 + FAN_W / 2                           # fan centre, x (fans' backs on the plate face)
    fyc = [yc - FAN_W / 2 - 0.05, yc + FAN_W / 2 + 0.05]          # fan centres, y
    r_open = FAN_OPEN / 2
    vy0, vy1 = fyc[0] - r_open, fyc[1] + r_open                    # void at the top, y
    vx0 = xfc - r_open
    # the shroud's outside is a plain block the size of the two fan frames (plus 0.5 round), straight-sided from the fan
    # face down to just above the SSR's side; inside, each fan has its own funnel from its round opening to its half
    # of the fin ends, with the wall between them. Beside the fin ends (z hz_hi to z_ssr) it is two side walls between
    # the plate and the SSR's base, which closes the front there. Printed fan end down, the funnels' walls lean in at
    # 45 degrees or less on the way up, and the block's far face is a top face.
    fx0 = FACE - 0.2 - FAN_W                                       # fans' front edge (their backs 0.2 off the plate face)
    oy0, oy1, ox0 = fyc[0] - FAN_W / 2 - 0.5, fyc[1] + FAN_W / 2 + 0.5, fx0 - 0.5
    block = trimesh.creation.box(bounds=[[ox0, oy0, z_ssr], [FACE + 0.3, oy1, z_fan]])
    disc = lambda cy, z: [(xfc + r_open * np.cos(t), cy + r_open * np.sin(t), z) for t in np.radians(np.arange(0, 360, 4))]
    halves = [(hs_lo, yc - 0.6), (yc + 0.6, hs_hi)]
    voids = []
    for fy, (ya, yb) in zip(fyc, halves):
        voids.append(hull(rect(xb, FACE + 0.3, ya, yb, z_ssr - 0.01) + disc(fy, z_fan - DECK)))
        c = trimesh.creation.cylinder(radius=r_open, height=DECK + 1.02, sections=90)
        c.apply_translation([xfc, fy, z_fan - DECK - 0.01 + (DECK + 1.02) / 2]); voids.append(c)
    low = [trimesh.creation.box(bounds=[[xb + 0.3, hs_lo - 1.6, hz_hi], [FACE + 0.3, hs_lo, z_ssr + 0.01]]),   # side walls beside
           trimesh.creation.box(bounds=[[xb + 0.3, hs_hi, hz_hi], [FACE + 0.3, hs_hi + 1.6, z_ssr + 0.01]]),   # the fin ends
           trimesh.creation.box(bounds=[[xb + 0.3, yc - 0.6, hz_hi], [FACE + 0.3, yc + 0.6, z_ssr + 0.01]])]   # divider, low part
    fan_holes = [(fy + sy * FAN_PITCH / 2, xfc + sx * FAN_PITCH / 2) for fy in fyc for sy in (-1, 1) for sx in (-1, 1)]
    # where a funnel passes close to a fan's corner, keep a column of solid round the pilot (inside the funnel, so it
    # builds up from the deck in the print)
    keep = []
    for fy, fx in fan_holes:
        k = trimesh.creation.cylinder(radius=BOSS_RF, height=PILOT_D + 0.5, sections=48)
        k.apply_translation([fx, fy, z_fan - (PILOT_D + 0.5) / 2]); keep.append(k)
    keep = trimesh.boolean.union(keep, engine="manifold")
    void = trimesh.boolean.difference([trimesh.boolean.union(voids, engine="manifold"), keep], engine="manifold")
    shroud = trimesh.boolean.difference([trimesh.boolean.union([block] + low, engine="manifold"), void], engine="manifold")
    cuts = []
    for fy, fx in fan_holes:
        c = trimesh.creation.cylinder(radius=PILOT / 2, height=PILOT_D + 1, sections=32)
        c.apply_translation([fx, fy, z_fan - PILOT_D / 2 + 0.5]); cuts.append(c)
    shroud = trimesh.boolean.difference([shroud] + cuts, engine="manifold")
    parts.append(shroud)
for p in parts:
    assert p.is_volume, "part not a volume"
out = trimesh.boolean.union(parts, engine="manifold")
cut = []
for yh in holes:
    slot = Point(0, 0).buffer(CLEAR / 2, 64).union(box(-half, -CLEAR / 2, half, CLEAR / 2)).union(
        Point(-half, 0).buffer(CLEAR / 2, 64)).union(Point(half, 0).buffer(CLEAR / 2, 64))
    c = trimesh.creation.extrude_polygon(slot, 11.6 - (x_top - 0.6))
    c.apply_transform(np.array([[0, 0, 1, x_top - 0.6], [1, 0, 0, yh], [0, 1, 0, zc], [0, 0, 0, 1]], float))
    cut.append(c)
    reach = half + 7.0 / np.sqrt(3) + 0.15        # nut corner (4.04) past the hole's furthest position, plus 0.15
    ya, yb = (y0 - 1.0, yh + reach) if yh < yc else (yh - reach, y1 + 1.0)
    cut.append(trimesh.creation.box(bounds=[[NUT_X, ya, zc - NUT_W / 2], [NUT_X + NUT_T, yb, zc + NUT_W / 2]]))
out = trimesh.boolean.difference([out] + cut, engine="manifold")
out.apply_transform(np.diag([1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_XY), 1 / (1 - SHRINK_Z), 1]))
if FANS:
    # export standing as it prints: turned half a turn about x (not mirrored), fan face on the bed
    K = 1 / (1 - SHRINK_XY)
    out.apply_transform(np.array([[1, 0, 0, 0], [0, -1, 0, K * (y0 + y1)], [0, 0, -1, length], [0, 0, 0, 1]], float))
out.export(dst)
if FANS:
    print("fans: centres y %s x %.2f, face z %.2f, holder length %.2f, fan holes %s" % ([round(v, 2) for v in fyc], xfc, z_fan, length, [(round(a, 2), round(b, 2)) for a, b in fan_holes]))
print("heatsink %g: holes y %s (z %.1f), pocket y %.2f..%.2f z %.2f..%.2f, post top x %.2f (SSR base at x %.2f), plate y %.0f..%.0f, length %.0f"
      % (H, [round(h, 2) for h in holes], zc, hs_lo, hs_hi, hz_lo, hz_hi, x_top, FACE - H, y0, y1, length))
print("watertight", out.is_watertight, "bodies", len(out.split(only_watertight=False)), "volume %.1f" % out.volume,
      "bounds", out.bounds.round(2).tolist())
