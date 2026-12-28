# DIN rail relay holders

Holders that clip cheap single-relay modules onto drnefario's DIN rail, for the relays that switch the printer's
power: the 10 A module and the 30 A one (Songle SLA-05VDC-SL-C). The same clip also carries the Mellow FLY-UTOC
(USB to CAN), the TOBSUN EA50-5V (24 to 5 V for the Pi), the Raspberry Pi, and the bed's SSR on a 40 x 40 heatsink.

## Where it comes from

Printables model 390059, "din rail holder for cheap chinese relay"
(https://www.printables.com/model/390059-din-rail-holder-for-cheap-chinese-relay), last updated 2024-06-11. The
owner downloaded `DIN_relay.stl` and `DIN v4.step` from it on 2026-12-20.

**Licence not known.** Printables refuses automated reads, so the author and licence have not been checked. For
that reason this folder was kept out of the public `farhoodliquor/printers` repository, where it was first made
(it is listed in that checkout's `.git/info/exclude`). It is in this repository whole, the original included.

## Files

| File | What it is |
|---|---|
| `DIN_relay.stl` | The original, unchanged: 3 mm pads with 2.0 mm pilot holes on a 45 x 20 mm pattern, for the 10 A module (see `DIN_relay_10A.stl`) |
| `DIN v4.step` | The original's STEP file, unchanged |
| `DIN_relay_10A.stl` | For the 10 A module on the original's 45 x 20 pattern, with M3 hex nuts, scaled for ABS shrink; made by `relay10a.py` |
| `relay10a.py` | `relay10a.py DIN_relay.stl DIN_relay_10A.stl` |
| `DIN_relay_30A.stl` | For the 30 A module, holes 66.55 x 34.4, scaled for ABS shrink; made from `DIN_relay.stl` by `relay30a.py` |
| `relay30a.py` | `relay30a.py DIN_relay.stl DIN_relay_30A.stl`; the hole pattern, pad, nut slot and shrink sizes are at the top |
| `DIN_UTOC.stl` | For the UTOC, holes 79.33 x 19.23, scaled for ABS shrink; made by `utoc.py` |
| `utoc.py` | `utoc.py DIN_relay.stl DIN_UTOC.stl` |
| `DIN_Tobsun_EA50.stl` | For the EA50-5V converter, scaled for ABS shrink; made by `tobsun.py` |
| `tobsun.py` | `tobsun.py DIN_relay.stl DIN_Tobsun_EA50.stl` |
| `DIN_Pi.stl` | For a Raspberry Pi 3 B, 4 B or 5 with its holes drilled out for M3, holes 58 x 49, scaled for ABS shrink; made by `pi.py` |
| `pi.py` | `pi.py DIN_relay.stl DIN_Pi.stl` |
| `DIN_SSR_40x40x10.stl`, `DIN_SSR_40x40x20.stl` | For a puck SSR (Inkbird SSR-25DA/40DA format) on a 40 x 40 heatsink 10 or 20 mm high, with M4 hex nuts, scaled for ABS shrink; made by `ssr.py` |
| `DIN_SSR_40x40x20_2510fans.stl` | The 20 mm version with a shroud for two 2510 fans pushing air through the fins; exported standing as it prints, fan face down; made by `ssr.py ... 20 fans` |
| `ssr.py` | `ssr.py DIN_relay.stl DIN_SSR_40x40x10.stl 10` (the last number is the heatsink's height) |
| `sections.png` | All three made holders cut through at the board face and through the nut slots |
| `rail-fit.png` | The 30 A holder's clip, as printed, on a steel rail and on the aluminium rail |

## The 10 A version

No seller publishes a hole pattern for these single-relay boards, and they vary, so `relay10a.py` keeps the original's:
45 x 20 mm, 2.5 mm in from the edges of a board about 50 x 26. It is built like the Pi holder, for the same reason.
At the board the original's pads are only 5 mm wide, reaching 2.5 to 2.7 mm from the hole, and nothing is known about
the module's underside beyond what those pads clear. So the first 3 mm under the board is a 5.5 mm boss, 2.75 mm
from the hole. The 9 mm block that holds the nut starts 3 mm down, where the original's plate was, and the board
stands 5 mm off the plate (the original 3). Lined up on the same board, the only new material under it where the
original had none is a 0.25 mm strip on each boss's inner side across the rail: 4.8 mm³ in all. The plate runs from
y 25 to 79, and the holder is 27 long (the original 25): each hole sits 3.5 from the ends and 4.5 from the sides, for
the nut slots' walls. The boss walls are 1.05 mm round the 3.4 hole. Nuts, slots, rail fit and screws (M3 x 10) are
as for the Pi holder.

## The 30 A version

The module is the 72 x 40 mm board. Its holes were first measured as 66 x 34 mm (owner, 2026-12-20). Printed in ABS
that did not line up. 67 x 35, asked for next, fitted worse. Sellers publish the pattern as 66.5 x 34.5 mm
(Sainapse) and 66.6 x 34.3 mm (TopHomer, alexnld); the holder now uses the midpoint, 66.55 x 34.4, which the owner
confirmed. The script takes the original's clip profile unchanged and extrudes it along the rail to the hole span
plus 7 mm (41.4). It stretches the board plate across the rail from y 25, where the original's plate starts, to
100.55, so it stays clear of the release tab, which moves toward the plate when the clip is levered off. The four
pads are 3 mm high with 45° inner chamfers, as on the original, and take square nuts (see Screws). With the
original's pattern, pads and pilots (45 x 20, 2.0 mm), the same method rebuilds the original to within 0.75 mm³.

## The UTOC holder

The board (UTOC-1 and UTOC-3 share it) is 85.45 mm long with a hole in each corner, 79.33 x 19.23 mm apart, from
Mellow's dimension drawing (mellow-3d.github.io, `fly-utoc_dimensions.png`); Mellow's own mount
(Klipper-CAN-Toolboards, `UTOC-1/Mounts/utoc1_mount.stl`) has its holes at the same places. Its long side runs
across the rail, as the relays' do (the owner's choice, 2026-12-20, over a two-bar layout along the rail). As in
`relay30a.py`, the clip profile is the original's, extruded to the short hole span plus 7 mm (26.2, about the
original's 25), and the plate is stretched across the rail from y 25 to 113.3, clear of the release tab. Pads are
3.5 mm high, as on Mellow's mount, which keeps the board clear of its through-hole leads, and 9 mm square (Mellow's
standoffs are 9 mm round).

## The EA50-5V holder

Tobsun publishes no drawing. The dimensions are the BakedBean3D 3d-printer-hardware-database record
`tobsun_ea50_5v` (`psu/tobsun.yaml`, medium confidence): another owner's calipers, and the screw axes of a CC BY
bracket (Printables 420640). Metal case 45.8 x 50 x 20.15 mm, the 4-way terminal block 7.0 mm past one end; M3
slots in two rows 26.3 mm apart along the case: the terminal-end pair 42.0 mm apart, 2.5 mm in from that end of
the case, and the side ears 57.0 mm apart, 3.5 mm outside the case's sides (63.73 mm tip to tip). A second
community bracket gives 56.68 for the ears (0.32 off).

The long side, ear to ear, runs across the rail, as the relays' and the UTOC's do. The clip profile is the
original's, extruded over the two rows plus 7 mm (33.3), and the plate runs across the rail from y 25 to 91. The
terminal block faces along the rail, 6 mm past the holder's end (on the left, seen from the front with the latch
at the bottom; mirror the output in z for the right); the case runs 13.5 mm past the other end. Pads 3 mm, as the
original's (the reference bracket seats it on 2 mm bosses, so the ears are at the case's bottom face).

