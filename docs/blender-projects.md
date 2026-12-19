# Organize Blender product projects

Use one working `.blend` per product. Keep assembly views, variants, fit studies and experiments in named scenes. Preserve the existing design when exploring an alternative. Keep backups, recovered files, staging copies and component builds separate from the designated master. Keep supplemental setups and coupons in `3mf/` and individual STLs in `stl/`. A separate product or an explicit request for a separate project can have another master.

This convention applies to product work. Keep the reference galleries, named MASTER collections, study IDs and generated library manifests in their existing layout.

## Keep a scene manifest

Put `SCENES.md` next to the working file. Use one row per saved scene, one Primary row for the usual design, and the exact Blender scene names. Escape table pipes with `\|`. Keep useful preview and export links relative to the project. For new folders, wait for an actual model before listing scenes.

```markdown
# Blender scenes

**Master** `Storage Box.blend`

| Exact scene | Role | What it contains | Why open it | Edit scope and shared data | Exports |
| --- | --- | --- | --- | --- | --- |
| 01 Assembly | Primary | Box with sliding lid | Check the preferred design | Edit the common base here. Recheck 02 | [Plate 1](<Storage Box.3mf>) |
| 02 Snap lid | Variant | Second lid on the same base | Compare release effort | Edit the independent lid only | [Plate 2](<Storage Box.3mf>) |
| 03 Section | Study | Section through the slide | Check running clearance | Inspect here. Edit the slide in 01 | — |
| 04 Original lid | Archive | First lid before the fit change | Compare the original seat | Preserve unchanged | — |
```

## Publish the print project

Always deliver an editable, colored Bambu Studio project for the **Bambu Lab P3C** at the product root, beside the Blender master. Use the same basename, for example `Storage Box.blend` and `Storage Box.3mf`. Refresh this stable file on printable geometry, plate layout or color changes. Follow explicit user exceptions. Folder setup and design discussion alone do not create model or print files.

