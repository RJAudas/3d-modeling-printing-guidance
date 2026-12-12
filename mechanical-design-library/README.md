# Using the mechanical design library

[Choose by function](catalog.md) · [Browse the scenes](../GALLERY.md) · [Open a Blender project](catalog.md#browse-the-files) · [Maintain the library](MAINTAINING.md)

## Find a pattern

For a design recommendation, start with the motion you want to allow. A [dovetail slide](galleries/G05/catalog.md#g05-002) blocks lift but can still slide out of either end. Add a [travel stop](galleries/G05/catalog.md#g05-006) if the carriage must stay on the rail in that direction. Check that you still have a way to install it.

From the repository root, search by phrase, list a gallery or request a single record. These commands use only the Python standard library. Try `"hold lid open"` to compare a friction hinge with a detent hinge.

```powershell
python mechanical-design-library/scripts/lookup.py "pinless hinge"
python mechanical-design-library/scripts/lookup.py G15
python mechanical-design-library/scripts/lookup.py G15-002 --json
```

An exact ID shows the study, collection, fit status and evidence. In JSON, paths start at the repository root. The underlying [registry](pattern-registry.json) uses the mechanical library folder as its base. The lookup follows the original [joint manifest](../joint-reference/joint-manifest.json) for J01–J21 and A01.

## Inspect and adapt a pattern

1. Open `study_file` and choose `scene` in Blender’s Scene menu. Use the numbered study to inspect the mechanism, entry path and clearance. Display copies can be scaled or rotated.
2. In your target file, choose **File → Append**, open `master_file`, then choose **Collection** and select `collection`. One coordinate unit in the master represents one millimetre.
3. Keep the two mating surfaces aligned while changing dimensions. Check the lead-in, supporting material, full range of travel and space for fingers or tools during removal.
4. For a variant, inspect the **VAR** collection in the master project. Only export objects with `export_solid` set to true. Supply physical hardware separately. Leave gauges, cutters and display copies out of the print.

| Inspect this scene | Append this collection | Where to find the master |
|---|---|---|
| [G03-008 · Push-button latch](../GALLERY.md#g03-008) | [G03-008 MASTER](G03-locks-latches-and-catches.blend) | The latch lives in the same file. |
| [G02-002 · Pinless hinge](../GALLERY.md#g02-002) | [J13 MASTER](../joint-reference/blender/joint-reference.blend) | The hinge gallery includes a local copy of the [original joint](../joint-reference/joint-catalog.md#j13). |
| [G15-002 · Captive nut](../GALLERY.md#g15-002) | [G13-007 MASTER](G13-holes-cutouts-and-pockets.blend) | The hardware study is a display view of the [side-loading pocket](galleries/G13/catalog.md#g13-007). |

## Read the evidence

The [validation index](validation/README.md) and [Phase 2 report](validation/phase2.md) distinguish geometry checks, sampled movement, clean appends and diagnostic slices. Contact in a flexure study identifies where the part must bend. The model alone cannot tell you the insertion force, service life or acceptable play.

Use your target printer, material and orientation to choose allowances. If a fit is unresolved, print a full-size interface coupon and record the result before committing to the whole part. See the [physical trial procedures](validation/physical-trials.md).

## Glue-in magnet pockets

For a face-loaded disc magnet, include one small half-round glue channel in the pocket sidewall. In CAD, center a smaller cylindrical cutter on the pocket circumference, parallel to the insertion axis. Start the cut at the flat seating floor and carry it to the open rim. Excess adhesive can then escape alongside the magnet as it seats. Place the channel where enough material remains between the groove and the part exterior.

Set each part in its intended print orientation before placing the channel. View a horizontal or inclined bore straight into its mouth with build-up pointing up. Put the channel at 12 or 6 o’clock so a side-facing notch cannot droop into the opening. For an inclined bore, project build-up onto the plane of the rim to find those positions. For a bore pointing straight up or down, the rim lies in one layer. Use the bed-front or bed-back edge and check the bridge over a face-down pocket. Check each mating piece in its own print pose and inspect the sliced walls and roof at the channel.

For a flush face, use the measured magnet thickness as the nominal pocket depth. The 5 mm diameter × 2 mm thick test magnet illustrates the geometry. Its coupon has a 2 mm deep seat and a channel 1.4 mm wide at the opening and 0.7 mm deep into the wall. Use those channel dimensions as a starting point. Check that the outlet stays open in the intended slice, then dry-fit the actual magnet in a full-size coupon to select the pocket diameter. [Pocket detail](../print-studies/flush-magnet/pocket-detail.png) · [Three-diameter fit coupon](../print-studies/flush-magnet/sidewall-channel.3mf)

On the dental set’s P3C fit strip, the 5.4 mm bore gave the preferred fit for the 5 × 2 mm discs. The tooth and dock pockets use that diameter with the same sidewall channel. Confirm the diameter on your own strip.

## Rebuild

See [Maintaining the library](MAINTAINING.md) for dependencies, pilot builds, catalog refreshes and audits. The [roadmap](roadmap.md) tracks the remaining coverage.
