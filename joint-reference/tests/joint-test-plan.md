# Verification and pilot print plan

## What was checked digitally

The delivered Blender 5.2.3 LTS file reopened in an independent background process with its index active, 22 asset-marked master collections and 57 distinct master objects. Each object passed saved-mesh checks for closed and consistently oriented edges, positive signed volume, nondegenerate triangles and intersections between triangles with no shared vertices. Dimensions, triangle counts and volumes were compared to the generated solids. The constructive-solid checks include connected components, seated pair intersections, motion samples and directed retention probes. The numerical intersection threshold in the receipt is a volume-reporting threshold. [Saved-file checks](saved-file-results.json) · [Pair and motion measurements](digital-results.json)

A 20 mm cube was exported with the library's metric scale, STL global scale 1 and scene-unit conversion disabled. OrcaSlicer imported the result as one manifold part measuring 20.000000 × 20.000000 × 20.000000 mm with 12 facets. The master collections contain only joint components.

Motion checks use at least 49 samples per stage. Angular checks include samples at half-degree intervals where that yields more samples. Stops and blocked paths were tested by displacing a master into the named counterpart and measuring the overlap. For compliant mechanisms the receipt also identifies the undeformed surfaces that must pass through one another. Sections and flexed poses show how that travel is intended to be supplied. The measurements establish sampled geometry. Spring forces, real extraction effort, wear, and layer adhesion remain unmeasured.

## A01 enclosure assembly checks

| Check | Observed result |
| --- | --- |
| Install first side, feed bottom, lower last side | Both parallel corner rails and the underside-open rebate cleared the installed pieces at the sampled positions. The seated floor met geometry under attempted withdrawal, upward lift and downward displacement. |
| Retain walls with lid open | The collar blocked +Z displacement of both sides and caught on the front and back walls. These tests use no lid geometry. |
| Release collar | The two illustrated outward-flexed clips cleared the walls at 81 positions across 40 mm of lift. The wall trials are reversible after collar removal. Check the customer's ability to hold both clips clear. |
| Operate and remove lid | Axial interference during insertion was confined to the hinge and latch sites. The flexed front latch cleared the 0–100° opening sweep at 201 positions. Reverse pivot extraction requires the C-throat to expand. |
| Swap decoration | Alternate front, right side and arched lid passed the same staged checks. Added volume was confined to the specified exterior zones and the mechanical stock was preserved. The interior keep-out remained clear. |

Use the A01 Motion scene to follow the actual part order. Its marker at frame 151 begins the lid opening. Use the release studies in the detail scene to examine the prescribed clip positions. The sequence still needs a printed check of long-rail binding, snap force, clip access, lid removal and handling with contents.

## Fit sources

Consult these existing sections when choosing actual interface allowances. The nominal library masters share the male profile and its receiver boundary. Bind each fit on its applicable contact faces and record the project, material, scale and orientation with the adaptation. No new general fit values are assigned by the library.

- Guide entry, seat progressively and retain deliberately (`skill_packages/design-durable-fdm-parts/SKILL.md#guide-entry-seat-progressively-and-retain-deliberately` in the external guide project)
- Add pegs holes and dovetail connectors (`guides/ai_blender_printing.md#add-pegs-holes-and-dovetail-connectors` in the external guide project)
- Test the mating feature at print scale (`guides/topics/durable_fdm_design.md#test-the-mating-feature-at-print-scale` in the external guide project)

## Pilot coupons

The sliced plates use the Boney trial scale and its saved project settings, with each crop placed separately in its original build direction. These are traceable reference coupons alongside the newly authored nominal masters. Confirm the printer and filament selections before using a plate. All three new pilot plates await physical testing. [Slice receipts](pilot-results.json) · [Deposited wall-path crossings](pilot-toolpaths.json)

