# AWD front motor mounts

The front-only all-wheel-drive mod for the ZeroG rebuild: a bottom and a top motor mount for each front corner.
The mod is by stanciuandrei_ and lives in a fork of ZeroG's UserMods repository:
https://github.com/Stanciu-Andrei/UserMods/tree/main/Mercury_One/stanciuandrei_/AWD_Mod/AWD_MotorMounts_Front
The author marks it as still in testing. What has been printed is under "The two recut sets".

ZeroG's own UserMods repository (https://github.com/ZeroGDesign/UserMods, GPL-3.0) does not contain the mod yet:
the author's pull request for it, https://github.com/ZeroGDesign/UserMods/pull/27, was still open on 2026-12-02.
Until it merges, the fork above is the only source.

## What is here

| Folder | Contents |
|---|---|
| `stock-mounts/` | The mod's four `*_8.5mmPulley.stl` mounts, unchanged. This build prints one of the recut sets instead |
| `AWD_x_endstop_block_PLUS.stl` | The mod's X endstop block, unchanged |
| `README_stanciuandrei.md` | The mod's README: bill of materials, belt paths, sample Klipper config |
| `IMAGES/`, `STEP/` | The mod's pictures, and STEP and Fusion 360 files for the four mounts |
| `shoulder-screw-mounts/` | All four mounts recut for this build, for the mod's 5 mm shoulder screws (below) |
| `m3-screw-mounts/` | The same recut for plain M3 screws and sleeves in place of the shoulder screws (below) |
| `recut.py` | Makes either recut set from the files in `stock-mounts/` |

The stock parts are in `stock-mounts/`; this build prints one of the two recut sets below. An older version of the four mounts is on Printables (model 1016322, dated
2024-09-23, against 2024-11-02 for the STLs here): its tops are 4 mm shorter and its bottoms about a third lighter,
so do not mix the two. The bill of materials calls for 8.5 mm GT2 20-tooth pulleys. The right top is 10 mm taller
than the left by design, and every mount loads with a flat face of about 1480 mm2 on the bed.

Points from the mod's README that affect the build: the X-joint bearing stacks and pulleys must be flipped
upside down, the X and Y motors swap and reverse because of the new belt path, and the two front motors are
configured as `stepper_x1` and `stepper_y1`.

Both bottoms have a pocket on the motor axis, 13.2 mm across and about 4.5 mm deep (12.5 to 17 mm above the bed as
loaded, over a 5.8 mm bore), which seats a 695 bearing (5 x 13 x 4 mm) to support the free end of the motor shaft.
It is optional: the front-only parts list does not mention it, and the full-AWD variant's README lists it as
"double shear", needing four 695-2RS bearings and motors with shafts at least 35 mm long. With shorter shafts the
pocket stays empty. (Measured from the STLs 2026-12-02; the bottoms are the same files in both variants.)

## Bottom mounts 0.3 mm shorter

Both recut sets below have 0.3 mm taken off the bottom of each bottom mount.

The front mounts and ZeroG's rear towers stand on the same top face of the frame (owner, 2026-12-07) and the
belts run from one to the other, so the posts the idler bearings stand on should be at one height. Measured
from the files, above the face each part stands on:

| Posts | Lower belt | Upper belt |
|---|---|---|
| ZeroG's rear towers (the Nebula bottoms in `../nebula/`) | 19.25 mm | 29.25 mm |
| The same at 0.2 mm layers, where the part layer above 19.2 and 29.2 is not printed | 19.2 mm | 29.2 mm |
| This mod's bottom mounts, stock | 19.5 mm | 29.5 mm |
| With 0.3 mm off the bottom | 19.2 mm | 29.2 mm |

The second row is how a slicer treats a face that falls between layers; no printed tower was measured. The
first cut made on 2026-12-07 was 0.5 mm, the owner's estimate by eye, and was replaced by this one.

