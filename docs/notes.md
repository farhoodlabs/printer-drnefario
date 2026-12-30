# drnefario: notes

The running log for drnefario. The machine had no notes file before 2026-12-28; this one was written that day
from the working sessions of 2026-11-25 to 2026-12-21 and from the part READMEs. From here on it is the file to
keep up.

**No one but the owner has seen the machine.** It has no host set up in these notes and nothing was ever read
from it. What is said about it is what the owner said, on the date given, or what was read from a file, and is
marked that way. The reasons behind each choice are in [`decisions.md`](decisions.md); dimensions are in
[`frame-geometry.md`](frame-geometry.md).

How to keep it useful: date every measurement and say how it was taken; mark anything read from a file and not
checked on the machine as unverified; once there is a host, copy the values that live only on it (the
`SAVE_CONFIG` block) here, so they survive a dead boot drive.

## Names

- **drnefario** since 2026-12-17: "pinky and the brain are dead, disassembled to make zerog which we should
  rename to drnefario". Before that the build was called "the zerog", and its parts folder was `parts/zerog/`.
- The name Dr. Nefario was first given, on 2026-11-29, to a Voron 2.4 that was to be built from the same two
  machines. That plan is "dead for now" (2026-12-17); it is kept as
  [`voron-2.4-250-plan.md`](voron-2.4-250-plan.md).