1. Stage the current printable parts at full size. Keep matched alternatives on named plates and include shared parts once. Preserve the user's P3C nozzle, bed, material and unrelated process choices. For every new or edited 3MF, set **Wall generator** to **Arachne**, turn on **Enable support** and **Enable prime tower**, and verify all three after reopening. Check imported parts and local overrides on every plate. Apply the [slicer defaults](../README.md#slicer-guidance) to fit samples, re-exports and merged plates too. Keep separate artwork and inspection geometry out of the print unless requested.
2. Try Bambu Studio **Auto Rotate** on copies of each distinct part and fit sample. Compare the suggested bed face with the planned pose for continuous contact, strength, supports and fit. Prefer the full flat base when available. On a flat-backed crown ring, put the rim down and the battlements up. Respect deliberate user poses. Preserve the chosen face while turning around plate Z to square parts to the grid, then arrange and check spacing. See the [bed face comparison and CLI helper](https://github.com/RJAudas/codex-skills/blob/master/.agents/skills/coordinate-blender-assemblies/references/p3c-export.md#choose-the-bed-face-before-arranging).
3. Assign solid parts and contrasting faces to the intended filament colors. Regenerate thumbnails, reopen in Bambu Studio and check the filament preview against Blender. A palette alone can still print entirely from slot 1.
4. Use the P3C helper with `--prepare` on a staged copy after all imports and `--check-settings` on the final saved file. Test-slice all plates with the reviewed poses fixed. Keep breakaway gaps and moving joints clear of trapped support. Inspect the actual first layer of every object for the intended contact area and isolated starts. Verify the part list, orientation, dimensions, per-part color extrusion and [prime tower paths](../README.md#slicer-guidance) on every multicolor plate. Use the [P3C checker and publishing instructions](https://github.com/RJAudas/codex-skills/blob/master/.agents/skills/coordinate-blender-assemblies/references/p3c-export.md) when available. Do not send a print.
5. Back up the prior 3MF before publishing the checked project. Keep the last good version if validation fails and flag the issue. Update the README and scene table with root links and plate choices. Report the settings, spool mapping and any warnings.

## Seat snap latches without a gap

For a snug snap latch, design the two retaining faces to touch when fully closed. Target **0.00 mm nominal gap** in the opening direction between the seated arm and the underside of its catch. A gap here allows the lid to lift before the catch takes load. Measure it in a section through the actual overlap. Record the overlap and the clearance for sideways release separately.

When correcting a loose fit, keep the hinge, closed position and catch fixed where possible. Build up the arm toward the catch from its existing base. Check the flexible root, available travel, bed contact and opening stops after thickening. Keep running clearance along sliding faces and around the pivot. Zero nominal gap does not create preload. Use interference only with a deliberate flex path and a measured fit test.

Check that the relaxed catch blocks an initial lift and that the pressed arm clears it through opening and closing. Test the full-size parts in their print orientations for play, binding, complete return and repeated release before treating the fit as proven.

### Keep the latch engaged across hinge play

A lid that stays caught when pushed toward the hook and lifts free when pushed away has failed the retention test, even with zero seated gap. Check the actual shoulder bearing on the tab. Exclude the entry ramp, rounded corners and any area lost to sag or support cleanup.

* Give locating screws, hinge cheeks and moving barrels the smallest running fit the actual print and hardware allow. Use a close locating fit on the fixed side and just enough bearing clearance for free rotation. Reduce excess end float between the cheeks. Keep a short entry chamfer separate from the bearing. Do not rely on tightening the nut until the hinge binds.
* Measure the screw where it bears and the printed holes in their working orientation. For round coaxial bores, a first bound on travel from center is half the fixed hole's diametral clearance plus half the moving hole's. A 3.00 mm shank in 3.50 and 3.56 mm bores allows 0.53 mm from center, or 1.06 mm between extremes, before tilt. Check yaw over the bearing span, end float, flex, wear and print error at the latch itself. Use measured travel at the tab when available and avoid counting the same play twice.
* Subtract motion away from the hook and edge losses from usable overlap. Require positive bearing with reserve for handling. If needed, lengthen the flat hook with a backed root and keep its lead-in. At the opposite limit, verify local tab travel clears the longer nose across its whole width before the arm bottoms out. The thumb can move farther than the part under the hook. Check both end positions along the screw as well.
* For an exposed flat hook underside, provide a removable support when the slice or print shows it needs one. Use an accessible breakaway web, a controlled release gap and a grip or cutter entry. Keep attachments off the bearing face. Inspect the sliced separation and check that automatic supports do not fill the removal path.

Test a full-size hinge-to-hook sample with the actual screw, nut, material and print orientation. Push and rock the closed lid in each direction and lift at both corners without touching the release. Reject any escape. Then hold it at each limit, press, open, close and release repeatedly. Check for rubbing, incomplete return, damaged edges and new play. Treat untested clearances as trial dimensions.

## Ramp raised lettering on upright walls

A short horizontal ledge under a letter can sag even when the slicer places no support there. In the intended print orientation, start each downward-facing stroke flush with the wall and slope its underside up and out to the raised face. Apply this to curves, crossbars, the tops of openings inside letters and separate marks such as apostrophes. A bevel around the outside of the word can leave unsupported starts inside it.

One way to build the ramp is to shift the front outline upward relative to the outline at the wall and join matching edges. Keep the face readable and check the openings from the front. For two colors, a matching recess can carry the lettering into the wall so the first colored line has enough width. Keep the two volumes in contact without overlap.

For a straight ramp, the outward step per layer is `projection × layer height / rise`. In one test slice, 0.72 mm of projection over 0.88 mm of rise gave about 0.16 mm per 0.20 mm layer. The square ledge produced overhang paths without support. The ramp sliced without either at the lettering. This was a digital check with a 0.4 mm nozzle. Pick the slope for the actual line width, layer height and material.

Inspect the first few layers of each stroke for overlap with the layer below, missing thin lines, bridges and support. Check small openings and punctuation in the filament preview. For a physical test, crop a full-size strip and keep it upright like the wall, even if Auto Rotate favors its back.

## Route an edit

1. Read the project instructions and manifest. Identify the requested design, its source scene and affected consumers. If the manifest is missing or stale, inspect the saved scenes and any live changes. File dates, backup suffixes and the current viewport alone are insufficient to pick the master.
2. Check the expected filepath, scene name and target objects immediately before mutation. Select a different scene deliberately when needed. Inspect linked data before editing. Share common parts, copy objects for independent poses and copy the affected datablocks for variant-only geometry. Keep one writer per file.
3. Recheck affected scenes and exports, including unchanged variants that share edited parts. Update the manifest alongside the model when scene names, purposes, edit scope, sharing, preferred design or output mappings change. Confirm it matches the saved file. Report the master and the relevant scene names.

The [Blender assembly skill](https://github.com/RJAudas/codex-skills/tree/master/.agents/skills/coordinate-blender-assemblies) includes a read-only scene checker. The [3D project scaffolder](https://github.com/RJAudas/codex-skills/tree/master/.agents/skills/scaffold-3d-projects) includes a blank manifest for both Personal and Etsy projects.
