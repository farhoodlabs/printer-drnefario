# SSD mounts for the DIN rail

Mounts that hold a 2.5 inch SSD, the host's boot drive, on drnefario's DIN rail. Made on 2026-12-20. Nothing here
has been printed.

These three files were only in the owner's downloads folder until 2026-12-28. The script that made the two side
mounts was in a working folder that no longer exists, so they cannot be rebuilt from source; this README is
written from the notes taken when they were made.

| File | What it is |
|---|---|
| `SSD_DIN_Mount_v2.stl` | The owner's own bar, unchanged (their file name was `SSD DIN Mount v2.stl`): 69.85 mm long, 13.24 × 6.35 mm, with a DIN clip, a 2.29 mm plate and two holes 61.72 mm apart for the holes in the drive's base. Two bars hold a drive with its length along the rail. By its header it was exported from Autodesk Fusion |
| `SSD_DIN_side_mount_left.stl`, `SSD_DIN_side_mount_right.stl` | Two bars that hold the drive flat with its SATA connector parallel to the rail: 100.80 × 21.95 × 13.20 mm each |

## Why the side mounts

The owner asked for the mount to be turned "so it mounts sideways", with "some meat" added, wrapping round the
edge of the drive and screwing in there. The first reading, the drive standing on its edge, was wrong. The
owner: "flat but with the sata connector parallel to the din rail".

## The side mounts

- **Layout.** The two bars cross the rail under the drive's two long edges. Each has a wall 5 mm thick up the
  drive's side and two counterbored holes for M3 x 4 screws into the drive's side holes.
- **Hole positions** are SFF-8201's: 3.00 mm above the drive's base, 14.00 and 90.60 mm from the connector end.
  The standard allows a screw 2.0 mm into a 7 mm drive and 3.0 mm into a thicker one.
- **Clip.** The owner's, unchanged, 6.35 mm wide at each bar's outer face. The base is thickened upward to 3.5 mm
  and is 13 mm wide, except across the latch (y −27 to −13 in the file), where the latch, its slot and the thin
  plate above it are exactly as the owner drew them.
- **Which way round.** The connector end is at +y, away from the latch.
- **Printing.** Outer face on the bed, no supports. About 6.4 g and 21 minutes each by a PLA estimate.

## Not checked

- **The clip on this build's rail.** It is the owner's clip as drawn. The other holders in
  `../din-relay-holder/` had their clips redrawn for the 35 mm flange and checked against the 10.37 mm deep
  aluminium rail; these were not.
- **Shrink.** The other holders are scaled for ABS. These are as drawn.
- **The drive.** No drive was measured; the positions are the standard's.

## Licence

The side mounts are this repository's own work around the owner's clip, GPL-3.0. Where the owner's bar comes
from, if it is not their own drawing, is not recorded.
