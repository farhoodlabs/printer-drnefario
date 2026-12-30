# Electronics enclosure

ZeroG's electronics enclosure for the ZeroG rebuild: a printed skirt that turns the space under the frame into an
electronics bay, with DIN-rail mounts for the boards and power supplies.
The original ZeroG files are unchanged. On 2026-12-29 the owner confirmed the **skirt is installed**
and the **DIN rail drop brackets are printed and ready**.

## Where it comes from

The owner built the set on 2026-12-03 with the configurator at
https://docs.zerog.one/manual/build/electronics_enclosure/printed_files, which zips the chosen files in the browser.
Every file is byte-for-byte the one in ZeroG's docs repository,
https://github.com/ZeroGDesign/docs/tree/gh-pages/docs/assets/stl/electronics_enclosure, at commit `dc8f6b2`
(2024-06-29; that folder last changed in `f3c8bab`, 2024-04-13), with the same names and layout
(git blob hashes compared 2026-12-03).

## What is here

This folder holds the configurator's output as downloaded, plus the docs repository's `LICENSE.md`: the DIN
mounts, clips and cable ties at the top, and the skirt sections in `skirt/`.
The owner ran the configurator twice; the second run differed only in choosing the unswitched IEC inlet, so its one
new file was added to the first run's set.
A `_xN` in a name is the number to print; `_1` and `_2` are two copies of the same file.

| Files | What they are |
|---|---|
| `DIN-RSP500-M4TR_1.stl`, `_2.stl` | DIN mounts for a Mean Well RSP-500 |
| `DIN-RS-25-5-Left.stl`, `DIN-RS-25-5-Rig_heatset.stl` | DIN mounts for a Mean Well RS-25-5 (5 V supply) |
| `DIN-Octopus-M3_heatset_1.stl`, `_2.stl` | DIN mounts for a BTT Octopus |
| `DIN-Pi-M2_5_1.stl`, `_2.stl` | DIN mounts for a Raspberry Pi |
| `DIN-5PL-Mosfet-M3_heatset.stl` | DIN mount named for the Ender 5 Plus MOSFET |
| `DIN-DropBracket_x4.stl` | DIN rail drop brackets |
| `Clip_Base_x4.stl`, `Clip_Top_x4.stl`, `2020_Cable_Tie_x3.stl` | Clips and cable-tie anchors |
| `skirt/5plus/SK-438-*.stl`, `SK-455-*.stl` | Skirt sections for the Ender 5 Plus frame. Two versions of the inlet section are kept: `SK-438-Left-IEC-SW.stl` for a switched IEC inlet and `SK-438-Left-IEC.stl` for an unswitched one. Print one of them |
| `skirt/SK_FT_38mm_x3.stl`, `SK_FT_38mm_PowerSW.stl` | 38 mm feet, one with a power-switch opening |
| `skirt/SK_Center_Logo_x4.stl`, `SK_CenterLogo_Inlay_x4.stl` | Skirt centre pieces and their logo inlays |
| `skirt/5plus/5Plus_Hydra_TopPanel.dxf`, `SK_5Plus_BottomPanel.dxf` | Panel outlines to cut, not print |
| `skirt/5plus/Electronics_Bay.pdf` | ZeroG's drawing of the bay |

The descriptions are read from the file names; the parts have not been opened and checked.

Also in this folder, and described further down or in their own READMEs: the recut drop brackets, the 40 mm fan
mounts, the cable passthrough, the two shelved panel designs, and

- `din-relay-holder/`: clip-on DIN holders made for this build's relays, the UTOC, the 24 to 5 V converter, the
  Pi and the bed's SSR. It has its own README.
