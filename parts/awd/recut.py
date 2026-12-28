"""Recuts an AWD front mount for this build, for 5 mm shoulder screws or for plain M3 socket head cap screws.

usage: recut.py <shoulder|m3> bottom <AWD_Front_Bottom_*_8.5mmPulley.stl> <out.stl>
       recut.py <shoulder|m3> top-left|top-right <AWD_Front_Top_*_8.5mmPulley.stl> <out.stl>

The inputs are the stock files in stock-mounts/.

The stock mod puts a 5 mm shoulder screw with an M3 thread on each of the motor's four screw axes: head in a
pocket under the bottom mount, shoulder up through the bottom mount, the idler bearings and the top mount,
thread into the motor.

Both kinds get the same three changes. The bottom mounts lose BOTTOM_CUT at the bottom face, which puts the
posts the idler bearings stand on level with those of ZeroG's rear towers. The pillar the two mounts meet on is
shortened to bring the bearing gap on the other three axes down to the owner's stack. On the fifth axis (a 5 mm
pin, carrying the same stack) the raised boss on each part is cut flush, so that gap is the same as the others.

shoulder: the bores stay. The head pockets' floor is moved so that it lands on a print layer.

m3: an M3 screw does the shoulder screw's job, and two 3 x 5 x 6 mm sleeves on it carry the bearings. On each
of the four axes of a part the 5.4 or 5.6 mm bore is filled and drilled for M3. In a bottom mount the head
pocket is deepened so that a screw of SCREW_L over a washer reaches ENGAGE into the motor. Where bearings sit
against the part the bore's end gets a seat for the sleeve.

Needs numpy and manifold3d.
"""
import struct
import sys

import numpy as np
from manifold3d import Manifold, Mesh

TOP_PLATE_T = 9.0             # top mount, between the bottom mount's pillar and the motor face

# What comes off the bottom of a bottom mount. Its idler posts are 19.5 and 29.5 mm above the bottom face in the
# stock file. ZeroG's rear towers have theirs at 19.25 and 29.25 mm, which print as 19.2 and 29.2 mm at 0.2 mm
# layers, so 0.3 mm off puts the front posts level with them. The bottom face has a bevel round its edge and a
# flare at the mouth of every hole, which slicing the face off would take away. The part has one unchanging
# section from 0.85 to 2.8 mm above the bed, so a slab is removed there and everything above moves down.
BOTTOM_CUT = 0.3
SLAB_FROM = 1.2               # height above the bed where the slab starts

# The shoulder screw, and where its head sits (mm).
SHOULDER_L = 40.0             # shoulder, 5 mm across, with an M3 thread beyond it
SHOULDER_SHORT = 1.4          # the shoulder ends this far short of the motor face (1.5 in the stock parts)
SHOULDER_LEAD = 0.3           # cone where the bore leaves the pocket floor

# The M3 screw, and the stack it passes through (mm).
SCREW_L = 45.0                # M3 socket head cap screw
WASHER_T = 0.5                # flat M3 washer under the head, 7 mm across
ENGAGE = 4.3                  # thread in the motor; the motors' holes are taken as 5 deep
M3_D = 3.4
LEAD = 0.5                    # cone where the M3 hole leaves the pocket floor, as the stock bore has
FLARE, FLARE_H = 0.2, 0.4     # extra radius where an M3 hole meets the bed

# Pocket floor, measured down from the bottom mount's top.
FLOOR_BELOW_TOP = {
    "shoulder": SHOULDER_L + SHOULDER_SHORT - TOP_PLATE_T,
    "m3": SCREW_L - WASHER_T - ENGAGE - TOP_PLATE_T,
}
POCKET_D = 8.4                # stock head pocket, kept

# The bearing gap on the three screw axes. The top mount and motor are pulled down onto those three stacks and
# the pillar, so the gap has to match the stack: 2 F695 and 3 shims sold as 1 mm measured 10.75 mm together.
# The stock gap is 11.0; 0.2 mm off the pillar makes it 10.8, which is a whole number of 0.2 mm layers.
STOCK_GAP = 11.0
PILLAR_CUT = 0.2
GAP = STOCK_GAP - PILLAR_CUT

