# Blender / FDM Mechanical Design Library — Phase 1 Batch Handoff

**Scope:** G02 Hinges and pivots · G03 Locks, latches and catches · G04 Buttons and actuators · G13 Holes, cutouts and pockets  
**Audience:** Codex Desktop agent with a connected Blender MCP server and access to the existing modeling/printing skills and joint reference project.  
**Execution brief:** Create actual reusable Blender assets, catalog entries, validation artifacts and skill integrations. Do not stop at planning or documentation.

## 1. Mission and context

The existing joint reference project (G01) is the foundation of a broader mechanical design pattern library for FDM printing. The first project established original, inspectable joint geometry, stable identifiers, mating interfaces, assembly paths, and a workflow for selecting patterns when an agent splits or modifies a model. Extend that work rather than rebuilding it.

The immediate application is a modular fantasy-themed MTG deck chest with independently printable decorative panels, a curved lid, removable or serviceable structural trim, a hinge, and a positive closure. The longer-term goal is a general engineering reference for printable products: enclosures, mechanisms, accessories, organizers and interactive objects.

This batch creates four coordinated galleries. A future agent should be able to take a request such as “add a concealed hinge and a button-release latch to this curved lid, with no glue or screws,” discover the relevant reference assets, adapt them to the target geometry, and verify operation and printability using established rules.

## 2. Non-negotiable: existing tolerance guidelines are protected

**The user has already tuned their tolerance guidelines. Explicitly do not overwrite, update, extend, normalize, reformat or replace them. Do not introduce competing clearance defaults, tolerance tables or calibration recommendations anywhere in this work.**

- Locate the current authoritative tolerance guidance and read it before modeling. Use the actual existing source, not the values in older chats or generic FDM guidance.
- Apply the existing fit definitions, clearance conventions, printer/material settings and compensation exactly as written where applicable. Preserve distinctions such as total versus per-side clearance and radial versus diametral values.
- Reference the original path and heading rather than copying or restating the policy. Geometry dimensions (e.g., lever length, travel or hook engagement) are separate from fit allowances and must not be presented as calibrated defaults.
- If an applicable fit class or value is missing, mark the parameter unresolved and the reference conceptual/digital-only where necessary. Continue with other work. Do not invent a value, silently use zero clearance or modify the policy to fill the gap.
- Preserve existing fit tests, slicer profiles, compensation, calibration artifacts and all tuned settings. Do not run broad formatting or skill regeneration over protected content.
- Before editing skills, record checksums for protected standalone files and capture the exact protected byte ranges or section contents for mixed-purpose files. After editing, verify the protected bytes are identical. Use a minimal patch in an unrelated section, or a companion reference if safe isolation is impossible. Report the evidence.
- Do not change the existing joint library's fit inputs or rebuild it with new assumptions. Any correction to pre-existing geometry that would alter a calibrated interface is outside this batch; document it separately.

The reference library explains geometry, mechanism selection and validation. It is not a second tolerance system.

## 3. Discover and extend the existing environment

1. Read repository instructions (`AGENTS.md` or equivalent), current modeling/Blender skill, FDM/printing skill, meta-skill conventions and authoritative fit guidance.
2. Find the actual G01 project, catalog, manifests, generator scripts, exports and asset naming conventions. Inspect their contents, not merely their filenames. Discover whether the previous chest demonstration already exists and how it is structured.
3. Record existing IDs, paths, collection conventions, scene units, fit adapters, mesh validation helpers and build/test workflows. In particular, check J07, J08, J09, J10, J11, J12, J13, J14 and J21 or their actual equivalents; these may already implement elements of the new galleries.
4. Discover available Blender MCP operations. Verify that the connected instance is the intended one. Inspect the active scene and unsaved state before touching it; never reset an unrelated scene. Create a new named project or work on a deliberate copy. Save frequently to durable workspace paths.
5. Prefer the existing deterministic `bpy` builder workflow if one exists. Reuse tested utilities for geometry construction, Boolean operations, mesh validation, profile generation, assembly poses and export. If MCP cannot execute Blender Python, use supported operations or an available verified local Blender execution workflow; do not assume a particular MCP method name.
6. If the prior assets cannot be located, report the missing dependency, create new gallery assets without modifying unknown originals, and leave cross-references explicitly pending. Do not fabricate paths or existing pattern IDs.
7. Establish the central library index and implement a thin pilot in each gallery before building the full set. Check that the saved scenes, metadata and reference links resolve. Then complete the required entries; a failed individual design must not block the other galleries.

### Suggested structure (adapt, do not gratuitously migrate)

```text
mechanical-design-library/
  README.md
  catalog.md                    # intent-based selection index, all galleries
  pattern-registry.json         # IDs, aliases, dependencies, statuses, asset paths
  roadmap.md                    # G01–G24 scope, planned versus implemented
  mechanisms/
    joints/                     # existing G01 or durable reference to it
    hinges/                     # G02
      README.md
      catalog.md
      manifest.json
      blender/hinges.blend
      scripts/
      tests/
      previews/
      exports/
    latches/                    # G03, same conventions
    actuators/                  # G04, same conventions
  engineering-features/
    cutouts/                    # G13, same conventions
  assembly-patterns/
    phase1-demonstrators/       # actual reference assemblies and dependency links
  shared/                       # only genuinely shared utilities/contracts
  validation/                   # optional shared validation summaries
```

Use the existing layout if already established; the above is a proposal, not an instruction to move the completed joint project. A central registry may point to a neighboring project. Keep one authoritative implementation per pattern and use aliases or dependency links rather than duplicating geometry across catalogs. Use portable relative paths where possible, and the existing resolver for references outside a skill directory. No ephemeral MCP paths.

## 4. Gallery-wide modeling and metadata contract

### 4.1 Geometry and scene conventions

