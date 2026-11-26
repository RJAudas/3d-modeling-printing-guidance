# Blender / FDM Joint Reference Library — Codex Desktop Handoff

## Mission

Build a reusable, inspectable Blender reference project containing working examples of mechanical joints for FDM-printed parts. Then update the existing 3D modeling and 3D printing agent skills so that future agents can select, adapt, and validate these joints when splitting models, designing enclosures, or adding sliding, locking, removable, or permanent connections.

The primary use case is a highly detailed fantasy-themed deck chest: separately printed front, back, left, and right wall panels; a captive bottom; a curved lid; interchangeable decoration; and mechanically retained assembly without glue, screws, or separate dowels. The library should also be useful for other printed products, not just chests.

The desired outcome is a real reference asset library, not merely a collection of pictures, a written taxonomy, or disconnected illustrative meshes. Each example should demonstrate mating geometry, how it assembles, what it constrains, and how it can be reproduced or modified by another agent.

## 0. Non-negotiable: preserve existing tolerance guidelines

**The user has already tuned the tolerance guidelines. Do not overwrite, revise, normalize, extend, or replace them. Do not add competing tolerance recommendations anywhere in the skills or project documentation.**

- Locate the existing authoritative tolerance guidance before modeling; read it without editing it. It may be embedded in a broader skill rather than in a standalone file.
- Apply those existing rules exactly as written, including their definitions of clearance, offsets, printer/material settings, fit classes, and compensation, where applicable.
- When guidelines are silent about a particular joint or fit, do not invent a new default or imply that an example dimension is a calibrated fit. Leave the relevant parameter unresolved, or mark the example as geometric/conceptual and not print-fit validated. A user-approved explicit project value may be used as such; it must not become a new guideline.
- Do not copy or paraphrase the tolerance policy into this library. Reference the original source and the applicable section by path/heading instead. Do not silently convert per-side clearance into total clearance, or vice versa.
- Do not edit tolerance tests, printer profiles, slicer compensation, existing joint fit tables, or calibration artifacts. Do not run a broad formatter on files containing the guidance.
- If tolerance guidance is in the same file that needs a new joint-library link, use a narrowly scoped patch in an unrelated section. Record a pre/post diff and confirm the tolerance content is byte-for-byte unchanged; if it cannot be safely isolated, use a separate companion reference instead.
- If the tolerance rules cannot be located, continue building nominal geometric references and explicitly report the blocker. Do not substitute generic values from internet sources or prior chat discussions.

The tolerance guidelines remain the source of truth. Joint examples demonstrate **geometry and mechanics**, not a replacement calibration system.

## 1. Session setup and discovery

You are operating in a new Codex Desktop session, with a fresh Blender instance and an MCP server connected to that instance. Use the actual available tools, workspace, and installed skill conventions; do not assume a specific Blender MCP implementation or method name.

1. Discover the Blender MCP capabilities. Confirm that you can inspect the active scene, create or execute geometry, inspect objects, save a `.blend`, and obtain a viewport image if available.
2. Verify the Blender instance is the intended new instance before changing anything. Never reset or modify another open project.
3. Inspect the current workspace and repository instructions (such as `AGENTS.md`), then locate the existing 3D modeling / Blender and 3D printing / FDM skills, their `SKILL.md` files, references, scripts, and tolerance guidance. Prefer discovery of the real skill locations to creating duplicate skills.
4. Record the actual source of tolerance guidance and the skill locations. Inspect existing utility functions for Booleans, scale, mesh validation, export, and test coupons so they can be reused rather than duplicated.
5. Choose a durable, project-appropriate location for the reference library. Use existing conventions if available. Do not place the only copy in a temporary folder or an ephemeral MCP cache.
6. Save a new named Blender project before substantial edits. Work in that project. If a project already exists under the proposed name, do not overwrite it without an explicit revision workflow or user approval.

