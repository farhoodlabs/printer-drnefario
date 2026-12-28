"""Turns ZeroG's skirt centre piece into a cable passthrough.

usage: passthrough.py <SK_Center_Logo_x4.stl> <out.stl>

The centre piece is a tray: a 3 mm face with the logo cut into it and a 20 mm rim. The tray and the logo are
filled, which leaves a solid block with the piece's outside shape, and a round hole with eased edges is cut
through it. The two frame screws keep their holes: each gets a pocket for its head, and the hex key still comes
up through the bottom end as on the original. Needs numpy, shapely and manifold3d.
"""
import math
import struct
import sys

import numpy as np
from manifold3d import CrossSection, Manifold, Mesh
from shapely.geometry import Polygon

# The original, measured from the file (mm, file coordinates: z is depth, 0 at the outside face, which prints
# on the bed; y runs from the frame end at 99.76 to the bottom end at 159.76).
DEPTH = 20.0
CENTRE_X = 122.5
FRAME_END_Y = 99.76
BODY_END_Y = 156.76           # the 3 mm lip for the bottom panel carries on to 159.76
SEAT_Y = 104.76               # face the two M5 screw heads sit on
SCREW_X = (112.5, 132.5)
SCREW_Z = 10.0
KEY_HOLE = 6.3                # hex key holes through the bottom end, in line with the screws
WALL = 3.0

# The passthrough.
BORE = 38.1                   # 1.5 in
CENTRE_Y = 126.7              # 3.06 mm towards the frame from the middle: equal margins at that end and the shoulders
FLARE = 4.0                   # how much wider the hole is at each face, per side
OUTSIDE_BLEND = 3.0           # outside face: 45 degrees, so it prints on the bed, rounded into the bore at this radius
HEAD_POCKET = 10.0            # M5 button head is 9.5 mm
FILL_INSET = 1.5              # the fill reaches this far into the walls
KEEP_CLEAR = 7.2              # no fill within this diameter of a screw axis inside the end walls: their holes stay as made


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


def body_outline(solid):
    """The piece's outside outline just above the face, where it has neither the lip nor the side ridges."""
    rings = [Polygon(np.asarray(r)) for r in solid.slice(WALL + 0.5).to_polygons()]
    outline = max(rings, key=lambda p: p.area)
    want = (CENTRE_X - 28.0, FRAME_END_Y, CENTRE_X + 28.0, BODY_END_Y)
    assert max(abs(a - w) for a, w in zip(outline.bounds, want)) < 0.05, "not the centre piece this script expects: %s" % (outline.bounds,)
    return outline


def prism(outline, z0, z1):
    ring = np.asarray(outline.exterior.coords)[:-1]
    if not outline.exterior.is_ccw:
        ring = ring[::-1]
    return Manifold.extrude(CrossSection([ring]), z1 - z0).translate((0, 0, z0))


def bore():
    """The hole as a turned shape: radius against depth."""
    r = BORE / 2
    # outside face: a 45 degree bevel that an arc blends into the bore
    blend_top = FLARE + (math.sqrt(2) - 1) * OUTSIDE_BLEND
    profile = [(0, -1), (r + FLARE + 1, -1)]
    for a in np.linspace(math.pi / 4, 0, 13):
        profile.append((r + OUTSIDE_BLEND * (1 - math.cos(a)), blend_top - OUTSIDE_BLEND * math.sin(a)))
    # inside face: a full quarter round
    for a in np.linspace(0, math.pi / 2, 25):
        profile.append((r + FLARE * (1 - math.cos(a)), DEPTH - FLARE + FLARE * math.sin(a)))
    profile += [(r + FLARE + 1, DEPTH), (r + FLARE + 1, DEPTH + 1), (0, DEPTH + 1)]
    return Manifold.revolve(CrossSection([np.asarray(profile)]), 180).translate((CENTRE_X, CENTRE_Y, 0))


def along_y(diameter, y0, y1, x):
    hole = Manifold.cylinder(y1 - y0, diameter / 2, diameter / 2, 64).rotate((-90, 0, 0))
    return hole.translate((x, y0, SCREW_Z))


if __name__ == "__main__":
    src, dst = sys.argv[1:3]
    part = read_stl(src)
    fill = prism(body_outline(part).buffer(-FILL_INSET, join_style=2), 0, DEPTH)
    for x in SCREW_X:
        fill -= along_y(KEEP_CLEAR, FRAME_END_Y - 1, SEAT_Y, x)
        fill -= along_y(KEEP_CLEAR, BODY_END_Y - WALL, BODY_END_Y + 1, x)
    out = part + fill - bore()
    for x in SCREW_X:
        out -= along_y(HEAD_POCKET, SEAT_Y, CENTRE_Y, x)
        out -= along_y(KEY_HOLE, CENTRE_Y, BODY_END_Y - WALL + 0.01, x)
    write_stl(dst, out, "ZeroG skirt centre piece as a 38.1 mm cable passthrough (CC BY-NC-SA 4.0)")
    print("volume %.2f -> %.2f cm3, %d triangles" % (part.volume() / 1000, out.volume() / 1000, out.num_tri()))