- Follow existing scene units and export conventions. Verify physical scale using a known-length object or existing test. Record coordinate datums, insertion axes, rotation axes, functional mating surfaces and protected keep-out volumes.
- Each mechanism must be actual mating geometry, not a mesh shaped like a mechanism. Use original parametric/reproducible construction, shared profiles or construction datums; retain clean editable master solids. Prefer controlled offsets of mating faces over scaling a cutter globally. Preserve functional lips, pivots, surfaces and contact edges during beveling or mesh cleanup.
- Establish a standard compact fixture: two simple plates, a lid and frame, a guided plunger, or a sample block as appropriate. Choose nominal demonstration dimensions that are suitable for inspection and eventual printing; label dimensions as demo inputs, not production specifications. Reuse the existing joint reference fixture dimensions when appropriate.
- Separate print solids from cutters, section meshes, arrows, text, cameras, axes, fixtures used only for testing, and display duplicates. Use object/collection tags and explicit export lists to prevent accidental export.
- Avoid unnecessary voxel remeshing of dimension-critical features. Use the existing Boolean and cleanup conventions; verify manifoldness, normals, intended connected components, wall/root thickness and no unintended debris.
- Make mechanisms printable in separate components by default. Explicitly distinguish all-printed, hardware-assisted and print-in-place variants. A filament pin is still a separate component; a magnet or spring is external hardware. Do not present them as hardware-free.
- Evaluate actual print orientation, layer direction at highly loaded roots, cantilever flexibility, bridging, trapped supports, wear and access for post-processing. Do not guarantee a part is support-free or durable without relevant verification.

### 4.2 Inspection states

Use existing G01 collection conventions and extend only where necessary. For each completed pattern, supply:

| State | Purpose |
|---|---|
| `MASTER` | Canonical parts/profile sources, clean transforms and datums; printable solids isolated. |
| `ASSEMBLED` | Normal operational state, actual engagement visible. |
| `EXPLODED` | Valid assembly order and insertion axes; not just random separated parts. |
| `SECTION` | Inspection view exposing pockets, catches, flexures or pivots; non-exportable. |
| `OPERATING` | At least the meaningful start, intermediate and end poses; more where path clearance matters. |
| `TEST_COUPON` | Compact representative physical test if fit inputs are resolved; otherwise pending. |
| `HELPERS` | Construction geometry, axes, labels, motion guides; excluded from export. |

For static cutouts substitute `UNCUT`, `CUT`, and `MATING_EXAMPLE` as useful; no artificial animation requirement. For rigid mechanisms, supply pose controls or keyframed demonstration if supported. For compliant mechanisms, any deflected display mesh must be identified as illustrative unless actual elastic analysis is performed. Do not imply Blender animation proves a part can flex safely.

Use the existing palette and collection layout; choose distinct colors for fixed parts, moving parts, retainers and actuators. Create an overview scene per gallery with readable names, stable IDs and inspectable close-ups. Use separate display copies rather than moving canonical masters. Actual viewport captures or renders are useful, but never substitute for geometry.

### 4.3 Registry and selection metadata

Reserve the following new IDs unless the existing registry already assigned different ones. Keep IDs immutable once published. Reconcile collisions explicitly, with an alias map; never rename existing J IDs solely to match this document. Registry entries should include:

```yaml
id: G03-008
name: Push-button release latch
aliases: [button-release catch, plunger latch]
gallery: G03
intent: Retain a lid until a deliberate button press
implementation: native_asset | composite | alias
canonical_ref: null  # actual existing ID for aliases, otherwise null
asset: relative/path/to/file.blend
collection: actual_collection_name
parts: []
inputs: []           # input action and motion
outputs: []          # output action and motion
allowed_dof: []
constrained_dof: []
assembly_path: []
release_path: []
retention: positive | friction | detent | none | other
external_hardware: []
serviceability: reversible | permanent | conditional
parameters: []       # nominal dimensions, design inputs, required fit references
fit_policy_ref: actual/path#heading
fit_status: resolved | unresolved | not_applicable
print_orientation: []
material_assumptions: []
dependencies: []     # actual canonical IDs; no dangling IDs
failure_modes: []
validation:
  geometry: pending
  assembly: pending
  motion: pending
  retention: pending
  printability: pending
  physical: pending
limitations: []
```

Adapt to actual schema; this is an illustrative entry, not a required duplicate format. A native asset has actual geometry; an alias points to an existing implementation; a composite may instantiate multiple references, with a new fixture or interface showing their interaction. Track status per validation dimension, with evidence and reasons for failures. Separate `digital_pass` from physical test results; use `not_applicable` only when genuinely irrelevant. No silent omission of pending patterns.

Document functional intent in ordinary language and common aliases: an agent should find a mechanism through requests such as “clicks shut,” “opens only if I press this,” “turns and locks,” “hide the screw head,” “make a finger hole,” or “pinless pivot,” not only the exact engineering term.

## 5. G02 — Hinges and pivots

**Purpose:** control angular motion, retain the moving member, and establish usable open/closed positions without interfering with the surrounding geometry. Build on existing J13 (pinless hinge) and other verified pivot assets if available. Use a representative frame and lid/lever plate. Keep hinge pins, bearing surfaces, knuckles and motion stops identifiable.

For each hinge, expose parameters for pivot datum, axis, usable rotation range, knuckle/bearing length, root section, mounting envelope, axial retention, stop geometry and the applicable fit policy. Show exactly how the hinge is installed and removed. A pin floating through two holes without axial retention is an incomplete captive hinge; a pair of plates touching at a line is not a hinge.