What was changed from stanciuandrei_'s parts: the bottom face, the one that prints on the bed and has the four
shoulder screw head pockets, is 0.3 mm nearer everything above it. The bevel round that face and the flare at
the mouth of each hole are kept as they were: the 0.3 mm is taken out as a slab from 1.2 to 1.5 mm above the
bed, where the part has one unchanging section, and the rest is moved down. Checked against the stock files
with this step alone applied: below the slab the two are identical, and above it the result equals the stock
part moved down 0.3 mm.

What that step changes, measured from the bottom face: the head pockets are 7.7 mm deep (stock 8.0), the side
hole for the M3 heat-set insert is centred 4.7 mm up (stock 5.0), and everything else sits 0.3 mm lower. The
distance from the floor of the head pockets to the top of the mount is unchanged by it.

## The two recut sets

`shoulder-screw-mounts/` and `m3-screw-mounts/` each hold all four mounts recut for this build on 2026-12-07.
Print one set or the other.

What has been printed, added 2026-12-28 from the working notes: the owner printed both bottom mounts on
2026-12-08 from files that still had the fifth-axis boss standing 0.8 mm proud, and scrapped them. The files
were corrected that day to what is described below. The owner's print project of 2026-12-09
(`../electronics-enclosure/electronics-enclosure.3mf`) has the four shoulder-screw mounts on its plates. A good
print of either set is not recorded.

- **`shoulder-screw-mounts/`** keeps the mod's screws: 5 mm shoulder, 40 mm long, M3 thread. No catalogue
  stocks that size (the owner had first bought M4-thread ones, which cannot go into the motors), but it can be
  ordered configured: the owner's pick on 2026-12-07 is a MISUMI stripper bolt, shoulder to e9, 6 mm of thread,
  class 10.9.
- **`m3-screw-mounts/`** needs no shoulder screws: a plain M3 x 45 socket head cap screw does the job, and two
  sleeves on it carry the bearings.

| File, with `_ShoulderScrew.stl` or `_M3Screw.stl` on the end | Made from |
|---|---|
| `AWD_Front_Bottom_Left_8.5mmPulley_0.3mmShorter` | `stock-mounts/AWD_Front_Bottom_Left_8.5mmPulley.stl` |
| `AWD_Front_Bottom_Right_8.5mmPulley_0.3mmShorter` | `stock-mounts/AWD_Front_Bottom_Right_8.5mmPulley.stl` |
| `AWD_Front_Top_Left_8.5mmPulley` | `stock-mounts/AWD_Front_Top_Left_8.5mmPulley.stl` |
| `AWD_Front_Top_Right_8.5mmPulley` | `stock-mounts/AWD_Front_Top_Right_8.5mmPulley.stl` |

Each folder also has `sections.png`, cuts through the screw axes of three of its parts. `recut.py`, beside this
file, makes every one of them (numpy, manifold3d).

**How the stock mod is put together**, worked out from the four files: each mount has four holes on the motor's
31 mm screw square. The motor sits on the top mount (the face that prints on the bed), and a shoulder screw on
each axis comes up from a pocket under the bottom mount, through both mounts, into the motor. On one axis the
two mounts meet (a pillar on the bottom mount, 40.5 mm tall in the stock file). On the other three there is an
11.0 mm gap between a post of the bottom mount and the top mount, where two F695 bearings and three 1 mm shims
ride on the shoulder. On the right side the top mount carries 10 mm posts and the bottom mount's posts are 10 mm
shorter, which puts that side's bearings 10 mm lower. From pocket floor to motor face is 41.5 mm. A fifth axis
on each side has no screw, only a 5 x 30 mm pin. The mod's bill of materials lists an "8.5mm gt2 20 tooth pulley"
for it and says nothing about trimming one. In `IMAGES/BOM.jpg` that part is a toothed idler with a bearing
in its bore, and the stock bosses' 7 mm rings, 8.5 mm apart, are inner-race contacts for it. The pillar's surface is 8.15 mm from that axis, so a flange more than
16.3 mm across hits it; the owner's toothed idlers did, so the owner filed their flanges down to 15.5 mm, which
clears the pillar by about 0.4 mm. The bosses on that axis are cut flush on both parts, as on the screw axes.

**What both sets change from stanciuandrei_'s parts**, besides the 0.3 mm off the bottom face:

