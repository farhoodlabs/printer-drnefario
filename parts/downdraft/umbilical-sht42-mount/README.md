# Umbilical PCB mount for a Fly-SHT42

DownDraft's generic umbilical PCB mount with a second hole pattern, so it takes a Mellow Fly-SHT42 toolhead board
(42 x 42 mm) as well as the 36 mm round boards it was made for. Made on 2026-12-06. It has not been printed or
fitted.

| File | Contents |
|---|---|
| `Umbilical_SHT42_Mount.stl` | The changed mount: 62.5 x 92.0 x 35.4 mm as the stock part, 18.2 cm3 (stock 17.4 cm3) |
| `sht42_mount.py` | Makes it from the stock file (numpy, shapely, manifold3d) |
| `layout.png` | The plate seen from the rear with the board drawn on it |
| `preview.png` | Six views of the part |
| `Umbilical_PCB36_Mount.stl` | The stock mount, unchanged: what the script starts from |
| `PCB_4mm_Spacer_x2.stl` | DownDraft's 4 mm spacer, unchanged. Print four (below) |

In `layout.png` the red square is the SHT42 and the red rings its four holes; the green boxes are its connectors,
placed from Mellow's CAD; the orange circle is a 36 mm board on the stock holes. Darker blue is thicker plate and
the two dark blocks are the arms.

## Where it comes from

- **The mount:** https://github.com/VoronDesign/voron-downdraft, commit `1115c4d` (2026-12-03), GPL-3.0.
  `Umbilical_PCB36_Mount.stl` and `PCB_4mm_Spacer_x2.stl` are byte-for-byte from there (git blob
  hashes compared 2026-12-06), where they are under `STLs/Common_Parts/PCB_And_Chain_Mounts/`.
- **The board's dimensions:** Mellow's CAD, `FLY-SHT42/STEP File/42CAN.step` in
  https://github.com/Mellow-3D/Klipper-CAN-Toolboards (commit `3e193b5`, 2023-07-05). Read from it: board
  42.0 x 42.0 mm, four 3.2 mm holes on a 31.0 mm square centred on the board, tallest part on the underside
  3.0 mm. The file is not copied here. It is the only SHT42 model in that repository; which revision the owner's
  board is has not been checked against it.

## How the stock mount is laid out

Measured from the stock file. The plate stands upright behind the extruder; the board bolts to its rear face,
which is the face that prints on the bed. In file coordinates y runs up the plate.

- Two insert holes for a 36 mm board at (-21.92, 55.6) and (21.92, 55.5), 43.84 mm apart.
- Between the arms the plate's lower edge is at y 44.3. A 36 mm board hangs 6.7 mm below it, to y 37.6.
- A window from y 59.7 to 73.5, then the plate thins from 7 mm to 4 mm and narrows into the umbilical tail, which
  runs from y 89.5 to 118.8 with tie notches near y 92, 102 and 112.

## What was changed

- **Four insert holes on a 31 mm square**, at x -15.5 and 15.5, y 51.5 and 82.5. Each is a copy of the stock
  insert hole, with the same step and chamfers.
- **Two ears** for the upper pair, which land about 3 mm outside the stock outline. Each ear is 9.2 mm wide and 7 mm
  thick, grown from the thick rib beside the window. They add 0.97 cm3.
- Nothing else. The two stock holes for a 36 mm board, the plate's two other insert holes, the window, the
  zip-tie arches and the tail are as they were, and the recess in the rear face beside the window is left open.

The board sits from y 46 to 88: its lower edge is 1.7 mm above the plate's lower edge, so nothing hangs lower than
the stock plate, and its upper edge is 14.4 mm higher than a 36 mm board's. The position was chosen to keep the
lower inserts about 2 mm clear of the zip-tie arches.

Measured on the finished mesh: one closed solid; the only stock material removed is the four holes (103 mm3 each);
at least 2.0 mm of wall round every new hole above the first millimetre, where the stock holes have 2.2 and 2.8 mm.
In the first millimetre the lower holes pass 1.0 mm from the lettering on the rear face.

## Fitting

- Four M3 heat-set inserts pressed in from the front, as for the stock holes.
- Four 4 mm spacers: print `PCB_4mm_Spacer_x2.stl` four times (the file holds one spacer). That leaves 1.0 mm
  under the board's tallest underside part.
- Four M3x10 button head screws; DownDraft's manual uses that length for its two.
- The board goes on with the CAN connector and USB socket at the top, towards the tail.
- The board covers the window, so wires from the toolhead cannot come through it. They can come round the
  plate's lower edge between the arms, where the two zip-tie arches are, or over the shoulders beside the tail.

Rebuild from this folder with
`python3 sht42_mount.py Umbilical_PCB36_Mount.stl <out.stl>`.

## Without printing anything

The stock mount already takes an SHT42 turned 45 degrees: the board's diagonal holes are 43.84 mm apart, the
same as the stock pair. The board then stands on a corner, from y 25.9 to 85.3, which is 11.7 mm lower than a
36 mm board and 18.4 mm below the plate's lower edge, with its connectors at 45 degrees.

## Not checked

- **Room behind and above the toolhead.** The board now reaches 14.4 mm higher behind the plate than a 36 mm
  board. Nothing was checked against the ZeroG's gantry, frame or the Chariot carriage.
- **Room in front of the ears.** They are no deeper than the stock plate, but DownDraft's CAD has no extruder
  motor in it to check against.
- **The wire runs.** Not tried on a toolhead.
- **The CAN cable.** Its plug leaves the board about 6 mm above the upper edge, behind the start of the tail,
  so the lowest tie notch may be too close to use.

## Licence

GPL-3.0, as the DownDraft repository. The design is Voron Design's; the changes are listed above.