| ID / name | Construction and required demonstration |
|---|---|
| **G02-001 — Barrel / knuckle hinge** | Build interleaved cylindrical knuckles integral to two plates around a shared axis. Subtract controlled bore geometry and create a separate pin. Include a headed/captured or intentionally removable pin variant; do not rely on unexplained friction. Show pin installation, closed, intermediate and open poses, axial retention and root load path. Verify knuckles do not collide through the intended arc. |
| **G02-002 — Pinless snap-fit hinge** | Reuse J13 if present: an integral cylindrical pivot and one or more C-shaped sockets. Separate the running bearing surface from snap entry lips; show engagement, pivot capture and an accessible deliberate removal path if serviceable. Identify flexing regions and weak-axis risks. Show the actual chest-friendly mounting geometry; do not claim snap feasibility from intersecting rigid meshes. |
| **G02-003 — Lift-off hinge** | Build a vertical or otherwise deliberately oriented hinge pin integral to one leaf and a mating socket on the other. Demonstrate rotational use and axial lift-off. Add a shoulder to define seating; an optional removable retainer may be shown separately. Explicitly state that lift-off motion remains possible, and identify the access needed above the pin. |
| **G02-004 — Continuous / piano hinge** | Distribute interleaved knuckles along a longer edge with a continuous or segmented retained pin. Make segment spacing/count parameters. Inspect straightness, end access, accumulated alignment and support removal. Do not treat a short coupon as validation of full-length pin insertion. |
| **G02-005 — Concealed offset pivot hinge** | Create an internal bracket or offset hinge arm placing the pivot away from the visible seam. Use an enclosure frame and lid with a representative thick or curved shell. Show the actual swept envelope, particularly rear-edge collision during initial opening, finger pinch points and assembly access. A single offset axis is adequate; do not imply it is a multi-link concealed cabinet hinge. |
| **G02-006 — Living hinge** | Connect two rigid sections with a thin integral flexure web and smooth transitions. Keep the compliant ligament clear of Boolean debris and sharp notches. Show rest and illustrative deflected states, likely print orientation and material-dependent risks. Define intended cycle/use case; do not mark ordinary FDM PLA as proven for repeated flexing. |
| **G02-007 — Friction hinge** | Create a pivot and a deliberate adjustable clamp/preload element or documented interference-bearing variant using existing fit guidance. Separate axial capture from the friction mechanism. Show that motion is allowed through the range and that arbitrary angular holding is a test-dependent claim. If a screw is used, identify it; no torque claim without measurement. |
| **G02-008 — Indexed / detent hinge** | Combine a pivot with a spring/flexible finger and multiple recesses or a toothed sector, reusing the canonical detent pattern. Demonstrate movement between indexed angles and resting engagement. Distinguish tactile indexing from a positive load-bearing lock. Identify flexure, backlash and release torque as test-dependent. |
| **G02-009 — Print-in-place captive hinge** | Build captive knuckles and a pin as separate non-fused solids arranged for simultaneous printing, with actual approved fit treatment, retention shoulders and accessible non-trapped separation regions. Assess bridging, orientation and fusion risk. No claim of print-in-place readiness when relevant gaps or slicer checks are unresolved. |
| **G02-010 — Stop-limited pivot hinge** | Build a pivot with independent contact stops defining closed and open limits. Use broad stop faces and route load into structural sections rather than snap clips. Demonstrate that stops contact before collision elsewhere and do not block assembly. Include adjustable stop variant only if useful; no unverified load rating. |
| **G02-011 — Two-axis / double-pivot hinge** | Use two parallel distinct axes joined by a rigid intermediate link. Provide independent pivot retention and demonstrate opening around an obstructing rim, with the full sequence and swept volume. Clearly note that the mechanism has two degrees of freedom unless a linkage/stop constrains them. Do not claim a unique guided path without a constraint. |

G02-002 is expected to be an alias or application fixture if G01 already contains the canonical implementation. Avoid duplicating it. G02-008 should similarly depend on the canonical detent. G02-010 can be a composition of an existing hinge and a stop feature.

### Hinge selection guide

| Intent | Starting patterns |
|---|---|
| Simple strong serviceable lid | G02-001 or G02-003 |
| No separate hardware, intentional snap assembly | G02-002 |
| Long lid, distributed support | G02-004 |
| Clean exterior with hidden pivot | G02-005, with G02-011 if clearance requires two axes |
| One-piece flexible connection | G02-006, material/physical tests required |
| Holds at arbitrary or discrete angles | G02-007 or G02-008 respectively |
| Minimal post-print assembly | G02-009 if supported by fit policy and print process |
| Defined safe opening limit | G02-010 combined with the selected pivot |

## 6. G03 — Locks, latches and catches

**Purpose:** retain a moving or removable component until an intended release action. Explicitly distinguish a positive lock (geometry blocks motion), a friction catch, a detent (resists motion), and a magnetic catch (force-based retention). These references are consumer-product closures, not security-rated locks or safety-critical restraint mechanisms.

Use a frame and removable panel or hinged lid as the fixture. Show open, approaching closure, engaged, attempted unintended separation, and deliberate release states. Record engagement depth, load path, actuator access, travel limits, latch return/bias and what happens when the user lets go. Never make a decorative catch appear mechanically locked if the actual load can cam it open.

