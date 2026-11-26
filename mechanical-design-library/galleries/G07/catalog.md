# Ratchets, detents and indexing

Compare an engaged tooth flank, a rounded detent and a removable pin as ways to restrict motion or select a position.

[Open the gallery](../../G07-ratchets-detents-and-indexing.blend) · [Intent catalog](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g07)

<a id="g07-001"></a>

## G07-001 · Linear ratchet and pawl

Advance a toothed strip and block reverse travel with an engaged pawl.

- **Use and access** Slide the pawl onto the stand pin along Y. Lift its tip by hand, advance the rack one pitch, then lower it.
- **Constraints and removal** The steep flank blocks reverse travel while the pawl is held down. The exposed pin permits axial removal.
- **Print pose and failure points** Print the toothed strip and pawl on their broad sides. Inspect the tooth corner and pivot bore.
- **Nominal inputs** pitch mm = 6 · tooth rise mm = 3 · pivot radius mm = 1.
- **Editable geometry** [G07-001 MASTER](../../G07-ratchets-detents-and-indexing.blend). Native master.
- **Lookup terms** only let a slider go one way · sawtooth rack.
- **Fit and evidence** pivot fit unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G07-digital.json) · [Saved-file checks](../../validation/G07-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g07-002"></a>

## G07-002 · Rotary ratchet and pawl

Advance a wheel one tooth and block reverse rotation at the steep flank.

- **Use and access** Drop the wheel and pawl onto their posts. Swing the pawl clear, turn the wheel one pitch and return the pawl.
- **Constraints and removal** The pawl must be engaged manually. The open top permits lift-off; no return spring is fitted.
- **Print pose and failure points** Print broad faces down. Inspect the tip, tooth flanks and post roots.
- **Nominal inputs** teeth = 12 · pitch degrees = 30 · wheel thickness mm = 3.
- **Editable geometry** [G07-002 MASTER](../../G07-ratchets-detents-and-indexing.blend). Native master.
- **Lookup terms** one-way wheel · manual indexing pawl.
- **Fit and evidence** pivot fit unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G07-digital.json) · [Saved-file checks](../../validation/G07-full-readback.json). Physical testing pending.
- **Related geometry** [G02-001](../G02/catalog.md#g02-001).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g07-003"></a>

## G07-003 · Linear bump detent

Locate a moving member at successive rounded pockets.

- **Use and access** Guide the follower by hand. Lift it clear, move one position, then reseat the rounded tip.
- **Constraints and removal** Rounded contact resists movement under bias. The exposed follower can withdraw freely.
- **Print pose and failure points** Print on the broad faces. Inspect rounding and repeatability at both seats.
- **Nominal inputs** positions = 4 · pitch mm = 6.
- **Editable geometry** [G07-003 MASTER](../../G07-ratchets-detents-and-indexing.blend). Native master.
- **Lookup terms** click positions · rounded follower.
- **Fit and evidence** follower clearance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G07-digital.json) · [Saved-file checks](../../validation/G07-full-readback.json). Physical testing pending.
- **Related geometry** [J09](../../../joint-reference/joint-catalog.md).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g07-004"></a>

## G07-004 · Rotary indexing detent

Locate a moving member at successive rounded pockets.

- **Use and access** Guide the follower by hand. Lift it clear, move one position, then reseat the rounded tip.
- **Constraints and removal** Rounded contact resists movement under bias. The exposed follower can withdraw freely.
- **Print pose and failure points** Print on the broad faces. Inspect rounding and repeatability at both seats.
- **Nominal inputs** positions = 8 · pitch degrees = 45.
- **Editable geometry** [G07-004 MASTER](../../G07-ratchets-detents-and-indexing.blend). Native master.
- **Lookup terms** click positions · rounded follower.
- **Fit and evidence** follower clearance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G07-digital.json) · [Saved-file checks](../../validation/G07-full-readback.json). Physical testing pending.
- **Related geometry** [G02-008](../G02/catalog.md#g02-008) · [J09](../../../joint-reference/joint-catalog.md).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g07-005"></a>

## G07-005 · Index pin and hole array

Hold a carriage at a hole position until a removable pin is withdrawn.

- **Use and access** Lower the carriage between the rails, align its bore and insert the pin. Lift the pin above the base before sliding.
- **Constraints and removal** The pin bridges two parts and blocks translation. Its head permits withdrawal.
- **Print pose and failure points** Print the base flat. Inspect hole alignment, pin diameter and the layers across its shear plane.
- **Nominal inputs** hole pitch mm = 8 · pin diameter mm = 3.
- **Editable geometry** [G07-005 MASTER](../../G07-ratchets-detents-and-indexing.blend). Native master.
- **Lookup terms** hold until I remove a pin · hole array.
- **Fit and evidence** pin fit unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G07-digital.json) · [Saved-file checks](../../validation/G07-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g07-006"></a>

## G07-006 · Notched positioning rack

Seat a removable locator at discrete positions along a symmetric rack.

- **Use and access** Lift the locator, move one pitch and lower it into the next V.
- **Constraints and removal** Inclined faces locate in both directions while held down. Upward travel remains free.
- **Print pose and failure points** Print on the rack side and check notch corners.
- **Nominal inputs** pitch mm = 6 · notch depth mm = 1.8.
- **Editable geometry** [G07-006 MASTER](../../G07-ratchets-detents-and-indexing.blend). Native master.
- **Lookup terms** positioning comb · V-notch locator.
- **Fit and evidence** locator fit unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G07-digital.json) · [Saved-file checks](../../validation/G07-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

