# Mounting and attachment systems

Follow the installation and removal paths for gravity-supported, captured and magnetically held plates.

[Open the gallery](../../G16-mounting-and-attachment-systems.blend) · [Intent catalog](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g16)

<a id="g16-001"></a>

## G16-001 · French cleat

Lower an angled cleat to support a plate under gravity.

- **Use and access** Lower the plate vertically onto the bevel. Lift above the hook before pulling away.
- **Constraints and removal** The seated bevel resists outward pull under downward load. The plate can lift off or slide sideways.
- **Print pose and failure points** Lay the end profile on the bed. Inspect the bevel, back plates and fastener access in the target mount.
- **Nominal inputs** bevel rise mm = 5 · bevel run mm = 5.
- **Editable geometry** [G16-001 MASTER](../../G16-mounting-and-attachment-systems.blend). Native master.
- **Lookup terms** hang a plate on the wall · bevel cleat.
- **Fit and evidence** flank allowance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G16-digital.json) · [Saved-file checks](../../validation/G16-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g16-002"></a>

## G16-002 · Keyhole hanger

Mount removable badges with short lateral travel.

- **Use and access** Pass the head through the round entry along +Z, then slide +X to the closed slot end. Reverse in order.
- **Constraints and removal** Pass the head through the round entry along +Z, then slide +X to the closed slot end. Reverse in order. The head blocks face-normal withdrawal in the narrow slot. The end stops forward travel.
- **Print pose and failure points** Inspect head-to-stem transition, bearing area behind the plate, and finger purchase.
- **Nominal size** Stud measures 8 × 8 × 10 mm along X, Y and Z. The canonical source defines its profile.
- **Editable geometry** [G13-006 MASTER](../../G13-holes-cutouts-and-pockets.blend). Local study of G13-006.
- **Lookup terms** hang from a screw · headed stud mount.
- **Fit and evidence** unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G16-digital.json) · [Saved-file checks](../../validation/G16-full-readback.json). Physical testing pending.
- **Related geometry** [G13-006](../G13/catalog.md#g13-006).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g16-003"></a>

## G16-003 · Hook-over-edge mount

Hang from the top of a thin plate with a single rigid hook.

- **Use and access** Drop the hook over the top edge. Lift before pulling it outward.
- **Constraints and removal** The crown carries downward load. The return leg blocks outward pull while seated; sliding along the edge remains free.
- **Print pose and failure points** Lay the hook on its side. Inspect crown roots and measure the target edge thickness.
- **Nominal inputs** demo edge mm = 3 · hook width mm = 8.
- **Editable geometry** [G16-003 MASTER](../../G16-mounting-and-attachment-systems.blend). Native master.
- **Lookup terms** hook over a rim · hang over an edge.
- **Fit and evidence** edge allowance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G16-digital.json) · [Saved-file checks](../../validation/G16-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g16-004"></a>

## G16-004 · Rail-mounted slide-on plate

Guide a flat carriage repeatedly while shoulders capture it across the rail.

- **Use and access** Feed the head through an open end. Slide back out through either end.
- **Constraints and removal** The undercut blocks lift. The open ends allow axial escape; long contact faces can bind.
- **Print pose and failure points** Print the track on its end to expose the profile. Check the lip and sliding faces for seams.
- **Nominal inputs** rail length mm = 36 · carriage length mm = 10 · stroke mm = 16.
- **Editable geometry** [G05-003 MASTER](../../G05-slides-and-linear-guides.blend). Local study of G05-003.
- **Lookup terms** slide a plate onto a rail · mounting track.
- **Fit and evidence** running flank allowance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G16-digital.json) · [Saved-file checks](../../validation/G16-full-readback.json). Physical testing pending.
- **Related geometry** [G05-003](../G05/catalog.md#g05-003).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g16-005"></a>

## G16-005 · Pegboard hook

Rotate a rear tang through an opening and seat the hook against the panel.

- **Use and access** Raise the hook 5 mm and tilt it 55 degrees, feed the tang through the slot, then rotate and lower the foot. Reverse to remove.
- **Constraints and removal** The tang overlaps the rear face. The slot floor supports the tine; the front foot limits tipping.
- **Print pose and failure points** Print the hook on its side. Match the actual panel thickness and opening before adaptation.
- **Nominal inputs** demo panel thickness mm = 3 · opening width height mm = [6, 9].
- **Editable geometry** [G16-005 MASTER](../../G16-mounting-and-attachment-systems.blend). Native master.
- **Lookup terms** perforated panel hook · insert and rotate.
- **Fit and evidence** panel fit unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G16-digital.json) · [Saved-file checks](../../validation/G16-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g16-006"></a>

## G16-006 · Magnetic attachment plate

Bring a magnet carrier against a mating plate with a flush steel target.

- **Use and access** Side-load the disc and shutter, bond the target in its pocket, then lower the target plate. Lift or peel to release.
- **Constraints and removal** Attraction depends on the field through the carrier roof. A steel target has no pole requirement. Side slip remains possible.
- **Print pose and failure points** Print the target recess up by turning that plate over. Check roof thickness, pocket access and the actual hardware.
- **Nominal inputs** magnet OD thickness mm = [8, 3] · demo target OD thickness mm = [9, 1].
- **Hardware or inspection gauges** Magnet proxy · Steel target envelope.
- **Editable geometry** [G16-006 MASTER](../../G16-mounting-and-attachment-systems.blend). Native master.
- **Lookup terms** magnetic mounting plate · detachable magnetic mount.
- **Fit and evidence** target fit and attachment unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G16-digital.json) · [Saved-file checks](../../validation/G16-full-readback.json). Physical testing pending.
- **Related geometry** [G15-004](../G15/catalog.md#g15-004).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

