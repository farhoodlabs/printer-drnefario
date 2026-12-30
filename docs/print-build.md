# Dr. Nefario print and build table

Updated **2026-12-29** for the Mercury One.1 AWD rebuild with Hydra Z. Left and right are viewed from the front.

[Prints](#frame-and-motion) · [Toolhead](#toolhead) · [Electronics](#electronics-bay) · [Plate index](#plate-index) ·
[Assembly](#hardware-and-assembly) · [Fasteners](#fasteners-and-bearings) · [Motors](#stepper-wiring) ·
[Other wiring](#electrical-connections) · [First power and motion](#commissioning)

**Installed** — both bottom 2040 sides, both 600 mm upper sides, bottom panel, skirt, front and rear fillers,
stepper mounts, XY joints, X beam and rail, both Y rails and carriages, four XY motors, pulleys, idlers,
all three Hydra Z drives, bed, heater and Z cable chain.
**Still to install on XY** — both [GT2 belts](#x-and-y-motion) and the [toolhead](#toolhead-hardware).
**Fit open** — [measure and adjust the rear fillers](frame-geometry.md#rear-filler-fit).
**Printed / ready** — DIN drop brackets.
**Steppers wired** — 0 of 8. The heater's installation is confirmed. Its wiring and test status are unknown.

## Next work

| Order | Work | Ready to move on when |
|---|---|---|
| 1 | Measure and adjust both rear fillers | Record the left and right gaps at the M3 ends separately. Adjust as needed and recheck fit and screw alignment. |
| 2 | Check the installed Z stacks and XY mounts | Label the Z motors, record screw lead and check couplers, bed leads and chain bend. Verify AWD hardware and XY joint orientation. |
| 3 | Dry-fit the bay on the two rails | Check the [front Pi/SSD mount](../cad/front-stack.png), PSU heat clearance, relay terminals, rear fan screws and bed cable reach. |
| 4 | Fit the toolhead and both belts | Choose the hotend and sensor. Check Chariot, ducts, Orbits and Eddy clearance. Route both belts and secure all four ends. |
| 5 | Map both relay boards before wiring | [Bench-test both 30 A modules](#relay-contact-checks). Verify ratings, map each harness and record tests. |

These are suggested work steps. **—** means unconfirmed, including whether a part needs printing.
**Unprinted** applies to the current revision. A group confirmation does not identify every variant.
Record partial sets by count or position. Date progress in the [build log](notes.md#the-log).

Plate numbers refer to the saved Bambu projects for the [enclosure](../parts/electronics-enclosure/electronics-enclosure.3mf)
(**E**) and [Hydra](../parts/hydra/hydra.3mf) (**H**). A plate number only locates a part.
See [print settings](notes.md#printing-the-parts) and [SolidCraft fit checks](../cad/README.md#checks-and-unresolved-fits).

## Frame and motion

| Part | Need | Plate | Print | Fit | Installed | Build notes |
|---|---:|---|---|---|---|---|
| [DIN rail drop brackets](../parts/electronics-enclosure/din-drop-bracket-4010-fan/) | 4 | — | **Printed / ready** | — | — | Two per rail. Check front 4010 and rear 4020 clearance. |
| [Skirt](../parts/electronics-enclosure/skirt/) | 1 set | E1–3 | Printed | — | **Yes** | Rear switch and Ethernet hardware tracked separately. |
| Stepper mounts | 1 group | H1, E6, E9 | Printed | — | **Yes** | XY and Z mounts installed. Confirm the front AWD [mount variant](#stepper-mount-sets). |
| [XY joints](../cad/assembly.png) | 2 pairs | — | Printed | — | **Yes** | Left and right, top and bottom. Check AWD bearing stack orientation. |
| [Front fillers](../parts/bottom-ring-filler/Filler_Front_x2.stl) | 2 | — | Printed | Fits | **Yes** | Fit confirmed Dec 13. |
| [Rear fillers](../parts/bottom-ring-filler/Filler_Rear_Lying_x2.stl) | 2 | — | Printed | **Rework** | **Yes** | Previously about 0.75 mm short. [Measure both installed gaps](frame-geometry.md#rear-filler-fit), adjust and recheck. |
| [Front joining plate](../parts/bottom-ring-filler/Joining_Plate.stl) | 1 | — | — | — | — | Spans the centre joint. |
| [TPU feet](../parts/tpu-feet/) | 4 | — | Unprinted | — | — | Check M5 alignment under the skirt corners. |
| [Thrust bearing spacers](../parts/hydra/thrust-bearing-spacer/) | 3 | E6 | Printed | Fits | — | 8.6 mm version confirmed Dec 7. Count the fitted spacers. |
| [Hydra arms](../parts/hydra/Arms/) | 3 | H2 | — | — | — | Left, right and rear. |
| [Mini Tanks](../parts/hydra/Mini_Tanks/a_MGN9C_12x5.stl) | 3 | E5 | — | — | — | Print the file once. It contains all three tanks. |
| [Z chain end](../parts/hydra/Misc/Chain_End.stl) | 1 | — | — | — | — | Chain installed. Confirm the actual end piece and bend. |
| [Hydra cable tie and triple Wago holder](../parts/hydra/Misc/) | As routed | — | — | — | — | Optional. Check the installed bed harness before printing. |
| [Extra switch mounts](../parts/endstop-mount/) | 4 or 6 | — | Unprinted | — | — | Two on X, two or four on Y. First pair at the rear of Y. |

### Stepper mount sets

The owner [confirmed installation](notes.md#the-log) of the stepper mounts on Dec 29. The exact printed variants remain unconfirmed.

| Position | Parts | Plate | Check |
|---|---|---|---|
| [Hydra Z](../parts/hydra/Stepper_Mounts/) | Left, right, rear | H1 | All three installed. [Stepper wiring](#stepper-wiring) pending. |
| [Front AWD](../parts/awd/#the-two-recut-sets) | Two bottoms and two tops | E6, E9 | Mounts installed. Identify shoulder screws or M3 sleeves. The Dec 8 bottoms were scrapped. |
| [Rear towers](../parts/nebula/) | Two Nebula bottoms with stock tops | E6 bottoms | Mounts installed. Check the tail holes against the upper extrusions. |

## Toolhead

| Part | Need | Plate | Print | Fit | Installed | Build notes |
|---|---:|---|---|---|---|---|
| [Chariot carriage and front plate](../parts/chariot/) | 1 each | E8 | Unprinted | — | **No** | Check the MGN12H block bevel. |
| [Chariot clamp](../parts/chariot/carriage_clamps/carriage_clamp_04i.stl) | 1 | — | Unprinted | — | **No** | Start with 0.4 mm interference. |
| [Belt clips](../parts/chariot/#what-to-print) | 2 | — | Unprinted | — | **No** | Two clips for the four belt ends. |
| [Eddy Duo mount](../parts/chariot/probe_mounts/) | 1 | — | Unprinted | — | **No** | **Check height first.** The CAD position hits both ducts and extends below the nozzle. |
| [DownDraft 5015 mounts](../parts/downdraft/) | 2 | E8 | Unprinted | — | **No** | Current 38 mm outlets, left and right. The Dec 2 left print was an earlier revision. |
| [ZeroG Orbits faceplate](../parts/downdraft/front-mount-zerog/) | 1 | E8 | Unprinted | — | **No** | One multicolour print, black with grey inlay. Check against the right duct. |
| [ZeroG diffuser and mask](../parts/downdraft/front-mount-zerog/#what-is-here) | 1 each | — | — | — | **No** | Clear or natural diffuser and opaque mask. Check the matching LED carrier. |
| [SHT42 umbilical mount](../parts/downdraft/umbilical-sht42-mount/) | 1 | — | Unprinted | — | **No** | Check connector access and tail clearance. |
| [SHT42 spacers](../parts/downdraft/umbilical-sht42-mount/PCB_4mm_Spacer_x2.stl) | 4 | — | Unprinted | — | **No** | One 4 mm spacer per file despite the x2 suffix. |
| Hotend mount | 1 | E8 | — | — | **No** | Confirm hotend before printing the Dragon mount on E8. |

## Electronics bay

**Proposed [DIN rail layout](../cad/README.md#rear-relay-layout), front to back.** Each relay sits immediately in front of the device it switches.

- **Left** — [Pi over SSD](../parts/electronics-enclosure/pi-ssd-din/) → **30 A DC relay → Octopus** → **10 A relay → FLY-UTOC/toolhead**.
- **Right** — RS-25-5 → RSP-500-24 → **30 A AC relay → Inkbird SSR**. Both PSU terminal blocks face front.

Both supplies stay powered with the main switch on. Keep all mains hardware and wiring on the right.
Only low-voltage power and signals cross to the left. The second 10 A relay is a spare.
**Hold both 30 A modules for [contact checks](#relay-contact-checks).** The printed labels conflict with the owner's test.

**Check E4 before reprinting.**
It includes the old 5020 brackets and M2.5 Pi mounts. Use the 40 mm fan brackets and the M3 Pi-over-SSD trial instead.
E4 also mirrors the [left RS-25-5 mount](../parts/electronics-enclosure/DIN-RS-25-5-Left.stl) for the other side.
That part is 16.25 mm high. The separate [right mount](../parts/electronics-enclosure/DIN-RS-25-5-Rig_heatset.stl)
is 11.25 mm high.

| Part | Need | Plate | Print | Fit | Installed | Build notes |
|---|---:|---|---|---|---|---|
| [Inkbird holder and fan shroud](../parts/electronics-enclosure/din-relay-holder/DIN_SSR_40x40x20_2510fans.stl) | 1 | — | Unprinted | — | — | Rear right. Check the 20 mm sink height and bed lead reach. |
| [30 A relay holders](../parts/electronics-enclosure/din-relay-holder/DIN_relay_30A.stl) | 2 | — | Unprinted | — | — | Octopus DC and bed AC. Check both board patterns. Earlier prints predate the hex nuts. |
| [RSP-500-24 mounts](../parts/electronics-enclosure/) | 2 | E4 | — | — | — | Behind the 5 V supply, terminal block facing front. |
| [RS-25-5 mounts](../parts/electronics-enclosure/) | 1 pair | E4 | — | — | — | Front right, terminal block toward the intake. Confirm which mount fits. |
| [Pi over SSD prototype](../parts/electronics-enclosure/pi-ssd-din/) | 1 pair | — | Rev B unprinted | — | — | Front left at Y −180 mm. Original print failed. Re-slice both revised arms at 0.20 mm. Check drive and connector clearance. |
| [Octopus mounts](../parts/electronics-enclosure/) | 2 | E4 | — | — | — | Left, between the DC relay and the toolhead relay. |
| [UTOC holder](../parts/electronics-enclosure/din-relay-holder/DIN_UTOC.stl) | 1 | — | Unprinted | — | — | Rear left, behind the 10 A relay. Check USB and CAN access. |
| [10 A relay holder](../parts/electronics-enclosure/din-relay-holder/DIN_relay_10A.stl) | 1 | — | Unprinted | — | — | Immediately in front of UTOC. Check the 45 × 20 mm hole pattern. |
| [Enclosure clips](../parts/electronics-enclosure/#what-is-here) | 4 pairs | E4 | — | — | — | Four bases and four tops. |
| [2020 cable ties](../parts/electronics-enclosure/2020_Cable_Tie_x3.stl) | As routed | — | — | — | — | Check harness routing before selecting a quantity. |
| Low-voltage raceway | 7 pairs | E7 | — | — | — | Project has five 150 mm and two 110 mm rails with covers. Confirm routing. |
| High-voltage raceway | 6 pairs | E10 | — | — | — | Project has four 150 mm and two 90 mm rails with covers. Confirm routing. |

The stack takes the place of the [separate Pi holder](../parts/electronics-enclosure/din-relay-holder/DIN_Pi.stl)
and [SSD side mounts](../parts/electronics-enclosure/ssd-din-mount/) for the fit trial. Keep those as alternatives.

## Plate index

Counts are placed objects in the saved projects. The enclosure has 78 and Hydra has 6.
An object can contain several parts. Check the selection before sending any plate to the printer.

| Plate | Objects | Contents | What to check |
|---|---:|---|---|
| E1 | 8 | 2 plain feet, 1 switch foot, 1 Ethernet foot, 3 logo centres and 1 passthrough | Skirt installed. Rear right switch and rear left Ethernet face back. |
| E2 | 4 | 2 right 455 sections, 1 plain left 438 and 1 left 438 IEC section | Check inlet and switch clearances independently. |
| E3 | 4 | 2 left 455 and 2 right 438 sections | Complete the two long sides and both ends with E2. |
| E4 | 20 | 4 old 5020 brackets, 2 RSP, 2 Octopus, 2 RS-25, 2 M2.5 Pi parts and 4 clip pairs | Select parts individually. Verify the mirrored RS-25 half. |
| E5 | 1 | All 3 Mini Tanks in one object | Check existing Hydra parts first. |
| E6 | 7 | 2 front AWD bottoms, 2 rear Nebula bottoms and 3 thrust spacers | Shoulder-screw variant. Check the printed set. |
| E7 | 14 | 5 × 150 and 2 × 110 mm raceways, each with a lid | Confirm low-voltage runs. |
| E8 | 6 | 2 ducts, Dragon mount, carriage, front plate and Orbits assembly | Main on filament 1 in black, inlay on 2 in grey. Keep them together. |
| E9 | 2 | Left and right front AWD tops | Match the E6 bottoms. |
| E10 | 12 | 4 × 150 and 2 × 90 mm raceways, each with a lid | Confirm high-voltage runs. |
| H1 | 3 | Z stepper mounts, left, right and rear | All three installed. |
| H2 | 3 | Hydra arms, left, right and rear | Check actual parts before repeating. |
| H3 | 0 | Empty | No print. |

## Hardware and assembly

Quantities are build targets. [On hand](notes.md#what-is-on-hand-as-far-as-it-was-said) reflects the owner's
reports. Count before ordering. **Installed** records physical mounting only. The individual Hydra checks
remain open where only the assembly was confirmed. Do not add these detail rows to the parent quantity.

### Frame, skirt and panels

| Assembly | Need | Supply | Installed | Build check |
|---|---:|---|---|---|
| Bottom 2040 side extrusions | 2 | On hand | **Both** | Bottom faces level with front and rear 2020s. |
| Front and rear bottom 2020s | 2 | Donors | — | Check front joint, rear filler length and centre upright. |
| Main uprights and upper crossbars | 1 set | Donors | — | Check diagonals and squareness at both ends. |
| Upper 600 mm side extrusions | 2 | On hand | **Both** | Check [rear tower landing](frame-geometry.md#the-top-side-extrusions-and-the-rear-motor-towers). |
| Rear extension cross brace | 1 spare | On hand | — | Confirm whether used between the extended tails. |
| Angled side corner plates | 6 | — | — | Per side, front upper, front lower and rear lower. |
| Side T-plates | 2 | — | — | One per side at the upper rear joint. Check angled shoulders. |
| Rear middle 2020 and T-plates | 1 + 2 | — | — | One T at each end of the centre upright. |
| Inside upper wedges | 4 | — | — | [Front pair](../cad/front-inside.png) and [rear pair](../cad/rear-inside.png). Check guide clearance. |
| Outer rear corner plates | 2 possible | CAD only | — | Confirm whether separate flat plates are used in addition to the wedges. |
| Bottom panel | 1 | On hand | **Yes** | Stock size. Keep the printed panel alternatives shelved. |
| [Hydra deck panel](../parts/electronics-enclosure/skirt/5plus/5Plus_Hydra_TopPanel.dxf) | 1 | — | — | Confirm cutouts, actual thickness and clearance above electronics. |
| Rear power switch | 1 | — | — | Right leg, facing back. Check [retention tabs](../cad/README.md#checks-and-unresolved-fits). |
| Ethernet keystone | 1 | — | — | Left leg, facing back. Check latch and internal plug space. |

### X and Y motion

| Assembly | Need | Supply | Installed | Build check |
|---|---:|---|---|---|
| Y guides and carriages | 2 sets | Donors | **Yes** | Record rail lengths, align the pair and check travel. |
| Y rear rail stops | 2 | — | — | One at the back of each Y rail. Check carriage retention at the extensions. |
| X beam and front MGN12 guide | 1 set | Donors | **Yes** | Confirm rail and block fit. The drawing uses a 450 mm X rail. |
| Rear stepper mounts | 2 | Mixed | **Yes** | Verify tower hardware and stock belt positions. |
| Front AWD stepper mounts | 2 | Mixed | **Yes** | Confirm screw type and check free idler rotation before belts. |
| XY joints | 2 sets | — | **Yes** | Verify bearing stacks and pulleys are flipped for [AWD routing](../parts/awd/README_stanciuandrei.md#belt-paths). |
| OMC 17HM19-2004S | 4 | Donors | **Yes** | Four matching 0.9°, 2.0 A motors with 24 mm shafts. Identify each corner before wiring. |
| Motor pulleys | 4 | — | **Yes** | Verify 20T GT2 fit on all four shafts and align each pair to its belt. |
| XY idlers | 1 set | On hand | **Yes** | Check free rotation and alignment with both belt paths. |
| 6 mm GT2 belts | 2 | — | **No** | [Lower](../parts/awd/IMAGES/BottomBeltPath.png) and [upper](../parts/awd/IMAGES/TopBeltPath.png). The 2,372 mm model loop excludes clamp take-up. Measure before cutting. |
| Primary X and Y endstops | 1 per axis | — | — | X on the Fly board. Confirm Y input and trigger locations. |
| Diagnostic lever switches | 4 or 6 | — | — | Two X and two or four Y. Leave clearance before hard stops. |

### Hydra and bed

| Assembly | Need | Supply | Installed | Build check |
|---|---:|---|---|---|
| Hydra Z drives | 3 | On hand | **All 3** | Left, right and rear mechanically installed. [Stepper wiring](#stepper-wiring) pending. |
| Z guide rails and blocks | 3 sets | Donors | — | Record fitted lengths and usable travel. [Hydra sizes](frame-geometry.md#what-hydra-asks-for) are reference values. |
| Z motors | 3 | Donors | **All 3** | Identify each installed 1.8°, 2.5 A motor. Record the model and physical position for each socket. |
| Motor couplings and thrust bearings | 3 each | Mixed | — | Check 5-to-8 mm couplings, bearing seats and 8.6 mm spacers at each motor. |
| TR8 screws and four-hole nuts | 3 sets | On hand | **3 screws** | Measure travel per turn on each. Verify nut orientation and length. |
| [Brass Oldham couplers](../cad/oldham.png) | 3 | On hand | — | Check both sliding directions, mounting hardware and rear chain clearance. |
| Bed arm guides and supports | 3 sets | — | — | Inspect the three arm attachments, MGN9C guides and Mini Tanks. |
| Bed plate | 1 | On hand | **Yes** | Record dimensions, thickness and three support coordinates. |
| Magnetic layer and print sheet | 1 set | — | — | Confirm actual surface, retention and usable probe area. |
| Bed heater | 1 | On hand | **Yes** | 1,000 W mains heater. Identify exact model, sensor and thermal protection. |
| [Z cable chain](../cad/z-chain.png) | 1 | On hand | **Yes** | Check anchors, bend radius and lead slack through full Z travel. |

### Toolhead hardware

| Assembly | Need | Supply | Installed | Build check |
|---|---:|---|---|---|
| Chariot on X carriage | 1 set | — | **No** | Check block bevel, belt entry and clamp interference. |
| Orbiter 2 | 1 | On hand | **No** | Check filament path, drive alignment and access to the lever. |
| Hotend and matching mount | 1 | Choice open | **No** | Dragon HF and Dragonfly BMO on hand. Confirm fit before using the Dragon mount. |
| Nozzle, heater and temperature sensor | 1 each | — | **No** | Record nozzle diameter, heater rating and sensor type for the selected hotend. |
| Hotend cooling fan | 1 | — | **No** | Confirm fan size, voltage and airflow after hotend selection. |
| GDSTime 5015 blowers | 2 | On hand | **No** | 8,500 rpm pair. Check both outlets and the right duct against Orbits. |
| BTT Eddy Duo | 1 | On hand | **No** | **Resolve before homing.** Source bracket intersects both ducts and projects below the nozzle. |
| Mellow Fly SHT42 | 1 | On hand | **No** | Check revision, spacers, board plugs and umbilical travel. |
| Logo lighting | 1 set | — | — | Verify carrier, ZeroG diffuser and opaque mask if fitted. |
| Filament motion sensor | 1 | On hand | — | Check feed path and mounting location. |

### Electronics and cooling

| Assembly | Need | Supply | Installed | Build check |
|---|---:|---|---|---|
| [Aluminium DIN rails](../cad/din-rails.png) | 2 | On hand | — | Front to back, 10.37 mm deep. Spacing at thirds is provisional. |
| Front 4010 intake fans | 2 | — | — | One per rail. Check blade and skirt clearance. |
| Rear 4020 exhaust fans | 2 | — | — | One per rail. Check screw clearance to the UTOC carrier and Inkbird. |
| Right rear Inkbird SSR | 1 | On hand | — | Check bed lead reach through the rear chain and actual module rating. |
| SSR heatsink and 2510 fans | 1 + 2 | On hand | — | Confirm 40 × 40 × 20 mm sink and rear exhaust clearance. |
| Right 30 A bed relay | 1 | On hand | — | Hold for contact mapping. Confirm AC load rating, enclosure and terminal protection. |
| Right front RS-25-5 | 1 | — | — | Pi supply, terminals forward. Check mount and wire bends near the intake screws. CAD gap along Y is 5.06 mm. |
| Right RSP-500-24 | 1 | On hand | — | Terminals toward the 5 V supply. Verify ventilation and cable access across the 10.5 mm gap. |
| Left front Pi 4 and SATA SSD | 1 each | On hand | — | Shared mount at Y −180 mm. Check SATA adapter, USB, Ethernet and intake screws. |
| Left 30 A Octopus relay | 1 | On hand | — | Hold for contact mapping. Marked 30 A at 30 VDC. Verify module limits and inrush. |
| Left BTT Octopus V1.1 | 1 | On hand | — | Try Y +30 mm. Read MCU marking and confirm board revision. |
| TMC5160T Pro modules | 4 | Selected | — | XY, SPI. Check availability, revision, heatsinks and airflow. |
| TMC2209 modules | 3 | On hand | — | Z, UART. Reserve one driver per motor. |
| Left rear FLY-UTOC | 1 | On hand | — | Behind the 10 A relay. Check USB access, CAN route and exhaust clearance. |
| Left 10 A toolhead relay | 1 | On hand | — | Immediately in front of the UTOC. Check access and DC switching rating. |
| Touchscreen, camera and lighting | As selected | Mixed | — | Confirm which devices are going on this printer. |

## Fasteners and bearings

Use these to sort hardware by assembly. **—** means the count on hand has not been checked.
The two AWD screw options are alternatives. This list covers documented fits, not a complete purchasing BOM.

| Assembly | Hardware for the set | Counted | Selection or fit check |
|---|---|---|---|
| [Bottom fillers](../parts/bottom-ring-filler/) | M5 × 30 at the raised motor mounts, M3 × 18 and T-nuts at the filler ends | — | Check engagement at the rear M3 ends. |
| [TPU feet](../parts/tpu-feet/) | 4 M5 screws and 4 washers | — | Confirm screw length against the corner stack. |
| [Front AWD common](../parts/awd/#the-two-recut-sets) | 16 F695, 24 × 1 mm shims, 2 × 5 × 30 mm pins | — | Use the recut stack quantities. Check the filed idlers and free movement. |
| [AWD shoulder version](../parts/awd/shoulder-screw-mounts/) | 8 shoulder screws, 5 mm diameter × 40 mm shoulder with M3 thread | — | E6 and E9. Check head diameter and motor thread depth. Small heads may need 8 extra shims. |
| [AWD M3 alternative](../parts/awd/m3-screw-mounts/) | 8 M3 × 45 socket heads, 8 flat washers, 12 sleeves of 3 mm ID × 5 mm OD × 6 mm | — | Use only with the matching M3 version. |
| [Chariot inserts and clips](../parts/chariot/BOM.md) | 16 inserts with Eddy, 2 MakerBeam XL T-nuts, 2 M3 washers, 1 cable tie | — | Includes the two probe inserts. Check chosen probe bracket. |
| [Chariot button heads](../parts/chariot/BOM.md) | 2 M3 × 6, 4 M3 × 8, 2 M3 × 20 | — | Reduce the M3 × 8 count to 2 if using the probe kit low-profile screws. |
| [Chariot socket heads](../parts/chariot/BOM.md) | 8 M3 × 8, 4 M3 × 16, 2 M3 × 30 and 1 M2 × 10 self-tapper | — | Check DownDraft-specific substitutions at the front plate. |
| [SHT42](../parts/downdraft/umbilical-sht42-mount/#fitting) | 4 M3 inserts, 4 M3 × 10 button heads and 4 printed spacers | — | Insert from the front. Verify board clearance on the 31 mm square. |
| [Extra switches](../parts/endstop-mount/) | Per switch, 1 countersunk M3 × 10 and T-nut, 2 M3 × 8 and hex nuts | — | Multiply by the final switch count. |
| [DIN drop brackets](../parts/electronics-enclosure/din-drop-bracket-4010-fan/) | 8 M5 × 10 and 8 T-nuts | — | Two frame fixings per bracket. |
| [Bay fans](../cad/README.md#placement-decisions) | 8 M3 × 16 front, 8 M3 × 25 rear, 16 M3 nuts | — | Check actual fan thickness and access to captive nuts. |
| [Inkbird and shroud](../parts/electronics-enclosure/din-relay-holder/#with-two-2510-fans) | 2 M4 × 30 with nuts for the 20 mm sink, 8 M3 × 14 for the fan pair | — | Verify sink thickness and fan corner holes. |
| [Relay and UTOC carriers](../parts/electronics-enclosure/din-relay-holder/#screws) | M3 × 8 for 30 A and UTOC, M3 × 10 for 10 A, M3 hex nuts | — | Match actual boards and test nut insertion. |
| [Pi over SSD](../parts/electronics-enclosure/pi-ssd-din/#first-fit) | 4 M3 × 4 for SSD, 4 M3 × 10 and 4 M3 hex nuts for Pi | — | Verify the drive's permitted side screw depth before assembly. |

## Stepper wiring

| Drive | Wired | Remaining | Selected driver |
|---|---:|---:|---|
| XY AWD | 0 of 4 | 4 | 4 × [TMC5160T Pro](https://neo.bttwiki.com/en/docs/accessories-docs/tmc-driver/tmc-5160-t-pro/), SPI |
| Hydra Z | 0 of 3 | 3 | 3 × [TMC2209](https://neo.bttwiki.com/en/docs/accessories-docs/tmc-driver/tmc-2209/), UART |
| Orbiter 2 extruder | 0 of 1 | 1 | Fly SHT42 onboard driver |
| **Total** | **0 of 8** | **8** | **7 StepSticks on the Octopus, 1 socket spare** |

### Suggested Octopus V1.1 socket layout

Group the drivers by interface for easy jumper checks. The owner selected the modules on 2026-12-29.
Socket assignments are provisional. Use the [standard Octopus V1.1 pin map](https://github.com/Klipper3d/klipper/blob/master/config/generic-bigtreetech-octopus-v1.1.cfg).

| Socket | Motor | Module | Interface | Location or label | Wired | Tested |
|---|---|---|---|---|---|---|
| 0 | X | TMC5160T Pro | SPI | Rear, identify belt | No | — |
| 1 | Y | TMC5160T Pro | SPI | Rear, identify belt | No | — |
| 2 | X1 | TMC5160T Pro | SPI | Front, pair with X | No | — |
| 3 | Y1 | TMC5160T Pro | SPI | Front, pair with Y | No | — |
| 4 | Z | TMC2209 | UART | Position and motor unknown | No | — |
| 5 | Z1 | TMC2209 | UART | Position and motor unknown | No | — |
| 6 | Z2 | TMC2209 | UART | Position and motor unknown | No | — |
| 7 | Spare | — | — | Leave free | N/A | N/A |
| Fly SHT42 | Extruder | Onboard | On toolboard | Orbiter 2 | No | — |

Use the four OMC 17HM19-2004S motors for XY. For Z, match left, right and rear to the actual
[donor labels](../README.md#motors-and-drivers), Honey Badger 42HS48-25044A or LDO 42STH48-2504AC.
Leave the TMC2240s out of this build.

- [ ] Disconnect power and USB before setting [socket jumpers](https://neo.bttwiki.com/en/docs/board-docs/octopus-series/octopus/octopus-hardware/).
  Check module orientation and airflow over all seven heatsinks.
- [ ] Connect X1 to just one MOTOR2 header. [Both headers share driver 2](https://neo.bttwiki.com/en/docs/board-docs/octopus-series/octopus/).
  Keep the three Hydra motors independently driven for levelling.
- [ ] Record the [Z motor models](../README.md#motors-and-drivers) and positions before tuning current.
- [ ] Verify sense resistors against the actual modules. [BTT specifies 0.075 Ω](https://neo.bttwiki.com/en/docs/accessories-docs/tmc-driver/tmc-5160-t-pro/) for the TMC5160T Pro V1.0.
  The [AWD example](../parts/awd/README_stanciuandrei.md) uses 0.022 Ω for different hardware.

## Electrical connections

Track each harness separately. A dash means its condition is unknown. Record partial progress by position.
The [power plan](decisions.md#electronics-and-power) keeps both AC inputs on the main switch. The right relay cuts
bed power upstream of the Inkbird. Separate left relays control the Octopus and toolhead DC feeds.
Verify control sources and default states. The standard Octopus V1.1
uses a shared motor rail. Keep the seven sockets on the planned 24 V supply. See the
[board manual](https://github.com/bigtreetech/BIGTREETECH-OCTOPUS-V1.0/blob/master/BIGTREETECH_Octopus_EN_updated_0719.pdf)
and [revision notes](https://github.com/bigtreetech/BIGTREETECH-OCTOPUS-V1.0/blob/master/Hardware/readme.txt).

| Area | Connection | Wired | Tested | Record or check |
|---|---|---|---|---|
| Mains | Inlet, switch and protection | — | — | Verify ratings, strain relief, insulation and overcurrent protection before energizing. |
| Mains | Protective earth | — | — | Verify continuity to frame, bed and exposed metal requiring bonding. |
| Bed | Heater, Inkbird and 30 A AC relay | — | — | Hold for relay mapping. Check independent thermal protection, contact ratings and shutdown behavior. |
| Bed | Temperature sensor | — | — | Identify sensor and input. Check reading with the heater off. |
| Supplies | RSP-500-24 and RS-25-5 | — | — | Both AC inputs stay on with the main switch. Verify protection and outputs. Keep mains on the right. |
| Controller | Octopus logic and motor feeds | — | — | Label both power inputs separately. Check fusing and polarity. |
| Relays | 10 A relay for UTOC / toolhead | — | — | Identify the switched 24 V feed. Record the control pin, default state and what stays powered over USB. |
| Relays | 30 A DC relay for Octopus | — | — | Hold for relay mapping. Verify load and inrush, terminal ratings, fusing, both Octopus feeds and USB backfeed. |
| Cooling | Front 4010 and rear 4020 pairs | — | — | Record fan ratings, outputs and airflow direction at all four locations. |
| Cooling | Two Inkbird 2510 fans | — | — | Check both spin and move air through the fins. |
| Host | RS-25-5 to Pi 4 | — | — | Check power connection and voltage under load. |
| Host | SSD adapter and Ethernet | — | — | Verify SSD boot and wired link through the rear-left keystone. |
| Host | Pi to Octopus | — | — | Confirm host link, board ID and power arrangements. |
| Toolhead | Pi USB to UTOC, CAN to Fly SHT42 | — | — | Verify connectors, termination, toolboard supply and communication. |
| Toolhead | Eddy Duo USB to Pi | — | — | Verify USB selection and independent device ID. |
| Toolhead | Hotend heater and sensor | — | — | Match the installed hotend, heater rating, sensor and outputs. |
| Toolhead | Hotend fan and two 5015s | — | — | Check fan ratings and each output independently. |
| Toolhead | Umbilical and strain relief | — | — | Check plugs, slack and snag points at all four corners. |
| Inputs | Primary X and Y switches | — | — | Confirm both states and input assignments before homing. |
| Inputs | Extra X and Y switches | — | — | Record each button input. Check Y DIAG jumpers and travel margins. |
| Inputs | Filament motion sensor | — | — | Record pin and verify detection. |
| Options | Display, camera and lights | — | — | Track only the selected accessories and logo lighting. |

## Relay contact checks

**Hold both boards.** Each has two NC markings and one COM marking. The owner's initial test
contradicts the labels. Leave the loads disconnected until the contacts and ratings are verified.

1. Isolate each board from the printer and mains. Photograph the contact block and label the three
   positions 1, 2 and 3 in that photo. Use a separate record for each board.
2. With no external voltage on any contact, check continuity across 1–2, 1–3 and 2–3.
   Record the closed pair with the coil off. Repeat with only the documented, isolated low-voltage
   control input active. Release it and verify the original pair closes again.
3. For a changeover relay, the terminal shared by both closed pairs is COM. The other terminal
   closed at rest is NC. The other terminal closed when energized is NO. If the pattern is missing,
   inconsistent or fails to return, leave the unit out of service.
4. Label the verified positions. Confirm the [module's switching limits](decisions.md#electronics-and-power)
   independently. Continuity establishes contact identity only.

| Proposed duty | Photo / ID | Off pair | On pair | Released pair | COM | NC | NO | Mapping |
|---|---|---|---|---|---|---|---|---|
| Right · bed AC | — | — | — | — | — | — | — | Hold |
| Left · Octopus DC | — | — | — | — | — | — | — | Hold |

See [Fluke's continuity precautions](https://media.fluke.com/23c824f0-c035-4004-a823-b2e30170f480_original%20file.pdf#page=13)
and [TE's contact definitions](https://www.te.com/en/products/relays-and-contactors/electromechanical-relays.html).

## Commissioning

Follow the [agreed configuration notes](notes.md#agreed-for-the-config-when-it-is-written),
[Voron electrical guidance](https://docs.vorondesign.com/build/electrical/) and
[Klipper configuration checks](https://www.klipper3d.org/Config_checks.html).
Keep the mains heater isolated until its electrical and protective checks are complete.

| Stage | State | Acceptance check |
|---|---|---|
| 01 Mechanical inspection | Open | Check frame square, belt paths, fasteners, travel limits, chain motion and harness clearance. |
| 02 Electrical inspection | Hold | Verify both contact maps, module and wiring ratings, mains separation, grounding, protection, PSU cooling and independent bed cutoff. |
| 03 Host and firmware | Open | Choose Klipper or Kalico, confirm MCU marking, SSD boot, backups, host links and board IDs. |
| 04 Driver communication | Open | Check each SPI and UART driver, current settings, cooling and actual motor assignment. |
| 05 Sensors and shutdown | Open | Verify ambient readings, real endstops, Eddy response and emergency shutdown before motion or heating. |
| 06 Motor direction | Open | With owner approval, check each drive and AWD pairing before coordinated motion. Account for the reversed belt routing. |
| 07 Homing and limits | Open | Resolve Eddy height first. Verify homing direction and record usable X, Y and Z ranges. Check all probe points. |
| 08 Heating and cooling | Open | Verify heater and sensor pairing, fan operation and thermal shutdown. Tune each heater only after its checks pass. |
| 09 Hydra levelling | Open | Confirm lead and support coordinates, calibrate Eddy drift and offset, run Z tilt and verify repeatability. |
| 10 Mesh and first layer | Open | Mesh at a stable temperature. Test centre and corners. Recheck Z offset after nozzle changes. |
| 11 Extrusion and motion | Open | Calibrate Orbiter feed, flow and pressure advance. Check belt balance and input shaping with the SHT42 accelerometer. |
| 12 Baseline and backups | Open | Record travel, full-step layer increment, temperatures and switch baselines. Save configuration and first-print results. |

Optional follow-up work includes three bottom Z reference switches, a health report and a belt comparison.
Keep the extra switches as measurement inputs with one primary homing input per axis.