## The Pi holder

Raspberry Pi's mechanical drawings (Pi 4 B, RP-008343-DS-1; Pi 5, RP-008347-DS-1) give the same board for both, and
the Pi 3 B shares it: 85 x 56 mm, corner radius 3, holes 3.5 mm in from the edges, 58 x 49 apart, 2.7 mm on 6 mm pads.
The owner has drilled them out for M3. The long side runs across the rail, as on the other holders: the plate runs
from y 25 to 92 and the holder is 56 long, the board's width. The USB and Ethernet end overhangs the plate's far end
by 19 mm. The microSD end sits over the plate's start, with the card about 2 mm short of the plate, and nothing of
the clip comes forward of the plate there.

The other holders' 9 mm square pads would not do here. On both boards some pins come through close to a hole: the
GPIO header's first pins about 4.8 mm from the hole along the header, and the PoE header's about 4.9 mm in from the
hole at the USB end (on the GPIO edge on the Pi 4, on the other edge on the Pi 5). A 9 mm pad reaches 4.5 mm from
the hole, onto those solder joints. So the board stands 5 mm off the plate, on 6 mm bosses (the size of the board's
own pads) for the first 3 mm below it. The 9 mm block round the nut starts 3 mm under the board, and elsewhere the
plate is 5 mm under it. The bosses print sideways, so each has a 45° point toward the bed instead of a round
underside. On the bed-side row the point runs down to the bed; on the far row it is cut flat at the circle (a 2.5 mm
bridge). The bosses reach no further than 3.25 mm from the hole on the board's inner side, and 3.58 toward its edge
(the edge is 3.5 from the hole).