If MCP supports execution of Blender Python, prefer a versioned, deterministic `bpy` builder for repeatable geometry rather than dozens of unrecorded manual operations. Run the builder through the available MCP execution mechanism or another supported Blender interface. The deliverable must include actual Blender geometry even if generated from scripts. If tool capability prevents this, report exactly which steps were blocked and preserve the executable source and any completed work; do not claim the scene was built.

### Suggested project structure (adapt to existing conventions)

```text
joint-reference/
  README.md                 # Library entry point, usage and fit-policy link
  joint-catalog.md           # Human-readable reference / joint selection guide
  joint-manifest.json        # Stable IDs, metadata, object/asset names
  blender/
    joint-reference.blend    # Main native Blender reference scene
  scripts/
    build_joint_library.py   # Reproducible builder, if supported
    ...                     # Only necessary helpers; reuse existing tooling
  tests/
    joint-test-plan.md       # Digital checks and physical print test protocol
  exports/                  # Optional, approved example test coupons only
  previews/                 # Optional, actual Blender viewport/render images
```

Use relative links where practical; if skills live outside the repository, use the established mechanism for resolving shared reference assets. Do not hardcode a temporary session path. A portable copy or durable link is preferable to duplicating the entire library inside multiple skills.

## 2. Modeling conventions and reference scene

### 2.1 Reference units and construction

- Follow the existing Blender skill's scene units, numeric dimensions, and export conventions. Verify that a known-length test object has the expected physical size in Blender and on export. Do not assume that setting a display unit alone fixes scaling.
- Use nominal dimensions suitable for compact FDM examples, small enough to inspect and later print as coupons. Nominal geometry sizes are distinct from the user's calibrated fit parameters. Use actual dimensions from the existing skills where those are prescribed.
- Each example should have a clearly defined local coordinate frame: **insertion axis**, **retention direction(s)**, and **mating plane**. Use consistent axes where possible; record exceptions such as twist-locks.
- Keep the actual solid geometry separated from arrows, annotations, text labels, section views, and exploded display copies. Never include display helpers in STL/3MF exports.
- Prefer editable profile definitions, helper geometry, or a reproducible builder over arbitrary sculpted mating features. Keep the canonical components in a clean rest coordinate system and use separate display instances/copies for showcase poses.
- Build the female geometry from the intended male profile plus the approved fit treatment, rather than independently eyeballing its dimensions. Apply clearance on the intended contact faces; do not blindly scale a male cutter around its origin as a substitute for controlled offsets.
- Boolean cutters and mesh cleanup should follow existing skills. For Booleans, ensure robust overlaps and avoid coincident/coplanar surfaces; do not accidentally create disconnected fragments or zero-thickness features. Avoid unnecessary voxel remeshing of dimension-critical mating features.
- Include lead-ins, fillets, stops, reliefs, and flexure clearances when mechanically relevant. These are separate design parameters, not new tolerance rules. Do not add a cosmetic bevel that reduces the retention lip or changes the required fit.
- Treat layer orientation and load path as design constraints: hooks, dovetail necks, and hinge barrels must not depend on weak interlayer tension where avoidable. Evaluate actual print orientation and overhangs; do not label a joint support-free without checking it.

### 2.2 Collections and presentation

Create a collection per example, using stable IDs (e.g. `J01_SLIDING_DOVETAIL`). Within each collection include, where applicable:

- `MASTER`: canonical mating solids in local coordinates, with repeatable profile parameters or source construction.
- `ASSEMBLED`: the final engaged state, with mating geometry visually clear.
- `EXPLODED`: the same solids separated along the valid assembly path; include arrows/labels outside printable geometry.
- `SECTION`: a cross-sectional or cutaway display that exposes hidden engagement surfaces. A section copy is not a printable master.
- `TEST_COUPON`: a compact printable subset, only when fit inputs are resolved; otherwise clearly label it as conceptual or leave the export pending.
- `HELPERS`: optional construction profiles, cutters, axes, labels and motion guides. Hide them from default export.

