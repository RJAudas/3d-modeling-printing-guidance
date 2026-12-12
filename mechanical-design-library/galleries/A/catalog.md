<a id="studies"></a>

# Mechanical assemblies

[Open the Blender project](../../phase1-assemblies.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#assemblies) · [Verification](#verification)

[Interchangeable lid closures](#a02) · [Interchangeable actuator panel](#a03) · [Engineering feature test board](#a04)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

<a id="a02"></a>

## A02 · Interchangeable lid closures

Compare a manual hook and a recessed button release on the same hinged enclosure.

**Append** [A02 MASTER](../../phase1-assemblies.blend)

[![A02 · Interchangeable lid closures in Blender](../../../scene-previews/assemblies/A02.webp)](../../../scene-previews/assemblies/A02.webp)

- **Use** Lower the left wall, slide in the floor, lower the right wall, seat the independent collar, then snap the lid into the rear bearing.
- **Release** Press the recessed front pad before swinging the lid. For teardown, remove the lid, release both structural collar hooks and reverse wall assembly.
- **Retention** The lid hook blocks lift and its snap pivot is axially captured. The outboard stop bears at 100 degrees. The collar retains the wall seams independently.
- **Print** Print wall and latch trials before applying decorative changes. Keep the rear sweep, access wells and collar release pads clear.
- **Nominal** pivot xyz [0, 38, 39] mm · opening 100° · button stroke 4 mm · latch datum xyz [17, -34, 35] mm
- **Variants** Manual hook on common interface
- **Check** A01-scale interface fixture with an 80 × 50 × 24 mm storage witness. Size the internal clearance and service opening for the intended contents. Confirm access, clip recovery and stop strength.

[A01](../../../joint-reference/joint-catalog.md#a01) · [J20](../../../joint-reference/joint-catalog.md#j20) · [J21](../../../joint-reference/joint-catalog.md#j21) · [G02-002](../G02/catalog.md#g02-002) · [G03-003](../G03/catalog.md#g03-003) · [G03-008](../G03/catalog.md#g03-008) · [G02-010](../G02/catalog.md#g02-010) · [Construction](../../scripts/demos.py) · [Scene](../../../GALLERY.md#a02) · [Back to studies](#studies)

<a id="a03"></a>

## A03 · Interchangeable actuator panel

Compare four input cartridges against one guided mechanical witness.

**Append** [A03 MASTER](../../phase1-assemblies.blend)

[![A03 · Interchangeable actuator panel in Blender](../../../scene-previews/assemblies/A03.webp)](../../../scene-previews/assemblies/A03.webp)

- **Use** Lower a cartridge into the receiver rebate. Feed the twin service pins from the front through both flange rails, then clip the right tip.
- **Release** Press or rock the input and watch the square flag below the frame. Reset the witness by hand or orient the fixture so gravity keeps the flag in contact.
- **Retention** The rebate locates the cartridge and the clipped service yoke blocks lift. The receiver guides the indicator and its lower shoulder prevents pull-through.
- **Print** Keep the indicator channel clear. Spring cartridges require the designated external coils. Inspect each module in isolation.
- **Nominal** flange 80 × 38 × 3 mm · linear stroke 4 mm · rocker rotation 14°
- **Hardware or gauges** Compression spring · Return coil
- **Variants** Plain plunger · Coil-return plunger · Pivot lever · Right-angle input
- **Check** The flag follows the input under gravity or manual bias. Verify spring return, pin and clip handling, and actual cartridge exchange.

[G04-001](../G04/catalog.md#g04-001) · [G04-002](../G04/catalog.md#g04-002) · [G02-001](../G02/catalog.md#g02-001) · [G04-009](../G04/catalog.md#g04-009) · [G13-014](../G13/catalog.md#g13-014) · [Construction](../../scripts/demos.py) · [Scene](../../../GALLERY.md#a03) · [Back to studies](#studies)

<a id="a04"></a>

## A04 · Engineering feature test board

Compare eight separate coupons with their mating envelopes in the intended print orientation.

**Append** [A04 MASTER](../../phase1-assemblies.blend)

[![A04 · Engineering feature test board in Blender](../../../scene-previews/assemblies/A04.webp)](../../../scene-previews/assemblies/A04.webp)

- **Use** Select one coupon by label. Feed its gauge along its bore or pocket entry and inspect the seating surface in section.
- **Release** Withdraw the removable proxy along the original access direction.
- **Retention** Shoulders locate hardware. Pocket roofs trap side-loaded elements.
- **Print** Print horizontal bores on their feet. Keep head seats, closed floors and access wells facing up. The disk and nut require actual hardware.
- **Nominal** Round roof - Sample measures 24 × 10 × 18 mm along X, Y and Z.
- **Hardware or gauges** Round roof - Shaft gauge · Peaked roof - Shaft gauge · Flat seat - Flat-head shoulder proxy · Conical seat - Conical head proxy · Blind floor - Depth pin · Trapped nut - Hex nut proxy · Shielded button - Stroke gauge · Captured disc - Magnet proxy
- **Check** Separate digital comparison coupons. Fit-dependent models require target-specific inputs before print release.

[G13-010](../G13/catalog.md#g13-010) · [G13-003](../G13/catalog.md#g13-003) · [G13-004](../G13/catalog.md#g13-004) · [G13-002](../G13/catalog.md#g13-002) · [G13-007](../G13/catalog.md#g13-007) · [G13-013](../G13/catalog.md#g13-013) · [G13-009](../G13/catalog.md#g13-009) · [Construction](../../scripts/demos.py) · [Scene](../../../GALLERY.md#a04) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/A-digital.json) · [Blender readback](../../validation/A-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
