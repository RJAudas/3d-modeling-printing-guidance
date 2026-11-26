# Fasteners and hardware integration

Inspect the installation path, bearing face and service access around inserts, nuts, bolts, magnets, pins and bearings.

[Open the gallery](../../G15-fasteners-and-hardware-integration.blend) · [Intent catalog](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g15)

<a id="g15-001"></a>

## G15-001 · Heat-set insert seat

Seat a specified brass insert in a backed boss.

- **Use and access** Approach axially with the pilot. The entry view shows the insert before heat displacement.
- **Constraints and removal** Service the attached fastener from above. Removing the embedded insert can damage the boss. Functional seating and access are shown against the cut sample.
- **Print pose and failure points** Seat geometry follows CNC Kitchen TC-M3x5.7. Verify polymer displacement, pull-out and thread alignment on a boss coupon.
- **Nominal inputs** component = TC-M3x5.7 · insert length mm = 5.7 · outer diameter mm = 4.6 · specified bore mm = 4.0.
- **Hardware specification** [Manufacturer drawing](https://cdn.shopify.com/s/files/1/0654/4821/4767/files/Poster_Dimensions-Guidlines.pdf?v=1751444185)
- **Hardware or inspection gauges** TC-M3x5.7 proxy.
- **Editable geometry** [G13-008 MASTER](../../G13-holes-cutouts-and-pockets.blend). Local study of G13-008.
- **Lookup terms** brass insert · threaded insert boss.
- **Fit and evidence** unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G15-digital.json) · [Saved-file checks](../../validation/G15-full-readback.json). Physical testing pending.
- **Related geometry** [G13-008](../G13/catalog.md#g13-008).
- **Open question** Manufacturer-specific bore defined. Polymer flow and installed retention require the actual insert and material.

<a id="g15-002"></a>

## G15-002 · Captive hex nut pocket

Trap a nut axially and resist rotation.

- **Use and access** Feed the nut through the side before installing the screw. The housing must cover the feed edge.
- **Constraints and removal** Reverse the installation path with access to the entry face. Functional seating and access are shown against the cut sample.
- **Print pose and failure points** Inspect pocket roof and the flat backing each nut face.
- **Nominal size** Sample measures 26 × 20 × 9 mm along X, Y and Z. The canonical source defines its profile.
- **Hardware or inspection gauges** Hex nut proxy.
- **Editable geometry** [G13-007 MASTER](../../G13-holes-cutouts-and-pockets.blend). Local study of G13-007.
- **Lookup terms** keep a nut from turning · side-fed nut.
- **Fit and evidence** unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G15-digital.json) · [Saved-file checks](../../validation/G15-full-readback.json). Physical testing pending.
- **Related geometry** [G13-007](../G13/catalog.md#g13-007).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g15-003"></a>

## G15-003 · Through-bolt and washer seat

Spread a bolt-head load over a flat washer seat on two aligned plates.

- **Use and access** Stack the two plates, place the washer, feed the bolt, then approach from below with the nut. Remove in reverse.
- **Constraints and removal** External threads supply clamp force. The smooth envelopes show access; verify actual hardware and wrench swing.
- **Print pose and failure points** Print plates broad face down. Inspect annular bearing area and bore alignment.
- **Nominal inputs** illustrative shank diameter mm = 4 · illustrative washer OD mm = 9 · hardware basis = Nominal unthreaded placeholders; measure selected hardware..
- **Hardware or inspection gauges** Washer envelope · Bolt envelope · Nut envelope.
- **Editable geometry** [G15-003 MASTER](../../G15-fasteners-and-hardware-integration.blend). Native master.
- **Lookup terms** bolt two plates · spread load with washer.
- **Fit and evidence** hardware and allowance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G15-digital.json) · [Saved-file checks](../../validation/G15-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g15-004"></a>

## G15-004 · Magnet recess

Retain an 8 × 3 mm disc magnet mechanically.

- **Use and access** Slide the disc from −Y below the pocket roof. Fit the shutter from the same edge and trap its flange with the mating housing.
- **Constraints and removal** Expose the flange, remove the shutter and slide out the disc. The roof blocks normal withdrawal and the shutter blocks the feed channel. Capture the shutter in the final housing.
- **Print pose and failure points** Label the outward pole during assembly. Check roof bridging and the actual disc dimensions.
- **Nominal size** Carrier measures 20 × 16 × 7 mm along X, Y and Z. The canonical source defines its profile.
- **Hardware or inspection gauges** Magnet proxy.
- **Editable geometry** [G13-009 MASTER](../../G13-holes-cutouts-and-pockets.blend). Local study of G13-009.
- **Lookup terms** seat a disc magnet · magnet pocket.
- **Fit and evidence** unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G15-digital.json) · [Saved-file checks](../../validation/G15-full-readback.json). Physical testing pending.
- **Related geometry** [G13-009](../G13/catalog.md#g13-009).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g15-005"></a>

## G15-005 · Removable pin seat

Align a removable external pin through two ears.

- **Use and access** Feed the shank from the right until the head seats; pull the head to remove it.
- **Constraints and removal** The head stops travel in one direction. The reverse path is open.
- **Print pose and failure points** Print the ears upright. Inspect bore roofs, ear roots and axial access.
- **Nominal inputs** illustrative pin OD mm = 3.2 · ear thickness mm = 3 · hardware basis = Generic headed pin envelope.
- **Hardware or inspection gauges** Headed pin envelope.
- **Editable geometry** [G15-005 MASTER](../../G15-fasteners-and-hardware-integration.blend). Native master.
- **Lookup terms** alignment ears · metal pin seat.
- **Fit and evidence** radial pin allowance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G15-digital.json) · [Saved-file checks](../../validation/G15-full-readback.json). Physical testing pending.
- **Related geometry** [G02-001](../G02/catalog.md#g02-001).
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

<a id="g15-006"></a>

## G15-006 · Bearing seat and shoulder

Support the stationary outer ring on an annular shoulder with rear removal access.

- **Use and access** Lower the bearing into the face recess. Press the outer ring evenly through the two rear openings for removal.
- **Constraints and removal** The shoulder stops inward travel. Outward retention and housing fit require the actual application.
- **Print pose and failure points** Print opening up. Check shoulder flatness, bore roundness and access behind the outer ring.
- **Nominal inputs** component = SKF 608-2RSH · ID OD width mm = [8, 22, 7] · shoulder opening mm = 20.
- **Hardware specification** [Manufacturer drawing](https://static.chipdip.ru/lib/982/DOC028982614.pdf)
- **Hardware or inspection gauges** 608-2RSH envelope.
- **Editable geometry** [G15-006 MASTER](../../G15-fasteners-and-hardware-integration.blend). Native master.
- **Lookup terms** seat a bearing · outer ring abutment.
- **Fit and evidence** housing allowance unresolved. [Policy and conventions](../../README.md#inspect-and-adapt-a-pattern) · [Geometry and motion](../../validation/G15-digital.json) · [Saved-file checks](../../validation/G15-full-readback.json). Physical testing pending.
- **Open question** Nominal contact datums only. Bind the required fit to the target material, orientation and mating component before printing.

