# Decision record

What was decided for drnefario, who asked for it, why it went the way it did, what was rejected on the way, and
what each claim rests on. Written 2026-12-28, when the build's notes and parts moved into this repository, from
the working sessions of 2026-11-25 to 2026-12-28. It follows the form of the decision record in
[farhoodlabs/printer-kevin](https://git.farh.net/farhoodlabs/printer-kevin).

Dates are local. "The owner" is the machine's owner; words in quotation marks are theirs. Almost everything here
was read, drawn and checked by Claude (an AI model) working with the owner, who built the machine, printed the
parts and corrected the work. **No one but the owner has seen the machine.** Treat every "checked" as "checked
in a model, or on a mesh, by the same hand that drew it" unless the entry says the owner tried the part.

The detail behind each entry (dimensions, what was changed from an upstream file, what was not checked) is in
the README of the part's folder under [`parts/`](../parts/). Dimensions of the frame are in
[`frame-geometry.md`](frame-geometry.md); the day-by-day log is [`notes.md`](notes.md).

### Status words

| Word | Meaning |
|---|---|
| **On the machine** | Fitted, by the owner's word |
| **Printed** | The owner printed it; fit as reported by them |
| **Files only** | Print files exist. Nothing printed, or printing not recorded |
| **Decided** | The owner chose it. Nothing bought or built is implied |
| **Assumed** | A number or position taken from a file, or a default taken, not confirmed by the owner or measured on the machine |
| **Closed** | Considered and dropped. Not to be raised again unless the owner does |

### What every model check rests on

ZeroG's Hydra assembly for the Ender 5 Plus is the model of the frame. It is ZeroG's machine and not the owner's:
the owner's top side extrusions, bottom ring, X rail position and DIN rail all differ from it
([`frame-geometry.md`](frame-geometry.md) has the table). Twice a figure taken from ZeroG's file was wrong for
this frame and the owner's measurement on the build was right (F2).

## Standing instructions that shaped the rest

These came from the owner over the period and apply to work here.

| Instruction | Where it came from | Effect |
|---|---|---|
| Nothing secret in a repository | 2026-12-17 and 2026-12-25, on creating the printer repositories: "nothing secret" | No host names, addresses, user names or credentials in any file. Slicer projects are committed with the account field blank |
| The parts a build uses are kept in the repository, third-party ones included | 2026-12-02: "i want the parts kept in this repo"; 2026-12-26: "you're not the copyright police" | Upstream files are here unchanged, with the source commit in the README. A part's author, page and licence are recorded as credit; what goes in is the owner's decision (R3) |
| What is made from ZeroG's parts carries ZeroG's licence | 2026-12-02: it "must inherit" CC BY-NC-SA 4.0 | The notice, the credit and a list of changes in each such folder |
| No separate `upstream/` folders; only files that get printed, and their source | 2026-12-13: "a weird mess of trying to keep upstream separate, which i never asked for"; 2026-12-07: "Why would you keep a 'wrong folder to avoid'?" | Unchanged upstream files sit beside changed ones. No intermediate or superseded STLs |
| drnefario's own parts are ABS, printed on the P1S. The machine itself prints PLA and PETG | 2026-12-11: "this isnt' an abs printer" | Parts for it are drawn for ABS and scaled for its shrink. No chamber, no enclosure, no high-temperature plans |
| Stack the small gains | 2026-12-05: "trying to add up every single marginal gain I can within the construct of the build" | Offer the cheap marginal options too, checked against the real parts |
| Each printer has its own purpose | 2026-12-02: "the zerog will be size but at as extreme a quality as achievable with a 0.6mm+ nozzle" | Quality before speed here. Do not propose making two machines alike |
| What the owner says is on their machine, or measures on it, beats a bill of materials, a README or a CAD file | 2026-12-08, after two scrapped prints (G2); 2026-12-12 (F2) | Where a document disagrees with the owner, ask in one line. Never overrule it silently, and never write the contradiction into a README as fact |
| Look up a bought part's published dimensions before drawing for it. A standard part is drawn to its standard | 2026-12-20: "make sure to plan for abs shrink and lookup the specs for this relay rather than guessing"; 2026-12-05: "check the spec on aluminium din rail don't just go off my measurement" | Hole patterns from makers' drawings and several listings (E3). The owner is not sent to measure what a standard defines |
| Scaling for shrink is not a fit check | 2026-12-20: "double check the snugness of the fit on the rails too" | Every mating fit is drawn to its printed target size and reported as a number, then the shrink scale is applied |
| Fasteners in printed parts: hex nuts first, then square nuts or self-tapping screws, heat-set inserts last | 2026-12-20: "i prefer hex nuts, square nuts, or self tapping screws, heatsets only where that's the only option" | Nut slots in the DIN holders. Decide how each screw is held, and check the wall round it, before drawing |
| A nut has to go into its slot by hand | 2026-12-22 and 2026-12-26, on another printer's parts | Slot = nut plus 0.6 mm in width and thickness, with a flared mouth. The DIN holders' slots here have only 0.3 mm and are suspect until a print proves them |
| Choose the print orientation first, then shape the part for it. No supports | 2026-12-11: "if the part is upside down you can make a much better printable design" | Compare every flat face for bed contact, overhangs, bridges and hole axes before modelling. A tall thin part standing on a small footprint is out (F2). A part that leans over the bed is not "no supports" |
| Heights land on whole 0.2 mm layers | 2026-12-07 | Post and pocket heights in the AWD mounts and the spacer |
| Before adding material to someone else's mesh, find out what each neighbouring void is for | 2026-12-02 (T2) | The corner between the blower pocket and the screw's head pocket on the fan mounts stays open |
| Decorative work shows the thing asked for | 2026-12-04: "you didn't actually put him on it" | A "character version" depicts the character. Check which way up a part sits from a picture of the assembly before placing artwork |
| Two-colour parts are Bambu-format projects, with inlays flush and deep | 2026-12-04, 2026-12-09 | One object, parts with filament numbers, project settings inside; checked by slicing |
| Pictures show the machine in its own colours, with its neighbours | 2026-12-26, on another printer | Say which colours are placeholders |
| Mainline Klipper or Kalico, nothing else | 2026-12-07: "no kipper forks other than kalico" | S1 |
| Free and already-owned before bought | 2026-12-17: "you're quick to spend my money on silly stuff, what will that really save me" | Suggest a purchase only when asked or when it clearly pays back |
| Fix the cause, do not add machinery round it | 2026-12-19, on another printer | Retune or redraw; no standing workaround to keep an old value valid |
| Act on a directive with a sensible default | 2026-12-02: "i said put them in this repo dude"; 2026-12-11, the endstop mount | Build from what was given, make the unknowns adjustable, list what to check at fitting. Do not hold the work behind questions |
| No changes to a running printer on a remark; motion and probing need the owner's go | 2026-12-17: "i didn't say change it now"; 2026-11-22, the missed probe on thebrain | Report and propose, then wait. Check each probe point and how far Z can go if the probe never triggers |
| Work on the owner's computer runs light | 2026-12-25 | One job at a time, low priority, nothing left in the background; nothing heavy started in the owner's own applications without saying what it costs |

The owner has rated Claude's mechanical design and mechanical fault-finding on this fleet as poor (2026-11-24,
2026-12-18, 2026-12-25, 2026-12-27). The table of mistakes below is long for that reason. Parts drawn here are
unproven until printed and fitted, and a record like this one should say so each time.