# m3 only: two sleeves 6 mm long stand in that gap, the rest of their length in a seat at each end.
SLEEVES = 12.0
SEAT_D = 5.2
SEAT_DEPTH = 0.8              # 0.4 mm of end float for the pair
SCREW_SQUARE = 31.0

# The fifth axis: where it is from the motor axis (x either way). The owner runs the same bearing stack there as on
# the screw axes, so each part's boss there (stock: 7 mm ring 0.2 mm tall on a 10 mm boss, 1.25 mm proud in all) is
# cut flush with the face the other stacks stand on, which gives it the same GAP.
FIFTH_AXIS = (2.5, 17.5)
FIFTH_RING_D = 7.0
FIFTH_BOSS_D = 10.0

# The pillar axis of each top mount, as signs of its offset from the motor axis in the file's x and y.
TOP_PILLAR = {"top-left": (1, 1), "top-right": (-1, 1)}
SEGMENTS = 96


def read_stl(path):
    raw = open(path, "rb").read()
    n = struct.unpack("<I", raw[80:84])[0]
    assert len(raw) == 84 + 50 * n, "not a binary STL"
    tri = np.frombuffer(raw, dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]), count=n, offset=84)
    return from_triangles(tri["v"].astype(np.float64))


def from_triangles(tris):
    """A solid and its vertices from triangle corners."""
    verts, index = np.unique(np.round(tris.reshape(-1, 3), 4), axis=0, return_inverse=True)
    return Manifold(Mesh(vert_properties=verts.astype(np.float32), tri_verts=index.reshape(-1, 3).astype(np.uint32))), verts


def triangles(solid):
    mesh = solid.to_mesh()
    return np.asarray(mesh.vert_properties, dtype=np.float64)[:, :3][np.asarray(mesh.tri_verts)]


def write_stl(path, solid, title):
    v = triangles(solid)
    normal = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0])
    length = np.linalg.norm(normal, axis=1)
    normal[length > 0] /= length[length > 0][:, None]
    out = np.zeros(len(v), dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))
    out["n"], out["v"] = normal, v
    with open(path, "wb") as f:
        f.write(title.encode("ascii")[:80].ljust(80))
        f.write(struct.pack("<I", len(v)))
        f.write(out.tobytes())


def round_holes(solid, z, diameter, tol=0.02, roundness=0.05):
    """Centre and diameter of each round hole near the given size in the section at z."""
    found = []
    for ring in solid.slice(float(z)).to_polygons():
        ring = np.asarray(ring)
        centre = (ring.max(axis=0) + ring.min(axis=0)) / 2
        radius = np.linalg.norm(ring - centre, axis=1)
        if len(ring) >= 24 and np.ptp(radius) < roundness and abs(2 * radius.max() - diameter) < tol:
            found.append((centre, 2 * radius.max()))
    return found


def wall_heights(verts, centre, diameter):
    """Lowest and highest vertex on the wall of a round hole."""
    wall = verts[np.abs(np.linalg.norm(verts[:, :2] - centre, axis=1) - diameter / 2) < 0.02]
    return wall[:, 2].min(), wall[:, 2].max()


def cut_fifth_boss(solid, verts, motor_axis, face):
    """Cuts the fifth-axis boss, found by its raised ring, down to face (a height above the bed)."""
    bed = verts[:, 2].min()
    for sx in (-1, 1):
        centre = motor_axis + np.array([sx * FIFTH_AXIS[0], FIFTH_AXIS[1]])
        ring = verts[np.abs(np.linalg.norm(verts[:, :2] - centre, axis=1) - FIFTH_RING_D / 2) < 0.02]
        if len(ring) >= 24:
            tip = ring[:, 2].max()
            assert tip - bed > face + 0.5, "the fifth-axis boss is not above the face"
            print("  fifth axis %8.2f %8.2f: boss tip %.2f -> %.2f above the bed, flush" % (
                centre[0], centre[1], tip - bed, face))
            return solid - cyl(centre, bed + face, tip + 1, FIFTH_BOSS_D + 0.4)
    raise AssertionError("no fifth-axis ring found")