| ID / name | Construction and required demonstration |
|---|---|
| **G03-001 — Sliding bolt / deadbolt** | Build a captive linear bolt, guide channel, keeper and thumb grip. Use an integral travel stop or separately retained end feature. Show fully retracted and extended states and overlap with the keeper. Add a detent only as a linked option. Verify lid opening is blocked by shear/contact rather than friction alone. |
| **G03-002 — Rotary cam / quarter-turn latch** | Build a retained rotating shaft, handle and offset cam or locking tongue that rotates behind a keeper. Include angular travel stops and axial capture. Show unlocked, partial rotation and locked positions. A plain rotary tab can be positive retention; a tightening eccentric cam variant needs separate preload validation. |
| **G03-003 — Cantilever hook / snap latch** | Reference J08/J14 if implemented. Model lead-in ramp, flexing arm, hook, keeper and deliberate thumb-access/release area. Demonstrate close/release and the load-bearing retention face. Distinguish serviceable from blind permanent snaps. Avoid sharp flexure roots and identify direction of layer loading. |
| **G03-004 — Draw latch / over-center toggle** | Build a base pivot, handle, link/hook and keeper on the lid. Demonstrate linkage moving through dead center into a stable locked state, with a positive stop limiting overtravel. Keep pivots captive and show actual force direction; if preload requires compliance, identify the element and unverified force. Do not merely pose an arbitrary handle closed. |
| **G03-005 — Magnetic catch** | Model two pockets or a magnet and ferromagnetic strike with correct alignment, polarity labeling and mechanical retention for the hardware. Separate the magnet from print solids. Use G13 magnet-pocket reference. Show lid mating and intentional release; note that holding strength depends on selected magnet, gap and material, and is not a positive lock. |
| **G03-006 — Squeeze-release latch** | Build two opposed compliant arms with hooks, or a clearly defined single-arm variant if appropriate. Provide finger pads and travel stops. Show simultaneous inward squeeze releasing keepers while separation is possible, then return. Check the unlocked hooks clear the keeper before extraction; identify fatigue and pinch risks. |
| **G03-007 — Bayonet / twist-lock closure** | Reference J10 for the canonical insert-and-rotate mechanism. Adapt it to a cap or removable accessory fixture. Demonstrate insertion, rotation into the captive track, end stop, reverse rotation and removal. If a detent is used against unintended rotation, identify it separately. No duplicate master if the joint already covers it. |
| **G03-008 — Push-button release latch** | Compose a guided plunger (G04), a translating or pivoting hook, a keeper, and a return/bias element. Build a ramp for closing if a push-to-close behavior is claimed. Button travel must fully disengage hook overlap before bottoming; verify the lid remains retained in the resting state. Ensure captive actuator and show release/return path. Use printed spring or external spring as explicitly different variants. |
| **G03-009 — Push-to-close / slam latch** | Build a spring-biased retractable hook or bolt with a lead-in ramp that retracts during lid closure and re-engages behind the keeper. Provide a deliberate release actuator and closing stop. Show the entire contact sequence, distinguish a compliant snap variant from a rigid spring-loaded bolt, and document dependence on return force. |
| **G03-010 — Push-push latch** | Build a visible cam track with a follower, guided moving member and return bias that alternates between retained and released positions on successive presses. Use a real one-way/heart-cam path or equivalent state-changing mechanism; include follower constraint, travel stops and enough stroke for state transition. If the follower cannot choose the correct branch deterministically, mark the mechanism unresolved. Cross-reference G04 push-push actuator. |
| **G03-011 — Detent / friction catch** | Reuse J09 where applicable. Provide a bump/recess or compliant finger and simple keeper, documenting the remaining escape path and intentional removal action. Distinguish a tactile detent from a load-bearing lock. Show that the geometry can seat and release; holding force remains physically unverified. |
| **G03-012 — Captive locking key / wedge** | Build a separate sliding key or wedge engaging two adjacent members after placement. It must block the actual release direction, with access for insertion and intentional removal. Add a stop or secondary retention against the key backing out. Reuse J19 or related joints where applicable; no hidden loose key assumption. |

### Closure selection guide

| Intent | Starting patterns |
|---|---|
| Reliable positive closure, simple printed parts | G03-001, G03-002 or G03-003 |
| Lid pulls tight against a rim | G03-004, test required for preload |
| Hidden easy-open closure, no positive lock required | G03-005 or G03-011 |
| Intentional release with finger input | G03-006 or G03-008 |
| Automatically catches when shut | G03-009 |
| Press once to retain, again to release | G03-010; higher complexity, do not promise until proven |
| Prevent reverse movement of a slide-in panel | G03-012 or canonical snap-lock dovetail |

## 7. G04 — Buttons and actuators

**Purpose:** turn a human action into a mechanical input. A button is not itself a switch or latch unless it actually actuates one. Keep the actuator module independent of the downstream mechanism when practical.

Every moving actuator must specify input travel or angle, output travel or angle, neutral/rest state, hard stops, guidance/anti-rotation where needed, means of retention, return behavior, user access and interaction with the target. For flexible/biased examples distinguish external springs from printed flexures and state uncertainty about force, fatigue and creep.

| ID / name | Construction and required demonstration |
|---|---|
| **G04-001 — Captive linear plunger** | Create a button stem, cap, guide bore or rectangular guide and positive axial capture (shoulder, assembled retainer or equivalent). Expose stroke and guide length. Show both endpoints, anti-rotation variant when required and installation route. No return behavior claimed unless a return element is present. |
| **G04-002 — Spring-return push button** | Combine G04-001 with a defined return spring seat and travel stop. Build a hardware-assisted spring version and, if feasible, an all-printed compliant beam variant. Identify spring preload assumptions, available compression length, interference and retention. Never infer printed spring performance from visual motion. |
| **G04-003 — Integral flexure button** | Build a membrane-like or cantilever button pad attached by one or more compliant ligaments to a frame; provide a displacement stop and a simple output contact. Show how the output contacts the latch/switch target. Identify layer orientation, strain concentrations and physical test needs. Distinguish sealed-looking geometry from actual waterproofing. |
| **G04-004 — Rocker actuator** | Build a two-sided pad or lever with a captured pivot and stops. Pressing either end rotates it and moves corresponding output surfaces. Demonstrate both directions; if neutral return is desired use a defined spring or flexure. Use G02 pivot reference rather than a new untracked hinge design. |
| **G04-005 — Sliding thumb actuator** | Build a guided captive slider, finger pad, travel stops and output lug. Use existing T-slot/tongue-and-groove or other verified guide geometry. Show end states and optional detented positions using canonical detent. Distinguish movement guidance from positive locking. |
| **G04-006 — Pivot lever / trigger** | Build a pivoting lever with input pad, output arm and pin/pivot retention. Demonstrate actual lever-arm geometry and endpoint motion; include return only if a bias element exists. Identify finger clearance, pinch points and output sweep. |
| **G04-007 — Rotary selector / thumbwheel** | Build a retained shaft and knob/thumbwheel, optional indexed positions, travel stops where rotation is limited, and a keyed or shaped output interface. Reuse G02 pivot and G07-planned indexing concept via existing detent if available. Demonstrate tactile indication separately from any claim of a locked selector. |
| **G04-008 — Push-push actuator** | Use the same canonical state-changing track/follower as G03-010, with a simple output stem fixture. Show two complete press/release cycles and output position transitions. Prefer one shared implementation with a separate use-case fixture; do not create a second incompatible heart-cam. |
| **G04-009 — Button-to-perpendicular-motion actuator** | Build a guided button driving a bell crank or a ramp/cam follower to redirect linear input into transverse output. Retain the moving members; provide travel stops, return strategy and actual input/output displacement relation. Check side loads and binding in both directions. This is a minimal dependency pattern, not a full G11 linkage gallery. |
| **G04-010 — Recessed / guarded release button** | Compose G04-001 or G04-002 with a recessed pocket, protective rim, finger-access relief and captive installation path. Demonstrate intentional finger access and that normal external contact with the rim is less likely to activate the button. Avoid unverified claims of child-proof or safety-rated operation. |