Use distinct, consistent object colors for male parts, female parts, auxiliary retainers, and motion guides. Use the same color for a component in all of its views. Give examples human-readable display names. Arrange the overview scene into a readable grid by family, with enough spacing to inspect individual examples. Prefer enabling one example collection at a time when validating it. Mark useful master collections or objects as Blender assets if the installed Blender/skill workflow supports asset reuse; set up the actual asset-library registration only if needed and supported, without changing unrelated global user preferences.

An overview scene is helpful, but the real deliverable is the reusable master geometry. Do not use the exploded display mesh as a production Boolean cutter.

### 2.3 Metadata for every joint

Store a stable ID and corresponding entry in the manifest/catalog. Include:

- Canonical name, common aliases, joint family, component names and Blender collection/object names.
- Intended uses and anti-use cases; permanent, serviceable, repeated-use, or context-dependent retention.
- Assembly motion, release motion, insertion/access requirements, retained directions, and any remaining free degree of freedom.
- Nominal design parameters, fit-parameter reference, and explicit fit-resolution status.
- Geometry construction procedure, important stress locations, orientation considerations, and support risks.
- Valid and invalid assembly sequences; required surrounding geometry or auxiliary retainers.
- Digital verification results, physical print verification status, and limitations.

For machine-readable metadata, use an explicit status such as `geometry_only`, `digital_validated`, `physical_test_pending`, or `physical_validated`, with separate fit-resolution and print-validation fields. Do not mark a joint physically validated just because Blender displays it correctly. If there are unresolved fits, do not present the examples as production-ready.

## 3. Required joint examples

Build all the examples below. They are deliberately grouped by mechanism; similar-looking joints are not interchangeable if their retention or assembly differs. For each example, build a paired male/female reference (or the applicable multi-part mechanism) on simple representative blocks/panels so that the geometry is obvious. Add the corner-specific versions where requested.

The descriptions below specify mechanical intent and modeling steps, not printer tolerances. Use the existing fit guidance for all clearances and compensation.

### A. Sliding and captive-profile joints

| ID | Joint | Blender construction / mechanical behavior |
|---|---|---|
| J01 | **Sliding dovetail** (straight, untapered) | Sketch a trapezoidal head with a narrower neck, extrude the constant profile along the slide axis, and Boolean a matching open-ended channel in the receiver. Add entry relief and a separate stop variant. Show both inline blocks and a 90-degree wall corner. Captive transverse to the slide; still free to reverse-slide unless independently retained. |
| J02 | **Tapered sliding dovetail / wedge-lock** | Derive from J01. Add a longitudinal taper to the mating profiles using sections at the entry and seated ends; loft or construct the solid with controlled geometry. Both profiles must have compatible taper and insertion direction. Demonstrate the progressive seating action and a defined stop. Do not represent friction alone as guaranteed retention; check for wedging, binding, and release accessibility. |
| J03 | **T-slot / T-rail** | Extrude a narrow stem and wider rectangular head; subtract the matching captive channel from the receiver. Include relief at internal corners and an entry opening. Show why the head prevents normal pull-out and why axial retention is still required. Compare roof/undercut printability with J01. |
| J04 | **Tongue-and-groove** | Extrude a rectangular or simple chamfered tongue and cut its matching groove. Include an edge-to-edge panel example and a captive-bottom groove example. This aligns parts and transfers some loads but does not inherently resist withdrawal normal to the groove opening. Show how another component can make the panel captive. |
| J05 | **Bulb-and-groove / keyhole rail** | Construct a rounded or circular head attached to a narrower stem; sweep/extrude it along the slide axis and cut the complementary enclosed channel with an entry opening. Use a suitable neck transition. Demonstrate end-entry sliding (not forced lateral snapping). Identify circular roof overhangs. A rounded captive rail is distinct from a discrete keyhole mounting slot. |
| J06 | **Discrete keyhole / headed-stud slide lock** | Build a headed stud and a receiver with a larger entry opening connected to a narrower capture slot. Demonstrate normal insertion through the entry, then lateral sliding to capture the head behind the receiver. Include an end stop and discuss reverse-slide retention. This is a compact alternative to a full-height rail and useful for removable decorative panels. |
| J07 | **Snap-lock sliding dovetail** | Combine J01 with an integral compliant tab or latch that engages a pocket at full insertion. Build a release-access variant as well as an example intended for permanent assembly if the existing material/design guidance supports it. Rail carries transverse loads; latch blocks reverse sliding. Show deflection clearance and distinguish the stop from the latch. |

