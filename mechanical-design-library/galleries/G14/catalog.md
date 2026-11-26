# Structural reinforcement

Compare six reinforced samples with their plain controls and trace how each changes the section under load.

[Open the gallery](../../G14-structural-reinforcement.blend) · [Intent catalog](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g14)

<a id="g14-001"></a>

## G14-001 · Straight reinforcing rib

Add section depth along the span of a plate.

- **Use and access** Support the two short ends and consider a load across the broad face.
- **Constraints and removal** The rib ends concentrate load; inspect their fusion into the plate.
- **Print pose and failure points** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal inputs** span mm = 30 · rib width mm = 2 · rib height above plate mm = 5.
- **Editable geometry** [G14-001 MASTER](../../G14-structural-reinforcement.blend). Native master.
- **Lookup terms** rib this wall · stiffen a plate.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G14-digital.json) · [Saved-file checks](../../validation/G14-full-readback.json). Physical testing pending.

<a id="g14-002"></a>

## G14-002 · Triangular gusset

Brace a right-angle bracket against opening at the inside corner.

- **Use and access** Follow the web from the upright into the foot. Keep the mounting faces clear.
- **Constraints and removal** The gusset takes up inner-corner space and its roots carry the load.
- **Print pose and failure points** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal inputs** web width mm = 3 · upright mm = 16.
- **Editable geometry** [G14-002 MASTER](../../G14-structural-reinforcement.blend). Native master.
- **Lookup terms** brace a corner · gusset web.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G14-digital.json) · [Saved-file checks](../../validation/G14-full-readback.json). Physical testing pending.

<a id="g14-003"></a>

## G14-003 · Reinforced boss

Carry lateral load from a hollow post into its base.

- **Use and access** Compare radial webs with the plain boss. The axial bore stays open.
- **Constraints and removal** Inspect the rib-to-boss junction and screw access; hardware sizing is separate.
- **Print pose and failure points** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal inputs** bore diameter mm = 4 · rib width mm = 2.2.
- **Editable geometry** [G14-003 MASTER](../../G14-structural-reinforcement.blend). Native master.
- **Lookup terms** strengthen a screw post · ribbed boss.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G14-digital.json) · [Saved-file checks](../../validation/G14-full-readback.json). Physical testing pending.
- **Related geometry** [G13-008](../G13/catalog.md#g13-008).

<a id="g14-004"></a>

## G14-004 · Root fillet

Blend the inside of an upright into its base.

- **Use and access** Trace the tangent arc from the vertical face to the floor. Check clearance at the corner.
- **Constraints and removal** A mating part with a sharp corner can foul the added radius.
- **Print pose and failure points** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal inputs** inside radius mm = 4.
- **Editable geometry** [G14-004 MASTER](../../G14-structural-reinforcement.blend). Native master.
- **Lookup terms** blend a wall root · inside fillet.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G14-digital.json) · [Saved-file checks](../../validation/G14-full-readback.json). Physical testing pending.

<a id="g14-005"></a>

## G14-005 · Edge flange / return lip

Fold one long edge upward to deepen a flat section.

- **Use and access** Compare the cross-sections along the span under out-of-plane bending.
- **Constraints and removal** The flange adds height along one edge; bending and twisting depend on load direction.
- **Print pose and failure points** Print on the flat foot. Inspect fusion at the junction and layer direction under bending.
- **Nominal inputs** plate thickness mm = 2 · flange total height mm = 9.
- **Editable geometry** [G14-005 MASTER](../../G14-structural-reinforcement.blend). Native master.
- **Lookup terms** stiffen a sheet edge · return flange.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G14-digital.json) · [Saved-file checks](../../validation/G14-full-readback.json). Physical testing pending.

<a id="g14-006"></a>

## G14-006 · Corrugated stiffening profile

Use a repeating corrugation to create a directional panel section.

- **Use and access** Compare three waves with a flat sheet of the same footprint and vertical thickness.
- **Constraints and removal** Inspect troughs and ridge direction. The developed material length changes.
- **Print pose and failure points** Print on a profile end. Inspect trough continuity.
- **Nominal inputs** pitch mm = 10 · vertical thickness mm = 2 · peak to trough mm = 3.6.
- **Editable geometry** [G14-006 MASTER](../../G14-structural-reinforcement.blend). Native master.
- **Lookup terms** corrugated sheet · directional stiffening.
- **Fit and evidence** not applicable. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G14-digital.json) · [Saved-file checks](../../validation/G14-full-readback.json). Physical testing pending.