- The fleet is named after Despicable Me: Gru (a Bambu P1S, the printer that makes drnefario's parts), Stuart
  (a Bambu A1 mini), kevin (a RatRig V-Minion), bob (a Voron V0) and drnefario.

## The two donors

thebrain and pinky were Ender 5 Plus machines converted to ZeroG's Mercury One. Their own notes are
[`thebrain.md`](thebrain.md), [`pinky.md`](pinky.md) and [`mercury-one-motion.md`](mercury-one-motion.md). What
they bring to drnefario:

| From | What |
|---|---|
| Both | The frames and gantries, MGN12 rails, 6 mm GT2 belts (thebrain's were new on 2026-11-24), a Mellow Fly SHT42 toolhead board each, a Raspberry Pi 4 each, a 24 V supply each, relays, Neopixel strips, a Logitech C930e (thebrain) |
| thebrain | Four OMC 17HM19-2004S motors (0.9°). An 800 × 480 touchscreen. A Dragon HF, by the owner's word |
| pinky | Two Honey Badger 42HS48-25044A and two LDO 42STH48-2504AC motors (1.8°) |

Things measured on them that still matter:

- thebrain's four motors on TMC2209 at 1.35 A ran clean to 400 mm/s and 10,000 mm/s² (2026-11-27).
- Both machines ignored very small Y moves (about ±0.04 mm on thebrain, ±0.07 mm on pinky). Friction in Y
  against the stiffness of the drive; the 0.9° motors followed smaller moves. How to measure it is in
  `mercury-one-motion.md`. Worth repeating on drnefario as a first health check.
- A missed probe drove thebrain's bed into its toolhead on 2026-11-22, because Z was allowed 15 mm below zero.
- thebrain's USB boot drive failed on 2026-11-25 and its host had to be rebuilt; kevin's did the same on
  2026-12-07. drnefario's host boots from an SSD.

## The log

**2026-11-25.** The owner ordered two TMC2240 drivers for the Octopus V1.1, then meant for pinky. The Octopus
already carries TMC2209s and its MCU is an STM32F446 (the owner).

**2026-11-27.** A BTT Eddy was on order. The owner's build list for pinky that day: a cast bed plate, Voron's
DownDraft toolhead, a Dragon HF, an Orbiter 2, two 5015 blowers at 8500 rpm. Their aim: "at or above bambu
quality prints in monocolor but not necessarily as fast".

**2026-11-28.** The Eddy arrived: an Eddy Duo, which a switch sets to USB or CAN.

**2026-11-29.** The two Mercury machines were to become one Voron 2.4 at 250 mm, named Dr. Nefario. Decided
through that day and kept by the build that followed: DownDraft with two 5015s, the Orbiter 2, Voron's Chariot
carriage, the Eddy Duo, all-wheel drive with thebrain's four 0.9° motors, pinky's 1.8° motors on Z, the Octopus
V1.1 with a Pi. By evening the owner was unsure ("i kind of want something really big") and raised Hydra on the
ZeroG instead: "i have almost all of it, the bed is the biggest piece i was missing". A cast 377 × 370 × 8 mm
Hydra plate for the Ender 5 Plus was found at one seller that day ($137.75); whether one was bought is not
recorded.

**2026-12-01.** The owner spoke of "the zerog build" as a Hydra, with a Dragon Ace hotend. Motors: "probably
makes more sense to use the 0.9 x 4 for the AWD gantry and the 1.8 for Z".

**2026-12-02.** The direction, in the owner's words: "i'm rebuilding my zerog with hydra, the goals for the
first build are size, speed, and consistent first layer leveling/quality via kinematic bed leveling + sensors".
- DownDraft in its dual-5015 form with GDSTime 5015 blowers. The left fan mount, printed in ABS, came off the
  plate three times until the bed went to 100°C and the fan down; the settings are under "Printing the parts".
- Hydra's bill of materials read. The owner asked about 450 mm Z rails in place of 500 mm.
- Power: a Mean Well RSP-500 and a bed heated from the mains, with more toolheads "eventually".
- A Phaetus Dragonfly BMO turned up in the owner's parts.
- The owner on keeping parts: "i want the parts kept in this repo". On ZeroG's licence: its parts are
  CC BY-NC-SA 4.0 and what is made from them "must inherit" it.

**2026-12-03.** The owner built ZeroG's electronics enclosure set with its configurator (Ender 5 Plus skirt,
38 mm feet, switched IEC inlet, mounts for an RSP-500, an RS-25-5, an Octopus and a Pi) and made the Bambu
project for the Hydra arms and motor mounts. A printed bottom panel and brackets to carry the old glass bed as
the deck were drawn and shelved the same day: "i think i'm just going to order the panel". The DownDraft front
mount with the ZeroG mark was started.

**2026-12-04.** "lets get this in the repo": Chariot. A set of rear towers that sit inside the frame was tried
and dropped. The owner's X carriage is on the front of the X extrusion. Decided: 600 mm top side extrusions
and Nebula's tower bottoms; the bottom ring stays as it is because "i already ordered the bottom". The owner's
motors have 24 mm shafts. Of the front mount patterns only Orbits is kept, with its colour made deeper because
"the layers bleed a little at this depth". A Dr. Nefario front mount was drawn; the first try was rejected
("you didn't actually put him on it"), the second has not been answered.

**2026-12-05.** Z: brass Oldham couplers at the nuts and a thrust bearing above each motor, no anti-backlash
nut. The DIN rail is aluminium and 10.37 mm deep; the 5020 fan drop bracket was recut for it. A skirt centre
piece became a cable passthrough.

**2026-12-06.** Thrust bearing spacer made and printed at 8 mm, then asked for at 8.5 and 8.6 mm. DownDraft's
umbilical mount got holes for the Fly SHT42.

**2026-12-07.** "spacer is good". AWD front mounts: the owner's shoulder screws had an M4 thread and cannot go
into the motors; two recut sets were made, one for the right shoulder screws (the owner began ordering M3-thread
ones, 5 mm shoulder, 40 mm long) and one for plain M3 screws on sleeves. The bottoms are 0.3 mm shorter to bring
their posts level with the rear towers'. The owner measured the stack of two F695 bearings and three shims at
10.75 mm and has shims of 1 mm and 0.5 mm only. They asked what stops them using a Trident gantry and
concluded: "Zero g seems to be the right answer, back to that awd setup". On firmware: "no kipper forks other
than kalico".

**2026-12-08.** The owner printed both AWD bottoms; they were scrap, because the files kept a raised boss on
the fifth axis that the owner had said to remove. Corrected that day. The toothed idlers for that axis hit the
mount's pillar, so the owner filed their flanges to 15.5 mm: "filing was the right call".

**2026-12-09.** The owner's print project for the build was saved (`parts/electronics-enclosure/electronics-enclosure.3mf`):
ten plates in black and grey.

**2026-12-11.** Extra limit switches planned, as measuring points. The Eddy Duo goes on USB: "we're moving to a
btt eddy connected via usb". Z homes on the Eddy. No chamber, and "this isnt' an abs printer". Already there by
the owner's word: a camera with fixed lighting, wired Ethernet, a filament motion sensor, a metered smart plug,
backups, and an SSD for the host. Room temperature is to come from a home-automation sensor near the printer.
The endstop mount was drawn, and drawn again upside down after the owner said the first was a poor design for
printing. Power, as described that day: line through a switch and a relay to both the 500 W supply and the
bed's SSR; the bed is 1000 W at 110 V.

**2026-12-12.** The bottom ring has 2040 sides. Filler bars were drawn for the gaps, with the owner correcting
two measurements from the build. 40 mm fan mounts for the bay.

**2026-12-13.** The front fillers "fit good". The rear ones, printed standing, came off the bed near the end;
the file now prints lying down. TPU feet drawn.

**2026-12-15.** The lying rear fillers are 0.75 mm short: ABS shrink along the length.

**2026-12-17.** thebrain and pinky are taken apart. The build is named drnefario. The Voron plan is dead for
now. The repositories moved to git.farh.net and the Mercury config files were removed from `printer-configs`.
Boards on hand that day, by the owner's list: an SKR 2, two SKR Picos, the Octopus V1.1 and a Manta M8P.

**2026-12-18.** ZeroG's plain drop bracket recut for the 10 mm rail. Relays talked through: an Omron-style
MY2NJ is only good as a pilot for a contactor; the owner has two 5 V, 10 A relay modules.

**2026-12-19.** A Wristwatch G2 extruder was weighed against the Orbiter 2: "seems like i should just use the
orbiter as is".

**2026-12-20.** The Pi is fed from a 24 to 5 V converter on the main supply, not from a 5 V supply of its own.
The supply's mains input is no longer switched by a relay; one relay switches mains into the bed's SSR, and
the 24 V side goes through relays, the UTOC on its own. DIN holders made for the 30 A relay, the UTOC and the
EA50-5V converter, first with self-tapping pilots, then with square nuts, then with hex nuts ("hex nuts would
be better"), and their clips redrawn to the rail standard. Two side mounts for the SSD.

**2026-12-21.** DIN holders for the Pi (the owner drilled its holes out for M3) and the 10 A relay. A holder for
the bed's SSR on a 40 × 40 mm heatsink, then with a shroud for two 2510 fans, redrawn once after the owner
called the first shroud's shape weird. The bed is 1000 W.

**2026-12-28.** Notes and parts moved to this repository.

**2026-12-29.** The owner confirmed the DIN rail drop brackets, skirt, stepper mounts and XY joints
are [**printed and ready**](print-build.md#frame-and-motion). Both 600 mm upper side extrusions, the bottom
panel, all three Hydra Z drives, the bed, heater and Z cable chain are [installed](print-build.md#hardware-and-assembly).
The owner reported that [no steppers are wired yet](print-build.md#stepper-wiring).
The four OMC 0.9° motors stay on XY. The owner chose four TMC5160T Pros for XY and three TMC2209s
for Hydra Z. The TMC2240s are tentatively reserved for another build.

**2026-12-29.** The owner proposed stacking the Pi above its 2.5-inch boot drive. The
[two shared DIN brackets](../parts/electronics-enclosure/pi-ssd-din/) have a separate SolidCraft
fit study and an ABS test slice.

**2026-12-29.** The owner confirmed the skirt, XY joints, stepper mounts and both front and rear
filler pairs are [installed](print-build.md#frame-and-motion). The rear fillers are still short.
[Measure each installed gap](frame-geometry.md#rear-filler-fit), adjust and recheck the fit.

**2026-12-29.** The owner confirmed the [X beam and rail, both Y guides and carriages, four XY
motors, pulleys and idlers](print-build.md#x-and-y-motion) are installed. Both GT2 belts and the
toolhead remain to install. Stepper wiring is still 0 of 8.

**2026-12-29.** The owner proposed moving the UTOC to the rear left for toolhead access and
keeping the Inkbird at the rear right for bed lead reach. Each has its switching relay immediately
in front. The [separate rail study](../cad/README.md#rear-relay-layout) uses the shared Pi/SSD
mount farther forward. These are dry-fit positions. The second 10 A relay's load is open.

**2026-12-29.** The revised [bay layout](../cad/README.md#rear-relay-layout) puts the Pi over
the SSD at the front left. All mains stays on the right. Both supplies remain on with the main
switch. The two 30 A relay positions are for the Inkbird AC feed and the Octopus DC feed.
One 10 A module stays with the UTOC. The other is spare.

**2026-12-29.** The owner reports 30 A at 30 VDC on the relays. The board markings show two NCs
and a COM. Initial testing contradicts the labels. [Map both boards separately](print-build.md#relay-contact-checks)
before wiring. No terminal identities or load ratings have been verified.

**2026-12-29.** The owner clarified the [right rail layout](../cad/power.png). The RS-25-5 stays
at the front, followed by the RSP-500-24. Both supplies and their mounts turn 180° in their original
footprints so both terminal blocks face the front intake. Cable access remains unverified.

**2026-12-29.** The owner reported an unusable Pi/SSD arm print. The four Pi pads started
on unsupported shelves. [Revision B](../parts/electronics-enclosure/pi-ssd-din/#print-revision)
slopes the pad undersides, pitches the screw hole roofs and steps the SSD recesses for
0.20 mm layers. The revised pair has been sliced. Printing and fit remain unverified.

## What is on hand, as far as it was said

Not an inventory: nothing was counted.

- **Installed:** 2040 bottom sides, 600 mm upper sides, stock-size bottom panel, skirt, XY joints,
  stepper mounts, front and rear fillers, X beam and rail, both Y guides and carriages, four XY motors,
  pulleys, idlers, Hydra Z, bed, heater and Z chain. Rear filler fit remains open.
- **Frame and motion:** both donors' frames and gantries; a spare cross
  brace; three or four 1.8° motors and four 0.9° motors; F695 bearings and shims of 1 mm and 0.5 mm; toothed
  idlers with flanges filed to 15.5 mm; brass Oldham couplers and thrust bearings; MGN12 rails, some of them
  450 mm.
- **Toolhead:** an Orbiter 2; a Dragon HF; a Phaetus Dragonfly BMO; two GDSTime 5015 blowers (8500 rpm); the
  BTT Eddy Duo; a Mellow Fly SHT42.
- **Electronics:** a BTT Octopus V1.1 with eight TMC2209; two TMC2240 (ordered 2026-11-25); a Mellow FLY-UTOC;
  a Raspberry Pi 4 and an SSD; a Mean Well RSP-500; a Tobsun EA50-5V; an Inkbird SSR with a 40 × 40 heatsink;
  two 30 A relay modules and two 10 A ones, Winsinn 2510 fans and 10.37 mm aluminium DIN rail.
- The owner was ordering shoulder screws for the AWD mounts on 2026-12-07.
- **Not known:** the bed plate and its heater's make; the lead screws; the hotend that will be fitted; which
  parts are printed beyond those in the [print and build table](print-build.md).

## Printing the parts

- Printer: the owner's Bambu P1S (Gru), 0.4 mm nozzle. Process `Voron`: 0.2 mm layers, 0.4 mm lines, 4 walls,
  5 top and bottom layers, 40% infill. A copy with an 8 mm brim, `Voron Brim`, exists for parts with little
  bed contact.
- Filament `ABS (Overture) @Gru`: nozzle 260°C, bed 100°C, part fan 0 to 20%. With the bed at 90°C and Bambu's
  ABS fan defaults the left DownDraft fan mount came off the plate three times.
- ABS shrink measured on this build's parts: 0.34% along the bed plane (the rear filler, 2026-12-15). Overture
  publishes no figure and the preset does not compensate. The DIN holders are scaled 1.005 in the bed plane as
  a starting value. Do not scale a part and also set the slicer's shrinkage.
- The owner prints at 0.2 mm layers and wants heights to land on whole layers.
- Two-colour parts go out as Bambu-format 3MF projects and are checked by slicing them and counting the
  filament changes.

## Agreed for the config, when it is written

None of this exists yet. Each motion test needs the owner's go.

- **Probe:** the Eddy Duo with its switch on USB, as its own MCU on the host. Z homes on it; it also does the
  bed tilt and the mesh. Run its temperature drift calibration once, probe at a steady temperature, and set
  the Z offset again after every nozzle change, because it measures the bed and not the nozzle.
- **Toolhead board:** the Fly SHT42 on CAN through the UTOC. The real X endstop stays on it (on thebrain that
  was `head0:PA2`), and both extra X switches can go on it too.
- **Extra switches:** one real endstop per axis. Every other switch is a `[gcode_button]`, read during slow
  moves. The Y switches go on the Octopus's `STOP_n` inputs beside each corner's motor, with the DIAG jumpers
  off. Each needs room before the hard stop.
- **AWD:** `stepper_x1` and `stepper_y1` for the front motors. Never an endstop of its own for one of a pair.
- **A diagnostic routine,** agreed in outline on 2026-12-11: home Z on the Eddy and level the bed; lower the
  bed toward three optional switches at the bottom of the Z arms and record where each triggers; keep the
  first run as the baseline in `save_variables` and report the difference later; fold the X and Y switch
  checks into the same macro.
- **Config-only extras:** temperatures of the MCU, the host, the Eddy and the drivers; a one-command health
  check (temperatures, switch states, driver status, the Eddy's reading, CAN error counts); a belt comparison.
- **Power device:** if a relay is driven from the host, name the Moonraker device `printer`, which the shared
  macros expect, and set `off_when_shutdown: True`, because an SSR fails shorted.
- **Z limits:** keep `position_min` close to zero from the start, and check every probe point before the first
  mesh. See the thebrain incident above.
- **Layer heights:** the owner wants slicer layer heights that are whole full steps of the Z drive, so work the
  full step out from the screws' lead once it is known.
- **Firmware:** mainline Klipper or Kalico. A module added to the tree is third-party code and is to be said
  so. The hybrid CoreXY kinematics file looked at on 2026-12-07 matches mainline's interface and not Kalico's.

## To find out

- The installed bed plate and heater models, the thermistor type and the three mounting point locations.
- The lead of the Z screws; the Z rails' length as fitted; Z travel.
- Which hotend goes on, and its thermistor.
- Whether the cross brace is fitted between the 600 mm top extrusions.
- Which AWD set was printed in the end, and with which screws.
- Whether Chariot fits the X rail and belts, and where the Eddy sits on it.
- The marking on the Octopus's MCU (STM32F446 or STM32F429: the crystal and the firmware build differ).
- What drives the relays, and whether the metered plug sits upstream of everything.
- Which touchscreen, camera and lights go on.
