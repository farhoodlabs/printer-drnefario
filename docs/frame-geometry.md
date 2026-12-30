# Frame geometry

What is known about drnefario's frame and the room in it, for anyone drawing a part that bolts to it or working
out travel. Collected on 2026-12-28 from the part READMEs and the working notes of 2026-12-02 to 2026-12-18.

**Almost all of it is read from CAD files, not measured on the machine.** The exceptions are marked "the owner
measured". The sources:

- ZeroG's Hydra assembly for the Ender 5 Plus size: `CAD/Hydra_5Plus.zip` in
  [ZeroGDesign/Hydra](https://github.com/ZeroGDesign/Hydra) (STEP, 132 MB, "Hydra 370 Assembly": frame, skirt,
  DIN rails, bed). It is not in this repository.
- ZeroG's Nebula frame drawing: `CAD/Nebula_370-Frame_Drawing.pdf` in
  [ZeroGDesign/Nebula](https://github.com/ZeroGDesign/Nebula), commit `56f493a`, Rev B, marked "Beta Release".
- The STLs in `parts/`, measured as meshes.
- Voron's Chariot and DownDraft CAD, for the toolhead.

The readers used on the STEP files were throwaway scripts and are gone. One that gives a bounding box for every
part of a STEP assembly follows PRODUCT_DEFINITION to SHAPE_DEFINITION_REPRESENTATION, places each part with
NEXT_ASSEMBLY_USAGE_OCCURRENCE and CONTEXT_DEPENDENT_SHAPE_REPRESENTATION (the ITEM_DEFINED_TRANSFORMATION's first
item is the child in ZeroG's file), and takes the vertices from VERTEX_POINT.

Directions: front is the side with the two corner Z motors, rear the side with the centre upright and the third
Z motor. Left and right are as seen from the front. In ZeroG's CAD +Y is the rear.

## Where the owner's frame is not ZeroG's CAD

| | ZeroG's Hydra CAD | The owner's machine |
|---|---|---|
| Top side extrusions | Notched 2040 | Both 600 mm 2020s installed as of 2026-12-29, replacing the 554.04 mm pieces measured on 2026-12-04 |
| Bottom ring, sides | 2020 | 2040, with their bottom faces level with the front and rear 2020 (the owner, 2026-12-12) |
| X rail | On top of the X extrusion, with an EVA toolhead | On the front face, "mercury 1.1 style, 4 belts coming into the front mounted carriage" (the owner, 2026-12-04) |
| DIN rails | Three left to right, 7.5 mm deep | Two front to back (the owner, 2026-12-28), aluminium, 10.37 mm deep (the owner measured, 2026-12-05) |

The [SolidCraft layout](../cad/din-rails.png) provisionally places the rail centres at the thirds of
the 498 mm opening, 166 mm apart at X ±83 mm.

Do not take a profile, a rail position or a height from the CAD for this machine without checking it against
this table first.

## The frame in ZeroG's CAD

- Footprint 538 × 555 mm. Bottom ring of 2020. Clear opening inside it 498 × 515 mm.
- The stock deck panel is 3 mm thick, with its underside 3 mm above the top of the bottom extrusions.
- The Z motor mounts are in the two front corners (from 189 mm off centre, 84 mm back from the front face) and at
  the rear centre (from 70.5 mm forward of the rear face). Their tops are 48 mm above the extrusion. The Hydra
  arms sit over them and are stopped by them.
- The three DIN rails are 5 mm above the bottom panel.
- The bed moves only in Z. The plate's rear edge is 92 mm from the inner face of the rear extrusions, the print
  sheet's 96 mm. The sheet is about 369 mm deep.
- Panels to cut (3 mm is taken from the printed parts; ZeroG states no thickness):
  - deck, `5Plus_Hydra_TopPanel.dxf`: 511 × 528 mm, with three cut-outs for Hydra, at two corners of one edge
    and the middle of the opposite edge;
  - bottom, `SK_5Plus_BottomPanel.dxf`: 530.5 × 547.5 mm, 16 slots.

## The bottom ring with 2040 sides

The owner reused 2040 for the two bottom side extrusions. Their bottom faces are level with the front and rear
2020s, so the sides stand 20 mm taller and the bay under the deck is 20 mm higher.

- Above the front 2020 and above the rear 2020 there is a gap 20 mm high and about 458 mm long between the
  2040s. `parts/bottom-ring-filler/` fills each with two printed bars (2 × 218.5 + 20.5 mm at the rear; the
  front pieces are 228.75 mm).
- The left and right Hydra motor mounts sit on the front ends of the front bars. **The owner measured** on the
  build that each mount reaches 40 mm out from the 2040, with its now unused screw at 20 mm. ZeroG's file gives
  60 and 40 mm from the side extrusion's inner face; the bars follow the owner.
- At the rear a vertical 2020 stands on the rear 2020 in the middle of the gap, and the rear Z motor is on it.
  ZeroG's rear mount straddles it with a U cut-out 20.5 mm wide (x −10.2 to 10.3) and sits on the rear
  extrusion out to −39.8 and +57.5 mm, with screws at ±30 mm.
- The mounts' screws into the bars become M5 x 30.
- Anything that sits on the front or rear of the bottom ring now sits on a bar. Anything that hangs below the
  ring is unchanged. A part drawn for a 2020 ring that fastens to a side uses the 2040's lower slot.

### Rear filler fit

Both rear fillers were installed by 2026-12-29 and remain short. The Dec 15 print was about
0.75 mm short at the M3 end. Measure each installed gap before choosing an adjustment.
Keep the [nominal 218.5 mm model](../parts/bottom-ring-filler/#lying-down-the-rear-file) unchanged.

| Rear filler | M3-end gap (mm) | Adjustment | Gap after adjustment (mm) | Screw alignment |
|---|---:|---|---:|---|
| Left | — | Pending | — | — |
| Right | — | Pending | — | — |

## Under the frame: skirt, panel and DIN brackets

Measured on 2026-12-12 from ZeroG's skirt STLs. Heights are below the M5 holes of a DIN drop bracket, for a
2020 bottom ring.

| | mm below the M5 holes |
|---|---|
| Bottom of the extrusion | 10 |
| Skirt's top wall, lower face | 14 |
| Skirt's bottom wall, top face | 64 |
| Bottom panel, top face | 67 |
| Skirt lip, bottom | 70 |
| ZeroG's drop brackets: rail floor, and bottom edge | 62, and 65 |

- The skirt is a tray hanging under the extrusion, open to the bay. A bracket's bottom edge is 2 mm off the
  panel and the rail 5 mm off it.
- The skirt sections' outer faces are vented, about 5700 mm² of openings in each long section. The centre
  pieces are not.
- With the owner's 10.37 mm rail in the recut brackets, the rail's floor is where ZeroG's was, so the face the
  DIN mounts clip onto is 3.0 mm nearer the frame.
- Air through the bay is light and runs front to back (the owner, 2026-12-21).

## The top side extrusions and the rear motor towers

The owner confirmed both 600 mm side extrusions installed on 2026-12-29. The tower positions and
fasteners below follow the 2026-12-04 plan.

- The two top side extrusions, 2020 and 554.04 mm long, are replaced by 600 mm ones. That is 45.96 mm more, all
  of it at the rear. The towers and motors stay where they are, so the belts keep their length; the new length
  puts extrusion under the part of each tower that hung off the back.
- Each tower bolts down as before: one M5 into the side extrusion's top slot, one into the rear cross
  extrusion's. The Nebula bottom's tail has an M3 hole that lands on the new length.
- The owner has a spare cross brace for the two new ends.
- About 5 to 8 mm of extrusion is left behind each tower (5 from ZeroG's CAD on a 555 mm piece, 8 by the
  owner's figure). The two ends become the rearmost points of the machine. Rail end stops are needed at the
  rear of both Y rails.
- The bottom ring, skirt and panels stay at stock length. The owner confirmed the bottom panel installed on 2026-12-29.

Nebula's own frame, from its drawing, for comparison: 2 × 2040 × 600 mm bottom Y, 2 × 2020 × 600 mm Y at gantry
level (5 mm through holes 10 mm from each end and 55 mm from one end), 3 × 2020 × 498 mm bottom X, 2 × 2020 ×
498 mm "Hydra X", 4 × 2020 × 800 mm and 4 × 2040 × 510 mm uprights, 1 × 2020 × 510 mm Hydra upright, 2 × 2020 ×
538 mm and 2 × 2020 × 560 mm. The rebuild takes only the 600 mm gantry-level pieces from it.

## Motor mounts on the top face

The front AWD mounts and the rear towers stand on the same top face (the owner, 2026-12-07), and each belt runs
from one to the other.

| Posts the idlers stand on | Lower belt | Upper belt |
|---|---|---|
| ZeroG's rear towers (Nebula bottoms) | 19.25 mm | 29.25 mm |
| The AWD front mounts, stock | 19.5 mm | 29.5 mm |
| The AWD front mounts as recut, and the towers as a slicer prints them at 0.2 mm layers | 19.2 mm | 29.2 mm |

- Belt loop, each belt, along the pitch line, from the pulley and idler positions in ZeroG's assembly: 2215 mm
  with ZeroG's front tensioners, 2372 mm with the AWD front mounts. Every millimetre a front mount slides
  changes its belt by 2 mm. How much belt the Chariot takes at each end was not checked.
- The donors' belts were 6 mm GT2 on 20-tooth pulleys, with MGN12H rails (ZeroG's manual).
- On thebrain the left rear motor drove the lower belt and the right rear motor the upper one
  ([`thebrain.md`](thebrain.md)). The AWD mod changes the belt path, so that does not carry over as it is.

## How far the nozzle reaches in Y

Worked out on 2026-12-04 and 2026-12-07 from the three CAD sources. Nothing was measured on the machine.

- Stock, the Y carriages travel 404.6 mm between hard stops. The X extrusion's front face is 6.0 mm in front of
  the Y carriage's centre.
- With the X rail on the front face of the X extrusion, Chariot and DownDraft put the nozzle 41.0 mm in front
  of that face: 13.0 mm of rail and carriage, 5.6 mm of carriage mount, 22.4 mm to the nozzle's axis. The two
  were mated by matching DownDraft's mounting screws to Chariot's inserts.
- With the rear towers in their stock position the nozzle then reaches the rear edge of the print sheet with
  about 4 mm to spare. The end of the rail is what stops it.
- The inside-frame towers that were tried and dropped would have cost 15 mm at the rear and left the nozzle
  about 11 mm short of the sheet's rear edge (see `parts/nebula/README.md`).
- The toolhead's body counts as well as its nozzle: DownDraft's dual-5015 front mount reaches 42.6 mm in front
  of the nozzle, and the toolhead is 68 mm wide. The owner's figure for the old toolhead's nozzle was "over
  40 mm" in front of its rail.

## The Z motor mounts

Measured on 2026-12-05 from ZeroG's `Left_Stepper_Mount.stl` and `Rear_Stepper_Mount.stl`.

- The plate the motor hangs under is 7.05 mm thick, with a 22.3 mm hole on the shaft's axis.
- The motor screws are M3 on 31 mm centres, with head pockets 7.3 mm across and 3 mm deep from the top.
- With a motor boss 2 mm tall, a well about 5.05 mm deep is left above the boss. A thrust bearing sits in it,
  on the spacer in `parts/hydra/thrust-bearing-spacer/`, and a coupler has to be under 22 mm across to reach it.

## What Hydra asks for

From ZeroG's bill of materials for the Ender 5 Plus size, read 2026-12-02:

- 3 × MGN12C or MGN12H, 500 mm, for Z; 3 × MGN9C, 100 mm; 1 × 2020, 510 mm
- 3 × TR8 lead screw, 450 or 470 mm, each with the round four-hole nut; 3 × NEMA 17; 3 × 5 to 8 mm shaft
  coupling; 3 × Oldham coupling, optional
- The lead of the screw differs between sources (a reseller's kit names a Tr8x4 part): check the screws in hand
  before setting `rotation_distance`.
- The owner asked about 450 mm Z rails in place of 500 mm: at most 50 mm of Z is lost, with the rails mounted
  toward the top. Whether three spare 450 mm MGN12 rails are on hand was not confirmed.
- The bill of materials does not give the Z travel or say what limits it. The arm assembly pages were not read.

## Not measured, and needed sooner or later

- Where the X extrusion sits against the Y carriages on the owner's gantry.
- Whether Chariot fits the owner's X rail and belt spacing, and DownDraft on Chariot's front plate.
- How the 600 mm pieces join the rear uprights, which stand 46 mm in from their ends.
- The bed plate: which one it is, its size and thickness, and where its three points are.
- Z travel as built, and the real travel of X and Y. The extra switches are meant to measure the last two.
- The room above the DIN rail now that the mounts sit 3 mm higher.
