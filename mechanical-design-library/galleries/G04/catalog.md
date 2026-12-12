<a id="studies"></a>

# Buttons and actuators

[Open the Blender project](../../G04-buttons-and-actuators.blend) · [Choose by function](../../catalog.md) · [Illustrated scenes](../../../GALLERY.md#g04) · [Verification](#verification)

[Captive linear plunger](#g04-001) · [Spring-return push button](#g04-002) · [Integral flexure button](#g04-003) · [Two-sided rocker](#g04-004) · [Sliding thumb actuator](#g04-005) · [Pivot lever actuator](#g04-006) · [Rotary thumbwheel selector](#g04-007) · [Push-push output actuator](#g04-008) · [Perpendicular motion actuator](#g04-009) · [Guarded release button](#g04-010)

Dimensions are nominal. [Check fit and print orientation](../../README.md#read-the-evidence) before use. Physical trials are pending.

<a id="g04-001"></a>

## G04-001 · Captive linear plunger

Transmit a short push through an enclosure wall.

**Append** [G04-001 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-001 · Captive linear plunger in Blender](../../../scene-previews/G04/G04-001.webp)](../../../scene-previews/G04/G04-001.webp)

- **Use** Feed the stem down through the guide. Snap the clip onto the exposed groove from the side.
- **Release** Remove the clip laterally before lifting the stem. Reset the plain plunger by hand.
- **Retention** The clip limits outward travel and the cap stops against the guide after 4 mm.
- **Print** Inspect the guide bore in the intended pose and the clip's net section.
- **Nominal** stroke 4 mm · guide length 8 mm
- **Variants** Keyed stem and matching guide

[Construction](../../scripts/pilots.py) · [Scene](../../../GALLERY.md#g04-001) · [Back to studies](#studies)

<a id="g04-002"></a>

## G04-002 · Spring-return push button

Reset a guided plunger after a momentary press.

**Append** [G04-002 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-002 · Spring-return push button in Blender](../../../scene-previews/G04/G04-002.webp)](../../../scene-previews/G04/G04-002.webp)

- **Use** Place the coil around the guide, insert the stem from above and fit the lower clip.
- **Release** Press to the mechanical stop, then allow spring recovery. Remove the clip for service.
- **Retention** The flange and clip limit motion. A separate compression spring provides return.
- **Print** Use the selected spring's real free and solid lengths and verify return force.
- **Nominal** stroke 4 mm · spring space [6, 10] mm
- **Hardware or gauges** Compression spring

[G04-001](catalog.md#g04-001) · [Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-002) · [Back to studies](#studies)

<a id="g04-003"></a>

## G04-003 · Integral flexure button

Press a panel pad to move an integral output nose.

**Append** [G04-003 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-003 · Integral flexure button in Blender](../../../scene-previews/G04/G04-003.webp)](../../../scene-previews/G04/G04-003.webp)

- **Use** Print the frame and flexure together; leave the space under the beam clear.
- **Release** Release the pad for elastic return.
- **Retention** The pad is rooted in the frame. A pedestal bounds travel at 2 mm.
- **Print** Choose orientation for continuous material at the root and test recovery and fatigue.
- **Nominal** Flexure frame measures 29 × 16 × 14 mm along X, Y and Z.

[Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-003) · [Back to studies](#studies)

<a id="g04-004"></a>

## G04-004 · Two-sided rocker

Drive an output with a finger pad on a captured pivot.

**Append** [G04-004 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-004 · Two-sided rocker in Blender](../../../scene-previews/G04/G04-004.webp)](../../../scene-previews/G04/G04-004.webp)

- **Use** Interleave the pivot, insert the headed pin and snap on its clip.
- **Release** Rock back by hand; remove the clip and pin to service.
- **Retention** A captured Z pivot controls motion; end faces limit the pad travel.
- **Print** Check fingertip clearance, pin support and the output sweep.
- **Nominal** angle limits [-12, 12]°

[G02-001](../G02/catalog.md#g02-001) · [Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-004) · [Back to studies](#studies)

<a id="g04-005"></a>

## G04-005 · Sliding thumb actuator

Deliver ten millimetres of short linear thumb travel.

**Append** [G04-005 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-005 · Sliding thumb actuator in Blender](../../../scene-previews/G04/G04-005.webp)](../../../scene-previews/G04/G04-005.webp)

- **Use** Slide the shortened T carrier down the open end and retain the end cheek in the host frame.
- **Release** Remove the cheek to service the carrier.
- **Retention** The T head retains transverse load. Lower floor and upper cheek terminate the stroke.
- **Print** Check the roof of the T channel, finger pad roots and external cheek fastening.
- **Nominal** Rail measures 16 × 14.5 × 14 mm along X, Y and Z.

[J03](../../../joint-reference/joint-catalog.md#j03) · [Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-005) · [Back to studies](#studies)

<a id="g04-006"></a>

## G04-006 · Pivot lever actuator

Drive an output with a finger pad on a captured pivot.

**Append** [G04-006 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-006 · Pivot lever actuator in Blender](../../../scene-previews/G04/G04-006.webp)](../../../scene-previews/G04/G04-006.webp)

- **Use** Interleave the pivot, insert the headed pin and snap on its clip.
- **Release** Rock back by hand; remove the clip and pin to service.
- **Retention** A captured Z pivot controls motion; end faces limit the pad travel.
- **Print** Check fingertip clearance, pin support and the output sweep.
- **Nominal** angle limits [0, 18]°

[G02-001](../G02/catalog.md#g02-001) · [Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-006) · [Back to studies](#studies)

<a id="g04-007"></a>

## G04-007 · Rotary thumbwheel selector

Turn a retained shaft with a keyed output.

**Append** [G04-007 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-007 · Rotary thumbwheel selector in Blender](../../../scene-previews/G04/G04-007.webp)](../../../scene-previews/G04/G04-007.webp)

- **Use** Lower the keyed output through the journal before fitting the split ring.
- **Release** Turn freely or remove the lower ring for service.
- **Retention** Wheel shoulder and ring prevent axial walkout. The rectangular output transmits rotation.
- **Print** Inspect the ring groove and repeat angular motion with the actual load.
- **Nominal** Bearing plate measures 18 × 12 × 7 mm along X, Y and Z.

[G02-001](../G02/catalog.md#g02-001) · [Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-007) · [Back to studies](#studies)

<a id="g04-008"></a>

## G04-008 · Push-push output actuator

Alternate a retained and extended output on successive presses.

**Append** [G04-008 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-008 · Push-push output actuator in Blender](../../../scene-previews/G04/G04-008.webp)](../../../scene-previews/G04/G04-008.webp)

- **Use** Feed the carriage through the open end with its shoe and springs, then seat the two locating pegs of the entry cap. Capture the cap under the host cover.
- **Release** First press and release seats the follower at the central notch. A second press and release follows the other branch to the extended rest.
- **Retention** The depressed output rests in the re-entrant notch under axial bias. A spring pushes the follower down each floor step.
- **Print** Check floor steps, follower tip, spring preload and branch choice through repeated operation.
- **Nominal** input extrema y [0, 12, 7, 12, 0] mm · track nodes xy [[0, 0], [-6, 12], [0, 7], [6, 12], [0, 0]] mm
- **Hardware or gauges** Follower spring · Carriage spring
- **Check** The prescribed path and reverse-step obstructions can be measured. Automatic branch selection under actual spring loads is unverified.

[G03-010](../G03/catalog.md#g03-010) · [Construction](../../scripts/pushpush.py) · [Scene](../../../GALLERY.md#g04-008) · [Back to studies](#studies)

<a id="g04-009"></a>

## G04-009 · Perpendicular motion actuator

Turn a vertical button stroke into a horizontal output.

**Append** [G04-009 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-009 · Perpendicular motion actuator in Blender](../../../scene-previews/G04/G04-009.webp)](../../../scene-previews/G04/G04-009.webp)

- **Use** Install the follower and return coil into the output bearing, then seat the keyed button and clip. Attach its wedge below the guide.
- **Release** The side coil returns the follower against the ramp; remove the wedge/clip for service.
- **Retention** A 45-degree contact surface gives 1:1 nominal displacement. The guide carries side load.
- **Print** Test sliding friction, coil solid height and actual return force.
- **Nominal** Guide measures 27 × 18 × 25 mm along X, Y and Z.
- **Hardware or gauges** Return coil
- **Check** The keyed shoe needs lateral capture in its surrounding housing. Verify follower preload, friction and return.

[G04-001](catalog.md#g04-001) · [Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-009) · [Back to studies](#studies)

<a id="g04-010"></a>

## G04-010 · Guarded release button

Recess a service control below an external contact plane.

**Append** [G04-010 MASTER](../../G04-buttons-and-actuators.blend)

[![G04-010 · Guarded release button in Blender](../../../scene-previews/G04/G04-010.webp)](../../../scene-previews/G04/G04-010.webp)

- **Use** Feed the stem through the recessed bearing and snap the underside clip into its groove.
- **Release** Reach the cap through the finger recess, press and reset.
- **Retention** Rim stands 2 mm above the resting cap. Clip and guide define its travel.
- **Print** Check fingertip reach and actual accidental-contact susceptibility.
- **Nominal** Guide measures 28 × 28 × 17 mm along X, Y and Z.

[G04-001](catalog.md#g04-001) · [G13-013](../G13/catalog.md#g13-013) · [Construction](../../scripts/actuators.py) · [Scene](../../../GALLERY.md#g04-010) · [Back to studies](#studies)

## Verification

[Manifest](manifest.json) · [Geometry and motion](../../validation/G04-digital.json) · [Blender readback](../../validation/G04-full-readback.json) · [Trial procedures](../../validation/physical-trials.md)
