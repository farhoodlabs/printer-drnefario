# TPU feet, 35 mm for M5

Printed TPU feet for the ZeroG rebuild: the Enderwire TPU foot v3 made larger and with an M5 hole. Made on
2026-12-13; not printed yet.

| File | Contents |
|---|---|
| `TPU_Foot_35mm_M5.stl` | One foot: 35 mm across, 15 mm tall, 12.88 cm3. Print one per corner |
| `tpu_foot.py` | Makes it (manifold3d, trimesh, numpy): `python tpu_foot.py out.stl [diameter]`; 35 mm when no diameter is given |

## The part

A round foot with an M5 screw through its middle:

- **Hole:** 5.5 mm, through a 5 mm floor. The face the hole starts from goes against the printer.
- **Pocket:** 12 mm across and 10 mm deep, open on the ground side. It takes an M5 socket head on an M5 washer
  (10 mm), and keeps the head off the floor.
- **Edges:** 3 mm rounds on the pocket mouth and the outer edge on the ground side. On the printer side, a 0.4 mm
  chamfer against elephant's foot.

The ground side touches the floor on a flat ring from 9 to 14.5 mm radius.

## Where it comes from

This is a redraw of the Enderwire TPU foot v3 (`enderwire-tpu-foot-v3-Body1.stl`), from the owner's download. Its
author, page and licence are not recorded.

The original is 27.5 mm across with a 5.4 mm hole. Its profile was measured from the mesh and drawn again in the
script with the same heights, pocket and rounds. Only the diameter and the hole were changed. The redraw at 27.5 mm
matched the original's volume apart from the hole. The original file is not copied here.

## Printing

Print it in TPU as it loads: the printer side on the bed, the pocket opening upward. No supports.

The owner asked about 75% infill with 3D honeycomb. Gyroid is the usual choice for TPU: it squashes evenly in every
direction.

## Not checked

- **How it meets the frame.** In particular, how it fits under ZeroG's skirt feet
  (`../electronics-enclosure/skirt/SK_FT_38mm_x3.stl`), and where the M5 goes on them.
- **Screw length.** It depends on what the foot screws into.
