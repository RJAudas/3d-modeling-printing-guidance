<a id="studies"></a>

# Printability and manufacturing patterns

[Open the Blender project](../../G18-printability-and-manufacturing-patterns.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g18) · [Verification](#verification)

[Self-supporting horizontal opening](#g18-001) · [Chamfer under a ledge](#g18-002) · [Short bridge over an open slot](#g18-003) · [Sacrificial membrane](#g18-004) · [Split for print orientation](#g18-005) · [First-layer edge relief](#g18-006)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

<a id="g18-001"></a>

## G18-001 · Self-supporting horizontal opening

Pass a shaft through a sideways bore with a peaked roof.

**Append** [G13-010 MASTER](../../G13-holes-cutouts-and-pockets.blend) from [G13 · Holes, cutouts and pockets](../G13/catalog.md#g13-010)

[![G18-001 · Self-supporting horizontal opening in Blender](../../../scene-previews/G18/G18-001.webp)](../../../scene-previews/G18/G18-001.webp)

- **Use** Feed along Y under the peak.
- **Release** Reverse the installation path with access to the entry face.
- **Print** Print standing on the flat foot. Inspect the top of the round control and the peaked roof.
- **Nominal** Sample measures 24 × 10 × 18 mm along X, Y and Z.
- **Hardware or gauges** Shaft gauge
- **Variants** Round horizontal control

[Construction](../../scripts/phase2_manufacturing.py) · [Scene](../../../GALLERY.md#g18-001) · [Back to studies](#studies)

<a id="g18-002"></a>

## G18-002 · Chamfer under a ledge

Replace the underside of a projecting ledge with a continuous slope.

**Append** [G18-002 MASTER](../../G18-printability-and-manufacturing-patterns.blend)

[![G18-002 · Chamfer under a ledge in Blender](../../../scene-previews/G18/G18-002.webp)](../../../scene-previews/G18/G18-002.webp)

- **Use** Print upright on the narrow foot. Compare the first layer beyond the stem in each sample.
- **Retention** The added wedge consumes space below the ledge; check that the underside can change.
- **Print** Keep the top service face level. Compare underside paths and access for cleanup.
- **Nominal** projection 12 mm · rise 8 mm
- **Variants** Horizontal underside

[Construction](../../scripts/phase2_manufacturing.py) · [Scene](../../../GALLERY.md#g18-002) · [Back to studies](#studies)

<a id="g18-003"></a>

## G18-003 · Short bridge over an open slot

Span an open slot between two established supports.

**Append** [G18-003 MASTER](../../G18-printability-and-manufacturing-patterns.blend)

[![G18-003 · Short bridge over an open slot in Blender](../../../scene-previews/G18/G18-003.webp)](../../../scene-previews/G18/G18-003.webp)

- **Use** Stand both feet on the bed. The roof must bridge from the left pier to the right.
- **Retention** Sag depends on span, direction, cooling and material. The slot ends provide inspection access.
- **Print** Inspect the first spanning layer and underside from the open ends.
- **Nominal** open span 10 mm · roof thickness 2 mm · roof width 8 mm

[Construction](../../scripts/phase2_manufacturing.py) · [Scene](../../../GALLERY.md#g18-003) · [Back to studies](#studies)

<a id="g18-004"></a>

## G18-004 · Sacrificial membrane

Temporarily close a stepped hole so the next layers can form a smaller bore.

**Append** [G18-004 MASTER](../../G18-printability-and-manufacturing-patterns.blend)

[![G18-004 · Sacrificial membrane in Blender](../../../scene-previews/G18/G18-004.webp)](../../../scene-previews/G18/G18-004.webp)

- **Use** Print counterbore down. Pierce the thin center from above and clear it through the open recess.
- **Retention** Remove the web before a fastener passes through. Tool access and clean breakaway require a print.
- **Print** The 0.20 mm web illustrates one layer on the inherited 0.20 mm diagnostic plate; rebind to the actual process.
- **Nominal** demo membrane 0.2 mm · through bore 5 mm · counterbore 12 mm
- **Variants** After removal

[Construction](../../scripts/phase2_manufacturing.py) · [Scene](../../../GALLERY.md#g18-004) · [Back to studies](#studies)

<a id="g18-005"></a>

## G18-005 · Split for print orientation

Split an overhanging L into two parts with accessible print faces.

**Append** [G18-005 MASTER](../../G18-printability-and-manufacturing-patterns.blend)

[![G18-005 · Split for print orientation in Blender](../../../scene-previews/G18/G18-005.webp)](../../../scene-previews/G18/G18-005.webp)

- **Use** Print the upright on its side and the shelf broad top down. Align the lap surfaces and bond if permanent retention is needed.
- **Retention** The lap locates the height and increases bonding area. It lifts apart until secured.
- **Print** Compare the unsplit upright with each flat print pose. Inspect both mating faces before joining.
- **Nominal** shelf projection 16 mm · lap length 4 mm
- **Variants** Unsplit upright · Independent print poses
- **Fit** bond line unresolved

[J18](../../../joint-reference/joint-catalog.md#j18) · [Construction](../../scripts/phase2_manufacturing.py) · [Scene](../../../GALLERY.md#g18-005) · [Back to studies](#studies)

<a id="g18-006"></a>

## G18-006 · First-layer edge relief

Make room for a flared first layer at two mating edges.

**Append** [G18-006 MASTER](../../G18-printability-and-manufacturing-patterns.blend)

[![G18-006 · First-layer edge relief in Blender](../../../scene-previews/G18/G18-006.webp)](../../../scene-previews/G18/G18-006.webp)

- **Use** Place the relieved edges on the bed. Compare the two faces above the bevel with the square control.
- **Retention** The illustrated relief is schematic. Measure the printed edge before choosing a functional relief size.
- **Print** Use the existing profile and compare the bottom edge. Slicer compensation is a separate setting.
- **Nominal** unrelieved width 18 mm · schematic relief leg 0.5 mm
- **Variants** Square edge
- **Fit** calibrated edge relief unresolved

[Construction](../../scripts/phase2_manufacturing.py) · [Scene](../../../GALLERY.md#g18-006) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/G18-digital.json) · [Blender readback](../../validation/G18-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