def cyl(centre, z0, z1, d0, d1=None):
    d1 = d0 if d1 is None else d1
    return Manifold.cylinder(z1 - z0, d0 / 2, d1 / 2, SEGMENTS).translate((centre[0], centre[1], z0))


def shorten(part):
    """Takes BOTTOM_CUT off the bottom of a bottom mount, keeping the bottom face's bevel and flares."""
    lo, hi = np.asarray(part.bounding_box()).reshape(2, 3)
    z0, z1 = lo[2] + SLAB_FROM, lo[2] + SLAB_FROM + BOTTOM_CUT
    areas = [part.slice(float(z)).area() for z in np.linspace(z0 - 0.2, z1 + 0.2, 10)]
    assert max(areas) - min(areas) < 0.01, "the section changes inside the slab: %s" % np.round(areas, 3)
    below = part.trim_by_plane((0, 0, -1), -z0)                                      # bed face up to the slab
    above = part.trim_by_plane((0, 0, 1), z1).translate((0, 0, -BOTTOM_CUT))
    print("  bottom face: %.1f mm off, height %.2f -> %.2f" % (BOTTOM_CUT, hi[2] - lo[2], hi[2] - lo[2] - BOTTOM_CUT))
    return from_triangles(triangles(below + above))


def bottom(part, verts, screw):
    part, verts = shorten(part)
    lo, hi = np.asarray(part.bounding_box()).reshape(2, 3)
    bed, old_top = lo[2], hi[2]
    top = old_top - PILLAR_CUT
    floor = top - FLOOR_BELOW_TOP[screw]
    pockets = round_holes(part, bed + 4.0, POCKET_D)
    assert len(pockets) == 4, "expected four %.1f mm head pockets, found %d" % (POCKET_D, len(pockets))
    out = part
    post_tops = []
    for centre, _ in pockets:
        old_floor = wall_heights(verts, centre, POCKET_D)[1]
        bore = [d for c, d in round_holes(part, old_floor + 2.0, 5.6, 0.25) if np.linalg.norm(c - centre) < 0.01]
        assert len(bore) == 1, "no bore over the pocket at %s" % centre
        bore_top = wall_heights(verts[verts[:, 2] > old_floor + 1.0], centre, bore[0])[1]
        pillar = bore_top > old_top - 0.01
        if screw == "m3":
            assert floor > old_floor + LEAD, "the pocket would get shallower: not handled"
            out += cyl(centre, old_floor + 0.3, bore_top, bore[0] + 0.1)             # fill the shoulder bore
            out -= cyl(centre, old_floor - 0.1, floor, POCKET_D)                     # deepen the head pocket
            out -= cyl(centre, floor - 0.1, bore_top + 1, M3_D)                      # M3 hole
            out -= cyl(centre, floor, floor + LEAD, M3_D + 2 * LEAD, M3_D)
            if not pillar:
                out -= cyl(centre, bore_top - SEAT_DEPTH, bore_top + 1, SEAT_D)      # seat for the sleeve
            what = "M3 hole to %.2f above the bed" % ((top if pillar else bore_top) - bed)
        else:
            assert abs(floor - old_floor) < 0.5, "the pocket floor would move %.2f mm more" % (floor - old_floor)
            mouth = max(floor, old_floor) + 0.9                                      # above the stock lead-in
            out += cyl(centre, min(floor, old_floor), mouth, POCKET_D + 0.1)         # new floor, lead-in filled
            if floor > old_floor:
                out -= cyl(centre, old_floor - 0.1, floor, POCKET_D)
            out -= cyl(centre, floor - 0.1, mouth + 0.1, bore[0])                    # the bore, as it was
            out -= cyl(centre, floor, floor + SHOULDER_LEAD, bore[0] + 2 * SHOULDER_LEAD, bore[0])
            what = "%.1f mm bore kept" % bore[0]
        print("  axis %8.2f %8.2f: pocket %.2f -> %.2f deep, %s%s" % (
            centre[0], centre[1], old_floor - bed, floor - bed, what,
            ", pillar %.1f mm shorter" % PILLAR_CUT if pillar else ", sleeve seat" if screw == "m3" else ""))
        if not pillar:
            post_tops.append(bore_top - bed)
    out = out.trim_by_plane((0, 0, -1), -top)                                        # shorten the pillar
    assert np.ptp(post_tops) < 0.01, "the posts are not level: %s" % np.round(post_tops, 2)
    motor_axis = np.mean([c for c, _ in pockets], axis=0)
    return cut_fifth_boss(out, verts, motor_axis, post_tops[0])


