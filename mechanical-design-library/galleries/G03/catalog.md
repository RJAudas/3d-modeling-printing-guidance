# Locks, latches and catches

[Open the Blender project](../../G03-locks-latches-and-catches.blend) · [Central selector](../../catalog.md) · [Engineering checks](../../validation/G03-digital.json) · [Saved-file checks](../../validation/G03-full-readback.json)

Append the named MASTER collection for unscaled working solids. The opening scene is an index. Numbered scenes show details, and Sequence scenes contain sampled poses. Source and evidence paths in the JSON manifest are relative to the library root.

<a id="g03-001"></a>

## G03-001 · Sliding bolt

Hold a lid shut with a thumb-operated cross bolt. Search terms include slide to lock, bolt across seam.

- **Install.** Slide the bolt through the guide from −X, then fit the transverse service pin. Mount the keeper across the seam.
- **Release.** Withdraw 7 mm to clear the keeper. Pull the service pin to remove the bolt.
- **Retention.** The guide roof captures the bolt. The pin and the slot end bound its stroke. The keeper resists lift in shear.
- **Print.** Check guide roof bridging, keeper backing and service-pin retention in the surrounding enclosure.
- **Use in Blender.** Append `G03-001 MASTER`. Original fixture. [Construction source](../../scripts/pilots.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-002"></a>

## G03-002 · Quarter-turn cam latch

Hold a panel with a rotating cross tongue. Search terms include turns and locks, quarter turn.

- **Install.** Assemble handle to the shaft through the frame; the tongue and handle shoulders flank the bearing.
- **Release.** Turn the handle a quarter-turn before withdrawing the panel.
- **Retention.** The tongue blocks movement of the keeper toward −Z. Stops limit shaft angle.
- **Print.** Check shaft roots and the backed keeper. This version supplies no draw-in preload.
- **Use in Blender.** Append `G03-002 MASTER`. Original fixture. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Open question.** Confirm cross-pin retention in the installed enclosure.

<a id="g03-003"></a>

## G03-003 · Releasable snap hook

Keep a hinged or removable lid intentionally closed. Search terms include clicks shut, manual hook release.

- **Install.** Lower keeper −Z onto the clip, press the exposed control behind the hook, then lift.
- **Release.** Lower keeper −Z onto the clip, press the exposed control behind the hook, then lift.
- **Retention.** The keeper bears on the hook shoulder. The broad base establishes a separate closed stop.
- **Print.** Inspect the nose, finger access, root and actual release effort over repeated cycles.
- **Use in Blender.** Append `G03-003 MASTER`. J14. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-004"></a>

## G03-004 · Over-center draw latch

Draw two members together and carry tension into an over-centre stop. Search terms include pull lid tight, toggle clamp.

- **Install.** Pin the handle to the base, engage the open hook with the keeper post, and lower the handle past dead centre.
- **Release.** Lift through alignment, slacken the link and unhook it sideways.
- **Retention.** With the keeper pulled toward −X, the crank beyond centre drives into the lower stop.
- **Print.** A rigid two-pin model establishes travel. Actual clamp preload requires a compliant load path.
- **Use in Blender.** Append `G03-004 MASTER`. Original fixture. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Open question.** Shoulder screws are thread-envelope proxies. Specify mating threads and clamp compliance in the target before printing.

<a id="g03-005"></a>

## G03-005 · Magnetic catch

Hold a removable panel against a concealed disc magnet. Search terms include magnetic hold, gentle lift.

- **Install.** Slide the disc from −Y below the pocket roof. Fit the shutter from the same edge and trap its flange with the mating housing. Align the steel strike over the pocket roof.
- **Release.** Lift the strike against the magnetic attraction. Remove the edge shutter for hardware service.
- **Retention.** The roof retains the magnet. Attraction supplies panel retention.
- **Print.** Check polarity, roof thickness, magnet seating and lift force with actual hardware.
- **Use in Blender.** Append `G03-005 MASTER`. G13-009. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-006"></a>

## G03-006 · Squeeze-release catch

Release a lid only when opposed catches are squeezed. Search terms include pinch to open, two tabs.

- **Install.** Push the receiver over both outward hooks until the retaining shoulders seat.
- **Release.** Pinch the two pads inward, lift the receiver, then release.
- **Retention.** Both shoulders oppose lift. The two finger pads bottom against the central post at full squeeze.
- **Print.** Check flexure-root load paths, pinch access and simultaneous recovery.
- **Use in Blender.** Append `G03-006 MASTER`. Original fixture. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-007"></a>

## G03-007 · Bayonet closure

Attach a round component with limited rotational travel. Search terms include push and twist, bayonet.

- **Install.** Align the two tabs with the axial slots, descend −Z, then turn +60° about Z. Reverse the turn before lifting.
- **Release.** Align the two tabs with the axial slots, descend −Z, then turn +60° about Z. Reverse the turn before lifting.
- **Retention.** The track roof retains the lugs and the closed track end stops further rotation.
- **Print.** Inspect lug roots and the underside of each circumferential track.
- **Use in Blender.** Append `G03-007 MASTER`. J10. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-008"></a>

## G03-008 · Push-button release latch

Click a cover shut and press a recessed button to release it. Search terms include opens only if I press this, button-release catch.

- **Install.** Install the guided integral pad with its keeper. Lower the keeper over the hook ramp to seat the ledge.
- **Release.** Press the pad inward to retract the shoulder, lift the keeper, then let both printed flexures recover.
- **Retention.** A backed hook arrests lift. The guard cheeks flank the control; the inner stop limits inward travel.
- **Print.** Test the pad beam and hook separately before evaluating the assembled return and release effort.
- **Use in Blender.** Append `G03-008 MASTER`. J14, G04-003, G13-013. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-009"></a>

## G03-009 · Push-to-close slam latch

Close a lid against a spring-loaded rigid bolt. Search terms include slam shut, spring-loaded catch.

- **Install.** Feed the bolt and return coil into the guide, fit its rear seat, then lower the keeper onto the ramp.
- **Release.** Pull the rear stem to retract the nose before lifting the keeper.
- **Retention.** The ramp retracts on closure. A separate lower shoulder blocks lift after spring return.
- **Print.** Select a real compression spring and check seating, guide friction and re-engagement.
- **Use in Blender.** Append `G03-009 MASTER`. Original fixture. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-010"></a>

## G03-010 · Push-push cam latch

Alternate a retained and extended output on successive presses. Search terms include press once to retain, press again to release.

- **Install.** Feed the carriage through the open end with its shoe and springs, then seat the two locating pegs of the entry cap. Capture the cap under the host cover.
- **Release.** First press and release seats the follower at the central notch. A second press and release follows the other branch to the extended rest.
- **Retention.** The depressed output rests in the re-entrant notch under axial bias. A spring pushes the follower down each floor step. The carriage tongue captures the lid keeper at the retained station and clears its footprint at the extended rest.
- **Print.** Check floor steps, follower tip, spring preload and branch choice through repeated operation.
- **Use in Blender.** Append `G03-010 MASTER`. Original fixture. [Construction source](../../scripts/pushpush.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Open question.** The prescribed path and reverse-step obstructions can be measured. Automatic branch selection under actual spring loads is unverified.

<a id="g03-011"></a>

## G03-011 · Detent catch

Index a slider to a repeatable resting position. Search terms include tactile click, detent catch.

- **Install.** Slide +X into the recess and reverse to cam out. The beam can deflect into the open slot behind it.
- **Release.** Slide +X into the recess and reverse to cam out. The beam can deflect into the open slot behind it.
- **Retention.** The bump resists initial movement. It permits intentional cam-out in either direction.
- **Print.** Inspect flexure clearance and test force, wear, and permanent set.
- **Use in Blender.** Append `G03-011 MASTER`. J09. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g03-012"></a>

## G03-012 · Captive wedge key

Lock two pre-positioned panels across a seam. Search terms include removable side panel, captive wedge.

- **Install.** Bring the two shoes together, drive the key along +X and insert the transverse locking pin.
- **Release.** Pull the locking pin, then retract the key 12 mm to clear the seam. Remove the gate pin only for service.
- **Retention.** The cross pin blocks back-out. A separate pin through the elongated tail slot keeps the retracted key captive.
- **Print.** Check the narrow key section and extraction access at the stop.
- **Use in Blender.** Append `G03-012 MASTER`. J19. [Construction source](../../scripts/closures.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

