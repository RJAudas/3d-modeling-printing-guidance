<a id="studies"></a>

# Ratchets, detents and indexing

[Open the Blender project](../../G07-ratchets-detents-and-indexing.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g07) · [Verification](#verification)

[Linear ratchet and pawl](#g07-001) · [Rotary ratchet and pawl](#g07-002) · [Linear bump detent](#g07-003) · [Rotary indexing detent](#g07-004) · [Index pin and hole array](#g07-005) · [Notched positioning rack](#g07-006)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

<a id="g07-001"></a>

## G07-001 · Linear ratchet and pawl

Advance a toothed strip and block reverse travel with an engaged pawl.

**Append** [G07-001 MASTER](../../G07-ratchets-detents-and-indexing.blend)

[![G07-001 · Linear ratchet and pawl in Blender](../../../scene-previews/G07/G07-001.webp)](../../../scene-previews/G07/G07-001.webp)

- **Use** Slide the pawl onto the stand pin along Y. Lift its tip by hand, advance the rack one pitch, then lower it.
- **Retention** The steep flank blocks reverse travel while the pawl is held down. The exposed pin permits axial removal.
- **Print** Print the toothed strip and pawl on their broad sides. Inspect the tooth corner and pivot bore.
- **Nominal** pitch 6 mm · tooth rise 3 mm · pivot radius 1 mm
- **Fit** pivot fit unresolved

[Construction](../../scripts/phase2_indexing.py) · [Scene](../../../GALLERY.md#g07-001) · [Back to studies](#studies)

<a id="g07-002"></a>

## G07-002 · Rotary ratchet and pawl

Advance a wheel one tooth and block reverse rotation at the steep flank.

**Append** [G07-002 MASTER](../../G07-ratchets-detents-and-indexing.blend)

[![G07-002 · Rotary ratchet and pawl in Blender](../../../scene-previews/G07/G07-002.webp)](../../../scene-previews/G07/G07-002.webp)

- **Use** Drop the wheel and pawl onto their posts. Swing the pawl clear, turn the wheel one pitch and return the pawl.
- **Retention** The pawl must be engaged manually. The open top permits lift-off; no return spring is fitted.
- **Print** Print broad faces down. Inspect the tip, tooth flanks and post roots.
- **Nominal** teeth 12 · pitch 30° · wheel thickness 3 mm
- **Fit** pivot fit unresolved

[G02-001](../G02/catalog.md#g02-001) · [Construction](../../scripts/phase2_indexing.py) · [Scene](../../../GALLERY.md#g07-002) · [Back to studies](#studies)

<a id="g07-003"></a>

## G07-003 · Linear bump detent

Locate a moving member at successive rounded pockets.

**Append** [G07-003 MASTER](../../G07-ratchets-detents-and-indexing.blend)

[![G07-003 · Linear bump detent in Blender](../../../scene-previews/G07/G07-003.webp)](../../../scene-previews/G07/G07-003.webp)

- **Use** Guide the follower by hand. Lift it clear, move one position, then reseat the rounded tip.
- **Retention** Rounded contact resists movement under bias. The exposed follower can withdraw freely.
- **Print** Print on the broad faces. Inspect rounding and repeatability at both seats.
- **Nominal** positions 4 · pitch 6 mm
- **Fit** follower clearance unresolved

[J09](../../../joint-reference/joint-catalog.md#j09) · [Construction](../../scripts/phase2_indexing.py) · [Scene](../../../GALLERY.md#g07-003) · [Back to studies](#studies)

<a id="g07-004"></a>

## G07-004 · Rotary indexing detent

Locate a moving member at successive rounded pockets.

**Append** [G07-004 MASTER](../../G07-ratchets-detents-and-indexing.blend)

[![G07-004 · Rotary indexing detent in Blender](../../../scene-previews/G07/G07-004.webp)](../../../scene-previews/G07/G07-004.webp)

- **Use** Guide the follower by hand. Lift it clear, move one position, then reseat the rounded tip.
- **Retention** Rounded contact resists movement under bias. The exposed follower can withdraw freely.
- **Print** Print on the broad faces. Inspect rounding and repeatability at both seats.
- **Nominal** positions 8 · pitch 45°
- **Fit** follower clearance unresolved

[G02-008](../G02/catalog.md#g02-008) · [J09](../../../joint-reference/joint-catalog.md#j09) · [Construction](../../scripts/phase2_indexing.py) · [Scene](../../../GALLERY.md#g07-004) · [Back to studies](#studies)

<a id="g07-005"></a>

## G07-005 · Index pin and hole array

Hold a carriage at a hole position until a removable pin is withdrawn.

**Append** [G07-005 MASTER](../../G07-ratchets-detents-and-indexing.blend)

[![G07-005 · Index pin and hole array in Blender](../../../scene-previews/G07/G07-005.webp)](../../../scene-previews/G07/G07-005.webp)

- **Use** Lower the carriage between the rails, align its bore and insert the pin. Lift the pin above the base before sliding.
- **Retention** The pin bridges two parts and blocks translation. Its head permits withdrawal.
- **Print** Print the base flat. Inspect hole alignment, pin diameter and the layers across its shear plane.
- **Nominal** hole pitch 8 mm · pin diameter 3 mm
- **Fit** pin fit unresolved

[Construction](../../scripts/phase2_indexing.py) · [Scene](../../../GALLERY.md#g07-005) · [Back to studies](#studies)

<a id="g07-006"></a>

## G07-006 · Notched positioning rack

Seat a removable locator at discrete positions along a symmetric rack.

**Append** [G07-006 MASTER](../../G07-ratchets-detents-and-indexing.blend)

[![G07-006 · Notched positioning rack in Blender](../../../scene-previews/G07/G07-006.webp)](../../../scene-previews/G07/G07-006.webp)

- **Use** Lift the locator, move one pitch and lower it into the next V.
- **Retention** Inclined faces locate in both directions while held down. Upward travel remains free.
- **Print** Print on the rack side and check notch corners.
- **Nominal** pitch 6 mm · notch depth 1.8 mm
- **Fit** locator fit unresolved

[Construction](../../scripts/phase2_indexing.py) · [Scene](../../../GALLERY.md#g07-006) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/G07-digital.json) · [Blender readback](../../validation/G07-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