- `electronics-enclosure.3mf`: the owner's Bambu Studio project for the build's printed parts, saved 2026-12-09
  (Bambu Studio 2.9.2). Read from the file, not opened in the slicer: 78 objects on 10 plates for the P1S with a
  0.4 mm nozzle, process `Voron`, textured PEI plate, two filaments (`Generic ABS` shown as black and
  `Sparta 3D ABS Sparkle` shown as grey). Besides the enclosure parts it holds the AWD shoulder-screw mounts, the
  Nebula bottoms, both DownDraft fan mounts and its `Dragon_Mount.stl`, Chariot's main mount and front plate, the
  thrust bearing spacers, the Mini Tanks, four of the recut 5020 fan brackets, three two-colour centre pieces, the
  passthrough, and cable duct pieces (`Rail90/110/150`, `Cover90/110/150`) and a `foot-cat-port.stl` whose source
  is not recorded here. Which plates have been printed is not recorded.
- `ssd-din-mount/`: the owner's DIN bar for a 2.5 inch SSD and two side mounts made from it on 2026-12-20. It
  has its own README.

None of these three was in `farhoodliquor/printers`, where these notes were first written; they exist in this
repository only.

## Shared Pi and SSD mount

The [front and rear DIN brackets](pi-ssd-din/) put the M3-drilled Pi above its 2.5-inch SATA drive.
The original print failed at the Pi pads. The revised left rail pair has sloped pads and
its own SolidCraft study. It still needs a trial print at 0.20 mm layer height.

## Panel thickness

ZeroG does not state a thickness for the two DXF panels: not in the DXFs, not in `Electronics_Bay.pdf`, and not on
the enclosure pages of either documentation site (checked 2026-12-03). The printed parts point to 3 mm for both:

- **Bottom panel:** the skirt sections have a lip that stands 3.0 mm below the face the panel screws to (measured
  on `SK-438-Right_x2.stl`), so a 3 mm sheet sits flush. It is held by M3x8 button-head screws into heat-set
  inserts in that face, which leaves 5 mm of thread with a 3 mm sheet.
- **Top (deck) panel:** the printed filler panels that go around it in ZeroG's newer release
  (`STLs/Plus/Hydra_Deck_Panel/`) are 6 mm thick with a step at 3.0 mm.

Fabreeko's cast acrylic panel set for the Mercury One is 3 mm for the sides, door and top; its listing includes a
bottom and a deck panel without giving their thickness. Material for these two panels is not stated anywhere read.

## Printed alternatives to the panels (shelved)

On 2026-12-03 the owner decided to order the cut panel rather than print a substitute. The two designs below were
drawn that day and are kept for reference; neither was printed.

## Printed bottom panel

`bottom-panel/` is a printed replacement for the cut sheet, drawn here on 2026-12-03 because a sheet was priced at
about $65. It has not been printed or fitted.

- The panel is 530.5 x 547.5 mm, too big for one bed, so it is cut on its two centre lines into four tiles of
  265.15 x 273.65 mm. Those fit the ZeroG's own 370 mm bed; the P1S would need nine.
- The outline, the corner cut-outs for the feet and the 16 screw slots are ZeroG's, taken from
  `SK_5Plus_BottomPanel.dxf`. The panel is symmetric, so there are two shapes: print two of
  `bottom_panel_tile_A.stl` and two of `bottom_panel_tile_B.stl` (its mirror image).
- Each tile is 3 mm thick with a flange 4 mm thick and 10 mm high along its two cut edges. Neighbouring tiles
  bolt together flange to flange with M3x12 screws and nuts, three per half seam, twelve in all. The flanges
  stop 24 mm from the outer edge to stay clear of the skirt.
- Print with the outside face on the bed and the flanges up; no supports. Each tile is 233 cm3.

**Do not print it as drawn.** ZeroG's assembly CAD (read after the tiles were drawn) puts the three DIN rails
5 mm above the bottom panel, so the 10 mm flanges on the inside face would hit them. The flanges need to move to
the outside face or drop below 4.5 mm (`flange_h` in `bottom_panel.scad`). The owner also has no printer that
takes a 265 x 274 mm tile until the ZeroG runs, so the design is parked.

Files: `bottom_panel.scad` (the design), `outline.scad` (ZeroG's outline and slots as OpenSCAD data, written by
`dxf_to_scad.py` from the DXF), and the two STLs, rendered with OpenSCAD 2021.01 using `-D 'tile="A"'` and
`-D 'tile="B"'`.

## Glass deck brackets

