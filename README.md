# Dr. Nefario

> **[Dr. Nefario has moved to Gitea](https://git.farh.net/farhoodlabs/printer-drnefario).**
> This GitHub repository is an archived snapshot. For current build notes, print files and CAD,
> visit the [project on Gitea](https://git.farh.net/farhoodlabs/printer-drnefario) or clone it with
> `git clone https://git.farh.net/farhoodlabs/printer-drnefario.git`.

![SolidCraft rendering of the planned Dr. Nefario build, with four XY motors, the DownDraft toolhead above the gold Hydra bed and the electronics bay below](cad/assembly.png)

[Full-size render](cad/assembly.png) · [SolidCraft views](cad/README.md) · [Build status](docs/print-build.md) · [Printable parts](#parts-in-this-repository)

Dr. Nefario is a ZeroG Mercury One.1 rebuild on an Ender 5 Plus-size frame. Four motors drive the
CoreXY gantry, and three independent lead screws level the Hydra bed. The build combines parts from
two earlier Mercury printers, thebrain and pinky, with frame components from ZeroG’s Nebula.

The render shows the planned assembly. The [build table](docs/print-build.md) tracks which parts are
printed, installed and wired.

- **Build** · [Print plates](docs/print-build.md#plate-index) · [Hardware and assembly](docs/print-build.md#hardware-and-assembly) · [Wiring](docs/print-build.md#stepper-wiring) · [Commissioning](docs/print-build.md#commissioning)
- **Design** · [Frame measurements](docs/frame-geometry.md) · [CAD views and fit checks](cad/README.md) · [Design decisions](docs/decisions.md) · [Part files](parts/)
- **Build history** · [Dated notes](docs/notes.md) · [thebrain](docs/thebrain.md) · [pinky](docs/pinky.md) · [Mercury motion tests](docs/mercury-one-motion.md)

An [earlier plan for a 250 mm Voron 2.4](docs/voron-2.4-250-plan.md) used the same name. Its notes
cover the Octopus, CAN, Eddy Duo, Chariot and DownDraft.

There is no Klipper configuration for drnefario yet. The shared macro files it will use are in
[farhoodliquor/printer-configs](https://git.farh.net/farhoodliquor/printer-configs). The Mercury machines' own
config files left that repository on 2026-12-17 and are in its history: the last commit that has them is the
parent of `0eca167`.

State on 2026-12-29. **The machine is being built, and nothing on this page was seen on it by anyone but the
owner.** "Decided" means the owner chose it; it does not mean bought or fitted. Where the state of something is
not known, the page says so.

## What it is for

The owner, 2026-12-02: "i'm looking to use the p1s to make something ultimately WAY better than it, i'm
rebuilding my zerog with hydra, the goals for the first build are size, speed, and consistent first layer
leveling/quality via kinematic bed leveling + sensors".

- Its place in the fleet: "the zerog will be size but at as extreme a quality as achievable with a 0.6mm+
  nozzle" (2026-12-02).
- It prints PLA and PETG in the open: "this isnt' an abs printer" (2026-12-11). No chamber and no enclosure
  are planned.
- Its own printed parts are ABS, printed on the owner's Bambu P1S.
- The owner is "trying to add up every single marginal gain I can within the construct of the build"
  (2026-12-05).

## The machine

| | | Source and state |
|---|---|---|
| Base | ZeroG Mercury One.1, CoreXY, on an Ender 5 Plus-size frame. Bed about 370 mm square | the donors |
| Frame | Bottom ring with 2040 side extrusions and 2020 front and rear. Printed bars fill the 20 mm step. Both upper sides are 600 mm 2020s, as on Nebula. | Bottom sides fitted by 2026-12-12. Owner confirmed both upper sides installed on 2026-12-29. |
| Side plates | Each outside face has corner plates at both front joints and the lower rear joint, and a T-plate at the upper rear joint | the owner, 2026-12-28 |
| Rear plates | T-plates at both ends of the rear centre 2020. The layout also shows flat plates at the two upper rear corners | the owner, 2026-12-28. The outer corner plates are an assumption |
| Inside corner wedges | Four, one at each upper corner, [front](cad/front-inside.png) and [rear](cad/rear-inside.png) | the owner, 2026-12-28. The model uses Hydra's 2020 brackets |
| X and Y drive | All-wheel drive with four motors, two per belt | [X beam, X and Y rails, four motors, pulleys and idlers installed](docs/print-build.md#x-and-y-motion) as of 2026-12-29. Both belts pending. |
| Rear motor mounts | ZeroG's stock towers with Nebula's bottoms, in the stock position | decided 2026-12-04 |
| Front motor mounts | stanciuandrei_'s front AWD mounts, recut for this build | decided 2026-12-07 |
| X carriage | Voron Chariot, on an MGN12 rail on the front face of the X extrusion, with four belt ends coming to it | agreed 2026-11-29; the rail's place by the owner, 2026-12-04 |
| Z | Hydra with three lead screws, one motor each, [brass Oldham couplers](cad/oldham.png) at the nuts and a thrust bearing between each motor and its coupler | All three drives installed as of 2026-12-29. [Stepper wiring](docs/print-build.md#stepper-wiring) pending. |
| Z cable chain | [Rear Z drive to bed arm](cad/z-chain.png) | Installed as of 2026-12-29. The illustrated routing and link count are provisional. |
| Bed | Hydra bed on three points with a 1000 W mains heater | Bed and heater installed as of 2026-12-29. Exact models, wiring and testing unconfirmed. |
| Toolhead | Voron DownDraft with two 5015 blowers (GDSTime, 8500 rpm) | [Installation pending](docs/print-build.md#toolhead-hardware) as of 2026-12-29 |
| Extruder | Orbiter 2, on hand | 2026-12-19: "seems like i should just use the orbiter as is" |
| Hotend | Not settled in these notes. A Dragon HF is on hand (2026-11-29); the owner spoke of a Dragon Ace on 2026-12-01; DownDraft's `Dragon_Mount.stl` is in the owner's print project. A Phaetus Dragonfly BMO is also on hand | |
| Probe | BTT Eddy Duo, set to USB, also the Z endstop. No nozzle-touch pin: Hydra leaves no place for one | decided 2026-12-11 |
| Extra switches | Two on X and two or four on Y, read as buttons, for measuring travel, lost steps and racking | planned 2026-12-11 |
| Faceplate | [ZeroG Orbits](parts/downdraft/front-mount-zerog/), one multicolour print in black with grey accents | the owner, 2026-12-28 |

### Motors and drivers

| Where | Motor | From |
|---|---|---|
| A and B, four motors | OMC 17HM19-2004S: 0.9°, 2.0 A, 46 N·cm, 24 mm shafts | thebrain, which had four |
| Z, three motors | Three of pinky's four 1.8°, 2.5 A motors: two Fabreeko Honey Badger 42HS48-25044A and two LDO 42STH48-2504AC | pinky. Which three is not recorded |
| Extruder | The Orbiter 2's own | |

- [Stepper wiring](docs/print-build.md#stepper-wiring) as of 2026-12-29 is pending for all four XY motors,
  the three Hydra Z motors and the Orbiter 2.
- On 2026-12-29 the owner selected four TMC5160T Pros for XY and three TMC2209s for Hydra Z.
  The [suggested Octopus layout](docs/print-build.md#suggested-octopus-v11-socket-layout) leaves one socket
  spare. The Orbiter runs from the Fly SHT42.
- From the AWD mod's own README, for the config when it is written: the bearing stacks and pulleys on the X
  joints are turned over, the X and Y motors swap and reverse, and the two front motors are `stepper_x1` and
  `stepper_y1`. An extra switch never becomes an endstop of its own for one AWD motor.
- thebrain's same motors on one pair of TMC2209 at 1.35 A ran clean to 400 mm/s and 10,000 mm/s² on 2026-11-27
  ([`docs/thebrain.md`](docs/thebrain.md)).

### Electronics and power

| | | Source |
|---|---|---|
| Controller | BTT Octopus V1.1. The owner gives its MCU as an STM32F446 | the owner, 2026-11-25; it is in the enclosure picks of 2026-12-03 and the relay plan of 2026-12-20 |
| Toolhead board | Mellow Fly SHT42 on CAN, the board both donors used. It carries the X endstop and the accelerometer | 2026-12-06 (its mount), 2026-12-11 |
| CAN interface | Mellow FLY-UTOC, USB to CAN | 2026-12-20 (its holder) |
| Host | A Raspberry Pi with its holes drilled out for M3, booting from an SSD, on wired Ethernet | the owner, 2026-12-11 and 2026-12-21 |
| 24 V supply | Mean Well RSP-500-24 on the right | the owner, 2026-12-02 and 2026-12-28 |
| 5 V for the Pi | Separate Mean Well RS-25-5 on the right. This replaces the earlier Tobsun plan | decided 2026-12-28 |
| Bed power | Mains through an [Inkbird SSR at the back right](cad/inkbird.png) on a 40 × 40 mm heatsink with two 2510 fans | 2026-12-21. Rear position requested 2026-12-28 for bed lead reach |
| Switching | Both supplies stay on with the main switch. One 30 A module controls the bed AC feed, the other controls Octopus DC. A 10 A relay controls the toolhead feed. | [Both 30 A modules on hold](docs/print-build.md#relay-contact-checks) for contact identification and rating checks, 2026-12-29. |
| DIN rails | [Two front to back](cad/din-rails.png), aluminium, 10.37 mm deep by the owner's caliper. The layout divides the bay into thirds for now | Depth measured 2026-12-05. Count and direction confirmed 2026-12-28 |
| [Proposed electronics layout](cad/README.md#rear-relay-layout) | [Front to rear](cad/rear-relays-plan.png) on the left is Pi over SSD, DC relay, Octopus, 10 A relay and FLY-UTOC. Right is RS-25-5, RSP-500-24, AC relay and Inkbird. Both PSU terminal blocks face front. | All mains on the right. [Fit study](cad/rear-relays.sc) updated 2026-12-29. Physical and thermal checks pending. |
| Bay airflow | One [4010 intake](cad/fan-intake.png) at the front of each DIN rail and one [4020 exhaust](cad/fan-exhaust.png) at the rear | The owner specified fan sizes and duties on 2026-12-28. The model assumes front-to-back airflow |
| Bay | ZeroG's printed electronics enclosure under the frame with Ender 5 Plus skirt, 38 mm feet and a switched IEC inlet. The layout assumes 3 mm cut panels. | Stock-size bottom panel installed as of 2026-12-29. Deck panel status unconfirmed. |
| Rear connections | Looking from the front, the power switch is on the back right leg and the Ethernet keystone on the back left. Both face rearward. | the owner, 2026-12-28 |
| Already there, by the owner's word | A camera with fixed lighting, a filament motion sensor, a metered smart plug, backups | 2026-12-11 |

What BigTreeTech's documents say about the Octopus V1.1 (MCU and crystal, CAN on PD0/PD1, the firmware build)
is in [`docs/voron-2.4-250-plan.md`](docs/voron-2.4-250-plan.md) under "Controller". The chip's marking on the
owner's board has not been read.

## Software

- Nothing is installed or written for drnefario in these notes: no host set-up, no config, no slicer presets.
- The owner's rule for every printer: mainline Klipper or Kalico, no other fork (2026-12-07). Both donors ran
  Kalico `v2026.11.00`.
- The donors' slicer profiles and the standard test piece are described in
  [`docs/mercury-one-motion.md`](docs/mercury-one-motion.md). They were for a 0.6 mm nozzle on other mechanics.

## Whose designs these are

| Part | By | Where | Licence |
|---|---|---|---|
| Mercury One.1 | ZeroG | [github.com/ZeroGDesign/MercuryOne](https://github.com/ZeroGDesign/MercuryOne) | CC BY-NC-SA 4.0 |
| Hydra | ZeroG | [github.com/ZeroGDesign/Hydra](https://github.com/ZeroGDesign/Hydra) | CC BY-NC-SA 4.0 |
| Nebula | ZeroG | [github.com/ZeroGDesign/Nebula](https://github.com/ZeroGDesign/Nebula) | CC BY-NC-SA 4.0 |
| Electronics enclosure | ZeroG | [docs.zerog.one](https://docs.zerog.one/manual/build/electronics_enclosure/printed_files) | CC BY-NC-SA 4.0 |
| Front AWD motor mounts | stanciuandrei_ | [his fork of ZeroG's UserMods](https://github.com/Stanciu-Andrei/UserMods/tree/main/Mercury_One/stanciuandrei_/AWD_Mod/AWD_MotorMounts_Front) | taken as CC BY-NC-SA 4.0, see the folder |
| Chariot X carriage | Voron Design | [github.com/VoronDesign/voron-chariot](https://github.com/VoronDesign/voron-chariot) | GPL-3.0 |
| DownDraft toolhead | Voron Design | [github.com/VoronDesign/voron-downdraft](https://github.com/VoronDesign/voron-downdraft) | GPL-3.0 |
| DIN rail holder for a relay module | Printables model 390059 | [printables.com/model/390059](https://www.printables.com/model/390059-din-rail-holder-for-cheap-chinese-relay) | not known |
| TPU foot | "Enderwire TPU foot v3", from the owner's download | not recorded | not known |

The owner on ZeroG's parts, 2026-12-02: they are CC BY-NC-SA 4.0, and anything made from them "must inherit" it.

## Print status

Use the **[print and build table](docs/print-build.md)** to track each part from printing to installation.
Jump to [frame and motion](docs/print-build.md#frame-and-motion), [toolhead](docs/print-build.md#toolhead),
[electronics bay](docs/print-build.md#electronics-bay) or [hardware and assembly](docs/print-build.md#hardware-and-assembly).

On 2026-12-29 the owner confirmed the skirt, stepper mounts, XY joints and both filler pairs
were **installed**. The [rear fillers need measurement and adjustment](docs/frame-geometry.md#rear-filler-fit).
The DIN rail drop brackets are **printed and ready**.

## Parts in this repository

| Folder | What | State |
|---|---|---|
| [`parts/hydra/`](parts/hydra/) | ZeroG's Hydra printed parts, unchanged: three arms, three Z motor mounts, the Mini Tanks and three small parts. The owner's Bambu Studio project for the arms and mounts. A thrust bearing spacer drawn for this build | Spacer **printed** in ABS, fits (2026-12-07). Left and right mounts on the frame by 2026-12-12. All three Z drives **installed** by 2026-12-29. |
| [`parts/nebula/`](parts/nebula/) | The two Nebula stepper tower bottoms, unchanged | Rear stepper mounts **installed**. Exact bottom variant unconfirmed. |
| [`parts/awd/`](parts/awd/) | stanciuandrei_'s front AWD motor mounts: the stock parts, two recut sets (for 5 mm shoulder screws, and for plain M3 screws with sleeves) and the script that makes them | The bottoms of one set were printed on 2026-12-08 from a wrong file and scrapped; the files were corrected that day. Front mounts **installed**. The project uses shoulder screws. Confirm the fitted variant. |
| [`parts/chariot/`](parts/chariot/) | Voron's Chariot X carriage: the whole repository | Main mount and front plate are on the print project's plates. Printing not recorded |
| [`parts/downdraft/`](parts/downdraft/) | DownDraft's two 5015 fan mounts changed for the GDSTime blower's taller outlet. Its low front mount with the ZeroG mark and a two-colour pattern, and again with a drawing of Dr. Nefario. Its umbilical mount with holes for the Fly SHT42 | The left fan mount was **printed** on 2026-12-02 in an earlier version. The files as they are now: not recorded as printed |
| [`parts/electronics-enclosure/`](parts/electronics-enclosure/) | ZeroG's enclosure set from its configurator, unchanged. Drop brackets recut for the 10 mm rail. 40 mm fan mounts. A skirt centre piece made into a cable passthrough. A two-colour centre logo. Clip-on DIN holders for the relays, the UTOC, the 5 V converter, the Pi and the SSR. Two shelved panel designs. The owner's print project for the whole build | Skirt **installed** and DIN rail drop brackets **printed and ready** (2026-12-29). The 30 A relay holder was **printed** twice in ABS in earlier versions. The second fitted worse. The holders as they are now, with hex nuts, are unprinted. |
| [`parts/bottom-ring-filler/`](parts/bottom-ring-filler/) | Printed bars that fill the 20 mm step above the front and rear bottom extrusions | Both pairs **installed** (2026-12-29). Front fits. Rear still short, pending [measurement and adjustment](docs/frame-geometry.md#rear-filler-fit). |
| [`parts/endstop-mount/`](parts/endstop-mount/) | A mount for a lever-switch endstop board on 2020 extrusion, for the extra switches | Unprinted |
| [`parts/tpu-feet/`](parts/tpu-feet/) | A 35 mm TPU foot for an M5 screw | Unprinted |

Carried over on 2026-12-28 from [farhoodliquor/printers](https://git.farh.net/farhoodliquor/printers)
(`parts/drnefario/` at commit `fe9b735`), file for file, with three READMEs corrected for the new paths. Four
things were only on the owner's computer until now and are in a repository for the first time: the relay
holders (`parts/electronics-enclosure/din-relay-holder/`), the recut 5020 fan bracket
(`parts/electronics-enclosure/din-drop-bracket-10mm-rail/`), the TPU foot and the owner's print project
(`parts/electronics-enclosure/electronics-enclosure.3mf`).

### Not here

- **Anything about the network or accounts.** Host names, addresses and tokens stay on the host.
- **A configuration.** None exists yet.
- **The rest of the upstream designs**: ZeroG's CAD (`Hydra_5Plus.zip`, Nebula's frame drawings), DownDraft's
  other parts, CAD and manual, and the parts of each repository this build does not print. Each folder's README
  names the commit it was taken at.
- **The donors' host files** (their `printer.cfg`, saved values, Moonraker files). The values that mattered are
  copied into their notes.

## Licence

- This repository's own work (notes, scripts, the thrust bearing spacer, the endstop mount, the bottom-ring
  filler, the 40 mm fan mounts, the glass deck brackets): GPL-3.0, see `LICENSE`.
- `parts/hydra/`, `parts/nebula/`, `parts/awd/` and `parts/electronics-enclosure/` hold ZeroG's files and parts
  made from them: CC BY-NC-SA 4.0. Each folder says what was changed.
- `parts/chariot/` and `parts/downdraft/` are Voron Design's, GPL-3.0.
- The [SolidCraft layout](cad/README.md#source-files-and-credits) includes an adaptation of Dr. Lorincz Robert's
  Orbiter v2.0 mockup, CC BY-NC-SA. The assembly notes list the other source models.

### Open questions about sources and licensing

- `parts/electronics-enclosure/din-relay-holder/`: made from Printables model 390059, whose licence is not known.
- `parts/electronics-enclosure/din-drop-bracket-10mm-rail/`: a recut of a file whose page is not recorded.
- `parts/tpu-feet/`: a redraw of a foot whose author is not recorded.
- `parts/downdraft/front-mount-zerog/`: GPL-3.0 geometry carrying ZeroG's mark, which comes from CC BY-NC-SA
  material.
- `parts/downdraft/front-mount-nefario/`: a drawing of a film character.
- `parts/electronics-enclosure/electronics-enclosure.3mf`: holds cable duct parts and a foot whose source is
  not recorded.
