# Printability and manufacturing patterns

Inspect print direction, unsupported regions and access for cleanup on six manufacturing examples.

[Open the gallery](../../G18-printability-and-manufacturing-patterns.blend) · [Intent catalog](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g18)

<a id="g18-001"></a>

## G18-001 · Self-supporting horizontal opening

Pass a shaft through a sideways bore with a peaked roof.

- **Use and access** Feed along Y under the peak.
- **Constraints and removal** Reverse the installation path with access to the entry face. Functional seating and access are shown against the cut sample.
- **Print pose and failure points** Print standing on the flat foot. Inspect the top of the round control and the peaked roof.
- **Nominal size** Sample measures 24 × 10 × 18 mm along X, Y and Z. The canonical source defines its profile.
- **Hardware or inspection gauges** Shaft gauge.
- **Editable geometry** [G13-010 MASTER](../../G13-holes-cutouts-and-pockets.blend). Local study of G13-010.
- **Lookup terms** make a sideways hole easier to print · teardrop bore.
- **Fit and evidence** unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G18-digital.json) · [Saved-file checks](../../validation/G18-full-readback.json). Physical testing pending.
- **Related geometry** [G13-010](../G13/catalog.md#g13-010).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g18-002"></a>

## G18-002 · Chamfer under a ledge

Replace the underside of a projecting ledge with a continuous slope.

- **Use and access** Print upright on the narrow foot. Compare the first layer beyond the stem in each sample.
- **Constraints and removal** The added wedge consumes space below the ledge; check that the underside can change.
- **Print pose and failure points** Keep the top service face level. Compare underside paths and access for cleanup.
- **Nominal inputs** projection mm = 12 · rise mm = 8.
- **Editable geometry** [G18-002 MASTER](../../G18-printability-and-manufacturing-patterns.blend). Native master.
- **Lookup terms** avoid support under a lip · sloped underside.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G18-digital.json) · [Saved-file checks](../../validation/G18-full-readback.json). Physical testing pending.

<a id="g18-003"></a>

## G18-003 · Short bridge over an open slot

Span an open slot between two established supports.

- **Use and access** Stand both feet on the bed. The roof must bridge from the left pier to the right.
- **Constraints and removal** Sag depends on span, direction, cooling and material. The slot ends provide inspection access.
- **Print pose and failure points** Inspect the first spanning layer and underside from the open ends.
- **Nominal inputs** open span mm = 10 · roof thickness mm = 2 · roof width mm = 8.
- **Editable geometry** [G18-003 MASTER](../../G18-printability-and-manufacturing-patterns.blend). Native master.
- **Lookup terms** bridge between posts · roof over a slot.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G18-digital.json) · [Saved-file checks](../../validation/G18-full-readback.json). Physical testing pending.

<a id="g18-004"></a>

## G18-004 · Sacrificial membrane

Temporarily close a stepped hole so the next layers can form a smaller bore.

- **Use and access** Print counterbore down. Pierce the thin center from above and clear it through the open recess.
- **Constraints and removal** Remove the web before a fastener passes through. Tool access and clean breakaway require a print.
- **Print pose and failure points** The 0.20 mm web illustrates one layer on the inherited 0.20 mm diagnostic plate; rebind to the actual process.
- **Nominal inputs** demo membrane mm = 0.2 · through bore mm = 5 · counterbore mm = 12.
- **Editable geometry** [G18-004 MASTER](../../G18-printability-and-manufacturing-patterns.blend). Native master.
- **Lookup terms** breakaway roof · sacrificial hole membrane.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G18-digital.json) · [Saved-file checks](../../validation/G18-full-readback.json). Physical testing pending.

<a id="g18-005"></a>

## G18-005 · Split for print orientation

Split an overhanging L into two parts with accessible print faces.

- **Use and access** Print the upright on its side and the shelf broad top down. Align the lap surfaces and bond if permanent retention is needed.
- **Constraints and removal** The lap locates the height and increases bonding area. It lifts apart until secured.
- **Print pose and failure points** Compare the unsplit upright with each flat print pose. Inspect both mating faces before joining.
- **Nominal inputs** shelf projection mm = 16 · lap length mm = 4.
- **Editable geometry** [G18-005 MASTER](../../G18-printability-and-manufacturing-patterns.blend). Native master.
- **Lookup terms** split so both pieces print flat · reorient a shelf.
- **Fit and evidence** bond line unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G18-digital.json) · [Saved-file checks](../../validation/G18-full-readback.json). Physical testing pending.
- **Related geometry** [J18](../../../joint-reference/joint-catalog.md).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g18-006"></a>

## G18-006 · First-layer edge relief

Make room for a flared first layer at two mating edges.

- **Use and access** Place the relieved edges on the bed. Compare the two faces above the bevel with the square control.
- **Constraints and removal** The illustrated relief is schematic. Measure the printed edge before choosing a functional relief size.
- **Print pose and failure points** Use the existing profile and compare the bottom edge. Slicer compensation is a separate setting.
- **Nominal inputs** unrelieved width mm = 18 · schematic relief leg mm = 0.5.
- **Editable geometry** [G18-006 MASTER](../../G18-printability-and-manufacturing-patterns.blend). Native master.
- **Lookup terms** elephant foot at a joint · first-layer chamfer.
- **Fit and evidence** calibrated edge relief unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G18-digital.json) · [Saved-file checks](../../validation/G18-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

