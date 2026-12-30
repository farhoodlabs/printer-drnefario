# Pi over a 2.5-inch SSD on one DIN rail

**Revision B · sliced, awaiting a physical print.** The pair replaces the separate Pi carrier and SSD bars for this
trial. It occupies **79.85 mm** of the left rail, freeing **78.15 mm** compared with the
158 mm span in [Dr. Nefario's layout](../../../cad/README.md#electronics-bay).
The drive stays flat. Its SATA port and the Pi's USB and Ethernet ports face left.

[SolidCraft study](pi-ssd-din.sc) · [Front STL](pi_ssd_front.stl) · [Rear STL](pi_ssd_rear.stl)

## Print revision

Reload both STLs and slice again. The original print failed where the Pi pads projected
3 mm into open air. Each pad now slopes up from the arm at 48° above the print bed.
The round 6 mm contact faces and 58 × 49 mm hole pattern stay in place.

![Original shelf and revised slope in 0.20 mm sections](pad-section.png)

Use **0.20 mm for the first layer and every subsequent layer**. Layers 14 and 15 span
the SSD screw recesses in perpendicular directions before tapering into the round holes.
The Pi screw holes retain 3.4 mm clearance with a pitched roof. In the P1S slice the four
pad edges advanced by at most 0.184 mm per layer. Short bridges remain across holes
and nut slots. Verify those openings on a trial print.

## First fit

1. Confirm a 7 mm drive with threaded M3 side holes and the owner's M3-drilled Pi.
   The [Pi 4 drawing](https://pip-assets.raspberrypi.com/categories/545-raspberry-pi-4-model-b/documents/RP-008341-DS-1-raspberry-pi-4-datasheet.pdf#page=8)
   gives a 58 × 49 mm pattern. Stock Pi holes are smaller than M3.
2. Print one of each STL as oriented, outside faces down. The files already allow for 0.5% ABS
   shrink in the bed plane. Leave slicer shrink compensation off. A Bambu Studio test slice
   with the enclosure project's P1S settings (0.4 mm nozzle, 0.2 mm layers, four walls, 40%
   infill, no supports) estimated 22.6 g and 1 h 11 min for both.
3. Test each clip separately on the 35 × 10.37 mm aluminium rail. Check that the latch
   releases under the drive shelf. Both levers point right when fitted.
4. Off the rail, slide the brackets onto the long sides of the SSD. Use four M3 × 4 button
   heads. Each bears on 2.4 mm of plastic, giving 1.6 mm nominal engagement. Check the actual
   drive's allowed thread depth. The [side pattern](https://www.seagate.com/files/www-content/product-content/seagate-laptop-fam/barracuda_25/en-us/docs/100804767f.pdf#page=22)
   is 14 and 90.6 mm from the SATA end, 3 mm above the base.
5. Slide four M3 hex nuts into the flared slots from outside. Use four M3 × 10 button heads
   through the Pi. Check that all four 6 mm pads sit flat and clear solder joints. The Pi can
   be removed without disturbing the SSD.
6. Hook both clips on the left flange and press the latches down together. Try Y −180 mm in the
   [current layout](../../../cad/README.md#rear-relay-layout), between the front intake and Octopus relay.
   Check the actual SATA adapter, USB loop, Ethernet boot, power lead, GPIO and cooling before
   fixing nearby wiring. Check Pi and SSD temperatures under load.

![Exploded view of the two brackets, SSD and Raspberry Pi](separated.png)

## What was checked

![Stack from the left with the SATA and Pi connectors exposed](assembled.png)

The [study](pi-ssd-din.sc) uses nominal dimensions. Set `PiLift` to 35 mm, then `Spread` to
22 mm and choose **Separated**. Return both to zero in reverse order for **Port side**.
These movements are for inspection. The screws travel with their respective parts.

- The stack measures 100.45 × 79.85 mm in plan and rises 48.9 mm above the flange. The
  Pi underside sits 11.5 mm above the SSD case. The support arms leave 2.5 mm above it.
- In the original layout at X −83, Y +165, the stack ends 23.64 mm ahead of the nearest rear fan screw and
  81.28 mm behind the Octopus USB/CAN envelope. The printer model clears the stack and
  straight connector exit spaces. The [front stack](../../../cad/front-stack.png) at Y −180 has
  18.64 mm to the nearest intake screw and 27.38 mm to the DC relay along the rail.
  Cable bends, latch travel, heatsinks and HATs are unverified.
- SolidCraft skips mesh interference. Manifold checked the 62 candidate pairs in the
  36-body assembly, including fasteners and a matching rail section, with no overlap above
  0.0001 mm³. Both STLs are single watertight bodies. Section checks cover both hole patterns,
  counterbores, 6.1 × 3 mm nut slots, 35.05 mm jaws and 1.2 mm grooves.
- In the 7 mm test slice, all 3,682 wall starts above layer one fell within the preceding
  layer's STL cross-section. This checks where walls start. Actual adhesion and bridge
  sag still need a print test.

## Rebuild

From this directory in a Python virtual environment, close the standalone study before
regenerating it. The SolidCraft CLI reads the Pi and SSD references from the main drawing.

```sh
python3 -m pip install numpy trimesh manifold3d shapely mapbox-earcut scipy networkx
python3 mount.py .
python3 check.py
python3 assembly.py
```

For a 9.5 mm drive, run `python3 mount.py /tmp/pi-ssd-95 --thickness 9.5`. This raises
the arms 2.5 mm. Only the 7 mm version has an assembly check and test slice.

The clip section comes from [the relay holder](../din-relay-holder/README.md) and its
`pi.py` rail corrections. Original [Printables model 390059](https://www.printables.com/model/390059-din-rail-holder-for-cheap-chinese-relay)
has an unconfirmed licence. The shared supports, side seats and nut pockets are new.