### Actuator selection guide

| Intent | Starting patterns |
|---|---|
| Linear press to release or trigger | G04-001/G04-002 |
| One-piece printable flexible button | G04-003 |
| Two-direction control | G04-004 or G04-005 |
| Pull/squeeze lever or change mechanical advantage | G04-006 |
| Turn to select/adjust | G04-007 |
| Alternating retained states | G04-008 |
| Change input direction inside a shallow box | G04-009 |
| Minimize accidental operation | G04-010 |

## 8. G13 — Holes, cutouts and pockets

**Purpose:** provide reusable geometric features for integrating other components, improving access, providing clearance, locating hardware, and making designs easier to print. These are engineering features, not automatically retaining mechanisms. Where a feature is associated with a mating component, include that component as an inspection/test example and cross-reference the relevant mechanism.

Use a standardized sample block/plate/wall with sufficient structural section. Supply editable Boolean cutter geometry and the resulting printable solid. Preserve the original uncut sample or a reproducible source. Parameterize depth, axis, orientation, wall thickness, edge distance, contact/retention surfaces and fit policy where applicable. Check blind-pocket floors, through-wall breakthroughs, internal corners and tool/support access. If existing printability guidance does not cover a feature, report it rather than inventing slicer or tolerance rules.

| ID / name | Construction and required demonstration |
|---|---|
| **G13-001 — Through-hole** | Create a cylindrical cutter through a sample plate. Show the hole axis, entry/exit, mating pin or fastener example and remaining wall section. Extend the cutter beyond both faces to avoid coplanar Boolean artifacts. Distinguish clearance hole from tapped or interference hole. |
| **G13-002 — Blind hole** | Create a closed-ended cylindrical pocket with controlled depth and an intact floor. Show a mating pin seating or stopping at the intended datum, entry lead-in where relevant, and the risk of trapped air or debris if a tight-fitting pin is used. Do not silently turn it into a through-hole. |
| **G13-003 — Counterbore** | Build a coaxial stepped hole with a flat-bottomed larger recess for a cylindrical fastener head or other shoulder. Show a representative head seated below or flush with the surface and check floor thickness. Hardware dimensions are explicit component data, not generic clearance defaults. |
| **G13-004 — Countersink** | Build a coaxial conical recess over a through-hole, matched to the intended screw-head geometry. Expose included cone angle and seating depth. Demonstrate flush seating with a representative fastener. Check that the thin remaining edge and printed orientation are practical. |
| **G13-005 — Obround / slotted hole** | Create a straight elongated slot with rounded ends. Show a sliding fastener/pin and adjustment range, retaining contact and end stops. Provide a distinct open-ended variant only if useful. A slot permits motion unless a separate clamp or lock restrains it. |
| **G13-006 — Keyhole mounting slot** | Combine a head-entry opening and narrower shank track. Show headed stud insertion through the large opening, translation into the captured region and intentional reverse removal. Distinguish this discrete keyhole mount from G01's continuous bulb rail or other canonical keyed joints. Check head clearance and keeper thickness. |
| **G13-007 — Captive hex nut pocket** | Cut a polygonal recess with a concentric fastener passage. Show an actual representative nut, anti-rotation faces and a route to insert it. Distinguish a side-loading capture pocket from an open recess that needs another part for axial capture. Do not claim heat-set insert compatibility from a hex nut pocket. |
| **G13-008 — Heat-set insert seat** | Create a parameterized cylindrical or stepped seat using the intended insert manufacturer's geometry and applicable existing guidance. Include a boss/sample section and representative insert. Identify insertion direction, seating stop and surrounding wall material. If insert spec or fit guidance is unavailable, keep the fit unresolved. No new installation-temperature or hole-sizing defaults. |
| **G13-009 — Magnet pocket / captured magnet cavity** | Model round or rectangular pockets for a specified magnet form factor, optional closed capture cover/retainer, and a mating strike or magnet reference. Show installation before closure and polarity labeling outside export solids. Distinguish adhesive-only retention from mechanical capture. Demonstrate a serviceable or fully captured variant where practical; do not imply magnet attraction alone retains the magnet in its own pocket. |
| **G13-010 — Teardrop / self-supporting horizontal hole** | Build a circular lower portion transitioning to a peaked upper roof profile; orient its axis horizontally in the intended print pose. Preserve the functional envelope of a pin/shaft where needed and compare with a normal round hole. Evaluate roof slopes against existing printing rules. No unconditional support-free claim. |
| **G13-011 — Arched or chamfered rectangular opening** | Compare a flat-roof rectangular opening with a chamfered/arched variant suitable for a representative wall orientation. Keep required pass-through envelope, specify roof geometry and inspect bridge span/support accessibility. Show mating cable, tab or component clearance if applicable. |
| **G13-012 — Finger-access notch / thumb scoop** | Subtract a rounded or shaped relief from an edge of a lid, drawer or panel. Show a representative opening/release interaction, protect nearby structural joints and latch geometry, and avoid an unintended hole into protected storage volume. Expose depth, width and position as ergonomic design inputs. |
| **G13-013 — Recessed button pocket / actuator guide** | Create an accessible finger recess and internal guide for a G04 plunger, with a retaining shoulder or mounting interface where required. Show the swept button envelope, full travel and clearance from the rim. The pocket alone is not an actuator. Cross-reference G04-010. |
| **G13-014 — Stepped locating pocket / rebate / rabbet** | Create a shallow locating shoulder for a lid, insert, faceplate or decorative panel. Demonstrate flush seating, lateral location and remaining extraction direction. Add a separate lock only as a composition. Keep mating reference surfaces planar and avoid reducing them with decorative bevels. |
| **G13-015 — Cable or service pass-through** | Create an open-edge or enclosed passage for a representative cable/connector envelope, with rounded contact edges and appropriate access. Distinguish passage sized for the cable itself from one that must admit the assembled connector. Include a cover or strain-relief interface only as an explicitly separate feature. |
| **G13-016 — Component keep-out / service access cavity** | Demonstrate a reusable cutter built from a component envelope plus its motion/installation/service envelope. Use a battery-shaped block, latch assembly or hinge as the example; show insertion path and tool access. Preserve required wall, attachment and structural zones. This is a modeling workflow pattern, not a generic recommendation to offset all surfaces equally. |

