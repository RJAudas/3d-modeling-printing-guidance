# Hinges and pivots

[Open the Blender project](../../G02-hinges-and-pivots.blend) · [Central selector](../../catalog.md) · [Engineering checks](../../validation/G02-digital.json) · [Saved-file checks](../../validation/G02-full-readback.json)

Append the named MASTER collection for unscaled working solids. The opening scene is an index. Numbered scenes show details, and Sequence scenes contain sampled poses. Source and evidence paths in the JSON manifest are relative to the library root.

<a id="g02-001"></a>

## G02-001 · Barrel and knuckle hinge

Hang a serviceable lid with distributed bearing surfaces. Search terms include serviceable lid, removable hinge pin.

- **Install.** Interleave both leaves at the shared Z axis, feed the headed pin from above, then push the split clip into its lower groove.
- **Release.** Remove the split clip sideways, lift the pin and separate the leaves.
- **Retention.** Alternating knuckles carry transverse loads. The head and clip oppose axial escape.
- **Print.** Orient the leaves for strong roots. Long pins require straightness and end access through the full hinge.
- **Use in Blender.** Append `G02-001 MASTER`. Original fixture. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-002"></a>

## G02-002 · Pinless snap-fit hinge

Give a removable lid one rotational degree of freedom. Search terms include pinless pivot, snap hinge, no separate pin.

- **Install.** Press the pivot down through the open throat. Swing about Y. Open the throat to separate.
- **Release.** Press the pivot down through the open throat. Swing about Y. Open the throat to separate.
- **Retention.** End cheeks limit axial walkout and the narrower throat retains the pin radially.
- **Print.** Inspect the socket arms, pivot shoulders and the full opening envelope.
- **Use in Blender.** Append `G02-002 MASTER`. J13. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-003"></a>

## G02-003 · Lift-off hinge

Remove a door by lifting it along the axis. Search terms include detachable door, lifts off.

- **Install.** Lower the socket onto the integral post until the shoulder seats.
- **Release.** Lift beyond the post tip, then move sideways.
- **Retention.** The post restrains lateral translation. Upward axial travel remains available.
- **Print.** Check socket backing and the space needed above the post.
- **Use in Blender.** Append `G02-003 MASTER`. Original fixture. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-004"></a>

## G02-004 · Continuous piano hinge

Hang a serviceable lid with distributed bearing surfaces. Search terms include long lid, distributed support.

- **Install.** Interleave both leaves at the shared Z axis, feed the headed pin from above, then push the split clip into its lower groove.
- **Release.** Remove the split clip sideways, lift the pin and separate the leaves.
- **Retention.** Alternating knuckles carry transverse loads. The head and clip oppose axial escape.
- **Print.** Orient the leaves for strong roots. Long pins require straightness and end access through the full hinge.
- **Use in Blender.** Append `G02-004 MASTER`. Original fixture. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-005"></a>

## G02-005 · Concealed offset pivot

Clear a thick rear lip while hiding the bearing inside a lid. Search terms include hidden hinge, concealed curved lid.

- **Install.** Press the lid pivot into the internal C carrier before enclosing its sides.
- **Release.** Open the lid and spread the accessible throat.
- **Retention.** The offset pivot has one rotational degree of freedom. End cheeks limit axial drift.
- **Print.** Inspect the rear edge and finger pinch area early in the opening sweep.
- **Use in Blender.** Append `G02-005 MASTER`. J13. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-006"></a>

## G02-006 · Living hinge

Fold a one-piece cover for occasional opening. Search terms include one-piece fold, flexible web.

- **Install.** Print the two leaves and connecting web together.
- **Release.** Flex back to rest. The ligament is integral.
- **Retention.** Continuity across the web holds the leaves together.
- **Print.** Orient paths across the web and test the actual material, transition and cycle use.
- **Use in Blender.** Append `G02-006 MASTER`. Original fixture. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-007"></a>

## G02-007 · Adjustable friction hinge

Set bearing drag with a split clamp. Search terms include holds any angle, adjustable drag.

- **Install.** Assemble the barrel pin and clip. Put the screw and nut through the split clamp ears.
- **Release.** Back off the clamp before withdrawing the pin.
- **Retention.** Axial capture comes from the pin and clip. Screw preload controls drag.
- **Print.** Hardware is a dimensional proxy. Check housing flex, torque and holding angle on the actual parts.
- **Use in Blender.** Append `G02-007 MASTER`. G02-001. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-008"></a>

## G02-008 · Indexed detent hinge

Index a lid at successive angles. Search terms include click stops, indexed angles.

- **Install.** Assemble the pivot with the sector under the frame finger, then install the pin and clip.
- **Release.** Rotate to cam the flexible tip out of each pocket.
- **Retention.** The detent resists rotation at 30 degree intervals. Pin shoulders retain the hinge.
- **Print.** Test the finger root, wear, backlash and indexing torque.
- **Use in Blender.** Append `G02-008 MASTER`. G02-001, J09. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-009"></a>

## G02-009 · Print-in-place captive hinge

Print a trapped pivot in the assembly pose. Search terms include no assembly, captive printed pin.

- **Install.** Co-print leaves and double-headed pin. Inspect separability and trapped bridging before use.
- **Release.** The heads permanently capture the pin.
- **Retention.** Both pin shoulders limit axial escape.
- **Print.** Manufacturing separation inputs and fusion behaviour are unresolved. Nominal bearing boundaries are inspection geometry.
- **Use in Blender.** Append `G02-009 MASTER`. G02-001. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.
- **Open question.** Print-in-place separation gaps and physical breakaway are unresolved.

<a id="g02-010"></a>

## G02-010 · Stop-limited pivot

Bound a lid's opening at two hard structural stops. Search terms include limit opening angle, hard stop.

- **Install.** Interleave the leaves with the tongue between the stop blocks. Fit the pin and clip.
- **Release.** Remove the clip and pin to separate.
- **Retention.** Broad blocks intercept the tongue at zero and 75 degrees.
- **Print.** Inspect tongue contact width and backing before applying load.
- **Use in Blender.** Append `G02-010 MASTER`. G02-001. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

<a id="g02-011"></a>

## G02-011 · Double-pivot hinge

Move a lid outward around an obstructing rim before folding it back. Search terms include clear a raised rim, two axes.

- **Install.** Snap the two open sockets radially over their independent headed posts.
- **Release.** Spread each socket and withdraw in reverse.
- **Retention.** Two independent Z axes remain free. The illustrated sequence is one operator-selected path.
- **Print.** Check both throat strains and the intermediate link roots.
- **Use in Blender.** Append `G02-011 MASTER`. J13. [Construction source](../../scripts/hinges.py)
- **Evidence.** geometry checked. Fit unresolved. Physical test pending.

