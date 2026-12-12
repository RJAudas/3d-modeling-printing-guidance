<a id="studies"></a>

# Structural reinforcement

[Open the Blender project](../../G14-structural-reinforcement.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g14) · [Verification](#verification)

[Straight reinforcing rib](#g14-001) · [Triangular gusset](#g14-002) · [Reinforced boss](#g14-003) · [Root fillet](#g14-004) · [Edge flange / return lip](#g14-005) · [Corrugated stiffening profile](#g14-006)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

<a id="g14-001"></a>

## G14-001 · Straight reinforcing rib

Add section depth along the span of a plate.

**Append** [G14-001 MASTER](../../G14-structural-reinforcement.blend)

[![G14-001 · Straight reinforcing rib in Blender](../../../scene-previews/G14/G14-001.webp)](../../../scene-previews/G14/G14-001.webp)

- **Use** Support the two short ends and consider a load across the broad face.
- **Retention** The rib ends concentrate load; inspect their fusion into the plate.
- **Print** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal** span 30 mm · rib width 2 mm · rib height above plate 5 mm
- **Variants** Plain reference

[Construction](../../scripts/phase2_reinforcement.py) · [Scene](../../../GALLERY.md#g14-001) · [Back to studies](#studies)

<a id="g14-002"></a>

## G14-002 · Triangular gusset

Brace a right-angle bracket against opening at the inside corner.

**Append** [G14-002 MASTER](../../G14-structural-reinforcement.blend)

[![G14-002 · Triangular gusset in Blender](../../../scene-previews/G14/G14-002.webp)](../../../scene-previews/G14/G14-002.webp)

- **Use** Follow the web from the upright into the foot. Keep the mounting faces clear.
- **Retention** The gusset takes up inner-corner space and its roots carry the load.
- **Print** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal** web width 3 mm · upright 16 mm
- **Variants** Plain reference

[Construction](../../scripts/phase2_reinforcement.py) · [Scene](../../../GALLERY.md#g14-002) · [Back to studies](#studies)

<a id="g14-003"></a>

## G14-003 · Reinforced boss

Carry lateral load from a hollow post into its base.

**Append** [G14-003 MASTER](../../G14-structural-reinforcement.blend)

[![G14-003 · Reinforced boss in Blender](../../../scene-previews/G14/G14-003.webp)](../../../scene-previews/G14/G14-003.webp)

- **Use** Compare radial webs with the plain boss. The axial bore stays open.
- **Retention** Inspect the rib-to-boss junction and screw access; hardware sizing is separate.
- **Print** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal** bore diameter 4 mm · rib width 2.2 mm
- **Variants** Plain reference

[G13-008](../G13/catalog.md#g13-008) · [Construction](../../scripts/phase2_reinforcement.py) · [Scene](../../../GALLERY.md#g14-003) · [Back to studies](#studies)

<a id="g14-004"></a>

## G14-004 · Root fillet

Blend the inside of an upright into its base.

**Append** [G14-004 MASTER](../../G14-structural-reinforcement.blend)

[![G14-004 · Root fillet in Blender](../../../scene-previews/G14/G14-004.webp)](../../../scene-previews/G14/G14-004.webp)

- **Use** Trace the tangent arc from the vertical face to the floor. Check clearance at the corner.
- **Retention** A mating part with a sharp corner can foul the added radius.
- **Print** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal** inside radius 4 mm
- **Variants** Plain reference

[Construction](../../scripts/phase2_reinforcement.py) · [Scene](../../../GALLERY.md#g14-004) · [Back to studies](#studies)

<a id="g14-005"></a>

## G14-005 · Edge flange / return lip

Fold one long edge upward to deepen a flat section.

**Append** [G14-005 MASTER](../../G14-structural-reinforcement.blend)

[![G14-005 · Edge flange / return lip in Blender](../../../scene-previews/G14/G14-005.webp)](../../../scene-previews/G14/G14-005.webp)

- **Use** Compare the cross-sections along the span under out-of-plane bending.
- **Retention** The flange adds height along one edge; bending and twisting depend on load direction.
- **Print** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal** plate thickness 2 mm · flange total height 9 mm
- **Variants** Plain reference

[Construction](../../scripts/phase2_reinforcement.py) · [Scene](../../../GALLERY.md#g14-005) · [Back to studies](#studies)

<a id="g14-006"></a>

## G14-006 · Corrugated stiffening profile

Use a repeating corrugation to create a directional panel section.

**Append** [G14-006 MASTER](../../G14-structural-reinforcement.blend)

[![G14-006 · Corrugated stiffening profile in Blender](../../../scene-previews/G14/G14-006.webp)](../../../scene-previews/G14/G14-006.webp)

- **Use** Compare three waves with a flat sheet of the same footprint and vertical thickness.
- **Retention** Inspect troughs and ridge direction. The developed material length changes.
- **Print** Print on a profile end. Inspect trough continuity.
- **Nominal** pitch 10 mm · vertical thickness 2 mm · peak to trough 3.6 mm
- **Variants** Plain reference

[Construction](../../scripts/phase2_reinforcement.py) · [Scene](../../../GALLERY.md#g14-006) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/G14-digital.json) · [Blender readback](../../validation/G14-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