### Feature selection guide

| Intent | Starting patterns |
|---|---|
| Pass a pin/fastener through a wall | G13-001, G13-010 for relevant horizontal orientation |
| Locate a pin without breaking the exterior | G13-002 |
| Hide a fastener head | G13-003 (cylindrical/flat-bottom), G13-004 (conical) |
| Permit adjustment or slide-in capture | G13-005 or G13-006 |
| Retain hardware within a printed part | G13-007/G13-008/G13-009 according to hardware |
| Improve printability of openings | G13-010/G13-011 with actual print orientation assessment |
| Give fingers access to a moving part | G13-012/G13-013 |
| Seat a decorative panel or lid flush | G13-014; add a separate retention mechanism if needed |
| Reserve space for a component and its service path | G13-015/G13-016 |

Do not turn G13 into a full fastener, ergonomics or printability gallery. Those are future G15, G17 and G18. Cross-reference these patterns from those galleries later rather than copying them.

## 9. Composition, dependencies and integrated reference assemblies

The real benefit comes from combining patterns. Build the following three functional demonstrators, using canonical assets or their reproducible interfaces. Use simple fixtures and representative curved/decorated envelopes; do not spend the batch generating production-quality fantasy artwork.

### A02 — Serviceable modular chest closure

If A01 from G01 exists, preserve it and create A02 as a new variant or documented assembly that references its interface. Otherwise create a simple fixture and report the missing A01 dependency. Do not overwrite or redesign existing production models.

Required:

- Four dovetailed wall panels, captive base and independent retaining collar, using the existing canonical interfaces where available.
- A curved/arched lid with a rectangular mating perimeter. The collar remains installed when the lid opens; it must not depend on the lid for wall retention.
- One pinless snap-fit hinge implementation or an existing verified equivalent. A conventional pinned hinge is an optional comparison, not a replacement for the hardware-free target.
- Two closure variants on a common front interface: a simple releasable hook latch and a push-button release latch. Use separate assembly copies or interchangeable fixture parts; do not stack two mutually interfering latches.
- At least one version with concealed/recessed button access, a mechanical stroke stop, and sufficient finger access. Prefer an all-printed bias mechanism for the initial target. A hardware-assisted spring alternative is permitted but must be labeled separately.
- An explicit lid-opening limit, interior card/storage keep-out, rear swing envelope, finger access, and protected decorative zones. Decorative changes must not alter these interfaces.
- Demonstrate assembly, closed/locked state, deliberate release, opening through the intended angle, closing/re-engagement, and intentional disassembly of serviceable components. Check that pressing the lid release does not release the structural collar.

If a material flexure or unverified fit prevents a complete digital/physical proof, record that condition and preserve a simpler mechanically valid closure variant. Do not label the entire assembly production-ready merely because one variant works in a rigid pose.

### A03 — Interchangeable front-panel actuator test fixture

Create a compact frame with a common replaceable actuator module envelope. Include:

- Captive linear plunger and spring-return variant.
- Rocker or pivot lever module using a canonical pivot.
- One perpendicular-motion actuator module driving the same representative output contact.
- Replaceable guide/pocket interface, accessible installation, hard stops and visible output indicator.
- Demonstrate neutral/rest state, full input stroke, output movement, and return where specified. Compare required assembly access and part count. This is not an electronics switch test; the output may be a simple mechanical witness/indicator.

### A04 — Engineering feature test board

Create an organized printable sample or separate coupons for selected G13 features. Include a normal versus teardrop horizontal hole comparison, a counterbore/countersink comparison, a blind pocket, a captured hardware pocket, and a recessed access feature. Use removable reference hardware or labeled geometric proxies as appropriate. Preserve intended print orientation; a single combined board is not useful if it forces mutually inappropriate orientations. Split into coupons where needed. Unresolved fit features stay as digital reference models and must not be exported as calibrated coupons.

### Dependency policy

Examples of dependency mapping (resolve to actual IDs from the registry):

| Composite | Dependencies |
|---|---|
| Indexed hinge | Canonical pivot + G01 detent + optional flexure |
| Button-release latch | G04-001/002 or G04-009 + hook/keeper + G13-013 + defined return element |
| Push-push latch and actuator | One canonical track/follower implementation + separate latch/output fixtures |
| Recessed release | G04-001/002 + G13-013 + finger-access geometry |
| Magnetic closure | G13-009 + actual hardware specification |
| Chest A02 | G01 wall/base/collar interfaces + G02 hinge + G03 latch + G04 actuator + G13 access feature |

The future G05 linear guides, G06 compliant mechanisms, G07 indexing, G11 linkages and G15 hardware integration will formalize several small dependencies introduced here. Implement the minimum working dependencies needed for this batch, tag them for future catalog ownership, and do not mark those future galleries complete. Do not introduce dangling references to non-existent assets.

## 10. Validation and evidence

### 10.1 Digital validation (required for every completed native/composite pattern)

1. **Geometry:** Inspect actual evaluated printable meshes. Check units, dimensions, transforms, topology, watertightness, normals, unintended islands, degenerate faces, unwanted self-intersections, Boolean artifacts, root sections and functional surfaces. Separate intended multiple bodies from accidental islands. Check export contents.
2. **Assembly:** Determine assembly order and available access. Sample translation and rotation paths, not just assembled endpoints. Use available evaluated-mesh intersection/overlap or equivalent checks; document test resolution and method. A collision-free endpoint is not proof of an assemblable mechanism.
3. **Motion:** Demonstrate start, intermediate, end and return paths. Check range limits, clearances, swept volume, alignment, contact transitions and stops. For multi-DOF mechanisms identify independent axes and unconstrained motion. For state-changing mechanisms demonstrate the full cycle, including return and branch selection.
4. **Retention:** Demonstrate what physically prevents unwanted movement. Check hook overlap, keeper support, pivot capture, axial escape, guide retention, stop contact, latch cam-out risks and accessible release. Do not count friction or magnetic attraction as positive geometry-based retention. Do not assert force/load ratings without testing.
5. **Compliance:** Explicitly identify the parts intended to flex and contact requiring deformation. Rigid collision checks cannot certify elastic snap action. Record geometry, plausible bending direction, material/print orientation assumptions and required physical testing. No invented FEA, fatigue life, return force or actuation effort.
6. **Printability:** Inspect actual print pose, layer/load orientation, support/bridge conditions, access for removal, print-in-place fusion risk and warping/alignment risk. If a slicer is available and permitted, inspect representative slices using existing profiles without modifying them. Otherwise record preliminary assessment, not a slicer pass.
7. **Fit:** Trace every functional mating allowance to existing authoritative guidance or an explicit user-approved project input. Distinguish unresolved fit from nominal geometry checks. Never change the policy to make a model pass.