`glass-deck/` holds brackets that carry the Ender 5 Plus's original glass bed as the top (deck) panel, in place
of the cut sheet. Drawn here on 2026-12-03; not printed or fitted. It is an original design made to dimensions
read from ZeroG's CAD, with no ZeroG geometry in it.

| File | Print | What it is |
|---|---|---|
| `glass_deck_bracket_side.stl` | 4 | Bracket for the left and right frame extrusions (60.5 mm from extrusion to glass) |
| `glass_deck_bracket_end.stl` | 4 | Bracket for the front and rear extrusions (72.5 mm) |
| `glass_deck_tab.stl` | 8 | Arrowhead turn tab that swings over the glass edge |
| `glass_deck_bracket.scad` | | The design; every dimension is a parameter |

Each bracket bolts to the top slot of a bottom extrusion with two M5 screws and reaches inward to a 12 mm ledge
the glass rests on. A shoulder locates the glass edge, and the arrowhead tab, on an M3 heat-set insert, turns over
the glass to keep it down. The M5 holes are slots, so each bracket moves 3 mm either way toward or away from the
glass. `preview.png` shows one bracket on the extrusion with the glass and tab; `assembly.png`, `assembly_top.png` and
`assembly_corner.png` show all eight in the frame, drawn by `glass_deck_assembly.scad` with the frame as plain blocks.

The shape follows ZeroG's skirt: a plate 44 mm wide at the extrusion tapering to 30 mm at the glass, a raised
rail along each edge, and chevron cut-outs pointing at the glass (two on the side bracket, three on the end one).
Brackets print flat, underside on the bed, without supports: 91.5 x 44 x 12 mm (side) and 103.5 x 44 x 12 mm (end).
A first version, a plain 30 mm bar printed on its side, was replaced the same day.

Hardware: 16 M5x10 button-head screws with washers (the heads sit over slots) and M5 T-nuts, 8 M3 x 5 x 4
heat-set inserts, 8 M3x8 screws.

Strength, calculated and not tested, for ABS or ASA: the glass weighs about 1.4 kg, so 1.7 N per bracket with all
eight carrying it and 4.6 N if only three touch. At 5 N the arm root sees about 1.4 MPa and the tip moves about
0.2 mm; a 5 kg load on a single bracket gives about 14 MPa, still under what printed ABS takes. The screws see
about 40 N between them at 5 N of load.

**The glass size is assumed, not measured:** 377 mm across, 370 mm front to back, 4 mm thick, centred in the
frame. Measure the plate and set `glass_x`, `glass_y` and `glass_t` before printing. The underside of the glass
sits 4 mm above the extrusion top, 1 mm higher than the stock deck's.

