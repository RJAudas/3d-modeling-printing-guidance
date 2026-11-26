# Holes, cutouts and pockets

[Open the Blender project](../../G13-holes-cutouts-and-pockets.blend) · [Central selector](../../catalog.md) · [Engineering checks](../../validation/G13-digital.json) · [Saved-file checks](../../validation/G13-full-readback.json)

Append the named MASTER collection for unscaled working solids. The opening scene is an index. Numbered scenes show details, and Sequence scenes contain sampled poses. Source and evidence paths in the JSON manifest are relative to the library root.

<a id="g13-001"></a>

## G13-001 · Through-hole

Pass a shaft through both faces. Search terms include drill through, pass a shaft.

- **Install.** Feed along Z through the open passage.
- **Release.** Withdraw from either face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Inspect the cylindrical wall and the exit surface. Gauge the actual printed bore.
- **Use in Blender.** Append `G13-001 MASTER`. Original fixture. [Construction source](../../scripts/pilots.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-002"></a>

## G13-002 · Blind hole

Seat a locating pin on an intact floor. Search terms include blind pocket, preserve the floor.

- **Install.** Insert from the top onto the floor at Z=3.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Check floor thickness, trapped debris and bottoming.
- **Use in Blender.** Append `G13-002 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-003"></a>

## G13-003 · Counterbore

Seat a cylindrical screw head below a flat surface. Search terms include hide the screw head, flat shoulder.

- **Install.** Insert along −Z until the flat shoulder seats.
- **Release.** Allow axial tool and fastener withdrawal.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Check the remaining shelf and tool access. Bind the head and shank to the selected fastener.
- **Use in Blender.** Append `G13-003 MASTER`. Original fixture. [Construction source](../../scripts/pilots.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-004"></a>

## G13-004 · Countersink

Seat a 90-degree conical head flush. Search terms include flush conical screw head.

- **Install.** Lower the matching taper onto the conical seat.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Inspect the seating cone and remaining edge. Match the actual hardware's included angle.
- **Use in Blender.** Append `G13-004 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-005"></a>

## G13-005 · Obround adjustment slot

Adjust the position of a located pin. Search terms include adjust mounting position, long hole.

- **Install.** Drop the shank into the closed-ended slot.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Check end-bearing material. An independent clamp is needed to fix an intermediate position.
- **Use in Blender.** Append `G13-005 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-006"></a>

## G13-006 · Keyhole mounting slot

Mount removable badges with short lateral travel. Search terms include hang on a screw, keyhole.

- **Install.** Pass the head through the round entry along +Z, then slide +X to the closed slot end. Reverse in order.
- **Release.** Pass the head through the round entry along +Z, then slide +X to the closed slot end. Reverse in order.
- **Retention.** The head blocks face-normal withdrawal in the narrow slot. The end stops forward travel.
- **Print.** Inspect head-to-stem transition, bearing area behind the plate, and finger purchase.
- **Use in Blender.** Append `G13-006 MASTER`. J06. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-007"></a>

## G13-007 · Side-loading captive hex nut

Trap a nut axially and resist rotation. Search terms include trap a hex nut, side feed.

- **Install.** Feed the nut through the side before installing the screw. The housing must cover the feed edge.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Inspect pocket roof and the flat backing each nut face.
- **Use in Blender.** Append `G13-007 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-008"></a>

## G13-008 · Heat-set insert seat

Seat a specified brass insert in a backed boss. Search terms include heat-set insert, brass boss.

- **Install.** Approach axially with the pilot. The entry view shows the insert before heat displacement.
- **Release.** Service the attached fastener from above. Removing the embedded insert can damage the boss.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Seat geometry follows CNC Kitchen TC-M3x5.7. Verify polymer displacement, pull-out and thread alignment on a boss coupon.
- **Use in Blender.** Append `G13-008 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** static feature. Fit unresolved. Physical test pending.
- **Variants.** Installed envelope after displacement.
- **Open question.** Manufacturer-specific bore defined. Polymer flow and installed retention require the actual insert and material.

<a id="g13-009"></a>

## G13-009 · Captured magnet pocket

Retain an 8 × 3 mm disc magnet mechanically. Search terms include capture magnet, cover the disc.

- **Install.** Slide the disc from −Y below the pocket roof. Fit the shutter from the same edge and trap its flange with the mating housing.
- **Release.** Expose the flange, remove the shutter and slide out the disc.
- **Retention.** The roof blocks normal withdrawal and the shutter blocks the feed channel. Capture the shutter in the final housing.
- **Print.** Label the outward pole during assembly. Check roof bridging and the actual disc dimensions.
- **Use in Blender.** Append `G13-009 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-010"></a>

## G13-010 · Teardrop horizontal bore

Pass a shaft through a sideways bore with a peaked roof. Search terms include make a hole easier to print sideways, teardrop.

- **Install.** Feed along Y under the peak.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Print standing on the flat foot. Inspect the top of the round control and the peaked roof.
- **Use in Blender.** Append `G13-010 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Variants.** Round horizontal control.

<a id="g13-011"></a>

## G13-011 · Chamfered rectangular passage

Retain a rectangular passage with a shorter roof bridge. Search terms include rectangular passage, shorter bridge.

- **Install.** Insert the gauge horizontally through the required opening.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Compare bridge starts and the central span with the flat roof.
- **Use in Blender.** Append `G13-011 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Variants.** Flat roof control.

<a id="g13-012"></a>

## G13-012 · Thumb scoop

Reach a panel or lift edge by fingertip. Search terms include make a finger hole, thumb scoop.

- **Install.** Reach through the open upper edge before lifting the panel.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Preserve the stock under the scoop and the storage keep-out.
- **Use in Blender.** Append `G13-012 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit not applicable. Physical test pending.

<a id="g13-013"></a>

## G13-013 · Recessed button pocket and guide

Shield a moving button behind a raised rim. Search terms include recessed button, shield the control.

- **Install.** Lower the stem through the central guide, leaving its collar accessible underneath.
- **Release.** Recover the stem after releasing its retainer.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Measure finger access through the side notch and full cap stroke.
- **Use in Blender.** Append `G13-013 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-014"></a>

## G13-014 · Stepped locating rebate

Locate a removable faceplate flush to the rim. Search terms include locate a faceplate, rebate.

- **Install.** Seat the plate onto the planar shoulder.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Inspect the corners and remaining floor. A separate latch can retain the panel.
- **Use in Blender.** Append `G13-014 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-015"></a>

## G13-015 · Connector service pass-through

Pass an assembled plug and its trailing cable. Search terms include pass a plug, cable entry.

- **Install.** Feed the connector end through the full rounded-corner passage.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Check the largest plug section, cable rub and bend access.
- **Use in Blender.** Append `G13-015 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g13-016"></a>

## G13-016 · Component and service keep-out

Reserve space to install and remove a component. Search terms include component removal envelope, service keep-out.

- **Install.** Lower the component from above. Reach the right-hand extraction edge through the service scallop.
- **Release.** Reverse the installation path with access to the entry face.
- **Retention.** Functional seating and access are shown against the cut sample.
- **Print.** Inspect the wall behind the access scallop and verify the entire installation sweep.
- **Use in Blender.** Append `G13-016 MASTER`. Original fixture. [Construction source](../../scripts/cutouts.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