Checked on the made file at drawn size: the board (1.6 thick) doesn't touch the part. Under it, nothing is more than
3.6 mm from a hole for the first 2.9 mm. The microSD area is clear. The nut slots, walls and rail fit come out the
same as the 30 A holder's (jaw 35.05, groove 1.2 as printed).

## The SSR holder

For the bed's SSR, an Inkbird in the common puck format, so the heatsink clips on with the holder instead of sliding
on from the rail's end (the owner's request, 2026-12-21). The format's published outlines (Fotek SSR-DA datasheet:
62 x 45 x 22.5, holes 47.0 apart; Meishuo SSR-DA: 62 x 45 x 23.5, holes 48 apart, 4.5) give a 62 x 45 body with two M4
holes on its long centre line, through the metal base in the notches at the ends. A 40 x 40 heatsink, 10 or 20 mm
high, sits under the middle of the base with its fins against the holder, so the base, which is the SSR's contact
face, sits on the heatsink. The screws pass 3.5 to 4 mm outside the heatsink's edges, down beside it into M4 hex
nuts in the plate. They clamp the base onto the heatsink and the fins onto the plate, so the heatsink is the spacer.
A post round each screw stops 0.5 mm short of the base, so overtightening can't bend the base's ends, and four low
lugs at the heatsink's corners hold it in place while the SSR goes on. The heatsink has 0.25 mm of play each way; a
40.5 mm one still fits.

The SSR's long side runs across the rail, as on the other holders: the plate is y 25 to 87, 6 mm thick (x 5 to 11),
and the holder is 45 long, the SSR's width. Round the heatsink it is open on all four sides. Run the fins along the
rail so the air from the intake fan goes through them; the posts are then beside the airflow, not in it.

Nuts: ISO 4032 M4 (7 across the flats, 3.2 thick) in 7.3 x 3.5 slots in the plate, 1.5 mm in front of them and 1.0
behind, running across the rail from the hole to the plate's side and open there. The holes are 4.5 mm clearance,
slotted 0.5 mm across the rail for 47 to 48 mm centres. Screws: M4 x 20 with the 10 mm heatsink, M4 x 30 with the
20. With a 3 mm base they end 1 mm behind the plate, and there is at least 3.25 mm free there.

Checked on the made files at drawn size: the heatsink, shifted 0.25 either way, and the SSR body don't touch the
part; the nuts and their way in are clear at 47, 47.6 and 48 mm centres, and so are the screws. The rail fit is the
same as the other holders'.

### With two 2510 fans