### B. Snap-fit, detent, and twist-lock mechanisms

| ID | Joint | Blender construction / mechanical behavior |
|---|---|---|
| J08 | **Cantilever snap-fit** | Model a compliant beam with root transition, ramped hook, retention face and mating ledge/pocket. Provide a flexure relief cavity and show undeformed and conceptual deflected positions. Create releasable and more permanent variants where feasible; release must be accessible on the releasable one. Avoid pretending that a static pose proves allowable strain. |
| J09 | **Detent** (integral bump/recess) | Add a rounded bump and corresponding recess to sliding parts with a deliberate compliant member or a documented flexible geometry. Show insertion and the seated detent. A rigid bump in a rigid channel may jam; a tactile detent is not automatically a structural lock. |
| J10 | **Bayonet joint / quarter-turn or short-turn lock** | Create cylindrical mating parts with tabs and open axial entry slots transitioning into circumferential retention tracks. Build the path with solid sweep/Boolean geometry and a rotation stop; show insert, rotate, and locked poses. A lock angle is a design parameter, not necessarily exactly 90 degrees. Add a detent only as a documented variant; check reverse-rotation access. |
| J11 | **Annular snap-fit** | Model circular mating parts using revolved profiles or equivalent: bead/ridge, mating groove, ramp and compliant ring/skirt. Use a segmented/relieved ring variant if appropriate. Show the circumferential engagement cross-section. Requires sufficient radial deformation; distinguish from a threaded connection and a rigid press fit. |
| J12 | **Segmented rectangular perimeter snap-fit** | Model a rectangular lid/rim with discrete flexible hooks and matching pockets/ledges. Show individual flexure relief and separate release access where serviceable. Do not call this an annular joint merely because it follows a perimeter; it is a rectangular array of snap-fit elements. Demonstrate why it need not deform the entire rigid lid. |
| J13 | **Pinless snap-fit hinge** | Model a cylindrical pivot and C-shaped socket with retention throat and relief. Include side/end retention so the pivot does not unintentionally walk out axially. Show intended radial or axial assembly as appropriate to the design, then show several opening angles. Check rotation envelope, capture, layer orientation, and assembly strain; it is not automatically fatigue-qualified. |
| J14 | **Releasable hook latch** | Model a front-facing flexure hook and catch with a finger-accessible release feature. Add opening clearance, engagement ledge and a positive closed stop where applicable. Keep the structural support load path independent of a thin latch when possible. Show closed and released states; this is intended for repeated use, unlike a one-time assembly clip. |

### C. Traditional and auxiliary interlocking joints

