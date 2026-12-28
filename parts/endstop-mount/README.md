# Endstop switch mount for 2020 extrusion

A mount for the common lever-switch endstop board (27 x 13 mm PCB, two 3 mm holes 20 mm apart, 3-pin connector).
The board lies across the extrusion on its long axis with the holes side by side, the switch facing along the
extrusion and the connector pointing up. Made on 2026-12-11 for the ZeroG's extra endstops. The first
pair goes at the rear of Y, between the rear stepper towers and the Y carriages. It has not been printed or fitted.

| File | Contents |
|---|---|
| `Endstop_Mount_2020.stl` | The mount, 29 x 12.5 x 17.4 mm as fitted, 2.5 cm3. It works on either side; print one per switch |
| `endstop_mount.py` | Makes it (numpy, trimesh, manifold3d); the sizes are constants at the top |
| `preview.png` | The mount on a length of 2020, with the board in red |

## The part

An L-bracket with a 45-degree gusset between the plate and the foot. The foot is as wide as the extrusion. From
the top of the foot (4 mm up) the plate widens to 29 mm by the bottom of the board, which it needs to reach the
board's holes, so nothing overhangs the extrusion at foot level.

- **Foot:** lies on the extrusion face and is 10 mm long, plate included. A 5.8 x 1.5 mm key underneath sits in
  the slot, so one countersunk M3 x 10 screw (DIN 7991 / ISO 10642) into a drop-in T-nut is enough to stop it
  turning. The foot is too short for the screw head behind the plate, so the head sits in a 6.4 mm channel cut
  into the back of the plate, open at the top for the hex key. The plate is 3.3 mm thick at the channel. Loosen
  the screw and slide the mount along the slot to set where the switch triggers.
- **Plate:** the board screws to it with two M3 x 8 screws into M3 hex nuts. The nuts sit in 5.7 mm hex pockets
  3.5 mm deep in the back of the plate, so the screw ends flush with the nut's far face. The board's ends sit on
  two pads 2.5 mm proud, which run from 7 mm out from the middle to the plate's ends and from the bottom of the
  board up to the plate's top. The board's solder joints are all in its middle 13 mm square, so they sit over
  the gap between the pads and clear the plate. The switch body's lower edge is 8 mm above the extrusion face
  (`SWITCH_Z` in the script), which puts the holes 10.9 mm up. The board is 27 mm long, so it overhangs the
  extrusion by 3.5 mm on each side.

**Printing:** print it upside down, standing on the top of the plate and the pads, as the file loads. About
107 mm2 touches the bed and the part is 17.4 mm tall. It needs no supports:

- Everything that faces down while printing is at 45 degrees or steeper: the gusset, the
  countersink under the foot screw's head, and the edge chamfers.
- The edges on the bed and the other edges that face down are chamfered at 45 degrees, so the first layer has
  no elephant's foot. The rest are rounded to 1 mm.
- The board screw holes are teardrops pointing up, cut flat at the radius. The nut pockets have flats top and
  bottom, so their tops are 3.3 mm bridges. The countersink is why the foot screw is countersunk: a socket
  head would need a flat seat, which would be a 6.4 mm bridge with a hole in it.
- The pads, the key, the foot screw hole and the head channel print as plain vertical walls.

The layers run across the plate, which is its weaker direction for the switch's push. The gusset carries that
load into the foot, and a lever switch pushes far less than the part can take.

## Points to check when fitting

- **The lever.** The board is the same way up on both sides of the printer. Its lever lies across the extrusion,
  so its free end points into the printer on one side and out of it on the other. The carriage meets it at the
  same place on both sides.
- **Clearance.** The connector's top is about 25 mm above the extrusion face, and the plug and its wires leave
  upward from there. Check that they clear whatever passes over the switch. Near the rear towers the belts run
  just inside the side extrusions, so also check the board's 3.5 mm overhang against them. The plate's sides
  overhang it by up to 4.5 mm from 4 mm above the extrusion face.

## Licence

My own design for this repository, under its GPL-3.0.