Where the brackets go, chosen to miss the DIN drop brackets, the panel magnet clips and the three Z motor mounts
in the CAD (distances are to the bracket's centre):

| Bracket | Position |
|---|---|
| Side, front pair | on the left and right extrusions, 117.5 mm back from the frame's front face |
| Side, rear pair | on the left and right extrusions, 377.5 mm back from the frame's front face |
| End, front pair | on the front extrusion, 119 mm in from the frame's left and right faces |
| End, rear pair | on the rear extrusion, 89 mm in from the frame's left and right faces |

The tightest spots are the rear pair, 5.5 mm from a magnet clip, and the front side pair, 11.5 mm from the front
Z motor mounts. Between the rear magnet clips and the rear Z motor there is no room for a 44 mm bracket, which is
why the rear pair sits out toward the corners; its ledge runs 6.5 mm past the glass corner.

Frame figures used, from `CAD/Hydra_5Plus.zip` in the Hydra repository (STEP, 2024-06-15; front is the side with
the two corner Z motors, rear the side with the centre upright):

- Frame footprint 538 x 555 mm; bottom ring of 2020 extrusion; clear opening inside it 498 x 515 mm.
- Stock deck panel 3 mm thick, its underside 3 mm above the extrusion top.
- Z motor mounts occupy the two front corners (from 189 mm off centre, 84 mm back from the front face) and the
  rear centre (from 70.5 mm forward of the rear face); the assumed glass clears them by 8.5 mm and 22 mm.
- The Hydra arms sit over the front corners and rear centre and are stopped by the motor mounts, whose tops are
  48 mm above the extrusion; the brackets reach about 13 mm above it with the tab and its screw.

Left open by this design: the 60 to 72 mm strip between the glass and the frame is not covered, so the bay is
open to anything dropped around the edge of the bed.

## Two-colour centre logo

`skirt/SK_Center_Logo_multicolor.3mf` is a Bambu Studio project for printing a skirt centre piece with the ZeroG logo
in a second colour, flush with the face. It was made here on 2026-12-03 from the two upstream centre-piece files;
it is not a ZeroG file.

How the two upstream files relate (measured from the meshes):

- `SK_Center_Logo_x4.stl` is the centre piece with the logo cut 2.05 mm deep into the face that prints against
  the bed.
- `SK_CenterLogo_Inlay_x4.stl` is one mesh holding the same piece and a second solid that fills that recess.

What was done:

- The filling solid was separated from the inlay file and saved as `skirt/SK_Center_Logo_Inlay_plug.stl`, in the
  coordinates of `SK_Center_Logo_x4.stl` so the two line up when loaded together. It is a closed solid of 576
  triangles, 1422 mm3, 0 to 2.05 mm high. Nothing was reshaped: the plug's faces are the inlay file's own.
- The project holds one object with two parts: `SK_Center_Logo_x4.stl` (unchanged) on filament 1 and the plug on
  filament 2. It was assembled with Bambu Studio 2.9.2's command line.
- Its settings are copied from `../hydra/hydra.3mf`: P1S with a 0.4 mm nozzle, process `Voron`, textured
  PEI plate, and `ABS (Overture) @Gru` in both filament slots, shown as black and white. The colours and the
  flushing volumes (280 mm3 each way) are placeholders: choose the real filaments before printing.

Checked by slicing the project on the command line: 100 layers, filament 2 on layers 1 to 10 only (up to 2.0 mm),
one filament change per layer over those ten, 19.7 g of filament 1 and 3.3 g of filament 2 for one piece, about
1 h 10 min. The first layer's toolpaths show the logo outline in filament 2 and everything else in filament 1.
It has not been opened in the Bambu Studio window or printed. The project holds one piece; four are needed.

## Skirt centre piece as a cable passthrough

`skirt-center-passthrough/` holds a skirt centre piece turned into a cable passthrough with a 38.1 mm (1.5 in)
hole, made on 2026-12-05 from `skirt/SK_Center_Logo_x4.stl`. It replaces one of the four centre pieces.
It has not been printed.

| File | Contents |
|---|---|
| `SK_Center_Passthrough_38mm.stl` | The passthrough: 58.76 x 60 x 20 mm as the original, 32.2 cm3 (original 18.8 cm3) |
| `passthrough.py` | Makes it from the upstream file (numpy, shapely, manifold3d) |
| `preview.png` | Six views of the part |
| `sections.png` | Cuts through each screw axis, the centre line and across the hole; outside face at the bottom |

What was changed from ZeroG's piece:

- **Filled solid.** The original is a tray, a 3 mm face with a rim 3 to 4 mm thick and 20 mm deep, open to the inside of the bay.
  The tray and the logo recess are filled, so the piece is a 20 mm thick block. The outside shape is unchanged:
  outline, side ridges, the lip for the bottom panel and both end faces. There is no logo, and the
  "SK CENTER V0.0.5" lettering inside is gone.
- **The hole** is 38.1 mm across and 20 mm long, 3.06 mm nearer the frame end than the middle of the piece, which
  leaves the same margin at the frame end and at the two shoulders. Each end is 4 mm wider per side (46.1 mm at
  the faces). On the outside face, which prints on the bed, that is a 45 degree bevel rounded into the hole at a
  3 mm radius, so it needs no support. On the inside face it is a full 4 mm round.
- **The two frame screws** keep their holes and seats exactly as ZeroG made them. Each head now sits in a 10 mm
  pocket that opens into the top of the hole: the screw goes in through the hole. The hex key still comes up
  through the bottom end as before, through a 6.3 mm channel that crosses the hole in line with ZeroG's key holes.

Measured on the finished mesh: one closed solid; nothing was removed from the original but the disc of the face
and three slivers under 1.3 mm3 where the bevel passes the edge of the logo recess. Material left between the hole
and the outside: about 3.7 mm at each face and 7.6 to 7.9 mm through the middle.
With an M5 socket head (5 mm tall) the head stops 0.7 mm short of the hole's wall; a button head stops 3 mm short.

Rebuild from this folder with
`python3 skirt-center-passthrough/passthrough.py skirt/SK_Center_Logo_x4.stl <out.stl>`.

Not checked:

- **The screws.** `Electronics_Bay.pdf` lists eight M5x10 socket head screws, which matches two for each of the four
  centre pieces. That those are the centre-piece screws is inferred, not stated on the drawing.
- **Fit of the key.** The key path is the original's, but it has not been tried with a screw in the pocket.
- **What is behind the piece in the bay.** The original tray was empty space; the filled piece takes up the same
  20 mm. Whether a DIN rail or bracket sits in line with the hole has not been looked at.
- **Print settings.** Print with the outside face on the bed, as the original. The pockets and channels are
  round holes on their sides, 10 and 6.3 mm, bridged without support.

## Fan drop bracket for a 10 mm aluminium DIN rail

A drop bracket with a 50 mm fan opening was recut on 2026-12-05 to take the owner's aluminium DIN rail. It has not
been printed. Its folder is `din-drop-bracket-10mm-rail/`. In `farhoodliquor/printers` that folder was kept out of
the public repository for the reason below; it is in this one. The owner's print project
(`electronics-enclosure.3mf`) has four copies of this bracket on its plates.

| File | Contents |
|---|---|
| `DIN-DropBracket_x2_5020_FAN_v104_10mm_rail.stl` | The bracket with the new slot: 78 x 73 x 8.05 mm, 19.8 cm3 |
| `rail_slot.py` | Makes it from the original file (numpy, shapely, manifold3d) |
| `preview.png` | The new bracket seen from above |

**Where the original comes from is not recorded.** It is `Aluminium DIN-DropBracket_x2_5020_FAN v104.stl`
(1,120,684 bytes, git blob `2afdd40`), downloaded by the owner on 2026-12-04. It carries the ZeroG mark and
"V 1.04". No file of that name is in ZeroG's `ElectronicEnclosure`, `docs`, `MercuryOne` or `Nebula` repositories
(file lists searched on 2026-12-05). The original file is not in this folder (it was not found on the owner's
computer on 2026-12-28), so `rail_slot.py` cannot be run again without it. Its page and licence are still not
known.

### Why

The original's slot is 7.5 mm deep, the depth of a standard rail. The owner's rail measures 10.37 mm.

What the published figures say about rails (read on 2026-12-05):

| Rail | Width | Depth | Other figures |
|---|---|---|---|
| Steel, EN 60715 (AutomationDirect DN-R35S1) | 35.0 | 7.5 | 1.0 mm thick, 27.0 mm across the raised part |
| Steel, EN 60715, deep (DN-R35HS1) | 35.0 | 15.0 | 1.5 mm thick |
| Aluminium, Wago 210-196 | 35 | 8.2 | 1.6 mm thick, "similar to EN 60715" |
| Aluminium, AutomationDirect DN-R35SAL1 | 35.0 | 10.0 | 26.0 mm between the legs, 31.1 to 31.2 mm base, flanges 1.0 mm at the tip; legs about 1.5 mm |
| Aluminium, IDEC BNDN1000 | 34.8 | 10.49 | thickness not listed |

The standard has no 10 mm depth. Aluminium rails of about 10 mm are sold by several makers, each to its own
drawing, at 10.0 or 10.5 mm. AutomationDirect lists only DIN 50960 and RoHS for its one, not EN 60715.
The owner's 10.37 mm sits between the two and nearest IDEC's figure. Its maker is not known. Shown the table on
2026-12-05, the owner said the rail matches the aluminium figures closely; no other measurement was given.

The original slot would not take AutomationDirect's profile even at the right depth: its legs are 1.1 mm wide
and its base channel 31.0 mm.

### What was changed

Only the rail slot. The outline, the height, the fan opening, the screw holes, the logo, the lettering underneath
and the 3.0 mm of plastic under the rail are as on the original.

| | Original slot | New slot |
|---|---|---|
| Depth | 7.50 mm | 10.50 mm |
| Overall width | 35.2 mm | 35.5 mm |
| Base channel | 31.0 x 1.75 mm | 31.6 x 1.90 mm |
| Legs | 1.11 mm wide, 26.0 mm between inner faces | 1.90 mm wide, 25.7 mm between inner faces |
| Flange slots | 1.10 mm high | 2.20 mm high |

The depth is the fit that holds the rail: 0.13 mm over the owner's measurement. The other dimensions are loose on
purpose, sized from AutomationDirect's drawing with 0.15 to 0.25 mm of room each side.
The slot's floor did not move, so the face the DIN mounts clip onto sits 3.0 mm nearer the frame than with a
7.5 mm rail.

Checked on the mesh: one closed solid, same bounding box as the original; nothing differs outside the slot area;
6.75 mm of plastic is left beside the flange slots, 4.4 mm between them and the fan recess, 2.2 mm to the lettering.
Outlines drawn from the table above (AutomationDirect's at 10.0 mm, and the same walls at 10.37 and 10.49 mm) all
fit inside the new slot and none fits the original.

To make it again, or with other numbers (they are at the top of the script):

    python3 rail_slot.py "Aluminium DIN-DropBracket_x2_5020_FAN v104.stl" DIN-DropBracket_x2_5020_FAN_v104_10mm_rail.stl

### Not checked

- **The owner's rail apart from its depth.** A rail with legs over about 1.7 mm, a base over 31.4 mm wide or
  1.8 mm thick, or an overall width over 35.3 mm needs the numbers in the script changed.
- **The fit as printed.** Slots usually print a little small; 0.13 mm may come out tight.
- **Room above the rail** now that the mounts sit 3.0 mm higher.
- `DIN-DropBracket_x4.stl`, ZeroG's plain drop bracket, has a 7.5 mm slot. It was recut with this slot on
  2026-12-18 (next section).

## Plain drop bracket for a 10 mm aluminium DIN rail

`din-drop-bracket-plain-10mm-rail/` holds ZeroG's plain drop bracket, `DIN-DropBracket_x4.stl`, recut on 2026-12-18
for the owner's aluminium rail (previous section). It has not been printed. Its original is ZeroG's file in this
folder, so unlike the 5020 bracket the recut is kept in the repository, under the same licence.

| File | Contents |
|---|---|
| `DIN-DropBracket_x4_10mm_rail.stl` | The recut bracket: 56 x 73 x 15.55 mm as the original, 17.95 cm3 (original 17.68). Print four |
| `plain_drop_bracket.py` | Makes it from `../DIN-DropBracket_x4.stl` (numpy, shapely, manifold3d) |
| `preview.png` | The new bracket from both faces, and a section through the plate against the original |

### What was changed

- **The rail slot** is the recut 5020 bracket's slot (table in the previous section) on ZeroG's floor, 62 mm below
  the M5 holes and 3 mm above the bottom edge. This bracket, the recut 5020 bracket and the inward 4010 bracket
  therefore hold the rail at the same height. ZeroG's slot was 7.5 mm deep and 38.0 mm across. Its legs were
  1.75 mm wide and 24.0 mm apart, its base channel 1.4 mm high and its flange slots 1.5 mm high.
- **The window** (the hourglass opening) ends 3 mm higher: its lower end is now 48.5 mm below the M5 holes, not
  51.5.
  - Why: ZeroG's window starts 10.5 mm above the rail floor, exactly where the deeper rail's top now is. Left
    there, the plastic inside the rail would hang from the plate on two strips 2.5 mm wide.
  - Raised, it keeps ZeroG's 3.0 mm between the top of the slot and the window.
  - The new end is ZeroG's own end moved up. Above 44 mm below the M5 holes the window is unchanged.
  - Where the raised end meets ZeroG's sides, the window is 20.07 mm at its widest instead of 20.66.
- **The tube** on the screw-head face is 0.5 mm shorter at its lower end, so it now ends 59.9 mm below the M5
  holes. That keeps its end 0.2 mm above the slot's base channel, as on the original. Its position and the rest
  of its shape are ZeroG's.
  - The tube is 9 mm across with a 3.5 mm bore. It runs up the plate and stands inside the rail's channel.
  - ZeroG's files and pages do not say what it is for.
- **Edges:** the new ones have the original's reliefs.
  - On every edge: a 0.5 mm chamfer at the bed and a 1 mm round on the top face.
  - On the slot also a 0.2 mm lead-in over the top 3 mm.
  - They are built in 0.05 mm steps and come within 0.15 mm of ZeroG's.

### Checked on the mesh

- One closed solid with genus 5, as the original (the two M5 holes, the window, the slot and the tube's bore).
  Same bounding box.
- Outside a 44 x 26 mm box round the slot and the window's lower end, nothing differs from ZeroG's file.
- At mid-plate:
  - 3.0 mm of plastic under the rail, unchanged
  - 4.62 mm between the flange slots and the side edges (5.00 on the original), because the flange slots now
    reach where the outline curves in
  - 3.0 mm from the top of the slot to the window
- The tube stays outside the slot's outline where the rail runs on past the plate.

### Not checked

- **The fit as printed and the owner's rail apart from its depth.** The limits are the same as for the 5020
  bracket: a slot 0.13 mm over the measured depth may print tight.
- **What the tube is for.** It was kept as drawn.

Print it as the original: the extrusion face on the bed, no supports. To make it again, from this folder:

    python3 din-drop-bracket-plain-10mm-rail/plain_drop_bracket.py DIN-DropBracket_x4.stl din-drop-bracket-plain-10mm-rail/DIN-DropBracket_x4_10mm_rail.stl

## 40 mm fan mounts

`din-drop-bracket-4010-fan/` holds two parts for a 40 x 40 mm fan, drawn here on 2026-12-12 as original designs
(no ZeroG geometry). Inward is a drop bracket with the fan on the bay side just below the extrusion; its rail
slot and height are the recut 5020 bracket's above, as on the recut plain bracket, so the brackets share a rail. Outward is a fan mount with no
rail, the fan standing into the skirt halfway up. Both print flat with no supports and take four M3 x 16 screws
into captive nuts for the fan. The folder's README has the details, including where they sit against the skirt
and bottom panel. The DIN drop brackets are **printed and ready**. The separate outward fan mount's
print status is unconfirmed.

## A newer release exists

ZeroG also publishes the enclosure as its own repository, https://github.com/ZeroGDesign/ElectronicEnclosure
(commit `c529448`, 2025-07-03), which is newer than the files the configurator serves.
Twenty-one of the 26 files here are identical to files there under other names. Five are not:
`Clip_Base_x4.stl`, `Clip_Top_x4.stl`, `skirt/SK_Center_Logo_x4.stl`, `skirt/SK_CenterLogo_Inlay_x4.stl` and
`skirt/5plus/Electronics_Bay.pdf`. That repository has `Magnet_Clips_x8.stl` and no clip base or top, and different
versions of the centre logo pieces and the drawing. It also has parts the configurator did not include, among them
seven filler panels under `STLs/Plus/Hydra_Deck_Panel/` and mounts for a Manta M8P. None of that is copied here.

The build pages start at https://docs.zerog.one/manual/build/electronics_enclosure/introduction, and ZeroG's print
settings are at https://docs.zerog.one/standard/print/settings (not read yet).

## Licence

Everything in this folder is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0, https://creativecommons.org/licenses/by-nc-sa/4.0/), not under the GPL-3.0 that covers the rest
of this repository. The design is by ZeroG (https://zerog.one/); the configurator page and `LICENSE.md`
both state the licence. Any changed version kept here must stay under CC BY-NC-SA 4.0, credit ZeroG, and say what
was changed.
