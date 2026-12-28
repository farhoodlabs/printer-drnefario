"""Spacer that carries a thrust bearing above a Hydra Z motor.

usage: spacer.py <out.stl> [section.png]

A turned shape: a disc that drops into the 22.3 mm well of the Hydra stepper mount and stands on the motor's
boss, with a short collar on top that the bearing's 8 mm bore sits over, and a hole the 5 mm motor shaft turns
in. The spacer and the bearing's lower washer stand still; the shaft, the upper washer and the coupler turn.
Prints with the disc on the bed and the collar up. Needs numpy and manifold3d (pillow for the section).
"""
import struct
import sys

import numpy as np
from manifold3d import CrossSection, Manifold

# Asked for: 22 mm disc 8.6 mm thick (8 at first, then 8.5, then 8.6 to land on 0.2 mm layers), a collar 8 mm across and 2 mm tall, centre going from 8 mm down to 5 mm.
DISC_D = 22.0                 # the well in the mount is 22.3
DISC_T = 8.6
COLLAR_D = 7.8                # bearing bore 8.0: slides on
COLLAR_T = 2.0
HOLE_D = 5.4                  # motor shaft 5.0: turns free

FOOT = 0.4                    # bevel on the bed edge, so a spread first layer still enters the well
EASE = 0.3                    # bevel on the other outside edges
SEGMENTS = 180


def profile():
    """Half the section, radius against height, anticlockwise."""
    r0, r1, r2 = HOLE_D / 2, COLLAR_D / 2, DISC_D / 2
    top = DISC_T + COLLAR_T
    return np.asarray([
        (r0 + EASE, 0), (r2 - FOOT, 0), (r2, FOOT),             # bed face
        (r2, DISC_T - EASE), (r2 - EASE, DISC_T),               # rim
        (r1, DISC_T),                                           # the face the bearing sits on, square to the collar
        (r1, top - EASE), (r1 - EASE, top),                     # collar
        (r0, top), (r0, EASE),                                  # hole
    ])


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


def draw_section(path):
    """The full section, hatched, with the sizes written beside it."""
    from PIL import Image, ImageDraw
    s, pad = 40, 110                                            # pixels per mm
    w, h = int(DISC_D * s) + 2 * pad, int((DISC_T + COLLAR_T) * s) + 2 * pad
    img = Image.new("RGB", (w, h), "white")
    d = ImageDraw.Draw(img)
    half = profile()
    for sign in (1, -1):
        pts = [(w / 2 + sign * r * s, h - pad - z * s) for r, z in half]
        d.polygon(pts, fill=(205, 215, 230), outline=(30, 40, 60))
    d.line([(w / 2, pad - 40), (w / 2, h - pad + 40)], fill=(200, 60, 60))
    notes = [
        (w / 2, pad - 70, "collar %.1f, hole %.1f" % (COLLAR_D, HOLE_D)),
        (w / 2, h - pad + 55, "disc %.1f across" % DISC_D),
        (pad + 150, h - pad - (DISC_T / 2) * s, "%.1f thick" % DISC_T),
        (w / 2 + (COLLAR_D / 2) * s + 90, pad + COLLAR_T * s / 2, "%.0f tall" % COLLAR_T),
    ]
    for x, y, text in notes:
        d.text((x, y), text, fill="black", anchor="mm", font_size=26)
    img.save(path)


if __name__ == "__main__":
    solid = Manifold.revolve(CrossSection([profile()]), SEGMENTS)
    write_stl(sys.argv[1], solid, "Thrust bearing spacer for a Hydra Z motor (GPL-3.0)")
    lo, hi = np.asarray(solid.bounding_box()).reshape(2, 3)
    print("size %s, volume %.2f cm3, %d triangles, genus %d" % (np.round(hi - lo, 3), solid.volume() / 1000, solid.num_tri(), solid.genus()))
    if len(sys.argv) > 2:
        draw_section(sys.argv[2])