def top(part, verts, kind, screw):
    lo, hi = np.asarray(part.bounding_box()).reshape(2, 3)
    bed = lo[2]
    motor = round_holes(part, bed + 4.0, 23.0, roundness=0.1)        # a coarse polygon
    assert len(motor) == 1, "no 23 mm motor opening found"
    out = part
    faces = []                                                       # where the stacks bear on the screw axes
    for sx in (-1, 1):
        for sy in (-1, 1):
            want = motor[0][0] + np.array([sx, sy]) * SCREW_SQUARE / 2
            hole = [(c, d) for c, d in round_holes(part, bed + 4.0, 5.5, 0.15) if np.linalg.norm(c - want) < 0.05]
            assert len(hole) == 1, "no screw hole at %s" % want
            centre, d = hole[0]
            bore_top = wall_heights(verts, centre, d)[1]
            pillar = (sx, sy) == TOP_PILLAR[kind]
            assert pillar == (abs(bore_top - bed - TOP_PLATE_T) < 0.01 and (kind == "top-right" or abs(d - 5.6) < 0.02)), \
                "the pillar axis is not where it was expected"
            if not pillar:
                faces.append(bore_top - bed)
            if screw == "shoulder":
                print("  axis %8.2f %8.2f: %.1f mm bore %.2f long, kept" % (centre[0], centre[1], d, bore_top - bed))
                continue
            out += cyl(centre, bed, bore_top, d + 0.1)
            out -= cyl(centre, bed - 1, bore_top + 1, M3_D)
            out -= cyl(centre, bed - 1, bed, M3_D + 2 * FLARE)
            out -= cyl(centre, bed, bed + FLARE_H, M3_D + 2 * FLARE, M3_D)
            if not pillar:
                out -= cyl(centre, bore_top - SEAT_DEPTH, bore_top + 1, SEAT_D)
            print("  axis %8.2f %8.2f: %.1f mm bore %.2f long -> M3%s" % (centre[0], centre[1], d, bore_top - bed, "" if pillar else ", sleeve seat"))
    assert np.ptp(faces) < 0.01, "the bearing faces are not level: %s" % np.round(faces, 2)
    return cut_fifth_boss(out, verts, motor[0][0], faces[0])


if __name__ == "__main__":
    screw, kind, src, dst = sys.argv[1:5]
    assert screw in FLOOR_BELOW_TOP, "first argument: shoulder or m3"
    part, verts = read_stl(src)
    out = bottom(part, verts, screw) if kind == "bottom" else top(part, verts, kind, screw)
    title = {"shoulder": "AWD front mount recut for 5 x %.0f mm shoulder screws" % SHOULDER_L,
             "m3": "AWD front mount for M3 x %.0f screws and 3x5x6 sleeves" % SCREW_L}[screw]
    write_stl(dst, out, title + " (CC BY-NC-SA 4.0)")
    print("  volume %.3f -> %.3f cm3, %d triangles" % (part.volume() / 1000, out.volume() / 1000, out.num_tri()))
