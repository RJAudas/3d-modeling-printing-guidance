# Plain example validation

**November 26, 2026.** The saved example contains the original solid and the editable finished assembly. The two views show the same chest with the shell fitted and removed.

![Plain example with its shell fitted and removed](preview.jpg)

| Check | Result |
| --- | --- |
| Layout and sizing | One row, two bays, 100 and 60 cards. The example preset assumes a 67 × 92 mm sleeve and 72 mm per 100 cards. The chambers behind the V23 holders measure 74.0 and 45.2 mm, including 2 mm of allowance. |
| Shell | Uniform scale 1.02518, finished exterior about 192.73 × 147.63 × 188.63 mm. The case stays within the specified 245 × 215 × 225 mm limit. |
| Lid and wall joints | Four slide paths checked at 29 heights. Each hook has positive retaining interference at 1 mm of simulated lid lift. Each locked bolt blocks shell lift. The four-sided shoulder stops downward travel at the nominal seam. |
| Cam | 63 angles from 9.46° to 70.54°. Follower, blade, socket, backing and bearing geometry checked through the sampled stroke. The ball detent is intentionally compliant. |
| Loaded tub removal | Seat, card and holder clearance checked in each bay. The 100-card tub tilts 8°. The 60-card tub needs 11.32° to clear its dock. Each path includes the imposed 1.45 mm thumb release, rear-pivot tilt, 10 mm forward withdrawal and lift with the neighboring bay occupied. |
| Shell lift | Twelve lift positions checked against loaded tubs, toppers, base and dock. The retracted bolts clear the socket shoulders. |
| Slice readback | 21 permanent parts on seven P1S plates. Orca reopened the 3MF. The named plate contents, embedded G-code checksums, placement, skipped objects and mesh-repair counters passed. All 19 editable four-loop reinforcement volumes survived Orca readback on their intended objects. The wall plate uses both PETG and PLA. Orca reports its bed-temperature advisory with these material profiles. |
| Two-row check | Two 60-card bays in two rows, 24 mm row spacing. Both occupied removal paths and the longer cam bolts passed the geometry check. With this source blank the resulting chest would be about 279.93 × 214.41 × 273.97 mm. This was a layout and geometry exercise. |
| Fixed envelope | Applying 190 × 146 × 187 mm to the 100/60 layout stopped the conversion at the shell-fit check. The requested counts and proportions were preserved. |
| Physical evidence | Boney's matched 50% open-groove rim was approved in a physical test. The new plain shell, mixed-capacity bays, loaded cam and support removal have digital and slicing evidence only. |

A separate painted input check preserved the donor material, UV map and vertex colors on the surviving decorated faces. Run `python example/check_layouts.py` to repeat the two layout cases.

## Independent reproduction

A fresh session started from the installed README, plain source and layout with the old Boney workspace excluded from its inputs. It rebuilt the chest and reopened both outputs. All seven plates matched the delivered object membership, estimated duration and mass plate by plate. Each embedded G-code file contained extrusion moves and passed its checksum.

The reopened Blender file contained 21 permanent parts, 12 structural supports, four PLA films and 19 modifiers. All 56 meshes had manifold edges and positive signed volume. Orca retained the modifiers under the intended lid, cam base, wheel, dock and tubs. Ray checks at all four sides placed the bearing shoulder at Z 4.35 mm and the top of the centering pilot at Z 6.75 mm. The straight pilot has 0.30 mm nominal clearance per face. The fresh session also repeated the two layout cases successfully.

The [machine-readable report](finished/report.json) lists individual plate estimates, filaments, warnings, hashes and geometry samples. The checked release estimates **46 hr 43 min 45 sec** and **1,233.40 g** for the complete kit.