| ID | Joint | Blender construction / mechanical behavior |
|---|---|---|
| J15 | **Mortise-and-tenon / tab-and-pocket** | Extrude a tab from one part and cut a matching through or blind pocket in the receiver. Demonstrate a right-angle example. A plain straight tab is a locating joint, not a positive lock; show a retained variant only if its added wedge/latch is modeled and documented. |
| J16 | **Finger joint / box joint / comb joint** | Build alternating fingers and matching slots on two right-angle panel edges from a shared pitch definition. Show the actual assembly direction and where another retainer would be required. Do not present simple fingers as inherently glueless locking geometry. |
| J17 | **Jigsaw / puzzle interlock** | Draw complementary lobed planar profiles, extrude through the panel thickness, and demonstrate insertion along the thickness axis. Show transverse retention and the out-of-plane escape direction. Useful for splitting broad decorative panels; requires capture if that remaining motion is unacceptable. |
| J18 | **Half-lap joint** | Remove complementary portions from the mating blocks so they overlap with a flush exterior. Show the alignment/contact area and remaining separation direction. Treat as a locating or load-transfer joint unless an additional locking mechanism is explicitly present. |
| J19 | **Butterfly key / double-dovetail key / bowtie** | Create two mating blocks with complementary flared recesses across the seam and a separate bowtie-shaped key. Show key insertion perpendicular to the exposed seam face. The key prevents selected separation directions but may itself need retention. This intentionally has a separate component and is optional when integral joints are preferred. |
| J20 | **Captive panel / captive bottom** | Model four short wall sections with compatible internal grooves and a separate flat bottom that is captured by the assembly sequence. The bottom should not simply float or depend on glue. Show the insertion route before the final wall is installed, or another valid sequence. Include vertical assembly stops where needed. |
| J21 | **Snap-on retaining collar / locking frame** | Build a rectangular structural rim that covers the tops of the four wall rails and actually prevents reverse sliding. Model discrete snap hooks engaging the assembled walls and a serviceable release variant. Add anti-racking locating geometry where feasible. A cosmetic cover that does not block motion is not a retaining collar. |

### Optional extensions (only after required examples)

- Blind snap-fit decorative attachment (hidden mounting pockets for nameplates/emblems); demonstrate access or explicitly classify as permanent.
- Short/intermittent dovetail tabs vs. a continuous rail; demonstrate assembly and retention tradeoffs, including easier printing and shorter friction length.
- Separate sliding locking key or wedge that captures two panels after they are positioned; useful when full-length sliding access is unavailable.
- Two-stage push-slide panel mounting with a detent (headed studs plus discrete keyholes); useful for interchangeable decorative skins on a permanent chassis.

Do not add redundant examples merely because they have different internet names. Treat variants as variants when the underlying mechanism is the same.

## 4. Build the integrated chest assembly reference

After the individual examples, build a separate `A01_MODULAR_DECK_CHEST` demonstration collection. Use simple mechanical panels with representative shallow decoration/relief, not a full production fairy or kraken sculpture. The purpose is to prove the interface contract and assembly sequence.

### Required components

- Front and back walls; left and right walls; base; retaining collar; curved/arched lid; pinless hinge; releasable front latch.
- A vertical sliding dovetail at each of the four wall corners. Prefer front/back panels carrying one profile polarity and left/right panels carrying the opposite polarity, where that makes simultaneous engagement of both parallel rails possible. Do not assume the last wall can be inserted until demonstrated.
- An actual captive bottom, mechanical seating stops, and a top collar with positive retention against wall reverse-sliding.
- A curved lid with a rectangular mating footprint and a hinge connected to the structural collar or another verified fixed member. The lid should open independently of the wall retention system.
- A removable/releasable collar option if feasible, so a customer can intentionally change panels without destructive force. If permanent assembly is the only validated option, clearly identify that limitation rather than calling the panels user-swappable.
- At least one alternate front panel, one alternate side panel, and one alternate lid shell that share the exact same mating interface. Demonstrate that changing decorative geometry does not change joint positions or the assembly envelope.

### Interface contract

Separate the mechanical interface from the artistic content. Define a stable coordinate datum, wall thickness/structural envelope, mating seam locations, polarity by wall type, slide direction, base capture, top collar attachment, hinge and latch datums, interior card clearance, and protected geometry zones. Set actual chest dimensions from existing project specifications if available; otherwise use clearly labeled demonstration dimensions, not a production card-capacity claim.

Create a canonical interface template (and a reproducible generator if practical). Keep the joint regions and their fit parameters protected when changing decorative relief. Preserve the interior keep-out volume and the functional clearances. A mirrored part must not accidentally reverse a one-way latch or change the required joint polarity. Verify that mirrored/alternative parts preserve the intended connection geometry.