- The pillar of each bottom mount is 0.2 mm shorter, which takes the bearing gap on the three screw axes from
  11.0 to 10.8 mm. The owner's stack for it, 2 F695 and 3 shims sold as 1 mm, measures 10.75 mm.
- On the fifth axis the boss on each part (a 7 mm ring 0.2 mm tall on a 10 mm boss, 1.25 mm proud of the
  faces the other stacks bear on) is cut flush with those faces. Its gap is then 10.8 mm like the others, for
  the same stack of 2 F695 and 3 shims.

**What the shoulder screw set changes besides:** the head pockets, still 8.4 mm across, have their floor
7.6 mm above the bottom face, which is a print layer (0.3 mm off the bottom alone would leave it at 7.7). The
bores are the stock 5.4 and 5.6 mm; where a bore leaves the pocket floor it opens to 6.2 mm (stock about 6.3).
Pocket floor to motor face is 41.4 mm, so a 40 mm shoulder ends 1.4 mm inside the top mount and 6 mm of thread
goes 4.6 mm into the motor.

**What the M3 set changes besides:**

- The 5.4 and 5.6 mm bores are filled and drilled 3.4 mm for M3.
- In the bottom mounts the head pockets, still 8.4 mm across, are 8.8 mm deep. Pocket floor to motor face is
  40.2 mm, so an M3 x 45 screw over a 0.5 mm washer goes 4.3 mm into the motor.
- Where bearings sit against a part on a screw axis (three axes on each of the four parts) the M3 hole ends in a
  seat 5.2 mm across and 0.8 mm deep. Two sleeves 3 x 5 x 6 mm go on the screw and carry the bearings and shims:
  12 mm of sleeve in a 10.8 mm gap with 0.8 mm of seat at each end, which leaves the pair 0.4 mm of end float.
  The sleeves carry no clamp load.

Heights in both sets, each from the bed its part prints on, all whole numbers of 0.2 mm layers:

| | Left | Right |
|---|---|---|
| Bottom mount, bearing posts | 29.2 mm | 19.2 mm |
| Bottom mount, pillar top | 40.0 mm | 40.0 mm |
| Bottom mount, fifth-axis face | 29.2 mm | 19.2 mm |
| Top mount, bearing faces and fifth-axis face | 9.0 mm | 19.0 mm |

Checked, the tops against the stock files and the bottoms against the stock files with only the 0.3 mm taken
off: each of the eight is one closed solid. Material was removed
from the pillar tops (10.7 mm3 each) and the fifth-axis bosses. In the shoulder screw set
3.1 mm3 was added at each pocket floor and nothing else changed. In the M3 set material was added only inside
the old bores, and each pocket lost 33.2 mm3 in being deepened, which shows no other opening was cut into.

**The bearing gaps, and ZeroG's own towers for comparison** (measured 2026-12-07):

| Where | Stock gap | Gap in both sets | What goes in it |
|---|---|---|---|
| This mod, the three screw axes of each side | 11.00 mm | 10.80 mm | 2 F695 + 3 shims: 11.0 mm at nominal sizes, 10.75 mm as measured by the owner |
| This mod, the fifth axis (a 5 mm pin, no screw) | 8.50 mm between two raised 7 mm rings, each 0.2 mm tall | 10.80 mm between flat faces | Stock: the 8.5 mm toothed idler alone. Here: the same stack as the screw axes |
| ZeroG's rear towers (Nebula bottoms here, stock tops from the MercuryOne repository, commit `554a5e7`) | 11.20 mm, and 21.20 mm where the other belt's idler sits | | idlers on 5 mm pins |

In ZeroG's towers the idlers ride on pins and the motor's screws pass through three pillars of their own, so
the bearings are never part of the clamp and the gap has 0.2 mm to spare. This mod does the same on its fifth
axis, where the stock gap equals the idler's 8.5 mm. On its screw axes the gap equals the nominal stack
exactly: with one pillar only, the three bearing stacks are what the top mount and motor are pulled down onto.
With the owner's stack 0.25 mm short of the stock gap, tightening those three screws would pull the top mount
down by that much at three corners, which is why the pillar is shortened here. The owner has shims of 1 mm and
0.5 mm only.

