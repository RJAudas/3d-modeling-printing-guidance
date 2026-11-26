# Joint selection catalog

Start with the movement that must survive handling. Identify the available insertion path, the load direction, and whether the owner needs to take the parts apart. Each ID opens a detail scene in [the Blender project](blender/joint-reference.blend).

| Design objective | Starting point | Deciding constraint |
| --- | --- | --- |
| Align panel edges | [J04](#j04), [J18](#j18) | Choose additional retention if the seam can peel or lift. |
| Join an end-accessible structural seam | [J01](#j01), [J03](#j03), [J05](#j05) | All three permit reverse sliding. Compare groove roof and neck. |
| Remove seated play or positively lock a slide | [J02](#j02), [J07](#j07) | A wedge seats progressively. A latched rail arrests reverse travel. |
| Fit a removable badge | [J06](#j06), [J09](#j09) | The opening admits a head. Decide how to prevent accidental travel back to it. |
| Close a rectangular or cylindrical enclosure | [J08](#j08), [J12](#j12), [J11](#j11) | Compare local beams and whole-skirt deformation. |
| Fit a quick-turn round component | [J10](#j10) | Allow both plunge and rotation; address reverse rotation. |
| Hinge and latch a lid | [J13](#j13), [J14](#j14) | Check pivot capture, hand access, and the opening sweep. |
| Locate right-angle panels | [J15](#j15), [J16](#j16) | Both need a separate strategy when the corner must positively lock. |
| Split a wide flat print | [J17](#j17), [J18](#j18), [J19](#j19) | Check face access, peel, and whether a separate key is acceptable. |
| Capture a base and keep walls locked with the lid open | [J20](#j20), [J21](#j21), [A01](#a01) | Prove the final wall can enter and the collar releases independently. |

A locating feature sets position. A friction seat depends on contact force. A positive lock blocks a specified motion by geometry. State which direction remains free.

## Inspection entries

<a id="j01"></a>
### J01 · Sliding dovetail

Join structural panels with an open end. Slide the rail down −Z. Lift +Z to remove. The corner variant seats against a floor.

Angled flanks block pulling the panels apart across the seam. The through channel leaves axial travel free. A stop sets depth. Add J07 or J21 when reverse travel must be blocked.

Inspect groove backing, rail neck, entry, and both ends of a representative long rail.

Append `J01 MASTER` for local-coordinate solids. Search aliases include straight dovetail, captive corner rail.

<a id="j02"></a>
### J02 · Tapered sliding dovetail

Remove seated play where insertion depth is bounded. Lower the narrower end first along −Z. The floor limits wedge depth. Lift from the same end.

The undercut captures the seam. The longitudinal taper seats progressively. Extraction force depends on material, finish and friction. Use a latch for specified pull-out retention.

Print both mating tapers in their intended orientations and check binding along the full run.

Append `J02 MASTER` for local-coordinate solids. Search aliases include wedge-lock, tapered rail.

<a id="j03"></a>
### J03 · T-slot rail

Carry a transverse pull on broad shoulders. Enter the open end along −Z and back out along +Z.

The head is captive across the channel. Either open end permits escape. Allow end access and add an axial retainer when needed.

Inspect the rectangular channel roof and internal corner relief. J01 offers sloping flanks.

Append `J03 MASTER` for local-coordinate solids. Search aliases include T-rail, captive tee.

<a id="j04"></a>
### J04 · Tongue and groove

Align panel edges or support a bottom along two edges. Enter from the end or bring the tongue into the open face. See the captive-bottom variant and J20.

Flats align the edges. A bottom becomes captive when the surrounding walls block withdrawal. A straight tongue can leave through the mouth. Use J01 when the seam itself must resist opening.

Inspect groove lips and the layers backing the floor.

Append `J04 MASTER` for local-coordinate solids. Search aliases include panel tongue, alignment groove.

<a id="j05"></a>
### J05 · Bulb rail

Guide an end-loaded rounded insert. Enter the open rail end along −Z. Withdraw along +Z.

The rounded head is wider than the throat. The axial path stays open. Do not force the head sideways through a rigid throat. J06 accepts a stud through a discrete entry.

Check neck strength and the curved internal roof for rough or unsupported paths.

Append `J05 MASTER` for local-coordinate solids. Search aliases include bulb and groove, keyhole rail.

<a id="j06"></a>
### J06 · Headed-stud keyhole

Mount removable badges with short lateral travel. Pass the head through the round entry along +Z, then slide +X to the closed slot end. Reverse in order.

The head blocks face-normal withdrawal in the narrow slot. The end stops forward travel. A backward slide unlocks it. Add a deliberately retained detent or catch for transport.

Inspect head-to-stem transition, bearing area behind the plate, and finger purchase.

Append `J06 MASTER` for local-coordinate solids. Search aliases include keyhole mount, push and slide.

<a id="j07"></a>
### J07 · Snap-lock dovetail

Hold a sliding structural seam against reverse travel. Slide −Z to the floor. Relieve the external hook before lifting. The shielded variant limits access.

Rail flanks carry transverse load, the floor stops insertion, and the hook arrests retreat. Requires end access, space for flex, and an intentional release strategy.

Inspect the rail and latch separately, especially the beam root and keeper lip.

Append `J07 MASTER` for local-coordinate solids. Search aliases include latched rail, locking slide.

<a id="j08"></a>
### J08 · Cantilever snap

Join by straight insertion with local elastic engagement. Push the clip +Z. Press the nose towards −X before withdrawal. The separate flex pose illustrates travel.

The hook shoulder catches behind the ledge. The relieved beam supplies travel. A shielded pocket limits service access. Strain and cycle life require material-specific testing.

Print the beam with continuous paths through its root and test at intended span and orientation.

Append `J08 MASTER` for local-coordinate solids. Search aliases include snap hook, snap-fit clip.

<a id="j09"></a>
### J09 · Integral detent

Index a slider to a repeatable resting position. Slide +X into the recess and reverse to cam out. The beam can deflect into the open slot behind it.

The bump resists initial movement. It permits intentional cam-out in either direction. For a structural reverse-slide lock use J07 or a separate positive stop.

Inspect flexure clearance and test force, wear, and permanent set.

Append `J09 MASTER` for local-coordinate solids. Search aliases include bump and pocket, tactile seat.

<a id="j10"></a>
### J10 · Bayonet lock

Attach a round component with limited rotational travel. Align the two tabs with the axial slots, descend −Z, then turn +60° about Z. Reverse the turn before lifting.

The track roof retains the lugs and the closed track end stops further rotation. Reverse rotation unlocks this version. Specify an independent rotational catch where needed.

Inspect lug roots and the underside of each circumferential track.

Append `J10 MASTER` for local-coordinate solids. Search aliases include short-turn lock, quarter-turn family.

<a id="j11"></a>
### J11 · Annular snap

Seat a round press-on cap. Press −Z as the skirt expands over the bead. Pull +Z to cam the bead back out.

A circumferential ridge seats in the internal groove. The cap remains free to rotate. Opening force depends on skirt stiffness. A relieved-skirt variant divides the compliant length.

Inspect bead and groove in section and test ring expansion without cracking.

Append `J11 MASTER` for local-coordinate solids. Search aliases include bead and groove, ring snap.

<a id="j12"></a>
### J12 · Rectangular perimeter snaps

Retain a rectangular lid at several edges. Lower −Z over the four independent hooks. Release each required shoulder before lifting the rim.

Separate hook roots carry each engagement. A rigid rim connects the keepers. Catch spacing and rim bending affect release. A single hook cannot establish full-rim retention.

Test both complete bands at actual hook spacing and inspect each shank and ledge.

Append `J12 MASTER` for local-coordinate solids. Search aliases include segmented lid snaps, four-hook rim.

<a id="j13"></a>
### J13 · Pinless snap hinge

Give a removable lid one rotational degree of freedom. Press the pivot down through the open throat. Swing about Y. Open the throat to separate.

End cheeks limit axial walkout and the narrower throat retains the pin radially. Throat expansion at insertion and fatigue during removal require a bench test.

Inspect the socket arms, pivot shoulders and the full opening envelope.

Append `J13 MASTER` for local-coordinate solids. Search aliases include C-socket hinge, snap pivot.

<a id="j14"></a>
### J14 · Releasable hook latch

Keep a hinged or removable lid intentionally closed. Lower keeper −Z onto the clip, press the exposed control behind the hook, then lift.

The keeper bears on the hook shoulder. The broad base establishes a separate closed stop. Use a hinge or guides to carry lateral load on a lid.

Inspect the nose, finger access, root and actual release effort over repeated cycles.

Append `J14 MASTER` for local-coordinate solids. Search aliases include front latch, release tab.

<a id="j15"></a>
### J15 · Mortise and tenon

Locate a right-angle partition. Insert +X through the open pocket mouth. Reverse −X for removal.

Pocket faces locate the tab and constrain rotation. Straight withdrawal remains free. Add deliberate retention if it must survive separation loads.

Inspect wall stock behind the blind pocket and the tab root.

Append `J15 MASTER` for local-coordinate solids. Search aliases include tab and pocket, blind mortise.

<a id="j16"></a>
### J16 · Finger joint

Register a square box corner with alternating contact faces. Bring the end panel +X into the complementary fingers. Reverse to separate.

Finger faces register the corner and transfer shear across alternating levels. A plain comb needs an independent retainer for a removable glueless box.

Check the first and last fingers and avoid forcing layer-sensitive teeth.

Append `J16 MASTER` for local-coordinate solids. Search aliases include box joint, comb joint.

<a id="j17"></a>
### J17 · Puzzle interlock

Split a broad flat panel with access to its face. Lower the lobed panel along −Z through the thickness. Lift to separate.

The lobe inhibits in-plane separation. Out-of-plane travel remains free. Use backing or surrounding capture if the panel must resist peeling.

Review the neck in plane and check first-layer expansion at the cut edge.

Append `J17 MASTER` for local-coordinate solids. Search aliases include jigsaw, planar interlock.

<a id="j18"></a>
### J18 · Half-lap joint

Align overlapping blocks with flush outer surfaces. Lower upper lap −Z onto the shoulder. Lift to separate.

The overlap supplies contact area and a locating shoulder. It has no positive lift restraint. Choose additional retention for lifting or peel loads.

Inspect the reduced section at the step and support the broad contact face.

Append `J18 MASTER` for local-coordinate solids. Search aliases include flush overlap, rebate joint.

<a id="j19"></a>
### J19 · Butterfly key

Bridge a seam that permits access from the exposed face. Bring blocks together first. Lower the separate key −Z into both pockets. Lift it before separating blocks.

Flared lobes resist opening the seam. The key can leave along +Z. Uses a third piece. Avoid it where every connector must be integral.

Test both recesses together and check key-neck strength.

Append `J19 MASTER` for local-coordinate solids. Search aliases include bowtie, double-dovetail key.

<a id="j20"></a>
### J20 · Captive bottom

Capture a floor without glue or fasteners. Seat the first side, feed the floor from +X, then lower the last side over its edge.

End-wall grooves carry vertical load. The two side walls close the horizontal escape paths. Before installing J21 the last wall can still rise. A closed last-wall groove would obstruct assembly.

Test the final wall at full travel and check groove lips and panel warp.

Append `J20 MASTER` for local-coordinate solids. Search aliases include captive panel, trapped floor.

<a id="j21"></a>
### J21 · Snap-on retaining collar

Keep a wall assembly together while its lid is open. Lower the collar −Z. Pull the two exposed external clips outwards to release, then lift.

The rim caps both side rails. Snap shoulders retain it on the two end walls. Requires access to both releases. Collar retention must be checked independently of the lid.

Test the paired clips and the frame stiffness with all four wall tops present.

Append `J21 MASTER` for local-coordinate solids. Search aliases include locking frame, retaining rim.

<a id="a01"></a>
### A01 · Interlocking panel enclosure

Combine independently printed walls, floor and curved lid with integral retention. Follow the six marked assembly stages. Release the front latch to open. For panel changes remove the lid, release both collar clips and reverse the wall sequence.

Four corner dovetails, captured base and latched collar retain the walls. A separate pinless hinge and front latch operate the lid. Demonstration envelope only. The interchangeable relief set reuses the same mechanical faces. Size the internal clearance for the components the enclosure will house.

Check full-length wall travel, simultaneous engagement, corner backing, clip flex, and lid sweep with the real decoration.

Append `A01 MASTER` for local-coordinate solids. Search aliases include four-wall enclosure, swappable panels.

See the [manifest](joint-manifest.json) for exact object names, variant names and assembly poses. See the [test plan](tests/joint-test-plan.md) for fit sources, pilot prints and the limits of each check.
