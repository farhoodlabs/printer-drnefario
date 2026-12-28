"""The Enderwire TPU foot v3 redrawn at a larger diameter for an M5 screw.
The original is a revolved profile, 27.5 mm across and 15 tall: a 5.4 mm hole through a 5 mm floor, a 12 mm
pocket above it for the screw head, 3 mm rounds on the pocket mouth and the outer top edge, and 0.4 mm chamfers on
the bed face. This keeps all of it and changes the diameter and the hole.
Usage: python tpu_foot.py out.stl [diameter]"""
import sys
import manifold3d as mf
import numpy as np
import trimesh

D = float(sys.argv[2]) if len(sys.argv) > 2 else 35.0
H, FLOOR = 15.0, 5.0
HOLE_R = 5.5 / 2               # M5 clearance (the original's is 5.4)
POCKET_R = 6.0                 # 12 mm: an M5 socket head (8.5) on an M5 washer (10)
ROUND, CHAMFER = 3.0, 0.4
R = D / 2

def arc(cx, cz, a0, a1, n=16):
    a = np.radians(np.linspace(a0, a1, n))
    return list(zip(cx + ROUND * np.cos(a), cz + ROUND * np.sin(a)))

pts = ([(HOLE_R + CHAMFER, 0), (R - CHAMFER, 0), (R, CHAMFER)]
       + arc(R - ROUND, H - ROUND, 0, 90)
       + arc(POCKET_R + ROUND, H - ROUND, 90, 180)
       + [(POCKET_R, FLOOR), (HOLE_R, FLOOR), (HOLE_R, CHAMFER)])
foot = mf.Manifold.revolve(mf.CrossSection([pts]), 128)
m = foot.to_mesh()
t = trimesh.Trimesh(m.vert_properties[:, :3], m.tri_verts)
t.export(sys.argv[1])
print(f'{D} mm: volume {t.volume / 1000:.2f} cm3, watertight {t.is_watertight}, size {t.extents.round(2).tolist()}, '
      f'flat ring on the ground side {POCKET_R + ROUND:.1f} to {R - ROUND:.1f} mm radius')