### Assembly demonstration

Document and model the actual sequence. One candidate sequence is:

1. Start with a front and back wall positioned parallel, supported temporarily by a jig or by hand.
2. Slide one side wall into both parallel corner channels from the open end and seat it.
3. Insert the bottom into the grooves that remain accessible through the open side.
4. Slide the final wall into both channels while engaging the bottom geometry. **Verify that this is geometrically possible**: a conventional horizontal closed groove can block vertical insertion around an already seated base. Use an appropriate open-ended capture slot, underside relief, staged base movement, or a different proven sequence as needed.
5. Install the retaining collar to block axial escape of the walls and stabilize the rim.
6. Engage the lid hinge and latch, then demonstrate opening, closing and release without disengaging the collar.
7. For the serviceable variant, demonstrate the reverse sequence using accessible release features without destroying the hooks.

The candidate sequence is not a requirement to preserve if it fails. Revise the design and document the actual feasible path. Show an exploded overview and several intermediate assembly states. Check the final wall, base capture, and collar release specifically; those are the common traps in a four-wall captive system.

Do not make the only structural top retainer part of the lid if the lid must open. Opening the lid must not allow the four walls to slide apart. If a lift-off lid is useful, it can be a separate optional variant with independent wall retention.

## 5. Validation workflow

### Digital geometry verification

Perform and record actual checks on the master solids, not merely visual inspection:

- Confirm physical units, transforms, dimensions and intended axes. Check appropriate scale application before export according to existing skills.
- Check for manifold/watertight printable solids, consistent normals, zero-area/degenerate faces, nonphysical self-intersections, unintended disconnected islands and Boolean debris. Intended separate components remain separate objects.
- Check assembly poses and sample the insertion/rotation path for collisions. A valid final state is not proof of assemblability. Use appropriate evaluated-mesh overlap/intersection checks when tooling permits; distinguish intended contact and intended flexure from forbidden rigid interference.
- For rigid profiles, assess designed clearance/contact at the actual mating faces using the existing fit policy. For compliant joints, clearly document which contacts require elastic deformation. Do not treat a rigid-body intersection test as an elastic simulation.
- Check positive retention in the claimed directions, remaining escape directions, seating stops, release access, and insertion path of the final component. If validation is incomplete, record the missing check.
- Check minimum structural sections, stress risers, roof/undercut overhangs, bridging, layer orientation, and access for support removal, using existing printing guidelines. If a slicer or structural analysis tool is unavailable, state that those assessments are preliminary.
- Verify the assembled chest opens and closes without interference with the walls, collar, decorations or interior keep-out volume. Confirm alternate panels fit the same nominal interface.

### Physical test plan (do not claim to have printed)

For each applicable joint, create or prepare a compact male/female coupon that preserves the joint profile, entry/stop behavior and local structural section. Use only approved tolerance settings. A short coupon may establish local fit but cannot validate full-height rail friction, cumulative variation, or warp; plan a longer representative coupon or full-size check before production.

Where practical, record the intended print orientation and material from the applicable guidelines, not newly invented printer settings. Plan checks for:

- insertion effort, seating, binding, play, and unintended pull-out;
- positive locking, latch/hinge release effort and accessibility;
- cracking, whitening, delamination, permanent set, fatigue and wear in repeated-use clips;
- long-rail alignment and final-wall insertion with real printed parts;
- fit repeatability across representative printed samples and material/orientation changes where relevant.

Record actual measured results only when the user supplies them or a real test is performed. Use `physical_test_pending` otherwise. A failed test should lead to a documented joint-geometry investigation, not an automatic rewrite of the user's tolerance guidelines. Any calibration-policy change is outside this task.

## 6. Joint selection guide for future agents

Include this decision logic in `joint-catalog.md` (or an equivalent reference), not as a new tolerance policy. The agent should first establish the assembly objective, not reflexively add a dovetail to every cut.