**Hardware.** Both sets: 16 F695 and 24 shims of 1 mm (eight stacks of two bearings and three shims), and two
5 x 30 mm pins for the fifth axes.

- Shoulder screw set: 8 shoulder screws as above. If their heads are under about 7 mm across, 8 more shims
  with a 5 mm bore, one under each head (see below).
- M3 set: 8 M3 x 45 socket head cap screws, 8 flat M3 washers (7 mm across, 0.5 mm thick), 12 sleeves 3 mm
  inside, 5 mm outside, 6 mm long.

Not checked:

- **The shoulder screws' heads.** The pocket is 8.4 mm across and 7.6 mm deep, and the bore's mouth is 6.2 mm.
  The owner read 6.5 from MISUMI's page for the head without saying which dimension it was. A head 6.5 mm
  across would have 0.15 mm of plastic to sit on each side, so it needs a shim under it: 5 mm bore, between
  about 7 and 8.3 mm outside. A 0.5 mm shim there leaves 4.1 mm of thread in the motor.
- **The motors' hole depth.** Taken as 5 mm on the owner's word. The shoulder screw set puts 4.6 mm of thread
  in the motor (4.1 mm with a 0.5 mm shim under the head), the M3 set 4.3 mm. If the holes are shallower, add
  a shim or washer under the head.
- **The rear towers as printed.** That their posts come out at 19.2 and 29.2 mm is taken from how slicers treat
  a part layer, not from a print.
- **The 0.5 mm shims.** Not measured. The 1 mm ones come out near 0.92 mm each, if the bearings are 4.0 mm.
- **The sleeves** (M3 set). None were measured. Bronze bushings are often made a few hundredths over size
  outside for pressing into a housing; the outside has to slide into the bearings' 5 mm bore and the M5 shims.
- **Screw length** (M3 set). `SCREW_L` in the script sets the pocket depth. For M3 x 50 the pocket floor would
  be 5 mm nearer the bottom face; the script refuses that as written (the floor would be below the stock one).
- **Printing.** Same orientation as the stock parts. The pocket floor is a bridge with a hole in it, as the
  stock one is.

Rebuild with `python3 recut.py shoulder bottom stock-mounts/AWD_Front_Bottom_Left_8.5mmPulley.stl <out.stl>`,
or `m3` for the other set, and `top-left` / `top-right` with a stock top mount.

## Belt length

Worked out on 2026-12-07 from the pulley and idler positions in ZeroG's Hydra 5 Plus assembly
(`CAD/Hydra_5Plus.zip`) and the positions these mounts are drawn at, which are in that assembly's coordinates.
Nothing was measured on the machine. Lengths are along the belt's pitch line, as if each belt were joined into
a loop at the carriage; the two belts are mirror images and come out the same.

| | Loop, each belt |
|---|---|
| Stock, with ZeroG's front tensioners | 2215 mm |
| With these front mounts | 2372 mm |

The stock path was checked against the belts drawn in ZeroG's assembly: same pulleys and idlers, same wrap on
each. The path through these mounts is read from `IMAGES/BottomBeltPath.png` and `TopBeltPath.png`: in
from the outer side, round the outer front stack, the inner front stack, the motor pulley (164 degrees of
wrap), the inner rear stack and the toothed idler, then up the inner line to the XY joint. Every millimetre a
front mount or tensioner slides changes its belt by 2 mm. How much belt the owner's carriage (Chariot) takes at
each end was not checked.

## Licence

Everything in this folder is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/), not under the GPL-3.0 that covers the rest
of this repository: the mod derives from the ZeroG Mercury One.1 design (https://github.com/ZeroGDesign/MercuryOne),
which is CC BY-NC-SA 4.0, and inherits it. (The UserMods repository the mod sits in carries a GPL-3.0 licence file;
the stricter CC terms are the ones followed here.) Any changed version kept here must stay under CC BY-NC-SA 4.0,
credit ZeroG and stanciuandrei_, and say what was changed.