drnefario's bed is 1000 W and its electronics bay has only light front-to-back airflow, which isn't enough for the
SSR's 11–12 W at full power: about 85–105 °C at the base on the 20 mm heatsink. With the fins against the plate each
gap between fins is a duct open only at its ends, so the fix is fans pushing straight into those ends (pushing gives
faster, turbulent air in the channels and uses the coolest intake air). The owner's fans are Winsinn 2510s; Winsinn
publishes no drawing, so the sizes are the 2510 format's (Sofasco sD2510: 25.55 square max, 10.8 thick max, holes
20.2 apart, Ø3.0, opening Ø24.2). Two side by side are 51 x 25.5 against the 40 x 20 fin opening.

`ssr.py DIN_relay.stl DIN_SSR_40x40x20_2510fans.stl 20 fans` adds a shroud at the holder's z = length end, which is
on the right seen from the SSR's side with the release tab down (the owner's choice); the fans' intakes face right
and the air leaves the fins at the left end. The shroud is a plain block the size of the two fan frames, 0.5 mm round
them, straight-sided from the fan face down to just above the SSR's side. (The first version, 2026-12-21, tapered
outside under the fans and had the screw bosses standing out as columns; the owner found it weird.) Inside, each fan
has its own funnel from its round opening to its half of the fin ends, 6.7 mm from the heatsink's end to the fan face
so the air spreads past the hubs; the wall between the funnels carries on down between the fin ends. Beside the fin
ends the shroud is two side walls between the plate and the SSR's base, which closes the front there. The plate is
the back wall, and the holder is 52 long, with the fans standing 10.8 past its end. Fan screws: M3 x 14 into 2.6 mm
pilots, 5.5 deep, in solid block at the fans' corners (1.85 mm of wall round each), vertical in the print, so the
screw cuts across the layers. Hex nuts don't fit there: the fans' holes are only 2 mm outside their air opening, and
a nut would break into the airway. The solid round the pilots takes about 2 % off each fan's opening, at its corners.

It prints fan end down: the STL is exported standing that way (turned half a turn, not mirrored). The shroud then
builds up from the deck, every funnel wall leaning in at 45° or less, and the fans sit on the bed face. The posts' 45°
undersides face that end in this version. As printed the only overhangs are the same as the plain holders': the
tops of the sideways screw holes, the nut slot roofs and the heatsink lugs.

Checked on the made file at drawn size: the fans (25.55 x 10.8), the SSR (with 0.3 extra on its width) and the
heatsink don't touch the part. The deck leaves about 98 % of each fan's opening clear. Each pilot is blind, with 1.85 mm of
wall all round. The SSR's nuts and screws and the rail fit
are as the plain version's. Expected with the fans running: roughly 2–3 °C/W for the heatsink, so about 60–75 °C at
the SSR base at 1000 W full power with 25 °C intake air (an estimate from typical heatsink figures, not a
measurement). Run the fans in parallel off a `[heater_fan]` with `heater: heater_bed`.

Earthing: the heatsink sits on plastic, so nothing earths it through the rail. A ring terminal under one SSR screw
head bonds the SSR's base and, through it, the heatsink.

## Screws