| Intent / constraint | Starting reference | Important caveat |
|---|---|---|
| Edge-to-edge panel alignment only | J04 tongue-and-groove; J18 half-lap | Needs additional retention if separation matters. |
| Structural seam with end access | J01 sliding dovetail; J03 T-slot; J05 bulb rail | Requires a valid slide path and axial retention where needed. |
| Tighter seated connection | J02 tapered dovetail | Wedge/friction is sensitive to fit and is not a guaranteed positive lock. |
| Hidden lock with slide assembly | J07 snap-lock dovetail | Need actual flexible travel, stop and release strategy. |
| Small removable decorative panel | J06 keyhole / stud slide; J09 detent | Ensure reverse-slide retention and access; do not rely on decorative protrusions as handles. |
| Press-on enclosure top | J08 or J12 segmented snap-fit | Determine whether one-time assembly or repeated release is intended. |
| Round press-on cap | J11 annular snap-fit | Ring deformation and print orientation matter. |
| Round quick-release component | J10 bayonet | Requires insertion and rotation clearance. |
| Tab-and-pocket positioning | J15 mortise-and-tenon | Plain tab is not a positive lock. |
| Large flat split print | J17 puzzle joint; J01 if feasible | Evaluate out-of-plane separation and assembly access. |
| No full-length wall slide access | J06, J19, or an approved short-key variant | Separate key may conflict with an integral-only requirement. |
| Removable or hinged lid | J13 hinge + J14 latch | Verify rotation, retention and repeated-use durability. |
| Four-wall chest or modular enclosure | A01, J20 and J21 | Verify closed-loop assembly sequence, final wall and independent rim retention. |

Also include an explicit warning: **a friction fit, a locating joint, and a positive mechanical lock are different mechanisms.** A joint can be captive in one direction while free in another. Specify which load or motion must be resisted before selecting a mechanism.

## 7. Update the existing agent skills (after the reference exists)

Do not create replacement skills from scratch. Inspect and update the installed/project skills in their established format and locations. Make the smallest change needed to provide reliable discoverability and workflow guidance. Preserve unrelated content, front matter, instructions, and all existing tolerance/calibration guidance exactly.

### Modeling / Blender skill update

Add a short section or companion reference describing when to consult the new library:

- Requests to split models into separately printable parts; connect walls; add slide-in, captive, snap-on, removable, or locking components; or create modular decorative panels.
- Inspect the reference catalog/manifest, select a stable joint ID and load the corresponding master asset or rebuild it from the versioned source. Inspect the existing scene and target dimensions before adapting it.
- Define assembly axis, insertion/release path, load/retention directions, final positioning, and surrounding access before cutting geometry.
- Adapt the reference to the target model, protect functional/visible surfaces, and maintain approved fit parameters. Do not blindly transplant a fixed-size mesh or globally scale a calibrated joint and its clearances together.
- Build male/female geometry from a consistent shared interface; check wall thickness and interior keep-outs. Validate the actual assembly sequence and retain a reversible/non-destructive source when feasible.
- Reference the authoritative tolerance guidance without changing it. Where joint-specific fit is not covered, explicitly surface the unresolved parameter instead of inventing a new guideline.

### Printing / FDM skill update

Add a short section or companion reference covering:

- Selecting the joint and intended fit class from the library and existing fit policy, then evaluating orientation, load direction, supports, warp, flexure and retention.
- Separately printable pieces, coupon-first verification, and long-rail/full assembly checks where necessary.
- Exporting clean printable components separately, preserving the project unit convention, and excluding reference arrows, cutters, and display copies.
- Distinguishing digital checks from actual print/test outcomes, and requiring user verification before describing a new joint as production-proven.
- Linking to the existing tolerance policy as the unchanged source of truth. Do not add tolerance tables or generic clearance defaults.

### Skill integration and discoverability

