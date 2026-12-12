<a id="studies"></a>

# Locks, latches and catches

[Open the Blender project](../../G03-locks-latches-and-catches.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g03) · [Verification](#verification)

[Sliding bolt](#g03-001) · [Quarter-turn cam latch](#g03-002) · [Releasable snap hook](#g03-003) · [Over-center draw latch](#g03-004) · [Magnetic catch](#g03-005) · [Squeeze-release catch](#g03-006) · [Bayonet closure](#g03-007) · [Push-button release latch](#g03-008) · [Push-to-close slam latch](#g03-009) · [Push-push cam latch](#g03-010) · [Detent catch](#g03-011) · [Captive wedge key](#g03-012)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

<a id="g03-001"></a>

## G03-001 · Sliding bolt

Hold a lid shut with a thumb-operated cross bolt.

**Append** [G03-001 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-001 · Sliding bolt in Blender](../../../scene-previews/G03/G03-001.webp)](../../../scene-previews/G03/G03-001.webp)

- **Use** Slide the bolt through the guide from −X, then fit the transverse service pin. Mount the keeper across the seam.
- **Release** Withdraw 7 mm to clear the keeper. Pull the service pin to remove the bolt.
- **Retention** The guide roof captures the bolt. The pin and the slot end bound its stroke. The keeper resists lift in shear.
- **Print** Check guide roof bridging, keeper backing and service-pin retention in the surrounding enclosure.
- **Nominal** stroke 7 mm · seated overlap 4 mm

[Construction](../../scripts/pilots.py) · [Scene](../../../GALLERY.md#g03-001) · [Back to studies](#studies)

<a id="g03-002"></a>

## G03-002 · Quarter-turn cam latch

Hold a panel with a rotating cross tongue.

**Append** [G03-002 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-002 · Quarter-turn cam latch in Blender](../../../scene-previews/G03/G03-002.webp)](../../../scene-previews/G03/G03-002.webp)

- **Use** Assemble handle to the shaft through the frame; the tongue and handle shoulders flank the bearing.
- **Release** Turn the handle a quarter-turn before withdrawing the panel.
- **Retention** The tongue blocks movement of the keeper toward −Z. Stops limit shaft angle.
- **Print** Check shaft roots and the backed keeper. This version supplies no draw-in preload.
- **Nominal** Bearing frame measures 19 × 20 × 7 mm along X, Y and Z.
- **Check** Confirm cross-pin retention in the installed enclosure.

[Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-002) · [Back to studies](#studies)

<a id="g03-003"></a>

## G03-003 · Releasable snap hook

Keep a hinged or removable lid intentionally closed.

**Append** [J14 MASTER](../../../joint-reference/blender/joint-reference.blend) from [G01 · Joint reference](../../../joint-reference/joint-catalog.md#j14)

[![G03-003 · Releasable snap hook in Blender](../../../scene-previews/G03/G03-003.webp)](../../../scene-previews/G03/G03-003.webp)

- **Use** Lower keeper −Z onto the clip, press the exposed control behind the hook, then lift.
- **Retention** The keeper bears on the hook shoulder. The broad base establishes a separate closed stop.
- **Print** Inspect the nose, finger access, root and actual release effort over repeated cycles.
- **Nominal** Clip measures 14 × 10 × 16 mm along X, Y and Z.

[Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-003) · [Back to studies](#studies)

<a id="g03-004"></a>

## G03-004 · Over-center draw latch

Draw two members together and carry tension into an over-centre stop.

**Append** [G03-004 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-004 · Over-center draw latch in Blender](../../../scene-previews/G03/G03-004.webp)](../../../scene-previews/G03/G03-004.webp)

- **Use** Pin the handle to the base, engage the open hook with the keeper post, and lower the handle past dead centre.
- **Release** Lift through alignment, slacken the link and unhook it sideways.
- **Retention** With the keeper pulled toward −X, the crank beyond centre drives into the lower stop.
- **Print** A rigid two-pin model establishes travel. Actual clamp preload requires a compliant load path.
- **Nominal** crank 5 mm · link 25 mm · angles [65, 0, -12]°
- **Hardware or gauges** Base shoulder screw · Crank shoulder screw
- **Check** Shoulder screws are thread-envelope proxies. Specify mating threads and clamp compliance in the target before printing.

[Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-004) · [Back to studies](#studies)

<a id="g03-005"></a>

## G03-005 · Magnetic catch

Hold a removable panel against a concealed disc magnet.

**Append** [G03-005 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-005 · Magnetic catch in Blender](../../../scene-previews/G03/G03-005.webp)](../../../scene-previews/G03/G03-005.webp)

- **Use** Slide the disc from −Y below the pocket roof. Fit the shutter from the same edge and trap its flange with the mating housing. Align the steel strike over the pocket roof.
- **Release** Lift the strike against the magnetic attraction. Remove the edge shutter for hardware service.
- **Retention** The roof retains the magnet. Attraction supplies panel retention.
- **Print** Check polarity, roof thickness, magnet seating and lift force with actual hardware.
- **Nominal** Carrier measures 20 × 16 × 7 mm along X, Y and Z.
- **Hardware or gauges** Magnet proxy · Steel strike

[G13-009](../G13/catalog.md#g13-009) · [Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-005) · [Back to studies](#studies)

<a id="g03-006"></a>

## G03-006 · Squeeze-release catch

Release a lid only when opposed catches are squeezed.

**Append** [G03-006 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-006 · Squeeze-release catch in Blender](../../../scene-previews/G03/G03-006.webp)](../../../scene-previews/G03/G03-006.webp)

- **Use** Push the receiver over both outward hooks until the retaining shoulders seat.
- **Release** Pinch the two pads inward, lift the receiver, then release.
- **Retention** Both shoulders oppose lift. The two finger pads bottom against the central post at full squeeze.
- **Print** Check flexure-root load paths, pinch access and simultaneous recovery.
- **Nominal** Squeeze clip measures 29 × 8 × 16 mm along X, Y and Z.

[Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-006) · [Back to studies](#studies)

<a id="g03-007"></a>

## G03-007 · Bayonet closure

Attach a round component with limited rotational travel.

**Append** [J10 MASTER](../../../joint-reference/blender/joint-reference.blend) from [G01 · Joint reference](../../../joint-reference/joint-catalog.md#j10)

[![G03-007 · Bayonet closure in Blender](../../../scene-previews/G03/G03-007.webp)](../../../scene-previews/G03/G03-007.webp)

- **Use** Align the two tabs with the axial slots, descend −Z, then turn +60° about Z. Reverse the turn before lifting.
- **Retention** The track roof retains the lugs and the closed track end stops further rotation.
- **Print** Inspect lug roots and the underside of each circumferential track.
- **Nominal** Plug measures 22 × 20.8 × 20 mm along X, Y and Z.

[Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-007) · [Back to studies](#studies)

<a id="g03-008"></a>

## G03-008 · Push-button release latch

Click a cover shut and press a recessed button to release it.

**Append** [G03-008 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-008 · Push-button release latch in Blender](../../../scene-previews/G03/G03-008.webp)](../../../scene-previews/G03/G03-008.webp)

- **Use** Install the guided integral pad with its keeper. Lower the keeper over the hook ramp to seat the ledge.
- **Release** Press the pad inward to retract the shoulder, lift the keeper, then let both printed flexures recover.
- **Retention** A backed hook arrests lift. The guard cheeks flank the control; the inner stop limits inward travel.
- **Print** Test the pad beam and hook separately before evaluating the assembled return and release effort.
- **Nominal** button stroke 4 mm · nominal hook overlap 2 mm

[J14](../../../joint-reference/joint-catalog.md#j14) · [G04-003](../G04/catalog.md#g04-003) · [G13-013](../G13/catalog.md#g13-013) · [Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-008) · [Back to studies](#studies)

<a id="g03-009"></a>

## G03-009 · Push-to-close slam latch

Close a lid against a spring-loaded rigid bolt.

**Append** [G03-009 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-009 · Push-to-close slam latch in Blender](../../../scene-previews/G03/G03-009.webp)](../../../scene-previews/G03/G03-009.webp)

- **Use** Feed the bolt and return coil into the guide, fit its rear seat, then lower the keeper onto the ramp.
- **Release** Pull the rear stem to retract the nose before lifting the keeper.
- **Retention** The ramp retracts on closure. A separate lower shoulder blocks lift after spring return.
- **Print** Select a real compression spring and check seating, guide friction and re-engagement.
- **Nominal** Guide measures 16 × 8 × 8 mm along X, Y and Z.
- **Hardware or gauges** Return spring

[Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-009) · [Back to studies](#studies)

<a id="g03-010"></a>

## G03-010 · Push-push cam latch

Alternate a retained and extended output on successive presses.

**Append** [G03-010 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-010 · Push-push cam latch in Blender](../../../scene-previews/G03/G03-010.webp)](../../../scene-previews/G03/G03-010.webp)

- **Use** Feed the carriage through the open end with its shoe and springs, then seat the two locating pegs of the entry cap. Capture the cap under the host cover.
- **Release** First press and release seats the follower at the central notch. A second press and release follows the other branch to the extended rest.
- **Retention** The depressed output rests in the re-entrant notch under axial bias. A spring pushes the follower down each floor step. The carriage tongue captures the lid keeper at the retained station and clears its footprint at the extended rest.
- **Print** Check floor steps, follower tip, spring preload and branch choice through repeated operation.
- **Nominal** input extrema y [0, 12, 7, 12, 0] mm · track nodes xy [[0, 0], [-6, 12], [0, 7], [6, 12], [0, 0]] mm
- **Hardware or gauges** Follower spring · Carriage spring
- **Check** The prescribed path and reverse-step obstructions can be measured. Automatic branch selection under actual spring loads is unverified.

[Construction](../../scripts/pushpush.py) · [Scene](../../../GALLERY.md#g03-010) · [Back to studies](#studies)

<a id="g03-011"></a>

## G03-011 · Detent catch

Index a slider to a repeatable resting position.

**Append** [J09 MASTER](../../../joint-reference/blender/joint-reference.blend) from [G01 · Joint reference](../../../joint-reference/joint-catalog.md#j09)

[![G03-011 · Detent catch in Blender](../../../scene-previews/G03/G03-011.webp)](../../../scene-previews/G03/G03-011.webp)

- **Use** Slide +X into the recess and reverse to cam out. The beam can deflect into the open slot behind it.
- **Retention** The bump resists initial movement. It permits intentional cam-out in either direction.
- **Print** Inspect flexure clearance and test force, wear, and permanent set.
- **Nominal** Spring slider measures 25 × 10.2 × 4.4 mm along X, Y and Z.

[Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-011) · [Back to studies](#studies)

<a id="g03-012"></a>

## G03-012 · Captive wedge key

Lock two pre-positioned panels across a seam.

**Append** [G03-012 MASTER](../../G03-locks-latches-and-catches.blend)

[![G03-012 · Captive wedge key in Blender](../../../scene-previews/G03/G03-012.webp)](../../../scene-previews/G03/G03-012.webp)

- **Use** Bring the two shoes together, drive the key along +X and insert the transverse locking pin.
- **Release** Pull the locking pin, then retract the key 12 mm to clear the seam. Remove the gate pin only for service.
- **Retention** The cross pin blocks back-out. A separate pin through the elongated tail slot keeps the retracted key captive.
- **Print** Check the narrow key section and extraction access at the stop.
- **Nominal** Guide measures 34 × 10 × 8 mm along X, Y and Z.

[J19](../../../joint-reference/joint-catalog.md#j19) · [Construction](../../scripts/closures.py) · [Scene](../../../GALLERY.md#g03-012) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/G03-digital.json) · [Blender readback](../../validation/G03-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