The 30 A, UTOC and EA50 holders take M3 x 8 screws through the board (or the converter's slots) into ISO 4032 M3 hex nuts
(5.5 across the flats, 2.4 thick). Until 2026-12-20 they had 2.5 mm pilots for self-tapping M3, copied from the
original's scheme: in a 5 mm pad that leaves about 1.25 mm of wall, and the pilots run sideways in the print, so a
screw cutting its thread pushes the layers apart. Now each hole is 3.4 mm clearance through a 9 mm square pad and
the plate, and the nut sits in a 5.8 x 2.7 mm slot across the pad and the plate (x 6.4 to 9.1), with 2.4 mm in front
of it on the board side (UTOC 2.9) and 1.9 mm of plate behind it. The nut's flats lie against the slot's sides, so it
can't turn. Each slot opens at the nearer end of the holder: the lower row's on the bed face, the upper row's at the
top. Slide the nut in to the hole, then drive the screw. There is 1.6 mm of wall beside every slot. (A square-nut
version, with the slot inside the plate, was made the same day; the owner prefers hex nuts.)

The Pi and 10 A holders take M3 x 10, because their pads stand 2 mm taller; the nut slots are in the same place (x 6.4 to 9.1). With a 1.6 mm
board the screw ends 1.6 mm past the nut, inside the plate. M3 x 12 also fits: it ends 0.4 mm behind the plate's back face, and nothing is there.

For the other three holders, M3 x 8 is the length to use: with a 1.6 mm board it ends 1.1 mm (UTOC) to 1.6 mm (the others) past the nut;
M3 x 6 would not go all the way through it. M3 x 10 fits every hole except the EA50 holder's lower one nearer the
release tab, where the clip's arm sits right behind the plate and a 10 would touch it.

## ABS shrink

The scripts scale their output for ABS: x 1.005 in the plane of the bed, nothing up the print's height
(`SHRINK_XY`, `SHRINK_Z`). Overture's ABS data sheets (v2.1, v5.1) give no shrink figure, and Bambu Studio's
ABS profiles don't compensate, so 0.5 % is a starting value inside ABS's usual 0.4 to 0.7 %. To measure it,
caliper the plate of the 67 x 35 ABS print: it is drawn 72.0 mm across the rail (in the bed plane) and 40.0 mm along
it (print height), and the shrink is 1 - measured / drawn. For PLA, set both to 0; don't use them together with the
slicer's own shrinkage setting.

## Fit on the rail

The clip is the original's profile with two changes, drawn to EN 60715 (35 mm wide, 1.0 mm flanges), which
drnefario's aluminium rail matches at the flanges; the ABS scale is applied after them, so these are the sizes as
printed:

- **Jaw** (flange edge to flange edge) 35.05, was 35.27. Everything above y 52, the fixed hook's side, moves down
  0.22; between the centre prongs the profile's edges run straight along y, so nothing else changes.
- **Groove** (flange front to the hook lips) 1.2, was 1.5. The lips are 0.3 thicker on the flange side; how far
  they reach over the flange edge (0.92 top, 0.77 bottom) is unchanged.

Until 2026-12-20 the whole original profile was only scaled x 1.005 for ABS. That printed the jaw at 35.27, 0.27
loose on a 35.0 rail, with 0.5 mm of front-to-back play on a 1.0 flange, and it was never checked against a rail.

Checked on the made files, printed at 0.5 % shrink (`railcheck.py` and `overlay.py` in the session scratchpad;
`rail-fit.png`):

| | EN 60715 steel 35 x 7.5 | 10 mm aluminium at drnefario's 10.37 depth |
|---|---|---|
| Overlap with the rail | none | none |
| Across the rail | 0.05 play | 0.05 play |
| Flange back to lip | 0.20 | 0.20 |
| Prongs | on the floor | 2.4 short of the floor, 0.77 from the upper leg |
| Jaw at 0.4 / 0.7 % shrink | 35.09 / 34.98 | |

The aluminium outline uses AutomationDirect's DN-R35SAL1 walls (26.0 between the legs, 1.5 legs, 31.2 base)
at the owner's measured depth, with a 1.5 mm base assumed. The prongs don't reach that floor, so it is the
flanges, held front to back within 0.2, that stop the holder rocking. Printed slots usually come out 0.1 to 0.2
small, which takes the groove to 1.0 to 1.1 on a 1.0 flange and the jaw to a slight press on the sprung latch.
To hook it on, the top groove lets the clip tilt about 14° before it binds; swinging the latch on needs about 8°.
A 1.6 mm flange (Wago's aluminium rail) would not go in. Not yet tried on the rail.

## Printing

All print on their side: the clip profile on the bed, the rail direction up, no supports. The only overhangs are
the 2.7 mm roofs of the lower nut slots and the tops of the sideways screw holes. The 30 A holder in OrcaSlicer
(kevin, Standard @Kevin, PLA Inland) was 18.2 g and 1h05m at the first spacing. The first spacing was printed in
ABS (see above), then 67 x 35; the hex-nut versions have not been printed yet.