| Pilot | Artifact and evidence | Bench question |
| --- | --- | --- |
| J01 sliding dovetail | [Matched corner pair](../exports/J01-matched-pilot.3mf), cropped through the full rail height from the 50% snug chest. Both parts have deposited outer-wall paths at the entry-side, mid-travel and lower bearing sections inspected. This particular source uses localized seating regions. | Does the pair enter by hand, seat on its stop, release deliberately and reproduce the source print's seated play? Compare with a full wall for warping and simultaneous engagement. |
| J04 tongue and groove | Nominal panel pair plus captive-floor variant in Blender. An applicable fit and profile for this new edge joint remain unresolved. | With an applicable fit, crop the two matching panel edges and groove backing, then check alignment and opening-direction withdrawal. |
| J07 snap-lock dovetail | Nominal rail, seating stop and independent hook in Blender. A matched fit for this combined rail and latch remains unresolved. | With the target fit established, test guidance and stop first. Check reverse-slide retention, release travel and the rail/latch timing on the combined pair. |
| J08 cantilever snap | [Single hook and keeper](../exports/J08-matched-pilot.3mf) cropped from the front of the four-hook trial. At the inspected shank section, three deposited wall centerlines crossed the beam, with wall paths present in the keeper. | Check engagement after support or brim removal, hold under the intended pull, accessible release, whitening and permanent set. |
| J12 rectangular perimeter snaps | [Two complete rim bands](../exports/J12-matched-pilot.3mf) retain the trial's four catch locations and their spacing. Deposited wall paths were found through all four shanks and keepers. | Check retention at each edge, simultaneous release, rim bending and repeated operation. Test whole-lid stiffness and weight separately. |

The original Boney print report records snug dovetails and unsuccessful two-catch lid retention. The subsequent four-hook geometry is a prototype. Neither outcome transfers automatically to a new library joint. Boney snug revision (`boney-chest/assembly/trials/five-piece-shell-half-snug-r001/README.md` in the external guide project) · Four-hook trial and prior print feedback (`boney-chest/assembly/trials/four-side-snap-demo-half-r001/README.md` in the external guide project)

To regenerate the three plates, run [pilot_coupons.py](../scripts/pilot_coupons.py) with the Etsy Modeling root and the path to OrcaSlicer via its `--etsy` and `--orca` arguments. It reads the previously saved source meshes and project settings, then slices the paired crops into this library's exports. Run [inspect_toolpaths.py](../scripts/inspect_toolpaths.py) to repeat the feature-level checks. Rerun the library builder to include revised pilot meshes in Blender.

## Physical checks for the remaining references

| Mechanisms | Representative test and failure to watch for |
| --- | --- |
| J02, J03, J05 | Include the entrance, full section and seat. Test both transverse pull and backwards slide. Extend the sample for wedge binding, rough channel roofs and long-rail distortion. |
| J06, J09 | Keep the actual plate thickness and spring backing. Try normal withdrawal in the capture position, then the intended reverse slide. Watch for loose studs, jammed detents or pockets that wear smooth. |
| J10, J11 | Preserve the complete opposing lugs or circular skirt. Try wrong-angle entry, seating, removal and repeated cycling. Inspect lugs, retaining track roof and skirt roots. |
| J13, J14 | Include the end cheeks, snap throat, hinge leaf and latch control. Test initial assembly, axial walkout, opening sweep, deliberate release and retention under the expected lid load. |
| J15–J19 | Print both panel edges at final thickness, including J19's key. Load across the seam and in the known escape direction. Check the tab root, end fingers, puzzle neck, lap shoulder or key recess as applicable. |
| J20, J21, A01 | Use the complete rim, floor, end walls and both side rails. Assemble and reverse the sequence with the intended contents present. Check the last wall, floor lips, collar hooks and independent lid motion. |

For each print, record the exact source revision and scale, printer, nozzle, material, orientation, slicer profile, measured feature and test outcome. Inspect actual slicer paths and support-removal access at the weakest sections. Report a physical observation against the tested pair and conditions.

## Skill discovery checks

A fresh-context reader followed the installed FDM skill to J06 for a swappable emblem with limited sideways travel and raised reverse-slide retention. Starting from Etsy Modeling's project guidance and deck-box skill, the reader found A01 and its independent J21 wall collar for a serviceable hinged enclosure. A green-to-gold paint request stayed in the visual workflow. The reader confirmed the catalog's test-plan link after the document was in place.

In a clean Blender scene, appending J06 MASTER brought in its two mating solids. Appending A01 MASTER brought in seven mechanical parts. Both checks excluded gallery objects. All three skill documents passed frontmatter validation. The deployed edits are insertions with recorded before/after hashes. Removing only the inserted bytes recovered the exact prior content of all four files, including the guide index. [Skill diff receipt](skill-integration.json)