Use progressive disclosure: add a compact workflow trigger and link in the main skill, while putting the detailed taxonomy and geometry instructions in a shared reference. Do not bloat the main skill with every example. Verify that the path resolves from the actual skill location and that a fresh agent can discover the `.blend`, the catalog, and the stable IDs without this conversation.

If a skill-maintenance or meta-skill already exists, follow it, subject to the non-negotiable tolerance-preservation rule. Do not run a broad regeneration that would rewrite the tuned guidelines. If both skills link to the same library, maintain one canonical reference rather than divergent copies. If skill files cannot be edited through the available workspace, provide proposed minimal patches and identify the exact blocker.

### Suggested future-agent response contract

When an agent modifies a model to add a joint, it should record:

```text
Joint reference: <ID and canonical name>
Connection: <parts being joined>
Assembly / release: <directions, order, access>
Retention: <constrained directions, remaining motion, stop or lock>
Fit policy: <existing authoritative reference and applicable fit class>
Print considerations: <orientation, load, overhang, flexure risks>
Verification: <checks actually performed; coupon/physical status>
```

This contract documents design intent; it does not require the user to restate known fit settings for every modeling task.

## 8. Execution order and acceptance criteria

Work in this order; do not spend the session producing only planning prose:

1. Discover tools, workspace and existing skills; preserve baseline tolerance content.
2. Establish project structure, scene conventions, shared geometry helpers and metadata schema.
3. Build and digitally inspect J01, J04, J07, J08 and J12 first to establish reusable profiles and retention workflows.
4. Complete the remaining required joint examples and their catalog entries; build the integrated chest example and demonstrate a feasible assembly path.
5. Save the actual Blender project, reproducible source if supported, manifest, catalog and test plan. Verify the saved file and object/collection names, ideally by reopening in a safe context or inspecting the saved file without overwriting another scene.
6. Add minimal links/workflows to the existing skills and verify the tolerance guidance is unchanged. Inspect the final diffs and link resolution. Avoid commits, pushes, global preference changes or deletion of existing assets unless explicitly authorized.
7. Report the actual artifacts, joint coverage, validation results, unresolved geometry/fit issues, and skill changes. Leave the Blender scene in a useful overview state if supported.

Acceptance checklist:

- [ ] A real `.blend` file exists in a durable location, containing the required joint masters and display/inspection states for completed examples.
- [ ] All 21 joint IDs are accounted for in the catalog and manifest; incomplete or blocked examples are explicitly identified, not silently omitted.
- [ ] Reference geometry and fit-policy handling are reproducible and inspectable.
- [ ] Assembly directions and remaining degrees of freedom are documented for each mechanism.
- [ ] A modular chest reference exists with verified or explicitly unresolved last-wall, base, collar and lid assembly paths.
- [ ] Alternate decorative parts share the same mechanical interfaces in the chest example.
- [ ] The digital checks and physical test status are recorded honestly; no unprinted example is marked physically validated.
- [ ] Existing Blender/modeling and printing skills link to the actual reference library or have documented minimal proposed patches if inaccessible.
- [ ] Existing tolerance guidance, calibration artifacts and slicer profiles are unchanged, with diff/verification evidence.
- [ ] No unrelated files were modified, and the project does not depend on a temporary session path.

### Final report format

Provide the user with actual workspace paths for the saved Blender project, catalog, manifest and source. Summarize completed vs. pending joints and the integrated chest's assembly verification. Identify the skills changed and precisely where links were added. Explicitly report whether the existing tolerance guidance was located and verified unchanged, and distinguish that from whether individual joint fits were resolved. Include any blockers (MCP capabilities, missing fit-policy information, unverified compliant mechanics, physical tests not performed) and decisions that were made without explicit user direction.

The goal is a reference library that future agents can **reuse as engineering precedent**, not a set of superficially plausible shapes. Prioritize correct mechanical engagement, reproducible geometry, and transparent validation over presentation polish.
