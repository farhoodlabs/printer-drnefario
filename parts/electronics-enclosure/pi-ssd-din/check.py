"""Read the printed files back at nominal size. Check sections to 0.02 mm."""
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import trimesh as tm

from mount import HERE, SHRINK, print_pair


def section(mesh, axis, depth):
    normal = np.eye(3)[axis]
    loops = mesh.section(normal, normal * depth).discrete
    return np.array([np.delete([p.min(0), p.max(0)], axis, axis=1) for p in loops])


def opening(loops, center, size):
    target = np.array(center) + np.array([[-.5], [.5]]) * size
    assert np.sum(np.abs(loops - target).max(axis=(1, 2)) < .02) == 1, target


def check_pad(part, x, top):
    # Only the short roof across the screw hole may bridge in the pad.
    px, h, u = part.triangles_center.T
    pad = (abs(px - x) <= 3.01) & (h > top - 3)
    roof = (abs(u - 17.425) < .001) & (abs(px - x) < .41)
    assert np.all(part.face_normals[pad & ~roof, 2] >= -.708), (x, "unsupported pad")

    # Measure the round land just inside the contact face, then follow
    # the underside down to the shoulder. The old shelf started at Z 12.425.
    face = section(part, 1, top - .005)
    opening(face, [x, 15.425], [6, 6])
    opening(face, [x, 15.575], [3.4, 3.7])  # 3.4 bore plus .3 roof relief
    for depth in (1, 2, 2.95):
        rise = depth * 3.6 / 3.2
        opening(section(part, 1, top - depth), [x, 15.425 - rise / 2], [6, 6 + rise])


def inspect(path, side, thickness):
    part = tm.load_mesh(path)
    assert part.is_volume and part.body_count == 1
    part.apply_scale([side * (1 - SHRINK), 1 - SHRINK, 1])
    top = thickness + 24.5
    np.testing.assert_allclose(part.bounds, [[-46, -6.5, 0], [48, top, 20.4]], atol=.02)
    for x in [-25, 33]:
        opening(section(part, 2, 1.5), [x, top - 6], [6.1, 3])
        check_pad(part, x, top)
    # The second span needs square corners before the round bore starts.
    loops = part.section([0, 0, 1], [0, 0, 2.9]).discrete
    points = np.vstack(loops)[:, :2]
    for x in [-36.1, 40.5]:
        opening(section(part, 2, 2.59), [x, 16], [6.8, 6.8])
        opening(section(part, 2, 2.7), [x, 16], [3.6, 6.8])
        opening(section(part, 2, 2.9), [x, 16], [3.6, 3.6])
        opening(section(part, 2, 4.1), [x, 16], [3.6, 3.6])
        for dx in (-1.8, 1.8):
            for dy in (-1.8, 1.8):
                assert np.linalg.norm(points - [x + dx, 16 + dy], axis=1).min() < .02
    jaws = section(part, 1, -.7)
    for x in (-17.525, 17.525):
        assert np.min(abs(jaws[:, :, 0] - x)) < .02
    for x in (-17.3, 17.3):
        for h, engaged in ((-1.19, False), (-1.21, True)):
            cut = section(part, 1, h)
            assert np.any((cut[:, 0, 0] < x) & (cut[:, 1, 0] > x)) == engaged
    print(path.name, "OK", thickness, "mm drive")


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        for height in (7, 9.5):
            directory = HERE if height == 7 else Path(tmp)
            if height != 7:
                print_pair(directory, height, SHRINK)
            inspect(directory / "pi_ssd_front.stl", -1, height)
            inspect(directory / "pi_ssd_rear.stl", 1, height)