Log each validation result with pattern ID, artifact/pose, method, result, evidence path and limitations. For aliases, link the canonical evidence and validate the new fixture or context if present; do not falsely claim new tests were run on identical existing geometry.

### 10.2 Physical test planning (actual physical testing is not implied)

Create test plans and compact coupons only where the existing fit rules resolve the required inputs. Include intended orientation, applicable material, assembly and observation procedure, and record templates. Avoid inventing acceptance forces, dimensions, temperatures, cycle targets or printer settings as universal defaults.

| Gallery | Physical tests to prepare |
|---|---|
| G02 | Pin insertion/capture, hinge friction/play, opening range, axial escape, stop contact, snap installation/removal, crack/whitening/fatigue observations, print-in-place separation where applicable. |
| G03 | Closing engagement, attempted unintended opening, intended release, repeatable re-engagement, return force/behavior, catch wear, hardware retention, over-center or state-change behavior where applicable. |
| G04 | Input stroke, full output motion, return, button retention, binding/side load, guide wear, accidental-contact resistance, compliant-root condition over repeated use. |
| G13 | Mating component fit, seating depth, hardware insertion/retention, access, bridge/overhang quality, wall integrity and dimensional accuracy where relevant. |
| A02–A04 | Full assembly and service sequence, longer-part alignment, lid sweep, structural collar independence, interchangeability, motion interactions and print-to-print consistency. |

Capture actual measurements only from real tests. A short coupon is not proof of a long hinge, production-size lid or mechanism's fatigue life. Record `physical_test_pending` until tested. If a physical failure is reported later, investigate the local geometry, material, orientation and process using existing guidance; never automatically change the user's tuned tolerances.

## 11. Central catalog and future-agent workflow

Create or extend a central catalog with a compact gallery index, an intent-based selection matrix, canonical pattern references, common aliases, status and links to each gallery's detailed catalog. Include the full scope so future sessions know where new patterns belong; do not create empty `.blend` files just to satisfy the roadmap.

| Group | Gallery IDs and scope |
|---|---|
| Core mechanisms | G01 Joints and connections (existing); G02 Hinges and pivots; G03 Locks, latches and catches; G04 Buttons and actuators; G05 Slides and linear guides; G06 Springs and compliant mechanisms; G07 Ratchets, detents and indexing; G08 Clamps and gripping mechanisms; G09 Threads and screw mechanisms; G10 Gears and transmissions; G11 Linkages and motion conversion; G12 Bearings, axles and articulation. |
| Engineering features | G13 Holes, cutouts and pockets; G14 Structural reinforcement; G15 Fasteners and hardware integration; G16 Mounting and attachment systems; G17 Ergonomics and user interaction; G18 Printability and manufacturing patterns. |
| Assembly patterns | G19 Enclosures and containers; G20 Storage and organization; G21 Adjustability and positioning; G22 Counters and indicators; G23 Dispensing and feeding; G24 Modular product systems. |

Roadmap phases: current batch G02/G03/G04/G13; next G05/G06/G07/G14/G15/G16/G17/G18; later G08/G09/G10/G11/G12; finally comprehensive G19–G24 reference products. The small integrated demonstrators in this batch are not completion of the corresponding future product galleries.

### Intent-first selection workflow

When an agent receives a modeling task, it should:

1. Determine which parts are fixed/moving, which motion or retention is desired, expected use (one-time assembly vs repeated operation), access, geometry envelope, hardware restrictions and available material/printing constraints. Use the target model and existing specifications rather than asking the user to repeat known information.
2. Search catalog by functional intent and synonyms. Select one or more stable canonical IDs and inspect the corresponding master/reference geometry, limitations, fit status and validation evidence.
3. Resolve dependencies and choose the simplest mechanism that meets the requirement. Prefer a verified simple latch over an unnecessarily intricate push-push mechanism. Do not choose purely by name or screenshot.
4. Adapt parametric interfaces and nominal geometry to the target model. Preserve mechanical datums, intended clearances, surrounding structural sections, protected decorative surfaces and interior keep-outs. Do not globally scale a reference with its calibrated gaps intact.
5. Add the motion/assembly/release states and perform appropriate checks. Include mechanical stops, capture, bias and release access when required, rather than assuming they will emerge from mating geometry.
6. Export or prepare test coupons according to existing skill conventions. Report fit/validation status and what remains untested. Use the canonical reference as precedent, not proof that every adaptation will function.

### Example lookup scenarios

- “Add a concealed hinge to this curved chest lid”: G02-005, possibly G02-011, with actual sweep and rear collision checks; compare G02-002 if pinless assembly is mandatory.
- “It needs to click shut and open when I press a button”: G03-008/G03-009 + G04-001/002 or 009 + G13-013; verify positive engagement, full release stroke and return.
- “Put a removable side panel here with no visible screws”: G01 captive slide pattern + G03-012 or snap-lock variant + a deliberate release-access feature; verify extraction path.
- “Hide the screws below the surface”: G13-003 or G13-004 depending on the actual head profile; do not assume the two are interchangeable.
- “Make a hole that is easier to print sideways”: G13-010/011; preserve the required functional envelope and check print orientation.
- “Add a button that stays down until pressed again”: G04-008/G03-010; do not offer as print-proven unless the track and follower have appropriate evidence.

## 12. Update the existing skills — minimal, progressive disclosure

Only update skill files after canonical library assets and links exist. Follow actual meta-skill maintenance conventions subject to the protected tolerance policy. Avoid duplicating all mechanism construction instructions inside the main skills.

### Modeling / Blender skill

