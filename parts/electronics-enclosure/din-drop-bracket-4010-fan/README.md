# 40 mm fan mounts for the electronics bay: DIN drop bracket (inward) and skirt fan mount (outward)

Two plates that hang from a bottom frame extrusion and carry a 40 x 40 mm fan (4010 by default). Inward is a DIN
rail drop bracket for the owner's 10 mm aluminium rail with the fan on the bay side. Outward is a fan mount only,
no rail, with the fan standing into ZeroG's skirt. Both were drawn here on 2026-12-12.

The owner confirmed the DIN rail drop brackets are **printed and ready** on 2026-12-29.
The separate outward fan mount's print status and the fit of both parts remain unconfirmed.

| File | Contents |
|---|---|
| `DIN-DropBracket_4010_FAN_10mm_rail_inward.stl` | The fan on the bay side, just below the extrusion. 55.7 x 73 x 8.05 mm, 19.5 cm3 |
| `Fan_Mount_4010_skirt_outward.stl` | Fan mount, no rail: the fan on the extrusion side, inside the skirt. 55.5 x 70 x 8.05 mm, 18.0 cm3 |
| `drop_bracket_4010.py` | Makes either (numpy, trimesh, manifold3d): `python drop_bracket_4010.py inward\|outward out.stl`; every size is a constant at the top |
| `preview.png` | Both parts with the fan, the extrusion, the skirt and the bottom panel, and the rail on inward |

Both files load on their print face.

## The part

A plate like ZeroG's drop brackets: it screws flat against the inside face of a bottom frame extrusion and hangs
below it. On inward the rail runs through a slot near its bottom edge. The fan blows through the plate.

- **Mounting:** two M5 holes 40 mm apart, 8 mm below the top edge, as on ZeroG's plain bracket, counterbored
  9.5 mm on the bay side with 3 mm of plastic clamped. Use M5 x 10 screws into T-nuts.
- **Rail (inward only):** the slot is the one cut into the 5020 fan bracket for this rail (described in `../README.md`; its files are not in this repository):
  10.5 mm deep, loose everywhere else. Its floor is 62 mm below the M5 holes and 3 mm above the bottom edge, as on
  that bracket and ZeroG's plain one, so all three hold a rail at the same height.
- **Fan:** a 2 mm deep recess with 0.6 mm round the fan locates it. Behind it is a 37 mm opening with a 2 mm
  honeycomb grille on the other face (6 mm cells, 1.2 mm ribs).
  - **Inward:** the fan is on the bay side, the same face as the M5 screw heads, centred over the rail. Its
    opening stops 0.5 mm below the extrusion's bottom face, so the extrusion does not cover it. The rail runs
    through the plate.
  - **Outward:** the fan is on the face against the extrusion and stands 8 mm into ZeroG's skirt, which is a tray
    under the extrusion, open to the bay. It sits halfway between the skirt's top and bottom walls, about 5 mm
    from each, and blows through the skirt's vents. There is no rail slot; the plate stops 2.4 mm below the
    fan's recess, 62 mm below the M5 holes.
- **Fan screws:** four M3 x 16 through the fan into M3 nuts in hex pockets on the face opposite the fan. Each
  pocket has a flat facing the fan's middle, which leaves at least 1.28 mm of wall to the opening.
  With the nut pulled up against its pocket's ceiling, an M3 x 16 ends flush with the face. For a 4020 fan, set `FAN_T = 20` and use M3 x 25 (the script prints
  the range); on outward a 4020 would stand 18 mm into a 17 mm deep skirt, so it does not fit.
- **Shape:** 56 mm wide at the top, narrowing to 50 mm at the rail on inward and to 46 mm at the bottom of
  outward. The outside edges are rounded on the fan side and chamfered on the other.

Hardware per part: 2x M5 x 10 and T-nuts, 4x M3 x 16 and nuts, one 4010 fan.

## Where it sits (measured from ZeroG's skirt STLs)

Distances below the M5 holes, taking the frame's bottom ring as 2020 with the holes in the middle of its face:

| | Below the M5 holes (mm) |
|---|---|
| Extrusion's bottom face | 10 |
| Underside of the skirt's top wall | 14 |
| Outward fan: top / bottom edge | 19 / 59 |
| Inward: rail floor; outward: bottom edge | 62 |
| Top of the skirt's bottom wall | 64 |
| Inward: bottom edge | 65 |
| Bottom panel's top face (the face it screws to) | 67 |
| Bottom of the skirt's lip round the panel | 70 |

The skirt's cavity is 17 mm deep from the bay side; the outward fan uses 8 mm of it.

## Printing

Print it flat with the fan recess facing up, as the files load. That puts the extrusion face on the bed for
inward and on top for outward. No supports:

- The outline, the grille, the holes and inward's rail slot go straight through, and the fan recess opens
  upward.
- The nut pockets open on the bed face. Each mouth has a 0.4 mm chamfer so elephant's foot does not close it,
  and the nuts press in from that face. Each ceiling is bridged in two steps: a slot 3.4 mm wide, then a 3.4 mm
  square, then the round hole, so each layer bridges a straight span.
- The M5 counterbores open upward on inward. On outward they are on the bed face, 5 mm deep (3.05 mm clamped),
  and bridged the same way: a 5.3 mm slot, then a 5.3 mm square, then the hole.
- The steps are 0.2 mm (`LAYER`), so slice at 0.2 mm layers, or change `LAYER` to the layer height used.
- Every hole and the slot have the same 0.4 mm chamfer at the bed, except the grille, whose ribs are too thin.

## Not checked

- **The fit of the slot** is taken from the recut 5020 bracket, which has not been printed either.
- **What the outward fan meets along the skirt.** The skirt sections have end walls, screw bosses under the top
  wall and insert bosses on the bottom wall, and the centre pieces have no vents. Where each mount goes along
  the extrusion decides whether the fan lands clear of those and in front of a vent.
- **The frame's bottom ring** is taken as 2020 with the M5 holes in the middle of its face; every height above
  depends on it. The rebuild's sides are 2040 with their bottom faces level with the front and rear 2020s
  (`../../bottom-ring-filler/`), so on a side use the lower slot and the heights hold.
- **Room round the inward fan.** It stands 16 mm proud of the extrusion face, plus its wire.
- **Which way the fan blows.** Either way works mechanically; turn the fan in the recess to choose.

## Licence

An original design drawn for this repository; it contains no ZeroG geometry. It sits with ZeroG's enclosure parts
and, like the rest of this folder, is under CC BY-NC-SA 4.0.
