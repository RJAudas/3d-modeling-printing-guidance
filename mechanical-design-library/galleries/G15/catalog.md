<a id="studies"></a>

# Fasteners and hardware integration

[Open the Blender project](../../G15-fasteners-and-hardware-integration.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g15) · [Verification](#verification)

[Heat-set insert seat](#g15-001) · [Captive hex nut pocket](#g15-002) · [Through-bolt and washer seat](#g15-003) · [Magnet recess](#g15-004) · [Removable pin seat](#g15-005) · [Bearing seat and shoulder](#g15-006)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

<a id="g15-001"></a>

## G15-001 · Heat-set insert seat

Seat a specified brass insert in a backed boss.

**Append** [G13-008 MASTER](../../G13-holes-cutouts-and-pockets.blend) from [G13 · Holes, cutouts and pockets](../G13/catalog.md#g13-008)

[![G15-001 · Heat-set insert seat in Blender](../../../scene-previews/G15/G15-001.webp)](../../../scene-previews/G15/G15-001.webp)

- **Use** Approach axially with the pilot. The entry view shows the insert before heat displacement.
- **Release** Service the attached fastener from above. Removing the embedded insert can damage the boss.
- **Print** Seat geometry follows CNC Kitchen TC-M3x5.7. Verify polymer displacement, pull-out and thread alignment on a boss coupon.
- **Nominal** component TC-M3x5.7 · insert length 5.7 mm · outer diameter 4.6 mm · specified bore 4.0 mm · [Manufacturer drawing](https://cdn.shopify.com/s/files/1/0654/4821/4767/files/Poster_Dimensions-Guidlines.pdf?v=1751444185)
- **Hardware or gauges** TC-M3x5.7 proxy
- **Variants** Installed envelope after displacement
- **Check** Manufacturer-specific bore defined. Polymer flow and installed retention require the actual insert and material.

[Construction](../../scripts/phase2_hardware.py) · [Scene](../../../GALLERY.md#g15-001) · [Back to studies](#studies)

<a id="g15-002"></a>

## G15-002 · Captive hex nut pocket

Trap a nut axially and resist rotation.

**Append** [G13-007 MASTER](../../G13-holes-cutouts-and-pockets.blend) from [G13 · Holes, cutouts and pockets](../G13/catalog.md#g13-007)

[![G15-002 · Captive hex nut pocket in Blender](../../../scene-previews/G15/G15-002.webp)](../../../scene-previews/G15/G15-002.webp)

- **Use** Feed the nut through the side before installing the screw. The housing must cover the feed edge.
- **Release** Reverse the installation path with access to the entry face.
- **Print** Inspect pocket roof and the flat backing each nut face.
- **Nominal** Sample measures 26 × 20 × 9 mm along X, Y and Z.
- **Hardware or gauges** Hex nut proxy

[Construction](../../scripts/phase2_hardware.py) · [Scene](../../../GALLERY.md#g15-002) · [Back to studies](#studies)

<a id="g15-003"></a>

## G15-003 · Through-bolt and washer seat

Spread a bolt-head load over a flat washer seat on two aligned plates.

**Append** [G15-003 MASTER](../../G15-fasteners-and-hardware-integration.blend)

[![G15-003 · Through-bolt and washer seat in Blender](../../../scene-previews/G15/G15-003.webp)](../../../scene-previews/G15/G15-003.webp)

- **Use** Stack the two plates, place the washer, feed the bolt, then approach from below with the nut. Remove in reverse.
- **Retention** External threads supply clamp force. The smooth envelopes show access; verify actual hardware and wrench swing.
- **Print** Print plates broad face down. Inspect annular bearing area and bore alignment.
- **Nominal** illustrative shank diameter 4 mm · illustrative washer OD 9 mm · hardware basis Nominal unthreaded placeholders; measure selected hardware.
- **Hardware or gauges** Washer envelope · Bolt envelope · Nut envelope
- **Fit** hardware and allowance unresolved

[Construction](../../scripts/phase2_hardware.py) · [Scene](../../../GALLERY.md#g15-003) · [Back to studies](#studies)

<a id="g15-004"></a>

## G15-004 · Magnet recess

Retain an 8 × 3 mm disc magnet mechanically.

**Append** [G13-009 MASTER](../../G13-holes-cutouts-and-pockets.blend) from [G13 · Holes, cutouts and pockets](../G13/catalog.md#g13-009)

[![G15-004 · Magnet recess in Blender](../../../scene-previews/G15/G15-004.webp)](../../../scene-previews/G15/G15-004.webp)

- **Use** Slide the disc from −Y below the pocket roof. Fit the shutter from the same edge and trap its flange with the mating housing.
- **Release** Expose the flange, remove the shutter and slide out the disc.
- **Retention** The roof blocks normal withdrawal and the shutter blocks the feed channel. Capture the shutter in the final housing.
- **Print** Label the outward pole during assembly. Check roof bridging and the actual disc dimensions.
- **Nominal** Carrier measures 20 × 16 × 7 mm along X, Y and Z.
- **Hardware or gauges** Magnet proxy

[Construction](../../scripts/phase2_hardware.py) · [Scene](../../../GALLERY.md#g15-004) · [Back to studies](#studies)

<a id="g15-005"></a>

## G15-005 · Removable pin seat

Align a removable external pin through two ears.

**Append** [G15-005 MASTER](../../G15-fasteners-and-hardware-integration.blend)

[![G15-005 · Removable pin seat in Blender](../../../scene-previews/G15/G15-005.webp)](../../../scene-previews/G15/G15-005.webp)

- **Use** Feed the shank from the right until the head seats; pull the head to remove it.
- **Retention** The head stops travel in one direction. The reverse path is open.
- **Print** Print the ears upright. Inspect bore roofs, ear roots and axial access.
- **Nominal** illustrative pin OD 3.2 mm · ear thickness 3 mm · hardware basis Generic headed pin envelope
- **Hardware or gauges** Headed pin envelope
- **Fit** radial pin allowance unresolved

[G02-001](../G02/catalog.md#g02-001) · [Construction](../../scripts/phase2_hardware.py) · [Scene](../../../GALLERY.md#g15-005) · [Back to studies](#studies)

<a id="g15-006"></a>

## G15-006 · Bearing seat and shoulder

Support the stationary outer ring on an annular shoulder with rear removal access.

**Append** [G15-006 MASTER](../../G15-fasteners-and-hardware-integration.blend)

[![G15-006 · Bearing seat and shoulder in Blender](../../../scene-previews/G15/G15-006.webp)](../../../scene-previews/G15/G15-006.webp)

- **Use** Lower the bearing into the face recess. Press the outer ring evenly through the two rear openings for removal.
- **Retention** The shoulder stops inward travel. Outward retention and housing fit require the actual application.
- **Print** Print opening up. Check shoulder flatness, bore roundness and access behind the outer ring.
- **Nominal** component SKF 608-2RSH · ID OD width 8 × 22 × 7 mm · shoulder opening 20 mm · [Manufacturer drawing](https://static.chipdip.ru/lib/982/DOC028982614.pdf)
- **Hardware or gauges** 608-2RSH envelope
- **Fit** housing allowance unresolved

[Construction](../../scripts/phase2_hardware.py) · [Scene](../../../GALLERY.md#g15-006) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/G15-digital.json) · [Blender readback](../../validation/G15-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
