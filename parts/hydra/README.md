# Hydra printed parts

The printed parts of ZeroG's Hydra, the three-point kinematic Z conversion going onto the ZeroG rebuild:
an arm and a Z stepper mount for each of the left, right and rear positions, the Mini Tanks, and three small parts.
The STLs are ZeroG's own and unchanged. `thrust-bearing-spacer/` is a part made for this
build. The owner reported that the printed spacer fits. The left and right Z mounts were on the frame on 2026-12-12.
By 2026-12-29 all three Z drives, bed, heater and Z chain were installed. Stepper wiring was still pending.
The [print and build table](../../docs/print-build.md#stepper-mount-sets) tracks stepper mounts as a group.

## What is here

| Path | Contents |
|---|---|
| `Arms/` | `Left_Arm.stl`, `Right_Arm.stl`, `Rear_Arm.stl` |
| `Stepper_Mounts/` | `Left_Stepper_Mount.stl`, `Right_Stepper_Mount.stl`, `Rear_Stepper_Mount.stl` |
| `Misc/` | `Chain_End.stl`, `2020_Cable_Tie.stl`, `Wago_221_Triple.stl` |
| `Mini_Tanks/` | `a_MGN9C_12x5.stl`, the Mini Tanks for MGN9C carriages in the 12 x 5 size |
| `LICENSE`, `README_ZeroG.md` | The Hydra repository's licence text and readme |
| `hydra.3mf` | The owner's Bambu Studio project for the six arms and mounts (below) |
| `thrust-bearing-spacer/` | Spacer that carries a thrust bearing above each Z motor (below) |

## Where it comes from

Two ZeroG sources hold these parts, and the same files appear in both under different names:

- **The Hydra repository**, https://github.com/ZeroGDesign/Hydra (branch `Hydra1`, commit `6add44f`, 2026-10-28).
  `Arms/`, `Stepper_Mounts/` and `Misc/` are byte-for-byte from there, with the names they have under its `STLs/`.
  So are `LICENSE`, and `README_ZeroG.md`, which is its `README.md`.
- **The docs site's configurator**, https://docs.zerog.one/manual/build/hydra/printed_files, which zips files from
  https://github.com/ZeroGDesign/docs/tree/gh-pages/docs/assets/stl/hydra (commit `dc8f6b2`, 2024-06-29).
  The owner's download of 2026-12-03 held ten files. Nine are identical to Hydra repository files and are stored
  under the repository's names (`Hydra_Left_Arm.stl` is `STLs/Arms/Left_Arm.stl`, `ChainEnd.stl` is
  `STLs/Misc/Chain_End.stl`, and so on). The tenth, `a_MGN9C_12x5.stl`, exists only on the docs site and is kept
  in `Mini_Tanks/` under its own name.

Git blob hashes were compared on 2026-12-02 and 2026-12-03.

## The Mini Tank file

`a_MGN9C_12x5.stl` is not the same file as the Hydra repository's `STLs/Mini_Tanks/Mini_Tank_12x5_9C.stl`.
Measured from the meshes on 2026-12-03:

| File | Footprint | Height | Volume |
|---|---|---|---|
| `a_MGN9C_12x5.stl` (docs site, here) | 43.0 x 60.8 mm | 12.38 mm | 8.04 cm3 |
| `Mini_Tank_12x5_9C.stl` (Hydra repository, not copied) | 28.9 x 20.0 mm | 12.40 mm | 2.61 cm3 |

The docs-site STL contains three disconnected meshes, each 20.0 × 28.9 × 12.38 mm (checked 2026-12-29).
Print one copy of the file for all three tanks. Other differences from the single tank have not been checked.
The repository also has ten other Mini Tank sizes (`11-7x3` to `12x4-5`).

## Not copied here

- `STLs/Mini_Tanks/` in the Hydra repository: the eleven single Mini Tanks.
- `STLs/Misc/Wago_221_Fabreeko_Heater.stl`.
- `CAD/`: `Hydra_5Plus.zip` and `Hydra_5pro.zip` (about 25 MB each), `Hydra 370 Bed Drawing.pdf` and
  `Hydra 255 Bed Drawing.pdf`.

The bill of materials and build pages start at https://docs.zerog.one/manual/build/hydra/introduction.

## Printing

`hydra.3mf` is a Bambu Studio project made by the owner on 2026-12-03. It holds the three arms and three stepper
mounts on three plates, set up for the Bambu Lab P1S with a 0.4 mm nozzle: process preset `Voron` (0.2 mm layers,
0.4 mm lines, 4 walls, 40% infill) and filament `ABS (Overture) @Gru`. These are read from the project file;
whether the plates have been printed is not recorded.

ZeroG's own print settings are at https://docs.zerog.one/standard/print/settings (not read yet).

## Thrust bearing spacer

`thrust-bearing-spacer/` holds a spacer for the thrust bearing that goes between each Z motor and its lead screw
coupler, made on 2026-12-06 to the owner's sizes. Three are needed. The first version, 8 mm thick, was printed that
day and the owner asked for 0.5 mm more, then for 8.6 mm. The 8.6 mm file here was printed in ABS and the owner
reported on 2026-12-07 that it fits.

| File | Contents |
|---|---|
| `Thrust_Bearing_Spacer_x3.stl` | One spacer: 22 mm across, 10.6 mm tall, 3.1 cm3 |
| `spacer.py` | Makes it (numpy, manifold3d; pillow for the picture): `python3 spacer.py <out.stl> [section.png]` |
| `section.png` | Section through the axis |

The spacer is a disc 22.0 mm across and 8.6 mm thick with a collar 2 mm tall on top. The disc drops into the
22.3 mm well of the stepper mount and stands on the motor's boss; the bearing's bore sits over the collar and its
lower washer rests on the disc. The motor shaft passes through the middle and turns free in it.

| | Asked for | In the file | Goes with |
|---|---|---|---|
| Disc | 22 mm | 22.0 mm | The mount's well, 22.3 mm in ZeroG's file |
| Collar | 8 mm | 7.8 mm | A bearing bore of 8.0 mm, to slide on |
| Hole | 5 mm | 5.4 mm | A 5.0 mm motor shaft, to turn without touching |

The bed edge has a 0.4 mm bevel and the other outside edges 0.3 mm. The corner between the collar and the disc is
left square so the washer sits flat.

Not checked:

- **The bearing.** Its size was not given. An 8 mm bore is taken from the collar size.
- **The stack height.** The mount plate is 7.05 mm thick, so with a 2 mm motor boss the disc stands about 3.6 mm
  above the plate. Shaft length left for the coupler was not measured.
- **Print settings.** Print with the disc on the bed and the collar up, no support, solid (it carries the bed's
  weight beside a warm motor: ABS or ASA, not PLA). 8.6 and 10.6 mm are whole numbers of
  0.2 mm layers with a 0.2 mm first layer.

## Licence

`thrust-bearing-spacer/` is not made from any ZeroG file and is under this repository's GPL-3.0.
Everything else in this folder is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/), not under the GPL-3.0 that covers the rest
of this repository. The design is by ZeroG (https://github.com/ZeroGDesign); the full licence text is in
`LICENSE`. Any changed version kept here must stay under CC BY-NC-SA 4.0, credit ZeroG, and say what was
changed.