## Repository

**R1. A repository for drnefario alone** (2026-12-28, **done**)
- Asked: "put what you know/need to in … printer-drnefario and … printer-bob to match … printer-kevin … we'll
  carry them forward in separate sessions from now on".
- Decided: the README, [`notes.md`](notes.md), [`frame-geometry.md`](frame-geometry.md) and this record, written
  from the sessions; the donors' three notes files and the shelved Voron plan, copied unchanged; `parts/`
  carried file for file from `farhoodliquor/printers` (`parts/drnefario/` at `fe9b735`).
- Also put in, for the first time in any repository: the relay holders, the recut 5020 fan bracket, the TPU
  foot, the owner's print project and the SSD mounts. See R3.
- Left as it was: `parts/drnefario/` and the donors' notes are still in `farhoodliquor/printers`. They were not
  asked to be removed, so they exist twice until that is done.
- Development continues in the public [farhoodlabs/printer-drnefario](https://git.farh.net/farhoodlabs/printer-drnefario) repository on Gitea.

**R2. Upstream's parts are stored here unchanged, in the design's own folders** (2026-12-02 and 2026-12-13, **done**)
- Each folder's README names the repository and commit, and says which files were compared by git blob hash.
- Why not link to upstream instead: the owner's instruction above.

**R3. Files of unknown licence are in** (2026-12-28, **done**; my reading of the owner's rule, not asked for by name)
- In `farhoodliquor/printers`, which is public, four things were kept on the owner's computer and out of the
  repository because their source or licence was not known: the relay holders, the recut 5020 bracket, the TPU
  foot and the owner's print project. That caution was mine. On 2026-12-26 the owner said of the same caution
  on another printer: "this is not a rule" and "you're not the copyright police".
- Decided: they are here, with what is and is not known about each stated in its README and in the README's
  [open questions about sources and licensing](../README.md#open-questions-about-sources-and-licensing).
- The SSD mounts existed only in the owner's downloads folder; their script is lost.

## The build

**B1. Hydra on the ZeroG, and not a Voron** (2026-12-02, **decided**; being built)
- How it got there:
  - 2026-11-25: the idea of making one Voron from thebrain and pinky.
  - 2026-11-29, morning: a Voron 2.4 R2 at 250 mm, named Dr. Nefario: "i don't need huge prints, i just like
    having a project printer, the 370mm size is unwieldy". Worked out in full in
    [`voron-2.4-250-plan.md`](voron-2.4-250-plan.md).
  - 2026-11-29, evening: "i'm still on the fence about the voron i kind of want something really big"; then
    Hydra on the ZeroG: "i have almost all of it, the bed is the biggest piece i was missing".
  - 2026-12-02: "i'm rebuilding my zerog with hydra".
  - 2026-12-17: "the voron 2.4 plan is dead for now", and the ZeroG build takes the name.
- Rejected on the way: the Voron 2.4 (most of a kit to buy: frame, rails, motion, bed, panels); a Trident; a
  RatRig V-Core 4 at 400 ("seems cool", but the owner never prints that big); waiting for Voron's large-format
  machine, which is unreleased.
- **Closed:** the Voron 2.4 at 250 mm, unless the owner reopens it.

**B2. What it is for** (2026-12-02, **decided**)
- "the goals for the first build are size, speed, and consistent first layer leveling/quality via kinematic bed
  leveling + sensors". A nozzle of 0.6 mm or larger. PLA and PETG in the open.
- The owner on a chamber: "high temp prints on a unit this size seem unlikely to be needed and
  expensive/frustrating to do". **Closed:** a heated chamber or an enclosure.

**B3. Four 0.9° motors on A and B, 1.8° motors on Z** (2026-11-29, again 2026-12-01, **decided**)
- The owner, for the Voron: "we're going to do AWD with all 4 of the brains motors and use the pinky ones for
  Z". For the ZeroG, after first thinking of the OMC motors on the Z screws: "probably makes more sense to use
  the 0.9 x 4 for the AWD gantry and the 1.8 for Z though".
- Why: a 0.9° motor halves the full step on a belt (0.1 mm against 0.2 mm) and holds its position about twice
  as stiffly; its cost is torque at speed, which a second motor on each belt gives back. On a lead screw the
  step is already far below a layer.
- Rejected: three of the OMC motors on bob's Z (decided 2026-11-29, undone 2026-12-01 when bob went to Galileo
  drives); buying more of them.
- Evidence: the motor models are from the donors' config comments; the owner confirmed the step angles on
  2026-11-23. **Not measured:** anything on the new drive.

## Frame

**F1. 600 mm top side extrusions, Nebula's tower bottoms, the towers in the stock position** (2026-12-04, **decided**)
- What started it: a set of rear towers that sit inside the frame and support the motor shaft's end
  (Printables 1285738). Read from its files: its bearing needs a shaft of about 27 mm and the owner's are
  24 mm; it is solid where the last 15 mm of each Y rail is, so the nozzle would stop about 11 mm short of the
  print sheet's rear edge.
- The owner's idea: longer top side extrusions, so that the stock towers get extrusion under the part that
  hangs off the back. ZeroG's Nebula does exactly this with 600 mm pieces and its own tower bottoms, which are
  the stock ones with a tail and one more hole.
- The owner: "add the nebula bottoms and drop those supported rear mounts then". Top pieces only: "i already
  ordered the bottom", so the bottom ring, skirt and panels stay stock. Their top pieces are 2020: "it's going
  to be 2020 not 2040".
- **Closed:** the inside-frame towers. Their folder was removed before it was ever committed.
- The bounding boxes and bores come from ZeroG's, Voron's and the tower author's files. The owner confirmed
  both 600 mm pieces installed on 2026-12-29. The tower fit remains unchecked.

**F2. 2040 bottom sides, with printed bars in the gaps** (2026-12-12 to 2026-12-15; front **printed**, fits; rear **printed**, 0.75 mm short)
- The owner reused 2040 for the bottom sides, which gives the bay 20 mm more height and leaves a 20 mm gap
  above the front and rear 2020s. More extrusion was refused: "cutting it alone sucks".
- Decided: two printed bars per gap, with T-slots where the owner asked for them, and solid ends where the
  Hydra motor mounts sit.
- Two corrections from the build: the left and right mounts reach 40 mm out with a screw at 20 mm, not the 60
  and 40 that ZeroG's file gives; and the rear mount straddles an upright with a U cut-out, which listing its
  holes had missed.
- The rear bars, printed standing 218 mm tall on a 20 × 21.5 mm foot, came off the bed. They now print lying
  down, with the top slot only: the owner did not need the side slots, and keeping them would have cost 34
  snap-off tabs per piece.
- Lying, they came out 0.75 mm short: ABS shrink, 0.34%, now along the length. The first answer, a longer
  file, was wrong ("definitely shouldn't be longer"). Decided: the file stays at nominal and the slicer
  compensates.

**F3. Cut panels chosen, printed alternatives shelved** (2026-12-03, **closed**)
- The owner confirmed the stock-size bottom panel installed on 2026-12-29.
- A cut sheet was priced at about $65, so a printed bottom panel in four tiles and brackets to carry the old
  glass bed as the deck were drawn. The owner the same day: "i think i'm just going to order the panel".
- Both designs stay in `parts/electronics-enclosure/` marked shelved. The bottom panel as drawn collides with
  the DIN rails, which was found after it was drawn.

**F4. TPU feet** (2026-12-13, **files only**)
- A redraw of a downloaded foot at 35 mm for M5. How it meets the skirt's feet was not checked.

## X and Y

**G1. All-wheel drive on the ZeroG gantry** (2026-12-07, **decided**)
- The owner asked what stops them using Voron's Trident gantry on this frame. Measured from Voron's CAD: Y
  travel comes out within a few millimetres of the ZeroG's, its front idlers sit where the owner's front cross
  extrusion is, and it needs other rails. The owner: "Zero g seems to be the right answer, back to that awd
  setup".
- Also looked at: the same author's hybrid CoreXY mod (two more motors on Y only). It needs a kinematics file
  that matches mainline Klipper's interface and not Kalico's. Kept as a fallback, not taken.
- **Closed:** the Trident gantry and the hybrid mod.

**G2. The front AWD mounts, recut** (2026-12-07 and 2026-12-08; bottoms **printed** once and scrapped; **files only** since)
- The mod: stanciuandrei_'s front-only AWD mounts for 8.5 mm pulleys. Its author marks it as in testing.
- Changes made, and why:
  - 0.3 mm off the bottom of each bottom mount, so its idler posts stand level with the rear towers'. The
    owner's first figure by eye was 0.5 mm; measured from the files it is 0.3.
  - The pillar 0.2 mm shorter, for a bearing gap of 10.8 mm: the owner's stack of two F695 and three shims
    measures 10.75 mm, and here the bearing stacks are what the motor is pulled down onto.
  - Two sets: one for the mod's 5 mm shoulder screws with an M3 thread (the owner's first screws had an M4
    thread), one for plain M3 x 45 screws on sleeves.
  - The fifth axis flat on both parts.
- The fifth axis is where it went wrong. The owner said on 2026-12-07 that the same bearing stack goes on every
  axis and to remove the ledge there. The mod's bill of materials shows a toothed idler on that axis, and the
  files followed the bill of materials. The owner printed both bottoms and scrapped them. The files were
  corrected on 2026-12-08. The toothed idler then turned out not to fit beside the pillar at all; the owner
  filed its flanges to 15.5 mm: "filing was the right call".
- Evidence: `recut.py` beside the files makes all eight parts from the stock ones; each was compared with its
  stock file. **Not known:** which set was printed in the end. The shoulder-screw set is on the plates of the
  owner's print project.

**G3. Extra limit switches, as measuring points** (2026-12-11, **decided**; mount **files only**)
- The owner has spare inputs and plans two switches on X and two or four on Y.
- They protect nothing: Klipper uses one endstop per axis, and soft limits cover crashes. Their use is as
  reference points: travel, direction, lost steps or belt slip over time, and with a pair on Y the gantry's
  racking against a baseline taken when it was squared by hand.
- Decided: one real endstop per axis; every other switch a `[gcode_button]`.
- The mount (`parts/endstop-mount/`) was first drawn to print on its side for layer strength, with wedges to
  make that printable. The owner: "if the part is upside down you can make a much better printable design".
  Redrawn upside down: twice the bed contact, a gusset, a countersunk screw.

## Z and the bed

On 2026-12-29 the owner confirmed that Hydra Z, the bed, heater and Z cable chain were installed.
All [stepper wiring](print-build.md#stepper-wiring) was still pending.

**Z1. Oldham couplers and thrust bearings on the Z screws** (2026-12-05 to 2026-12-07; spacer **printed**, fits)
- The owner is fitting brass Oldham couplers at the nuts and a thrust bearing between each motor and its
  coupler. No anti-backlash nut: the bed hangs on the nuts.
- The spacer that carries the bearing was asked for at 8 mm, then 8.5, then 8.6 mm: "spacer is good".
- A thrust bearing only helps under a rigid coupler; a spiral or jaw coupler stays a spring in the load path.
  **Not known:** the owner's couplers and bearings.

**Z2. Z homes on the Eddy** (2026-12-11, **decided**)
- With three arms under a kinematic bed there is no practical place for a nozzle-touch pin, which the Voron
  plan had kept.
- What that asks for: the Eddy's temperature drift calibration once, probing at a steady temperature, and a new
  Z offset after every nozzle change.
- Offered and left open: one switch at the bottom of each Z arm, read as buttons, to check each arm's travel
  apart from the Eddy. Too coarse for first-layer work and not a safety stop.

**Z3. A 1000 W bed on the mains** (2026-12-02, 2026-12-21, **decided**)
- With a 500 W supply and several toolheads "eventually", the bed is heated from the mains through an SSR.
- The installed plate and heater models, thermal fuse and thermistor remain unconfirmed.

## Toolhead

**T1. Chariot, DownDraft with two 5015s, Orbiter 2** (2026-11-29 and 2026-12-02, **decided**)
- DownDraft is Voron's own toolhead; its dual-5015 form names the owner's GDSTime blower. It bolts to Voron's
  carriage pattern and has no probe mount of its own. Chariot is Voron's carriage with that pattern, and has
  the probe mounts.
- Chariot needs the X rail on the front face of the X extrusion. The owner's is there.
- Extruder: a Wristwatch G2 was weighed against the Orbiter 2 on 2026-12-19. From the gear data the Orbiter
  has about 13% more push per unit of motor torque. The owner: "seems like i should just use the orbiter as
  is". **Closed:** the Wristwatch G2.
- **Not checked:** Chariot on the owner's rail and belts; DownDraft on Chariot's front plate; the probe's
  height on the generic mount.

**T2. Fan mounts for the GDSTime blower's taller outlet** (2026-12-02; left **printed** in an earlier version)
- A relief above the outlet and the blower seat 1 mm deeper, on both mounts.
- With the seat deeper, the corner of the blower pocket opens into the head pocket of the M3 screw beside it.
  A first "fix" on the right mount filled that corner, taking it for outside air; a screw head would not have
  seated. Found when the owner reported daylight at the same place on the left mount. The corner stays open.

**T3. The front mount's artwork** (2026-12-03 to 2026-12-28, **decided**)
- On 2026-12-28 the owner chose ZeroG Orbits for the machine. The faceplate prints in one piece, with
  a black body and grey accents.
- The ZeroG mark in place of the lit Voron logo, with a two-colour pattern. Of five patterns only Orbits is
  kept (the owner's pick), its inlay made 0.6 mm deep because the first depth let the layers bleed.
- A Dr. Nefario version: the first try put themes round a bare pair of goggles and was rejected; the second
  draws the character, with his goggle lenses as the lit logo. That version remains an alternative.
- The first drawings were upside down: the Voron logo looks the same either way up, and the part's file
  coordinates were taken as up.

**T4. The Fly SHT42 on DownDraft's umbilical mount** (2026-12-06, **files only**)
- DownDraft has mounts for 36 mm boards. The Voron plan had chosen a new 36 mm board; this build keeps the
  board the donors had and adds a 31 mm hole square to the mount for it.

**T5. The Eddy Duo on USB** (2026-12-11, **decided**)
- "we're moving to a btt eddy connected via usb". The Voron plan had it on CAN at the toolhead.
- Why USB reads well: its own link to the host, nothing added to the toolhead's CAN bus, no termination to
  sort out. Temperature compensation works on either link.

**T6. Hotend: open**
- A Dragon HF is on hand; a Dragon Ace was named once; DownDraft's `Dragon_Mount.stl` is in the print project.

## Electronics and power

**E1. Octopus V1.1 with a Pi** (2026-11-29, **decided**)
- "put the manta on the pandoras box, octopus+pi on the voron": said of the Voron plan, and kept. The Manta M8P
  and its CM4 went to bob.
- Seven of its eight driver sockets are used. What BigTreeTech's documents say about the board is in the
  Voron plan under "Controller".
- On 2026-12-29 the owner chose four TMC5160T Pros for the existing OMC AWD motors and three
  independent TMC2209s for Hydra Z. The [suggested socket layout](print-build.md#suggested-octopus-v11-socket-layout)
  groups the SPI and UART drivers to simplify jumper checks. The Orbiter uses the Fly SHT42.

**E2. How power is switched** (2026-12-20, updated 2026-12-29)
- How it got there:
  - 2026-12-11: line through a switch and one relay to both the supply and the bed's SSR.
  - 2026-12-18: one 30 A relay with a 5 V coil in place of an AC contactor and its pilot. An Omron-style
    MY2NJ the owner proposed is rated 5 A resistive and is only good as a pilot.
  - The 2026-12-20 plan fed the Pi from a 24 to 5 V converter on the main supply, so the supply stayed on and its
    mains input is not switched. One relay switches mains into the bed's SSR. The 24 V side goes out through
    10 A relays, with the UTOC on one of its own so that the toolhead can be cut off apart from the Octopus.
  - On 2026-12-28 the owner replaced the Tobsun converter in the plan with a separate Mean Well RS-25-5.
    The [right rail](../cad/power.png) carries both supplies, the 30 A relay and the Inkbird. The owner
    wants the Inkbird at the back so the bed leads can reach. The [left rail](../cad/controllers.png)
    carries the Octopus, FLY-UTOC, Pi, SSD and two 10 A relays.
  - On 2026-12-29 the owner proposed a [rear pair on each rail](../cad/README.md#rear-relay-layout).
    A 10 A relay immediately in front of the FLY-UTOC keeps the toolhead connection at the back left.
    The 30 A relay sits immediately in front of the Inkbird on the right for bed lead reach.
  - The revised plan keeps both PSU inputs on the protected mains feed after the main switch.
    Keeping mains on the right leaves the Pi and SSD available when the Octopus and toolhead
    DC feeds are off. The right 30 A module is for the bed upstream of the Inkbird. The left
    30 A module is for the Octopus and one 10 A module is for the toolhead. The other 10 A is spare.
    The independent RS-25-5 stays in the plan.
- **Hold both 30 A modules.** The owner reports 30 A at 30 VDC on the relays and duplicate NC markings
  on the boards. The [Songle SLA sheet](https://files.seeedstudio.com/wiki/Grove-SPDT_Relay_30A/res/SLA-05VDC-SL-C_Datasheet.pdf)
  lists 30 A at 30 VDC for TÜV NO and 20 A at 30 VDC in the Form C NO resistive table.
  [Map each board](print-build.md#relay-contact-checks) separately. Verify exact model, applicable
  rating, board and terminal limits, inrush, protection and control-loss behaviour for each load.
  The [RSP-500-24](https://www.meanwell.com/Upload/PDF/RSP-500/RSP-500-SPEC.PDF) can deliver
  21 A. The Octopus branch load remains unmeasured.
- Keep an independent bed overtemperature cutoff. Verify the [SSR failure response](https://www.ia.omron.com/product/cautions/18/safety_precautions.html)
  and what remains energized with the controller off. Control pins and supply clearances are open.

**E3. Clip-on DIN holders, drawn to the rail and to published hole patterns** (2026-12-20 and 2026-12-21; the 30 A one **printed** twice in earlier versions; **files only** as they are)
- One clip profile, from a downloaded relay holder, carries the 30 A relay, the 10 A relay, the UTOC, the
  EA50-5V converter, the Pi and the SSR.
- What went wrong on the way, in order:
  - The 30 A holder's holes were moved to 67 × 35 mm on the owner's word, with no source, and the print fitted
    worse. Looked up afterwards: sellers give 66.5 × 34.5 and 66.6 × 34.3. Drawn at 66.55 × 34.4.
  - The holders had 2.5 mm self-tapping pilots in 5 mm pads, copied from the original without thinking about
    an M3 screw in 1.25 mm of wall. Redone with square nuts, then with hex nuts at the owner's choice.
  - The whole part had been scaled for ABS, clip included, and nobody had checked the clip against a rail. The
    jaw is now drawn to print at 35.05 mm and the groove at 1.2 mm, for EN 60715's 35 mm wide, 1.0 mm thick
    flange, and the scale is applied after.
  - The owner was asked to measure the rail's flange, which a standard defines.
  - The UTOC was first held on two bars along the rail: "denied on the utoc, mount it the other way".
- On the owner's 10.37 mm rail the clip's centre prongs stop 2.4 mm short of the rail's floor, so the grip on
  the flanges is what stops a holder rocking.
- The nut slots are 0.3 mm over the nut. That has since been found too tight on another printer's parts.
- **Not known:** the licence of the original holder. The EA50's hole spans are from another owner's
  measurements, not this unit's.

**E4. The bed's SSR on a heatsink, with fans** (2026-12-21, **files only**)
- The owner disliked the supplied heatsink because it slides on from the rail's end. Decided: a latching
  holder with a 40 × 40 mm heatsink under the SSR as the spacer, at the front of the rail just inside the
  intake fan, fins along the rail; then a shroud for two 2510 fans.
- The first shroud tapered under the fans with the screw bosses standing out as columns. Redrawn as a plain
  block the size of the fan frames.

**E5. The bay's rails and fans** (2026-12-05, 2026-12-12, 2026-12-18, 2026-12-28)
- The owner confirmed two rails running front to back on 2026-12-28 and asked for thirds for now.
  The [layout](../cad/din-rails.png) uses 166 mm centres across the 498 mm opening. The spacing and
  cut length remain provisional.
- The owner specified 4010 intakes and 4020 exhausts on 2026-12-28. The layout uses one intake at
  the front and one exhaust at the back of each rail. The inward brackets keep the thicker fans
  on the bay side of the skirt. The [Inkbird](../cad/rear-fans.png) stays at the back of the right
  rail, 12 mm forward of its first position to clear the exhaust. Its two 2510 fans remain in place.
- The DIN rail is 10.37 mm deep. The owner, before a bracket was cut to that one number: "check the spec on
  aluminium din rail don't just go off my measurement". No standard has a 10 mm depth; makers' aluminium rails
  are 10.0 to 10.5 mm. The slot is 10.5 mm deep and loose elsewhere.
- Recut for it: the 5020 fan drop bracket the owner prints, and ZeroG's plain drop bracket.
- 40 mm fan mounts: after three rounds on height and side, an inward drop bracket at ZeroG's height and an
  outward fan mount with no rail ("ditch the rail mount outward version and just make me an outward fan
  mount").

**E6. What watches the machine** (2026-12-11, **decided**)
- The owner counts these as there already: a camera with fixed lighting, wired Ethernet, a filament motion
  sensor, a metered smart plug, backups.
- Room temperature comes from a home-automation sensor near the printer, not a thermistor on it.
- Planned monitoring includes board, host and probe temperatures, a one-command health check and a belt
  comparison. The selected Octopus drivers provide thermal warning flags. [Klipper's numeric temperature field](https://www.klipper3d.org/Status_Reference.html#tmc-drivers)
  is unavailable on these modules.

**E7. Pi over the boot SSD** (2026-12-29, **files only**)
- The owner proposed putting the Pi above the drive to save rail space. The [prototype](../parts/electronics-enclosure/pi-ssd-din/)
  reduces the rear-left span from 158 to 79.85 mm. Two brackets grip the rail, screw to the drive sides and
  carry the drilled Pi on four bosses with captive M3 hex nuts. The Pi comes off separately.
- The study uses the existing Pi 4 reference and assumes a 7 mm drive. SATA, USB and Ethernet face left.
  The full layout keeps the independent mounts pending a physical trial.

## Software

**S1. Mainline Klipper or Kalico** (2026-12-07, **decided**)
- "no kipper forks other than kalico". Both donors ran Kalico.
- Nothing is written for drnefario. What was agreed for the config is listed in [`notes.md`](notes.md).

## Mistakes made and corrected

Listed together because an audit should find them easily. All are Claude's unless it says otherwise.

| What | Corrected |
|---|---|
| The AWD fifth-axis boss was left standing on a bill of materials' word, against the owner's instruction; two prints scrapped (G2) | 2026-12-08 |
| The 0.5 mm cut on the AWD bottoms was the owner's estimate by eye, taken as a measurement; and a folder of superseded files was kept "to avoid" | 2026-12-07: 0.3 mm from the files; the folder folded into the script |
| The AWD head pockets were recut to 9.4 mm for shoulder screws that turned out to be the wrong ones (the owner's) | Reverted the same day |
| A screw's head pocket on the right fan mount was filled as if it were outside air (T2) | 2026-12-02 |
| Front mount artwork drawn upside down; the first patterns dull; the first Dr. Nefario version without him (T3) | 2026-12-04 |
| The endstop mount was drawn for a poor print orientation and patched (G3) | 2026-12-11 |
| ZeroG's file was argued against the owner's measurement of the Hydra mounts for three turns; the rear mount's U cut-out was missed (F2) | 2026-12-12 |
| A 218 mm tower on a 20 mm foot; then 34 snap-off tabs to save slots nobody needed; then a longer file to answer shrink (F2) | 2026-12-13, 2026-12-15 |
| The printed bottom panel's flanges collide with the DIN rails (F3) | Not corrected: shelved |
| The 4010 bracket's height against ZeroG's was reported 0.89 mm out; it is the same | 2026-12-12 |
| DIN holders: unsourced hole pattern, thin walls round pilots, a scaled clip never checked against a rail, the owner sent to measure a standard rail, the UTOC the wrong way round (E3) | 2026-12-20 |
| The SSD mount was first read as standing the drive on edge | 2026-12-20 |
| The first SSR fan shroud's shape (E4) | 2026-12-21 |
| Y reach was first worked out from the XY joint and not the Y carriage, and the owner's X rail was described as top-mounted from ZeroG's CAD | 2026-12-04 |
| The Voron 2.4 was called "nearly free"; its buy list is most of a kit | 2026-11-29 |
| Four sets of files were kept out of the repository on licence grounds that were never the owner's rule (R3) | 2026-12-28 |

## Open and unverified

Open questions include the bed plate and heater models, thermistor type, Z screw lead, Z rail length,
hotend, upper cross brace, AWD variant and screws, relay control, Octopus MCU marking, screen, camera and lights.

**Not checked:** Chariot against the owner's X rail and belts; DownDraft on Chariot; the Eddy's place and height;
the tail hole of the Nebula bottoms on the new extrusions; the DIN holders' nut slots and clips as printed; the
SSD mounts' clip on this rail; anything about stiffness, vibration or heat.

**Not decided by the owner:** the hotend; a switch under each Z arm; whether
`parts/drnefario/` and the donors' notes in `farhoodliquor/printers` are to be removed now that this repository
exists.

The [print and build table](print-build.md) tracks printing, physical fit and installation separately.

**Limits of this record:** the scripts' working folders from before 2026-12-21 are gone, so some checks named in
the part READMEs (the rail fit checker, the STEP readers, the SSD mounts' script) cannot be run again. The part
scripts that are in `parts/` were not run again for this record.
