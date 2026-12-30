# Bottom ring filler for 2040 sides

The ZeroG rebuild's bottom ring has 2040 side extrusions instead of 2020, with their bottom faces level with the
front and rear 2020s. The sides therefore stand 20 mm taller, which leaves a 20 mm gap above the front and rear
2020s. The owner chose to fill each gap with a printed bar rather than more extrusion. Drawn here on 2026-12-12.
The front pieces were printed and fit on 2026-12-13. The rear ones, printed standing, came loose from the bed
near the end, so the rear file now prints lying down (below). The owner printed those, and on 2026-12-15 found
them about 0.75 mm short at the M3 end: ABS shrinkage along the length, which lying puts in X/Y (see Printing).

**2026-12-29.** Both pairs are installed. The rear fillers still need adjustment.
Record the [left and right gaps](../../docs/frame-geometry.md#rear-filler-fit) before changing compensation.

| File | Contents |
|---|---|
| `Filler_Front_x2.stl` | One front piece, 20 x 20 x 228.75 mm plus the key, 64.9 cm3: a 42 mm solid end with its hole 20 mm from it. Print two |
| `Filler_Rear_Lying_x2.stl` | One rear piece, 218.5 mm long, with a 49.25 mm solid end and its hole 19.75 mm from it, 79.8 cm3. A top slot only, no side slots. Prints lying on its top face. Print two |
| `Joining_Plate.stl` | A 40 x 40 x 5 mm plate with four M5 holes on a 20 mm square |
| `bottom_filler.py` | Makes them (numpy, trimesh, manifold3d): `python bottom_filler.py front\|rear\|plate out.stl [lying]`; the sizes are constants at the top |
| `preview.png` | The section, and both gaps from the bay side with the stepper mount bases |

## The part

Each gap, measured by the owner as about 458 mm between the 2040s, takes two pieces (`GAP = 457.5` in the
script, so they drop in). The front pieces butt in the middle. The rear pieces stop either side of the vertical
2020 that stands on the rear 2020 in the middle and carries the rear Z motor, leaving 20.5 mm for it
(`UPRIGHT_GAP`). A piece is a 20 x 20 bar whose top sits flush with the 2040s'
tops:

- **Slots:** 2020-style T-slots in the top, outer and inner faces (6.2 mm opening, 2 mm lips, 10.4 mm wide
  under them, 6.05 mm deep). Panels rest on the top as they do on the 2040s, and parts made for a 2020's face,
  such as the 40 mm fan mounts, screw to the inner face. The rear pieces have the top slot only.
- **Key:** a 5.8 x 1.5 mm key underneath sits in the 2020's top slot and keeps the faces in line.
- **Solid end:** one end has no slots (42 mm on the front pieces, 62 mm on the rear), because a Hydra stepper
  mount's base sits on it. A through hole
  there (5.5 mm) takes the mount's screw down into a T-nut in the 2020's top slot. The key is cut away 7 mm
  either side of the hole so the T-nut's neck has room.
- **Other end:** an M3 hole 10 mm from that end goes from the floor of the top slot down into a second T-nut in
  the 2020's top slot. An M3 socket head (5.5 mm) passes through the slot's 6.2 mm opening and sits on the slot's
  5.7 mm floor, below the top face. The key stops 7 mm short of the hole. Use M3 x 18 and an M3 T-nut for 2020:
  it ends 4 mm below the 2020's top face.

The front figures are the owner's, measured on the build; the rear ones are from ZeroG's Hydra rear stepper mount
(`../hydra/Stepper_Mounts/`):

| | Front | Rear |
|---|---|---|
| Mount | Left and right, at the corners | Rear, in the middle |
| Its base on the filler | 40 mm out from the 2040 | 40 mm one way from the middle, 57.5 mm the other |
| Its screw | 20 mm from the 2040 | Two, 30 mm either side of the middle |
| The pieces' solid ends | Against the 2040s | Either side of the vertical 2020 in the middle, the holes 19.75 mm from their ends |

ZeroG's rear mount has a U cut-out 20.5 mm wide at the back for the vertical 2020, so its base sits on the
rear extrusion from 39.8 to 10.2 mm left of the middle and from 10.3 to 57.5 mm right of it. The rear pieces
stop 10.25 mm either side of the middle and are solid out to 59.5 mm from it, with the holes at 30 mm. This
assumes the vertical 2020 is centred on the rear extrusion, as it is in ZeroG's CAD.

The mount screws are 20 mm longer than without the filler: **M5 x 30**. The head seats 5.1 mm above the mount's
base, so an M5 x 30 ends 4.9 mm below the 2020's top face.

## Fitting

- **T-nuts.** Each piece's slots are closed at the solid end, so slide-in T-nuts go in from the other end before
  the piece is placed: the middle end on the front pieces, the 2040 end on the rear ones. Put the top slot's
  nuts in before the M3, whose head then sits in that slot. Drop-in nuts made for 2020 should also turn into the
  slots, which follow a 2020's shape, but that has not been tried.
- **Holding the pieces down.**
  Each piece is screwed down at both ends: the stepper mount screw at the solid end and the M3 at the other.
  - Front: the M3s are 10 mm either side of the middle joint. A joining plate across the joint on the inner face
    (two screws into the filler, one each side, and two into the 2020) also lines the two pieces up.
  - Rear: the holes by the vertical 2020 hold the middle ends and the M3s are 10 mm from the 2040s.
  - Anywhere else, add joining plates as needed. They take M5 x 10 into T-nuts, which ends 5 mm into either slot.

## Printing

Print the front pieces standing on their solid end, as the file loads, in ABS or ASA like the rest of the frame
parts. A front piece is 228.75 mm tall, so it fits the P1S's 256 mm. Use a brim, because the footprint is only
20 x 21.5 mm. The rear file prints lying down instead (below).

Standing up, every slot prints as a straight profile with no supports:
- the slots start above the solid end, on a floor that faces up
- the through holes are horizontal, so they are teardrops pointing up, cut flat at the radius (a 2.3 mm bridge
  on the M5 hole, 0.7 mm on the M3)
- the key's cut-out ends in a 45 degree ramp at the top
- the edges on the bed have a 0.4 mm chamfer against elephant's foot

The thinnest walls are the 1.6 mm webs between the slots at the corners.

The layers run across the bar. That is its weak direction for bending along its length, but the 2020 under it
carries that. Each slot lip is loaded within its layers.

The joining plate prints flat, as it loads.

### Lying down (the rear file)

The owner's standing rear pieces came loose from the bed near the end of the print, so the rear file prints lying
on its top face instead (`lying` in the script; `front ... lying` makes a lying front piece too). That gives it a
20 x 218.5 mm footprint, and it fits the P1S's bed straight.

- **Top slot:** it opens onto the bed, so the lips print on the bed and its floor is a 5.7 mm bridge. The bed
  edges, the slot opening's among them, have the same 0.4 mm chamfer.
- **No side slots:** lying, they would open sideways with the lip above each opening hanging in the air, and
  the owner does not use them on the rear. The sides are plain faces.
- **Holes:** they are vertical, so they are plain round holes.

There are no supports and nothing to clean up.

The layers now run along the bar, which is its strong way for bending.

**Shrinkage.** Lying puts the length in X/Y, where ABS shrinks as it cools; standing, it was in Z, which hardly
shrinks. The owner's lying rear pieces came out about 0.75 mm short (0.34%). If they were Overture ABS on the P1S,
its preset has no shrinkage compensation (Bambu's default, 100%). Set the filament's XY shrinkage to about
99.66%, or scale the part to 100.34% along its length, rather than changing the file.

## Not checked

- **The gap length.** The front pieces fit. 458 mm is the owner's rough measurement. 458 mm is the owner's rough measurement. Each piece is `GAP / 2` long, and ABS shrinks
  a little, so expect a millimetre or two of play overall. The stepper mount holes are placed from the ends
  against the 2040s (front) or from the middle (rear), so play does not move them much.
- **The front mounts against ZeroG's file.** In ZeroG's left and right mounts the base reaches 60 mm past the
  inside face of the side extrusion and the front screw is 40 mm from it. The owner measured 40 mm and 20 mm on
  the build, and the filler follows the owner.
- **The rear gap** is taken to be the same length as the front, with the vertical 2020 centred in it.
- **The height.** ABS shrinkage makes the bar about 0.15 mm lower than the 2040s. The mount screws pull the
  mount down onto it.
- **T-nut fit** in the printed slots.

## Licence

My own design for this repository, under its GPL-3.0. It contains no ZeroG geometry; the stepper mount positions
were measured from ZeroG's files.
