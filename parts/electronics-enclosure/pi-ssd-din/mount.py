"""Generate a mirrored pair of Pi-over-SSD TS35 saddles. Dimensions in mm.

Build coordinates (x, h, u) follow the rear part on the print bed. x is
across the rail, h is height from its flange, u grows in from the outside.
The front part is reflected in x for printing. Both latches face right
when installed. Use the nominal parts, without shrink, for CAD.
"""
import argparse
from pathlib import Path

import numpy as np
import trimesh as tm
from shapely.geometry import MultiPoint, Point, Polygon, box
from shapely.ops import unary_union

HERE = Path(__file__).resolve().parent
CLIP = HERE.parent / "din-relay-holder" / "DIN_relay.stl"
EDGE = 69.85 / 2 + 5
PAD = EDGE - 24.5
PI_X = (-25, 33)
SSD_X = (-36.1, 40.5)
SEAT = 13
SHRINK = 0.005


def prism(outline, start, stop):
    part = tm.creation.extrude_polygon(outline, stop - start, engine="earcut")
    return part.apply_translation([0, 0, start])


def vertical(outline, bottom, top):
    """Turn a footprint in x,u into a prism along h."""
    return prism(outline, bottom, top).apply_transform(
        [[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]])


def rail_section():
    """Same nominal 35.05 jaw and 1.20 groove as din-relay-holder/pi.py."""
    mesh = tm.load_mesh(CLIP)
    line, = mesh.section([0, 0, 1], [0, 0, 12.5]).discrete
    a, b = line[:, :2].T.copy()
    shift = 68 - 32.734 - 35.05
    b[b > 52] -= shift
    outline = Polygon(np.column_stack((50.259 - b, 20 - a))).buffer(0)
    return unary_union([outline, box(-17.555, -1.55, -16.69, -1.2),
                        box(16.92, -1.55, 17.559, -1.2)])


def pi_pad(x, arm):
    """Leave a round seat at the PCB and slope its full underside into the arm."""
    # u is print Z. Sweep the root towards the bed so every section through
    # the pad grows outward by 3.2 / 3.6 mm per mm of print height.
    base = arm + 5.8
    pad = vertical(Point(x, PAD).buffer(3, quad_segs=24), base, arm + 9)
    root = pad.vertices[np.isclose(pad.vertices[:, 1], base)].copy()
    root[:, 2] -= 3.6
    return tm.convex.convex_hull(np.vstack([pad.vertices, root]))


def pi_clearance(x):
    """Keep the 3.4 mm screw clearance and pitch the roof to a short span."""
    hole = Point(x, PAD).buffer(1.7, quad_segs=24)
    peak = (x, PAD + 1.7 * 2**.5)
    roof = MultiPoint([*hole.exterior.coords, peak]).convex_hull
    return roof.intersection(box(x - 2, PAD - 2, x + 2, PAD + 2))


def ssd_recess(x):
    """Close around the screw in two perpendicular, anchored 0.20 mm layers."""
    center = Point(x, 16)
    pocket = center.buffer(3.4, quad_segs=24)
    # A circular perimeter inside the counterbore would start in midair.
    yield prism(pocket, -1, 2.6)
    yield prism(pocket.intersection(box(x - 1.8, 12, x + 1.8, 20)), -1, 2.8)
    # Ease the square corners into the round bore over the next millimetre.
    square = prism(box(x - 1.8, 14.2, x + 1.8, 17.8), -1, 3)
    bore = prism(center.buffer(1.8, quad_segs=24), 3, 4)
    yield tm.convex.convex_hull(np.vstack([square.vertices, bore.vertices]))
    yield prism(center.buffer(1.8, quad_segs=24), 3.5, 6)


def saddle(thickness=7.0):
    """One unscaled saddle. The SSD slides into it from the open side."""
    arm = SEAT + thickness + 2.5
    # Leave room for the release lever under the right-hand drive seat.
    foot = Polygon([(-46, 13), (-46, 11), (-44, 9), (24, 9),
                    (26.5, 11.5), (38, 11.5), (40.5, 9), (46, 9),
                    (48, 11), (48, 13)])
    # Chamfer the ends, and open the centre between the two raised arms.
    cheek = Polygon([(-46, 12), (-46, 17), (-43, 20), (-36, 20),
                     (-30.5, arm + 4), (-19.5, arm + 4),
                     (-11, 13), (19, 13), (27.5, arm + 4),
                     (38.5, arm + 4), (45, 20), (48, 17), (48, 12)])
    parts = [prism(rail_section(), 0, 10), prism(foot, 0, 13),
             prism(cheek, 0, 5)]
    cuts = []
    for x in SSD_X:
        cuts.extend(ssd_recess(x))

    for x in PI_X:
        # The bolt and nut are above the SSD. Feed the nut straight in
        # from the outside, trapping its flats between the walls.
        shoulder = Polygon([(x - 5.5, arm), (x + 5.5, arm),
                            (x + 5.5, arm + 5), (x + 4.5, arm + 6),
                            (x - 4.5, arm + 6), (x - 5.5, arm + 5)])
        parts.append(prism(shoulder, 0, 20.4))
        parts.append(pi_pad(x, arm))
        cuts.append(vertical(pi_clearance(x), arm - 1, arm + 10))
        cuts.append(prism(box(x - 3.05, arm + 1.5, x + 3.05, arm + 4.5),
                          -1, 18.8))
        # 0.6 mm total allowance on the nut, then a flared entry.
        cuts.append(tm.convex.convex_hull(np.array([
            (x + i * (3.05 + extra), arm + 3 + j * (1.5 + extra), u)
            for u, extra in [(-0.4, 0.8), (0.6, 0)]
            for i in (-1, 1) for j in (-1, 1)])))

    solid = tm.boolean.union(parts, engine="manifold")
    body = tm.boolean.difference([solid, *cuts], engine="manifold")
    assert body.is_volume and body.body_count == 1
    return body


def installed(part, side):
    """Nominal part in the assembly, centred along the rail."""
    return part.copy().apply_transform([
        [1, 0, 0, 0], [0, 0, -side, side * EDGE],
        [0, 1, 0, 0], [0, 0, 0, 1]])


def print_pair(folder, thickness, shrink):
    folder.mkdir(exist_ok=True, parents=True)
    part = saddle(thickness)
    scale = 1 / (1 - shrink)
    for side, name in ((-1, "front"), (1, "rear")):
        path = folder / f"pi_ssd_{name}.stl"
        part.copy().apply_scale([side * scale, scale, 1]).export(path)
        mesh = tm.load_mesh(path)
        assert mesh.is_volume and mesh.body_count == 1
        print(path, mesh.extents.round(3), "watertight", mesh.is_watertight)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--thickness", type=float, choices=(7, 9.5), default=7)
    parser.add_argument("--shrink", type=float, default=SHRINK,
                        help="XY shrink fraction, use 0 for nominal dimensions")
    args = parser.parse_args()
    if not 0 <= args.shrink <= 0.02:
        parser.error("expected shrink fraction between 0 and 0.02")
    print_pair(args.directory, args.thickness, args.shrink)
