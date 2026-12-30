# Dr. Nefario in SolidCraft

The [whole-machine render](assembly.png) shows the planned rebuild. The first two saved views in SolidCraft show the full printer and the DownDraft toolhead.

Views 03–05 show the left Z drive, front AWD tower and bed. Views 06–10 show the rear connections,
power switch, Ethernet keystone, side plates and Orbiter 2. Views 11–13 show the rear frame,
an outer corner plate and the lower centre T-plate. Views 14–17 show the [Z cable chain](z-chain.png),
its [upper bend](chain-return.png), the [two DIN rails](din-rails.png) and the [fixed anchor](chain-anchor.png).
Views 18–19 show the [front](front-inside.png) and [rear](rear-inside.png) inside wedges.
Views 20–22 show the [left](oldham.png), [right](right-oldham.png) and [rear](rear-oldham.png)
Oldham couplers. Views 23–26 show the [electronics bay](electronics.png), [power rail](power.png),
[controller rail](controllers.png) and [rear Inkbird](inkbird.png). Views 27–29 show the
[front intake](intake-installed.png), [rear exhaust](exhaust-installed.png) and
[right exhaust beside the Inkbird](rear-fans.png). The file embeds its imported geometry.

The document description lists the [print groups confirmed ready](../docs/print-build.md#frame-and-motion).
The DIN drop brackets, skirt and XY joints also carry **Print status** in their component properties.
Stepper mounts are tracked as a group until the individual sets are identified.

This is a stationary layout of the planned Mercury One.1 rebuild. Dimensions are in mm. X is right,
Y is toward the rear motor and Z is up, with zero at the center of the underside of the lower ring.
The [frame notes](../docs/frame-geometry.md) distinguish owner measurements from source CAD.

[Whole machine](assembly.png) · [Toolhead](toolhead.png) · [Side plates](side.png) · [Rear frame](rear-frame.png) · [Rear connections](rear.png)

![Rear view of the switch, IEC inlet and Ethernet keystone](rear.png)

Left and right are defined from the front. In this rear view the power switch appears on the left,
with the IEC inlet beside it. The Ethernet keystone appears on the right.

## What can be changed

| SolidCraft parameter | Starting value | Drives |
|---|---:|---|
| `TopSide` | 600 | Both upper Y extrusions, measured from the front. The towers stay put. |
| `PlateThickness` | 3 | Eight side plates and four rear plates, measured outward from the frame |
| `DinSpacing` | 166 | Centre distance between the two front-to-back rails. The brackets, four bay fans and all ten electronics assemblies follow the rails. |
| `DinHeight` | 10.37 | Height of both TS35 sections above their bottom faces. The bracket slots stay fixed. |
| `LeadLength` | 450 | Three smooth screw references, measured from the couplings |

The ten Y parameters below move each device and its carrier together. The rest of the geometry has a fixed pose.
Imported printed parts retain their nominal positions or the
small placement allowances below. Bodies with REF in the name represent approximate hardware or paths.
There are no motion joints. Use the original part files for fabrication.

## Electronics bay

### Rear relay layout

Open [rear-relays.sc](rear-relays.sc) for the proposed 2026-12-29 layout.
View 01 shows [both rails from above](rear-relays-plan.png), rear at the top. View 02 shows
the [two rear pairs](rear-relays.png). Views 03–05 show each pair and the [Pi over the SSD](../parts/electronics-enclosure/pi-ssd-din/).
View 06 shows the full bay at an angle. View 07 shows the Octopus DC relay. View 08 shows the
clips under the [front stack](front-stack.png). The main printer file retains the earlier layout below.

![Rear left UTOC and rear right Inkbird with their relays immediately in front](rear-relays.png)

Read down each column from the front intake to the rear exhaust. The values are provisional
Y positions in mm. Positive Y points toward the rear. Each parameter moves the whole device and mount.

| Left rail | Position | Right rail | Position |
|---|---|---|---|
| Pi over 2.5-inch SSD | `StackY` −180 | Mean Well RS-25-5 | `Psu5Y` −195 |
| 30 A Octopus DC relay | `DcRelayY` −92 | | |
| Octopus V1.1 | `OctopusY` +30 | Mean Well RSP-500-24 | `Psu24Y` −16 |
| 10 A toolhead relay | `Relay10AY` +164 | 30 A bed AC relay | `Relay30Y` +130 |
| FLY-UTOC | `UtocY` +203 | Inkbird SSR and fans | `InkbirdY` +203 |

The 166 mm rail spacing is unchanged. All mains stays on the right. The left 30 A relay is a
second copy of the holder for a 24 V DC branch. [Map the contacts on both boards](../docs/print-build.md#relay-contact-checks)
before wiring. Their printed labels are unreliable. The Pi/SSD stack clears the intake screws
by 18.64 mm and the Octopus relay by 27.38 mm along Y.

The UTOC sits at the back for the toolhead cable. The Inkbird stays near the bed chain.
The gaps along Y from each relay to its device are 12.39 mm on the left and 11.45 mm on the
right, including the Inkbird fan hardware. The nearest 4020 exhaust screw leaves 12.45 mm
to the UTOC carrier and **3.06 mm to the Inkbird assembly**. Check the real fasteners first.

Both [supplies and mounts](power.png) are rotated 180° about the centre of each original rail footprint.
Both terminal blocks face front (−Y). The RS-25-5 spans Y −233.5 to −141.5 and the RSP-500-24
spans Y −131 to +99. The 5 V terminal block clears the nearest front intake screw by 5.06 mm along Y.
Check wire bends there and in the 10.5 mm gap between supplies.

**Heat clearance is unresolved.** [Mean Well's installation guide](https://www.meanwell.com/Upload/PDF/Enclosed_Type_EN.pdf)
calls for 100–150 mm from adjacent heat sources. Review the supplies, SSR, terminal access
and ventilation before mounting. This study checks geometry only.

All 175 meshes reopened closed. Both PSU assemblies followed a 2 mm shift and returned to their original positions.
SolidCraft skips mesh interference, so Manifold checked all 243 pairs with overlapping bounds.
None overlapped above 0.0001 mm³. The relocated assemblies and the stack's straight connector
exits clear the surrounding printer geometry. Dry-fit the plugs, cable bends, clip release and
toolhead and bed leads through their travel before cutting wires.

### Earlier full assembly

The full printer still shows separate Pi and SSD mounts. The initial standalone
[Pi-over-SSD study](../parts/electronics-enclosure/pi-ssd-din/pi-ssd-din.sc) tested Y +165
before the UTOC and its relay moved into that space.

![Electronics viewed from above, with the back of the printer at the top](electronics.png)

The table runs from rear to front. Change a Y position in mm to move that assembly along its rail.
Positive Y is toward the rear. The positions are provisional. The [rail assembly](din-rails.png)
shows the fan positions before the electronics are installed.

| Right rail | Y parameter | Left rail | Y parameter |
|---|---|---|---|
| Inkbird, heatsink and two 2510 fans | `InkbirdY` +203 | Raspberry Pi | `PiY` +190 |
| Songle 30 A relay | `Relay30Y` +130 | 2.5-inch SATA SSD | `SsdY` +100 |
| Mean Well RSP-500-24 | `Psu24Y` −16 | BTT Octopus V1.1 | `OctopusY` −38 |
| Mean Well RS-25-5 | `Psu5Y` −195 | Mellow FLY-UTOC | `UtocY` −144 |
| | | 10 A relay A | `Relay10AY` −183 |
| | | 10 A relay B | `Relay10BY` −221 |

The [Inkbird](inkbird.png) sits beside the rear chain entrance to shorten the bed lead run. The
forward-facing 2510 fans feed the 40 × 40 × 20 mm sink. The SSR base clears the right exhaust
frame by 5.95 mm and its nearest screw head by 3.06 mm. Check the real cable length through the
full bed travel, including slack and terminal bends.
The two supplies have a 10.5 mm gap between their modelled outlines. Check terminal access and airflow
before fixing their positions. The layout does not establish electrical or thermal suitability.

The electronics are simplified references. The Octopus model shows eight driver modules. The
[build plan](../docs/print-build.md#stepper-wiring) uses four TMC5160T Pros and three TMC2209s with one
socket spare. Check heatsink clearances against the actual modules.
The model assumes a Pi 4-style port layout, a 7 mm SSD,
and an Inkbird in the common 62 × 45 mm format. The SSD lies flat with its SATA edge parallel to the
rail. Board components, connectors and labels illustrate placement. Confirm them on the actual devices.

## Placement decisions

- **Frame.** The 538 × 555 lower ring uses the donor’s notched 2040 sides flipped over. The ends leave
  room for four 510 mm uprights. This is an assumption about the corner joints. The upper side profiles
  are simplified 2020 sections with slots and a core bore. Their tails extend 5 mm behind the Nebula
  bottoms. The owner confirmed both 600 mm pieces installed on 2026-12-29.
- **Side plates.** On each outer face, [corner plates](corner-bracket.png) span both front joints
  and the bottom rear joint. A [T-plate](t-bracket.png) spans the upper rear joint where the rail
  extends past the upright. The model assumes flat plates with one long 45° edge on each corner
  and two 45° shoulders on each T. The 60 × 60 × 3 mm size, five 5.5 mm holes on 20 mm centres
  and finish are provisional.
- **Rear plates.** The centre 2020 has a T-plate at each end. The [lower T](rear-t.png) points
  upward and the upper T points downward. The two provisional [flat corner plates](rear-wedge.png) use the inner
  slots of the 2040 uprights at X ±239. Their outer edges meet the overhanging top rails at X ±249.
  All four plates sit on the rear face at Y +277.5 and use the same profiles as the side plates.
  The rear Z motor mount ends about 0.6 mm forward of that face. Fastener clearances are unverified.
- **Inside corner wedges.** Each upper corner has a ZeroG 2020 bracket between the inner face of
  the upright and the underside of the front or rear crossbar. Each has two triangular ribs and
  two button heads. The donor's 8 mm M5 screws overlapped the extrusion cores by 1 mm.
  The model uses 6 mm shanks and omits the T-nuts. Verify engagement with the actual hardware.
- **Rear legs.** The rear right foot and switch face back. The layout mirrors the switch foot from the
  front and rotates the rocker 180°. The rear left foot comes from `foot-cat-port.stl` in the owner's
  [print project](../parts/electronics-enclosure/electronics-enclosure.3mf). Its rear opening measures
  about 14.4 × 16 mm. The 14 × 15.6 mm RJ45 insert is a reference. Its clip, cable and termination
  need to be checked against the actual keystone.
- **Bay.** The deck is 20 mm higher than stock. The bottom panel stays at stock height. Two front-to-back
  [TS35 rails](din-rails.png) divide the 498 mm clear width into thirds at X −83 and +83. Both sit 5 mm
  above the floor. The provisional 514 mm length leaves 0.5 mm at either end of the 515 mm opening.
  Confirm the rail length before cutting. Wiring and most fasteners are omitted.
- **Bay fans.** Each rail has a [40 × 40 × 10 intake](fan-intake.png) at the front and a
  [40 × 40 × 20 exhaust](fan-exhaust.png) at the back. Teal and orange arrows on the housings
  point toward the rear. The [inward DIN brackets](../parts/electronics-enclosure/din-drop-bracket-4010-fan/)
  hold all four fans on 32 mm screw centres at Z −19. The model uses M3 × 16 screws at the front
  and M3 × 25 at the rear, with captive nuts. The fan blades, hubs and fasteners are representative.
  The CAD seats have small reliefs for the square rail corners. The print files are unchanged.
- **Hydra.** The owner confirmed Hydra Z, the bed, heater and Z chain [installed](../docs/print-build.md#hardware-and-assembly)
  on 2026-12-29. The model uses ZeroG’s 8 mm plate, heater, magnetic layer and sheet as stand-ins. The actual plate
  model and Z travel are unconfirmed. The front mounts sit 0.105 inward and 0.115 rearward of the original
  XY positions. The rear mount sits 0.11 forward. The front motor axes move 0.035 inward and 0.035 rearward.
  These allowances clear the upright corners in the layout. The motor couplings and thrust bearings
  are simplified. The screw pitch is unresolved.
- **Brass Oldhams.** Each arm sits on a three-piece coupling above a four-hole TR8 nut. The model
  uses [Trianglelab's drawing](https://www.trianglelab.net/products/oldham-coupling-16mm) as a
  reference for the 22 mm diameter, 13.6 mm height, 10.4 mm bore and two 3.2 mm mounting holes
  on 16 mm centres per end. The two dovetails run at right angles. Their profiles and screw
  pockets are estimates. The short nut pilot faces up and the long barrel faces down. The nut
  bore is simplified to 8.1 mm around the smooth 8 mm screw. Confirm the part, nut orientation,
  attachment screws and travel on the machine. The layout omits the M3 hardware and threads.
- **Z cable chain.** The [fixed end](chain-anchor.png) sits on the rear motor mount, 20 mm above the
  donor position. The [chain](z-chain.png) rises beside the rear centre 2020 and turns back down to the
  bed arm. This pose uses 31 links at 16.77 mm pitch, one fewer than the donor. Each cover is joined
  to its link. At the donor mounting position the last cover crosses the arm by about 0.55 mm.
  The model offsets the bed end 0.65 mm toward +X. Confirm that fit, the link count and the bend
  through the full Z travel on the machine.
- **Motion.** The X beam and rear tower positions come from Hydra. The 450 mm X rail sits on the front,
  with the nozzle 41 mm ahead of the extrusion. The two 6 mm belt paths use the AWD routing and terminate
  at X ±34. Closing across the gap gives about 2,372 mm per loop. Clamp take-up, pulley fit and tension
  remain unverified. Do not use this as a cut length.
- **Faceplate.** [ZeroG Orbits](../parts/downdraft/front-mount-zerog/) is one multicolour print.
  The black `Orbits Main` and flush grey `Orbits Inlay` share one SolidCraft component. In the original
  3MF, load both regions as one object and assign grey to `Inlay`. It occupies the first 0.6 mm.
  The ZeroG diffuser and opaque mask sit behind the logo.
- **Toolhead.** The Orbiter 2.0 seats on the bridge at Z 618.10 with the motor to the rear. Its mounting
  screws are 37 mm apart and the filament path lines up with the nozzle. Both 38 mm outlet ducts
  and the Chariot parts come from this repo. The fan housings are DownDraft references, seated 1 mm lower
  with the left fan 0.6 mm farther forward. The hotend is a layout shape. The toolboard, umbilical and
  Eddy Duo are omitted. The Chariot Eddy bracket in its source pose intersects both ducts by about
  11 mm³ each and extends below the nozzle, so its mounting height needs a separate fit check.

## Checks and unresolved fits

The lower ring measures 538 × 555, the deck 511 × 528 × 3 and the floor 530.5 × 547.5 × 3.
The upper members end at Y +322.5. The nozzle tip is at (0, −37.66, 538.10), with the top of the
reference sheet at Z 452.15. This is a display position. It does not establish travel limits.

The profile sketches are fully constrained. The native features were tested with 605 mm top sides,
4 mm frame plates and 470 mm screws. The rails and brackets were tested at 180 mm spacing and
10.49 mm rail height. The file uses the starting values in the table above.

All 523 bodies are closed. SolidCraft reported no collisions on the solid pairs it could test.
It could not resolve four upper frame joints. A separate check of the X extents found the crossbars
end at ±249, exactly where the side extrusions begin, so they meet without overlap.

The four inside wedges clear the Z guides. The three Oldham stacks are concentric with the screws
and seat against the arm undersides at Z 372.405. The rear Oldham and chain end have at least
9.3 mm of clearance in this pose. The couplers and nuts stayed in place when the screw length
changed from 450 to 470 mm and back.

SolidCraft skips the 239 mesh bodies in its solid interference check. Separate checks used Manifold,
the part meshes and SolidCraft’s OBJ export with a 0.06 mm chord tolerance. Of 40 candidate pairs
involving the new rails, brackets or chain, only five neighbouring hinge pairs at the bend showed
overlap, each under 0.007 mm³. The figures below are approximate.
Overlaps at coincident mesh faces can be smaller than the export tolerance.

All 164 bodies in the rail assembly moved together at 180 mm centres and returned to 166 mm.
The electronics cleared the deck by at least 26.36 mm and the floor by at least 8.87 mm.
Manifold found no overlap in the 208 candidate pairs among the fans, brackets, rail profiles
and electronics. A 0.31 mm grid across each 37 mm opening showed a clear line through both the
honeycomb and skirt at about 38% of the sample points, excluding the fan itself. Air can also move
sideways between the two grilles. Fan wiring, actual flow and cooling performance remain unverified.

| Location | What needs checking |
|---|---|
| Switch and rear right corner | About 48 mm³ at the two retention tabs in their uncompressed shape. Check the actual switch and cutout. |
| MGN12H and Chariot | The lower rear edge of the modeled block meets the mount over about 1.26 mm³. Check the block’s edge bevel. |
| Right duct and Orbits faceplate | About 1.34 mm³ near X 19, Y −71, Z 555. Check the printed duct and cover together. |
| Blower housings | Small contacts with the ducts and the left side of the cover. The largest is about 0.07 mm³. Verify the real GDSTime outlet and flange. |

Additional contacts at the feet, plate and toolhead bridge were within 0.02 mm of their mating planes. The layout is for inspection and
planning. It does not certify that the entire moving assembly clears throughout its travel.

## Source files and credits

- Supply outlines and mounting positions follow Mean Well’s [RSP-500](https://www.meanwell.com/Upload/PDF/RSP-500/RSP-500-SPEC.PDF)
  and [RS-25](https://www.meanwell.com/Upload/PDF/RS-25/RS-25-SPEC.PDF) drawings. The controller uses
  the [Octopus](https://github.com/bigtreetech/docs/blob/master/docs/Octopus.md) footprint.
- The [enclosure](../parts/electronics-enclosure/) supplied the Octopus and Mean Well clips. The
  layout relieves the rounded clip seats slightly where they meet the square rail lips. The
  [custom carriers](../parts/electronics-enclosure/din-relay-holder/) use their intended post-shrink
  dimensions. The [SSD mounts](../parts/electronics-enclosure/ssd-din-mount/) use the side bars.
  Original print files are unchanged. The original relay clip licence remains unknown.
- Dr. Lorincz Robert's [Orbiter v2.0 mockup](https://www.orbiterprojects.com/orbiter-v2-0/) is licensed
  CC BY-NC-SA. The layout uses the standard STEP model, meshed and grouped by material. Overlapping
  volumes were trimmed, the hub mesh was closed and the latch pivot diameter was reduced by 1.5% to
  avoid a tangent edge. Internal bearing balls and other hidden details are omitted.
- [ZeroG Hydra 5 Plus](https://github.com/ZeroGDesign/Hydra/tree/6add44f/CAD) supplied the selected
  STEP solids for the frame, inside wedges, TR8 nuts, moving bed, Z cable chain, motion hardware
  and electronics bay. The donor 2040s were
  reoriented, the deck and Z drives raised, and the X rail and carriage rotated onto the front.
  SolidCraft healed the eight vent sections, three arms, rear motor mount and hotend fan rotor.
- ZeroG [Nebula](../parts/nebula/), [electronics enclosure](../parts/electronics-enclosure/) and
  stanciuandrei_’s [AWD](../parts/awd/) with the repo’s shoulder-screw edits. ZeroG and derived
  geometry retain [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- Voron Design [Chariot](../parts/chariot/) and [DownDraft](https://github.com/VoronDesign/voron-downdraft/tree/4fac99e/CAD),
  plus this build’s [duct and faceplate changes](../parts/downdraft/), GPL-3.0. The blower shells were
  joined for this layout. The Chariot and skirt corner meshes were simplified for display.
- The [filler bars](../parts/bottom-ring-filler/), [spacer](../parts/hydra/thrust-bearing-spacer/)
  and [TPU feet](../parts/tpu-feet/) follow the local designs. See the [repo provenance notes](../README.md#licence)
  before redistribution.
