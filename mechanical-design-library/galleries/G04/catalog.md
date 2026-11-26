# Buttons and actuators

[Open the Blender project](../../G04-buttons-and-actuators.blend) · [Central selector](../../catalog.md) · [Engineering checks](../../validation/G04-digital.json) · [Saved-file checks](../../validation/G04-full-readback.json)

Append the named MASTER collection for unscaled working solids. The opening scene is an index. Numbered scenes show details, and Sequence scenes contain sampled poses. Source and evidence paths in the JSON manifest are relative to the library root.

<a id="g04-001"></a>

## G04-001 · Captive linear plunger

Transmit a short push through an enclosure wall. Search terms include push a stem, captive button.

- **Install.** Feed the stem down through the guide. Snap the clip onto the exposed groove from the side.
- **Release.** Remove the clip laterally before lifting the stem. Reset the plain plunger by hand.
- **Retention.** The clip limits outward travel and the cap stops against the guide after 4 mm.
- **Print.** Inspect the guide bore in the intended pose and the clip's net section.
- **Use in Blender.** Append `G04-001 MASTER`. Original fixture. [Construction source](../../scripts/pilots.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Variants.** Keyed stem and matching guide.

<a id="g04-002"></a>

## G04-002 · Spring-return push button

Reset a guided plunger after a momentary press. Search terms include spring return, momentary push.

- **Install.** Place the coil around the guide, insert the stem from above and fit the lower clip.
- **Release.** Press to the mechanical stop, then allow spring recovery. Remove the clip for service.
- **Retention.** The flange and clip limit motion. A separate compression spring provides return.
- **Print.** Use the selected spring's real free and solid lengths and verify return force.
- **Use in Blender.** Append `G04-002 MASTER`. G04-001. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g04-003"></a>

## G04-003 · Integral flexure button

Press a panel pad to move an integral output nose. Search terms include printed return, integral flexible button.

- **Install.** Print the frame and flexure together; leave the space under the beam clear.
- **Release.** Release the pad for elastic return.
- **Retention.** The pad is rooted in the frame. A pedestal bounds travel at 2 mm.
- **Print.** Choose orientation for continuous material at the root and test recovery and fatigue.
- **Use in Blender.** Append `G04-003 MASTER`. Original fixture. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g04-004"></a>

## G04-004 · Two-sided rocker

Drive an output with a finger pad on a captured pivot. Search terms include rock either way, rocker switch.

- **Install.** Interleave the pivot, insert the headed pin and snap on its clip.
- **Release.** Rock back by hand; remove the clip and pin to service.
- **Retention.** A captured Z pivot controls motion; end faces limit the pad travel.
- **Print.** Check fingertip clearance, pin support and the output sweep.
- **Use in Blender.** Append `G04-004 MASTER`. G02-001. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g04-005"></a>

## G04-005 · Sliding thumb actuator

Deliver ten millimetres of short linear thumb travel. Search terms include thumb slide, linear control.

- **Install.** Slide the shortened T carrier down the open end and retain the end cheek in the host frame.
- **Release.** Remove the cheek to service the carrier.
- **Retention.** The T head retains transverse load. Lower floor and upper cheek terminate the stroke.
- **Print.** Check the roof of the T channel, finger pad roots and external cheek fastening.
- **Use in Blender.** Append `G04-005 MASTER`. J03. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g04-006"></a>

## G04-006 · Pivot lever actuator

Drive an output with a finger pad on a captured pivot. Search terms include pivot trigger, lever arm.

- **Install.** Interleave the pivot, insert the headed pin and snap on its clip.
- **Release.** Rock back by hand; remove the clip and pin to service.
- **Retention.** A captured Z pivot controls motion; end faces limit the pad travel.
- **Print.** Check fingertip clearance, pin support and the output sweep.
- **Use in Blender.** Append `G04-006 MASTER`. G02-001. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g04-007"></a>

## G04-007 · Rotary thumbwheel selector

Turn a retained shaft with a keyed output. Search terms include turn a dial, thumbwheel.

- **Install.** Lower the keyed output through the journal before fitting the split ring.
- **Release.** Turn freely or remove the lower ring for service.
- **Retention.** Wheel shoulder and ring prevent axial walkout. The rectangular output transmits rotation.
- **Print.** Inspect the ring groove and repeat angular motion with the actual load.
- **Use in Blender.** Append `G04-007 MASTER`. G02-001. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g04-008"></a>

## G04-008 · Push-push output actuator

Alternate a retained and extended output on successive presses. Search terms include button stays down until pressed again.

- **Install.** Feed the carriage through the open end with its shoe and springs, then seat the two locating pegs of the entry cap. Capture the cap under the host cover.
- **Release.** First press and release seats the follower at the central notch. A second press and release follows the other branch to the extended rest.
- **Retention.** The depressed output rests in the re-entrant notch under axial bias. A spring pushes the follower down each floor step.
- **Print.** Check floor steps, follower tip, spring preload and branch choice through repeated operation.
- **Use in Blender.** Append `G04-008 MASTER`. G03-010. [Construction source](../../scripts/pushpush.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Open question.** The prescribed path and reverse-step obstructions can be measured. Automatic branch selection under actual spring loads is unverified.

<a id="g04-009"></a>

## G04-009 · Perpendicular motion actuator

Turn a vertical button stroke into a horizontal output. Search terms include turn a corner, right angle output.

- **Install.** Install the follower and return coil into the output bearing, then seat the keyed button and clip. Attach its wedge below the guide.
- **Release.** The side coil returns the follower against the ramp; remove the wedge/clip for service.
- **Retention.** A 45-degree contact surface gives 1:1 nominal displacement. The guide carries side load.
- **Print.** Test sliding friction, coil solid height and actual return force.
- **Use in Blender.** Append `G04-009 MASTER`. G04-001. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Open question.** The keyed shoe needs lateral capture in its surrounding housing. Verify follower preload, friction and return.

<a id="g04-010"></a>

## G04-010 · Guarded release button

Recess a service control below an external contact plane. Search terms include recessed button, prevent accidental presses.

- **Install.** Feed the stem through the recessed bearing and snap the underside clip into its groove.
- **Release.** Reach the cap through the finger recess, press and reset.
- **Retention.** Rim stands 2 mm above the resting cap. Clip and guide define its travel.
- **Print.** Check fingertip reach and actual accidental-contact susceptibility.
- **Use in Blender.** Append `G04-010 MASTER`. G04-001, G13-013. [Construction source](../../scripts/actuators.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