Add a short trigger and shared reference link (or update the existing G01 section to refer to the central catalog without losing joint discoverability). Trigger when requests involve splitting/connecting models, hinges/pivots, lids and moving parts, latches/locks, buttons/actuators, holes/pockets, access relief, mounting features, or other mechanical geometry. Instruct agents to:

- Identify functional intent, motion/retention, assembly and release path, serviceability and hardware restrictions.
- Consult central registry, select canonical IDs and inspect actual reusable assets and validation status before creating new geometry.
- Reuse profile/feature sources or builders, adapt nominal geometry while preserving existing fit inputs, protect target interfaces, and validate real assembly/motion/retention paths.
- Document dependencies and deviations; update registry with genuinely reusable new patterns only when that work is requested or project conventions require it. Do not create duplicate canonical assets.

### Printing / FDM skill

Add a short reference workflow to the same canonical library and existing fit guidance. Cover mechanism-specific orientation/load path, compliant feature risks, trapped supports, print-in-place feasibility, hardware integration, print coupon preparation and distinction between digital checks and real print results. Preserve all existing tolerance instructions, profiles and calibration content. Do not add a second fit table or a fallback set of generic clearances.

### Shared reporting contract

```text
Mechanical intent: <requested behavior, constraints and serviceability>
References: <canonical IDs, names, dependency links>
Adaptation: <nominal inputs, preserved datums and protected zones>
Assembly / operation / release: <actual sequence, travel or angle, access>
Retention and remaining DOF: <what blocks unintended movement; what remains free>
Fit policy: <original source/heading, applicable inputs and unresolved items>
Print considerations: <orientation, material assumptions, supports, load/flexure>
Verification: <checks and evidence actually obtained; physical status>
Limitations: <unverified behavior, fit, material or tool limitations>
```

Verify that a fresh agent, with only the skills and workspace, can resolve the central catalog, actual `.blend` file/collection, source, fit reference and relevant validation record. Perform a dry-run lookup for the chest closure and a recessed button. If skill paths are inaccessible, provide proposed minimal patches and describe the blocker; do not claim they were applied.

## 13. Execution plan, checkpoints and acceptance

Work through real artifacts in the following order. Save useful completed work at each checkpoint. Do not merely create scaffold folders for later implementation.

1. **Discovery / baseline:** locate G01 and current skills; confirm fit protection; record current paths and IDs. Set up registry, project structure and gallery fixtures. Establish reusable geometry and validation helpers from existing code.
2. **Vertical slice:** implement G02-001, G03-001, G04-001 and G13-001/003 plus links to existing snap hinge/latch patterns. Save and inspect actual assets. Confirm scale, manifest resolution, model source repeatability, inspection poses and export boundaries before scaling up.
3. **Core closures:** complete hinges, simple positive latches, plunger/lever actuators and relevant G13 guide/access/pocket patterns. Build a first working A02 closure variant and A03 fixture. Make the serviceable chest interfaces explicit.
4. **Remaining required examples:** complete the more advanced mechanisms, including push-push and two-axis references; if a specific example cannot be validated, keep a truthful pending entry and report the precise issue. Finish G13 and A04. Reuse existing canonical implementations rather than force all examples to be separate new assets.
5. **Validation and integration:** run available digital checks, prepare eligible coupons and physical plans, verify all links/dependencies and saved Blender assets. Integrate skills using narrowly scoped edits. Verify protected tolerance bytes and inspect diffs. Do not commit, push, change global settings or delete unrelated existing artifacts without authorization.
6. **Final report:** provide actual durable paths, counts/status by gallery, demonstrator status, skill changes, fit-protection evidence, test status, and decisions/blockers. Leave the intended Blender instance in a useful overview state if supported.

### Acceptance checklist

- [ ] Existing G01 library is preserved and discoverable from the central catalog; stable J IDs and old references still resolve.
- [ ] All 49 planned entries (11 G02 + 12 G03 + 10 G04 + 16 G13) are accounted for; aliases, composites, completed native assets and pending work are clearly distinguished. No duplicate masters merely to inflate counts.
- [ ] Actual native `.blend` gallery files or an equivalent inspectable saved project exist. Each completed native mechanism contains clean reusable solids and relevant assembly/operation views, and each completed feature has reproducible cutter/result geometry.
- [ ] The four gallery catalogs, central registry and roadmap resolve to actual assets. No stale/dangling dependency IDs; planned galleries are not claimed complete.
- [ ] A02, A03 and A04 exist as demonstrators or have precise documented blockers and saved partial progress. A02 shows an independently retained wall assembly and a lid closure that does not release the collar.
- [ ] Geometry, assembly, motion and retention evidence is recorded for applicable completed entries. Complex or compliant mechanisms are not called validated merely because visually posed. No unprinted part is marked physically validated.
- [ ] Export lists exclude helpers and inspection copies. Coupons are only described as fit-ready when actual inputs are resolved. Unit conventions are verified.
- [ ] Skills link to the central catalog and preserve the existing joint workflow. A fresh agent can locate examples without the conversation.
- [ ] Existing tolerance guidance, fit tests, calibration artifacts and slicer profiles are unchanged, with explicit verification evidence. No competing fit guidance has been added.
- [ ] Existing user models and unrelated files are untouched. Any deviations from the suggested structure, identifiers or mechanisms are explained.

### Final report template

```text
Library root and central index:
G01 preservation and legacy links:
Gallery       Planned   Native   Composite   Alias   Pending
G02           11        ...      ...         ...     ...
G03           12        ...      ...         ...     ...
G04           10        ...      ...         ...     ...
G13           16        ...      ...         ...     ...

Saved Blender assets / source / catalog paths:
A02 / A03 / A04 implementation status:
Digital checks and actual evidence paths:
Fit policy location and pre/post protection evidence:
Physical test status and recommended first coupons:
Skill files edited and exact sections / links changed:
Unresolved mechanisms, fit inputs, tooling blockers and decisions:
```

**Definition of done:** a reusable engineering precedent library, not a gallery of superficially plausible shapes. Favor mechanically meaningful geometry, actual assembly paths, reliable discoverability and honest validation over decorative polish. Preserve the user's existing fit policy without exception.
