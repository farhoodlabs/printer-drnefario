"""Adds a Mellow Fly-SHT42 hole pattern to DownDraft's generic umbilical PCB mount.

usage: sht42_mount.py <Umbilical_PCB36_Mount.stl> <out.stl>

The SHT42 is 42 x 42 mm with four 3.2 mm holes on a 31 mm square (Mellow's 42CAN.step). The mount gets four
insert holes on that square, copies of its own PCB holes. The lower two go into the plate; the upper two land
outside its outline, so each gets an ear grown from the thick rib beside the window. Nothing is removed from
the stock part except the four holes, no opening or recess of the stock part is filled, and its two 36 mm board
holes stay. Needs numpy, shapely and manifold3d.
"""
import struct
import sys

import numpy as np
from manifold3d import CrossSection, Manifold, Mesh
from shapely.geometry import Point, Polygon

# The stock mount, measured from the file (mm, file coordinates: z = 0 is the rear face the board bolts to,
# which prints on the bed; y runs up towards the umbilical tail).
PLATE_T = 7.0
STOCK_HOLE = (21.92, 55.53)   # one of the two insert holes for a 36 mm board

# The SHT42: hole pitch, and where the board's centre goes. The plate's lower edge between the arms is at
# y 44.3; a centre of 67.0 puts the 42 mm board from y 46 to 88.
PITCH = 31.0
CENTRE_Y = 67.0

# The ears for the upper pair.
EAR_R = 4.6                   # 2.3 mm of wall round the insert hole
ROOT = (18.3, 73.0, 3.0)      # x, y, radius of the ear's foot inside the stock rib
FIRST_LAYER_RELIEF = 0.2
REAR_RECESS = 2.2             # depth of the stock part's recess in the rear face, right of the window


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


def prism(outline, z0, z1):
    ring = np.asarray(outline.exterior.coords)[:-1]
    if not outline.exterior.is_ccw:
        ring = ring[::-1]
    return Manifold.extrude(CrossSection([ring]), z1 - z0).translate((0, 0, z0))


def stock_hole(part):
    """The empty space of one stock insert hole, through the plate, centred on the origin."""
    x, y = STOCK_HOLE
    plug = Manifold.cylinder(PLATE_T, 3.0, 3.0, 96).translate((x, y, 0))
    hole = plug - part
    assert len(hole.decompose()) == 1 and 80 < hole.volume() < 125, "no insert hole where this script expects one"
    return hole.translate((-x, -y, 0))


def section(part, z):
    level = Polygon()
    for ring in part.slice(z).to_polygons():
        level = level.symmetric_difference(Polygon(np.asarray(ring)).buffer(0))
    return level


def ear(part, side):
    outline = Point(side * PITCH / 2, CENTRE_Y + PITCH / 2).buffer(EAR_R, quad_segs=24)
    outline = outline.union(Point(side * ROOT[0], ROOT[1]).buffer(ROOT[2], quad_segs=24)).convex_hull
    foot = prism(outline.buffer(-FIRST_LAYER_RELIEF), 0, FIRST_LAYER_RELIEF)
    solid = foot + prism(outline, FIRST_LAYER_RELIEF, PLATE_T)
    # the stock part has a recess in its rear face beside the window, under the rib: leave it open
    recess = section(part, REAR_RECESS + 0.8).difference(section(part, REAR_RECESS - 1.2))
    recess = recess.buffer(-0.3).buffer(0.3).intersection(outline)
    for piece in getattr(recess, "geoms", [recess]):
        if piece.area > 0.01:
            solid -= prism(Polygon(piece.exterior), -1, REAR_RECESS + 0.05)
    return solid


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    part = read_stl(src)
    hole = stock_hole(part)
    out = part + ear(part, 1) + ear(part, -1)
    for sx in (-1, 1):
        for sy in (-1, 1):
            out -= hole.translate((sx * PITCH / 2, CENTRE_Y + sy * PITCH / 2, 0))
    write_stl(dst, out, "DownDraft Umbilical_PCB36_Mount with Fly-SHT42 holes (GPL-3.0)")
    print("volume %.2f -> %.2f cm3, %d triangles" % (part.volume() / 1000, out.volume() / 1000, out.num_tri()))
