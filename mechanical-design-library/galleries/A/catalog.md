# Mechanical assemblies

[Open the Blender project](../../phase1-assemblies.blend) · [Central selector](../../catalog.md) · [Engineering checks](../../validation/A-digital.json) · [Saved-file checks](../../validation/A-full-readback.json)

Append the named MASTER collection for unscaled working solids. The opening scene is an index. Numbered scenes show details, and Sequence scenes contain sampled poses. Source and evidence paths in the JSON manifest are relative to the library root.

<a id="a02"></a>

## A02 · Interchangeable lid closures

Compare a manual hook and a recessed button release on the same hinged enclosure. Search terms include push-button enclosure latch, curved lid, no screws.

- **Install.** Lower the left wall, slide in the floor, lower the right wall, seat the independent collar, then snap the lid into the rear bearing.
- **Release.** Press the recessed front pad before swinging the lid. For teardown, remove the lid, release both structural collar hooks and reverse wall assembly.
- **Retention.** The lid hook blocks lift and its snap pivot is axially captured. The outboard stop bears at 100 degrees. The collar retains the wall seams independently.
- **Print.** Print wall and latch trials before applying decorative changes. Keep the rear sweep, access wells and collar release pads clear.
- **Use in Blender.** Append `A02 MASTER`. A01, J20, J21, G02-002, G03-003, G03-008, G02-010. [Construction source](../../scripts/demos.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Variants.** Manual hook on common interface.
- **Open question.** A01-scale interface fixture with an 80 × 50 × 24 mm storage witness. Size the internal clearance and service opening for the intended contents. Confirm access, clip recovery and stop strength.

<a id="a03"></a>

## A03 · Interchangeable actuator panel

Compare four input cartridges against one guided mechanical witness. Search terms include interchangeable control, common indicator.

- **Install.** Lower a cartridge into the receiver rebate. Feed the twin service pins from the front through both flange rails, then clip the right tip.
- **Release.** Press or rock the input and watch the square flag below the frame. Reset the witness by hand or orient the fixture so gravity keeps the flag in contact.
- **Retention.** The rebate locates the cartridge and the clipped service yoke blocks lift. The receiver guides the indicator and its lower shoulder prevents pull-through.
- **Print.** Keep the indicator channel clear. Spring cartridges require the designated external coils. Inspect each module in isolation.
- **Use in Blender.** Append `A03 MASTER`. G04-001, G04-002, G02-001, G04-009, G13-014. [Construction source](../../scripts/demos.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Variants.** Plain plunger, Coil-return plunger, Pivot lever, Right-angle input.
- **Open question.** The flag follows the input under gravity or manual bias. Verify spring return, pin and clip handling, and actual cartridge exchange.

<a id="a04"></a>

## A04 · Engineering feature test board

Compare eight separate coupons with their mating envelopes in the intended print orientation. Search terms include sample coupons, compare hole profiles.

- **Install.** Select one coupon by label. Feed its gauge along its bore or pocket entry and inspect the seating surface in section.
- **Release.** Withdraw the removable proxy along the original access direction.
- **Retention.** Shoulders locate hardware. Pocket roofs trap side-loaded elements.
- **Print.** Print horizontal bores on their feet. Keep head seats, closed floors and access wells facing up. The disk and nut require actual hardware.
- **Use in Blender.** Append `A04 MASTER`. G13-010, G13-003, G13-004, G13-002, G13-007, G13-013, G13-009. [Construction source](../../scripts/demos.py)
- **Evidence.** static feature. Fit unresolved. Physical test pending.
- **Open question.** Separate digital comparison coupons. Fit-dependent models require target-specific inputs before print release.

