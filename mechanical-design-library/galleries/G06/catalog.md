<a id="studies"></a>

# Springs and compliant mechanisms

[Open the Blender project](../../G06-springs-and-compliant-mechanisms.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g06) · [Verification](#verification)

[Cantilever leaf spring](#g06-001) · [Supported leaf spring](#g06-002) · [Serpentine flexure](#g06-003) · [U-shaped spring clip](#g06-004) · [Spiral planar spring](#g06-005) · [Living hinge / thin-web flexure](#g06-006)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

Displaced shapes illustrate motion. Test return force, fatigue and allowable deflection on a printed part.

<a id="g06-001"></a>

## G06-001 · Cantilever leaf spring

Apply a transverse displacement at one free tip.

**Append** [G06-001 MASTER](../../G06-springs-and-compliant-mechanisms.blend)

[![G06-001 · Cantilever leaf spring in Blender](../../../scene-previews/G06/G06-001.webp)](../../../scene-previews/G06/G06-001.webp)

- **Use** Hold the thick heel. Press the far end toward the foot; inspect the curved transition.
- **Retention** The displaced view is schematic. Material, recovery, force and cycle life require a printed trial.
- **Print** Lay the wide side down so toolpaths follow the beam. Inspect the 1.6 mm leaf and root.
- **Nominal** leaf 1.6 mm · free length 19 mm · root radius 3 mm

[Construction](../../scripts/phase2_springs.py) · [Scene](../../../GALLERY.md#g06-001) · [Back to studies](#studies)

<a id="g06-002"></a>

## G06-002 · Supported leaf spring

Flex the center of a strip between two fixed feet.

**Append** [G06-002 MASTER](../../G06-springs-and-compliant-mechanisms.blend)

[![G06-002 · Supported leaf spring in Blender](../../../scene-previews/G06/G06-002.webp)](../../../scene-previews/G06/G06-002.webp)

- **Use** Fix both feet and press the crown. Both ends share the load and remain fixed.
- **Retention** The displaced view is schematic. Material, recovery, force and cycle life require a printed trial.
- **Print** Print on its long side. Look for separation at both roots.
- **Nominal** leaf 1.5 mm · support span 22 mm

[Construction](../../scripts/phase2_springs.py) · [Scene](../../../GALLERY.md#g06-002) · [Back to studies](#studies)

<a id="g06-003"></a>

## G06-003 · Serpentine flexure

Extend the distance between two pads with three open turns.

**Append** [G06-003 MASTER](../../G06-springs-and-compliant-mechanisms.blend)

[![G06-003 · Serpentine flexure in Blender](../../../scene-previews/G06/G06-003.webp)](../../../scene-previews/G06/G06-003.webp)

- **Use** Hold the lower pad and move the upper pad along Y. Keep adjacent turns clear.
- **Retention** The displaced view is schematic. Material, recovery, force and cycle life require a printed trial.
- **Print** Print flat. Inspect inner turns and confirm that neighboring runs remain separate.
- **Nominal** ribbon width 1.5 mm · thickness 2 mm · pitch 4 mm

[Construction](../../scripts/phase2_springs.py) · [Scene](../../../GALLERY.md#g06-003) · [Back to studies](#studies)

<a id="g06-004"></a>

## G06-004 · U-shaped spring clip

Squeeze two opposing contact tips toward each other.

**Append** [G06-004 MASTER](../../G06-springs-and-compliant-mechanisms.blend)

[![G06-004 · U-shaped spring clip in Blender](../../../scene-previews/G06/G06-004.webp)](../../../scene-previews/G06/G06-004.webp)

- **Use** Press the free tips inward. The rounded U joins both arms without a hook.
- **Retention** The displaced view is schematic. Material, recovery, force and cycle life require a printed trial.
- **Print** Print flat and inspect the inner bend before cycling.
- **Nominal** arm width 2 mm · thickness 4 mm · bend center radius 5 mm

[Construction](../../scripts/phase2_springs.py) · [Scene](../../../GALLERY.md#g06-004) · [Back to studies](#studies)

<a id="g06-005"></a>

## G06-005 · Spiral planar spring

Allow a small in-plane angular displacement at the center pad.

**Append** [G06-005 MASTER](../../G06-springs-and-compliant-mechanisms.blend)

[![G06-005 · Spiral planar spring in Blender](../../../scene-previews/G06/G06-005.webp)](../../../scene-previews/G06/G06-005.webp)

- **Use** Hold the outer pad and turn the center pad through the illustrated short angle.
- **Retention** The displaced view is schematic. Material, recovery, force and cycle life require a printed trial.
- **Print** Print flat; inspect the inside termination and gaps between turns.
- **Nominal** turns 1.65 · ribbon width 1.3 mm · thickness 2 mm

[Construction](../../scripts/phase2_springs.py) · [Scene](../../../GALLERY.md#g06-005) · [Back to studies](#studies)

<a id="g06-006"></a>

## G06-006 · Living hinge / thin-web flexure

Fold a one-piece cover for occasional opening.

**Append** [G02-006 MASTER](../../G02-hinges-and-pivots.blend) from [G02 · Hinges and pivots](../G02/catalog.md#g02-006)

[![G06-006 · Living hinge / thin-web flexure in Blender](../../../scene-previews/G06/G06-006.webp)](../../../scene-previews/G06/G06-006.webp)

- **Use** Print the two leaves and connecting web together.
- **Release** Flex back to rest. The ligament is integral.
- **Retention** Continuity across the web holds the leaves together.
- **Print** Orient paths across the web and test the actual material, transition and cycle use.
- **Nominal** web span 6 mm · web section 0.7 mm

[Construction](../../scripts/phase2_springs.py) · [Scene](../../../GALLERY.md#g06-006) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/G06-digital.json) · [Blender readback](../../validation/G06-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
