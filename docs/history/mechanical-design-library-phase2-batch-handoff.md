# Blender / FDM Mechanical Design Library — Phase 2: Basic Mechanical Concepts

**Audience:** Codex Desktop with the connected Blender MCP server and access to the existing mechanical design library and modeling/printing skills.

**Scope:** G05 Slides and linear guides; G06 Springs and compliant mechanisms; G07 Ratchets, detents and indexing; G14 Structural reinforcement; G15 Fasteners and hardware integration; G16 Mounting and attachment systems; G17 Ergonomics and user interaction; G18 Printability and manufacturing patterns.

**Execution request:** Create actual, reusable Blender reference geometry, update the existing catalog/registry, validate each simple example, and minimally extend the existing skill references where necessary. This is an implementation task, not a request to write another plan.

## 1. Change of direction from Phase 1 — keep it generic and simple

The earlier joint and Phase 1 galleries established the foundation of a mechanical engineering reference library for FDM printing. The user is happy with that work but wants the next batch to focus on **small, generic, standalone concept examples**, not product-specific demonstrations or elaborate mechanisms.

Think of this as a mechanical vocabulary or standard library: one primitive per example, with a visually obvious function. The gallery should teach a human what a pattern is called and give an agent a proven starting shape to adapt. It is not a collection of complete products.

- Use plain rectangular blocks, plates, rails, rods, disks, brackets and simple fixtures. Do not model themed objects, decorated surfaces, chests, deck boxes or application-specific enclosures.
- One design intent per pattern. Normally use one or two printed pieces; add a third part or standard hardware only when intrinsic to the concept. A ratchet needs a wheel and pawl; it does not need a complete counter assembly.
- Prefer short, obvious motions and exposed interfaces. Avoid unnecessary housings, release systems, automatic resets, compound linkages, nested mechanisms and decorative detail.
- Choose the simplest representative implementation first. Do not create variants just to increase the catalog count. If a concept already exists, reference it rather than rebuilding it.
- No integrated demonstration products, multi-gallery assemblies or elaborate testing rigs in this batch. Those belong in a subsequent systems phase. Do not rewrite prior demonstrations merely because they are more elaborate than this batch.
- Keep examples understandable in seconds: if the motion or purpose cannot be explained by one sentence, simplify the fixture.
- The dimensions are nominal demonstration dimensions, not engineering standards. Do not optimize for production loads, a particular product or a particular printer beyond the existing authoritative guidance.

**Target:** 48 catalog entries (six per gallery), including canonical aliases where appropriate. This is a bounded scope, not a demand for 48 new meshes. Favor correctness over quantity; mark blocked entries honestly rather than fabricating a successful result.

## 2. Non-negotiable — preserve existing tolerance guidance

**DO NOT overwrite, update, extend, normalize, reformat, replace or otherwise modify the user's existing tolerance guidelines, calibration settings, compensation, fit policy or tuned slicer settings.** This prohibition remains in force from the original handoffs.

1. Locate and read the actual authoritative guidance and existing fit helpers before building mating geometry. Use its definitions and conventions as written, including per-side versus total and radial versus diametral clearances.
2. Apply existing values only in the applicable context. Reference the actual source path and section; do not copy the tolerance table into the new galleries or introduce competing numerical defaults. Do not infer that an existing rigid sliding fit is a suitable snap-fit or print-in-place fit.
3. If a relevant fit class, material rule or hardware-specific allowance is missing, record an unresolved fit parameter. Continue with nominal conceptual geometry if helpful; do not invent a fit value, silently use zero clearance, or publish the example as ready to print.
4. Before editing files, record checksums for protected standalone files and exact bytes of protected sections in mixed-purpose files. After editing, verify that protected bytes are unchanged. Use minimal patches outside those sections or add companion references instead. Do not run repository-wide formatting, normalization or skill regeneration over protected material.
5. Preserve existing calibration artifacts, prior fit tests and generator defaults. Any correction to previously calibrated geometry is outside this batch. Report the discrepancy rather than changing it.
6. Nominal feature sizes, travel, spring shape and similar demonstration inputs may be specified independently of fit allowances. They are not new tolerance guidance. Hardware dimensions must come from actual hardware specifications or clearly identified nominal placeholders.

Report the pre/post verification evidence in the completion summary. If it cannot be established that a skill edit is safe, do not make that edit.

## 3. Discover and extend the actual project

- Read `AGENTS.md` or equivalent, existing Blender/modeling and FDM skills, meta-skill conventions, the G01 joint gallery, Phase 1 assets (G02/G03/G04/G13), central registry, roadmap, scripts and tests. The previous handoffs are intent documents, not proof of what was actually implemented.
- Inspect the existing assets and canonical IDs. The most likely overlaps are sliding dovetails and T-slots (G01), detents and spring-loaded latches (G01/G03), actuator guides and flexures (G04), hardware pockets and support-conscious holes (G13). Reuse these where they already satisfy the concept. Do not invent an existing ID.
- Verify the Blender MCP connection and intended Blender instance. Inspect the active scene and unsaved work; do not clear or overwrite unrelated work. Use new gallery files or deliberate working copies, following existing project conventions.
- Prefer the existing deterministic Blender Python (`bpy`) generation workflow, fit adapter, validation helpers and asset naming. Use MCP to inspect and build geometry, or invoke the existing verified local Blender build workflow if MCP does not expose suitable operations. Do not assume a particular MCP tool name.
- Preserve all published IDs, links and previous galleries. No gratuitous restructuring, migration, renaming, or rebuilding of prior work.
- Build a thin pilot (one new example per gallery or a canonical alias when appropriate), verify saved assets and registry lookups, then complete the remaining entries gallery by gallery. Save at each gallery checkpoint.
- If an existing dependency is missing, record it, create independent examples where safe, and avoid dangling links. Do not stop the whole batch because of one unsupported feature.

### Suggested placement — adapt to the established layout

```text
mechanical-design-library/
  catalog.md                    # existing central discovery index
  pattern-registry.json         # existing canonical registry
  roadmap.md
  mechanisms/
    slides/                     # G05
    compliant-mechanisms/       # G06
    indexing/                   # G07
  engineering-features/
    reinforcement/              # G14
    hardware-integration/       # G15
    mounting/                   # G16
    ergonomics/                 # G17
    printability/               # G18
```

Use the same per-gallery organization as previous work: Blender file(s), reproducible builder/source, concise catalog, manifest or registry references, and validation evidence. Do not create parallel catalogs or scripts if the existing library already handles these centrally. No new assembly-pattern directories are required.

## 4. Common example contract

### Geometry and presentation

- Use existing scene units, palette, gallery collection hierarchy, scale and export conventions. For standalone concepts, use neutral fixtures and consistent colors for fixed/moving parts; use a third color for hardware if appropriate. Label patterns by ID and name.
- Master geometry must be inspectable and editable or reproducible from the generator. Keep nominal parameters, mating datums and fit inputs separate. Use the existing fit offset convention; do not globally scale a tuned interface to create clearance.
- Keep examples physically compact and easy to inspect. Show the mechanism exposed instead of covering it with a housing. Make the gallery overview legible without excessive zoom or navigating a complex scene.
- Separate printable solids from cutters, annotations, arrows, axes, optional hardware placeholders, display copies and section meshes. Never export helper geometry as part of a printable solid.
- Preserve mechanically meaningful edges and mating surfaces. Avoid remeshing dimension-critical interfaces unless specifically required by the existing workflow. Validate actual evaluated meshes after modifiers/Booleans.
- Simple reference parts may double as physical test coupons. Do not build a separate test rig or a second copy of an equivalent coupon unless necessary. Export according to existing project practice, and only label an asset print-ready when its required inputs are resolved and digital checks passed.

### Minimal inspection states

Follow existing collection naming rather than forcing a new schema. Supply the following states where relevant, without duplicating geometry unnecessarily:

| State | Required for |
|---|---|
| Canonical/master geometry | Every native example |
| Normal/assembled state | Mating or moving examples |
| Exploded/assembly state | Examples with distinct assembled parts |
| Start/end motion poses | Moving examples; add midpoint only if useful for checking interference |
| Section or exposed view | Hidden pockets, hardware seats, captive guides, other obscured interfaces |
| Before/after comparison | Static engineering features where it clarifies the benefit |
| Print pose | Printable native examples, as a pose or explicit instruction |

No animation or multiple staged renderings are required when static states teach the concept. Use existing pose/animation helpers if helpful, but do not spend effort on cinematic presentations. Deflected flexure shapes are schematic unless supported by actual analysis; rigid collision checks do not prove elastic movement.

### Per-pattern documentation

Keep each entry concise (typically one short paragraph plus existing structured metadata). Provide canonical ID, familiar aliases, functional intent, applicable situations, when not to use it, geometry inputs, allowed and constrained motion, assembly/removal path if applicable, hardware requirements, relevant print orientation and likely failure modes, fit-policy source/status, canonical dependency IDs and validation status. Distinguish positive capture from friction, elastic bias or magnetic retention. Avoid unverified performance claims.

Prefer the existing registry schema. Extend only if essential, retaining backward compatibility. Native implementations own master geometry; aliases reference existing canonical IDs/assets; a small contextual fixture can point to canonical sources but should not copy them into an independent implementation. Preserve status of existing entries.

## 5. G05 — Slides and linear guides

**Purpose:** constrain a part to a chosen translation path. Unlike an assembly-only sliding joint, a guide is intended to move repeatedly. Do not include motors, drive screws, a complete drawer, or elaborate carriage systems.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G05-001 — Rectangular channel slide | Make a shallow U-channel and a rectangular sliding block using nominal profile dimensions and applicable face offsets. Show a short linear stroke. The open top permits lift-out; explicitly label this a noncaptive guide. Inspect side clearance and base contact. |
| G05-002 — Captive dovetail slide | Reuse the canonical sliding dovetail profile from G01. Show a short rail and carriage with repeated movement along the rail. Retain the cross-sectional capture geometry; demonstrate end insertion and axial escape if open-ended. Do not reinterpret an interference-fit assembly dovetail as a running fit. |
| G05-003 — Captive T-track slide | Reuse the T-slot profile if present. Build a short T-head carriage and a corresponding track with an open insertion end. Show normal travel and cross-axis capture; indicate accessible print pose and lip thickness. |
| G05-004 — Round rod and sleeve guide | Build a straight round rod and a short sleeve with an axial bore; use existing cylindrical fit rules. Show translation and explain that rotation around the rod is also allowed. No bearing system or dual-rod stage required. |
| G05-005 — Telescoping square tubes | Make two short nested square sleeves with sufficient overlap for an inspectable stroke. Show extension and retraction; the square cross-section constrains rotation. Open-ended extraction is acceptable and should be documented. Avoid complicated multistage or locking tubes. |
| G05-006 — Simple travel stop | Use a plain rail and carriage with one integral end shoulder; demonstrate the carriage contacting the shoulder at the travel limit. Preserve an insertion path at the other end. Show the stop feature separately from lateral retention. |

**Validation:** inspect real profiles and running allowance source; sample linear travel for unintended collision; verify insertion/removal access, actual stop contact and stated degrees of freedom. Note possible binding from long contact surfaces and layer seams. Do not claim a wear life or carrying capacity.

## 6. G06 — Springs and compliant mechanisms

**Purpose:** illustrate how printed geometry can bend, bias, return or flex. No complete actuator or compliant machine. Unless physical evidence exists, classify return force, allowable deflection, fatigue and life as unverified. A printed spring is not equivalent to a characterized metal spring.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G06-001 — Cantilever leaf spring | Model a rectangular fixed base with one projecting flexible beam and a rounded root transition. Add an arrow for transverse input; use a separate schematic displaced pose, not a second print solid. Explain thickness, free length, root and layer orientation. Reuse an existing canonical flexure if equivalent. |
| G06-002 — Supported leaf spring | Build a curved or straight flexible strip supported at its ends (make the actual support conditions explicit), with a central load location. Show how it deflects compared with a cantilever. If one end is allowed to slide, model that contact; do not silently assume fixed or free ends. |
| G06-003 — Serpentine flexure | Create a simple planar path with two or three U-shaped turns, round transitions and integral mounting pads. Construct a constant-width ribbon profile extruded to thickness. Show the intended stretch/compression direction and the gaps that must remain open. No nested flexures. |
| G06-004 — U-shaped spring clip | Model a short U-shaped body with two flexible arms and smooth bend/root transitions. Show two possible contact points and schematic inward deflection. It is a spring element, not a locking latch; reference G01/G03 for actual snap retention. |
| G06-005 — Spiral planar spring | Build a flat open spiral ribbon with an outer anchor and inner loading pad. Use a smoothly sampled curve/profile with sufficient space between turns and no self-intersection. Show intended in-plane angular deflection only; no wound-up high-energy device, housing or claimed torque. |
| G06-006 — Living-hinge / thin-web flexure | Reference G02 living hinge if already implemented. A minimal standalone representation uses two rigid pads linked by a thin flexible web and gradual transitions. Show nominal flat geometry and schematic bend. Do not label a brittle material or layer orientation durable without tests. |

**Validation:** inspect minimum sections, root transitions, connectivity, actual gaps, and nominal printable geometry. Record material assumptions, layer direction, intended deformation and the absence of validated force/fatigue data. Distinguish visualization from elastic analysis. No FEA required; do not fabricate FEA or physical results. No arbitrary target forces, cyclic-life guarantees or material-specific calibrated dimensions.

## 7. G07 — Ratchets, detents and indexing

**Purpose:** demonstrate one-way movement or discrete repeatable positions. Use small exposed wheels and sliders. No counters, odometers, multi-digit displays, Geneva drives, or compound transmissions in this batch.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G07-001 — Linear ratchet and pawl | Build a short strip of asymmetric teeth and a simple pivoted or compliant pawl with an identifiable contact tip. Show permissive travel direction and blocking flank in the reverse direction. Use a schematic bias or manual engagement unless the actual bias is modeled. Note release is not implied. |
| G07-002 — Rotary ratchet and pawl | Build a small wheel with repeated asymmetric teeth around a central pivot and a single exposed pawl. Use a canonical pivot where available. Show advance over one tooth and reverse blocking with pawl engaged; show the disengaged state if manually releasable. No full drive lever or housing. |
| G07-003 — Linear bump detent | Reuse G01/G03 detent geometry as appropriate. Model a shallow sequence of recesses and a rounded follower/bump on a guided member. Show seating in two positions and movement over a ramp; identify the required compliance or manual lift. This is positional resistance, not necessarily positive locking. |
| G07-004 — Rotary indexing detent | Make a disk with a few equally spaced rounded pockets and a matching simple follower. Show two indexed angles and the transition. Reuse the prior rotary selector/detent pattern if equivalent. Keep the follower exposed; do not invent a spring force. |
| G07-005 — Index pin and hole array | Build a flat plate with a few holes or a disk with a hole array and a removable pin or plunger. Demonstrate withdrawal, repositioning, reinsertion and geometric blocking when engaged. No spring return or automatic actuator required. State whether the pin is captive or removable. |
| G07-006 — Notched positioning rack | Make a short rack with symmetric V or rounded notches and a matching seated locator. Show repeatable discrete positions and deliberate disengagement before repositioning. Contrast with a one-way ratchet and a friction detent; do not imply self-locking in the absence of follower engagement. |

**Validation:** inspect tooth/flank shape, pivot alignment, actual engagement, intended forward/reverse travel, index position spacing and removal path. For compliant pawls, use the G06 caveats. Use only small manual demonstrations; no unsupported torque, retention-force or cycle-life claims.

## 8. G14 — Structural reinforcement

**Purpose:** show how geometry can alter the load path or stiffness of a printed part. For each example, show an unreinforced sample next to a reinforced sample when useful, with the same nominal external span or relevant dimensions. Arrows indicate illustrative loading, not simulation or measured performance.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G14-001 — Straight reinforcing rib | Start with a plain thin plate or wall and add one integral rib along a relevant bending direction. Union the rib cleanly with the base; inspect the root. Show nominal rib thickness, height and direction. Do not prescribe a universal thickness ratio. |
| G14-002 — Triangular gusset | Use a plain L-bracket and add a triangular web between its perpendicular legs. Compare with the unbraced bracket and identify the load direction. Check the web is fused and doesn't obstruct necessary access or mounting faces. |
| G14-003 — Reinforced boss | Build a hollow cylindrical boss on a plate, then add short radial ribs to support it. Keep the bore or hardware seat unchanged; cross-reference G13/G15. Show a section. No screw-specific sizing unless the hardware specification exists. |
| G14-004 — Root fillet | Create a simple perpendicular wall/base junction and add a smooth concave root fillet. Compare sharp and filleted versions; preserve mating faces. Record the intended reduced stress concentration without claiming measured improvement. |
| G14-005 — Edge flange / return lip | Add a perpendicular flange along one edge of a thin plate. Compare flat and flanged cross-sections; identify the bending direction affected and the added envelope. Avoid assuming the lip strengthens every loading direction. |
| G14-006 — Corrugated stiffening profile | Make a small plate with a few repeating shallow ribs or corrugations, generated from a continuous profile. Compare to a flat plate of clearly stated nominal thickness/envelope. Explain directional stiffness and print orientation; no lattice or topology optimization. |

**Validation:** compare actual geometry, verify unions and wall/root sections, preserve functional envelope, identify likely layer-separation locations and support implications. Do not state numerical stiffness or strength gains, equivalent mass, or load ratings unless actually established. Before/after shapes are explanatory, not experiments.

## 9. G15 — Fasteners and hardware integration

**Purpose:** show common ways printed plastic receives simple external hardware. Use actual hardware specifications when available. A colored nominal hardware placeholder is reference-only, not a printable replacement. Do not require buying hardware or change fit guidance. Hardware-assisted examples are clearly labeled as such.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G15-001 — Heat-set insert seat | Reuse the existing G13 insert seat or make a small boss with a bore and seating region based on a specified insert's geometry and existing guidance. Include a section and reference-only insert envelope, installation axis, surrounding wall and tool access. If insert specifications are missing, mark fit unresolved. No invented installation temperatures. |
| G15-002 — Captive hex nut pocket | Reuse G13 nut pocket if present. Demonstrate a hex cavity with one insertion route and a bolt axis. Show the nut prevented from rotating by the flats; identify whether it can fall out along insertion direction. No unnecessary nut-retention clip. |
| G15-003 — Through-bolt and washer seat | Make two small plates with aligned through-bores and a flat seating area for a washer and bolt head/nut. Model nominal hardware envelopes, not decorative threads. Show assembly order and tool access. Identify the external bolt/nut/washer requirements. |
| G15-004 — Magnet recess | Reuse G13 magnet pocket. Make a sample block with a circular or rectangular recess and magnet envelope. Show seating depth and insertion direction; identify actual retention method (existing fit, adhesive, or none in the conceptual sample). A simple recess alone does not positively retain a magnet. Do not glue or install anything in this task. |
| G15-005 — Metal or filament pin seat | Build a short pair of aligned ears or simple boss and a nominal pin envelope, based on available canonical hinge/axle geometry. Show pin insertion and one simple intentional axial retention approach (headed or externally retained, or explicitly removable). Do not assume friction retains an unspecified pin. |
| G15-006 — Bearing seat and shoulder | Create a plain cylindrical pocket for a specified off-the-shelf bearing envelope, with a shoulder contacting the appropriate stationary ring. Show insertion, shoulder and access for removal. Do not model rolling elements or claim retention from a nominal bore alone. |

**Validation:** inspect pocket/seat dimensions against actual hardware reference or mark unresolved; verify assembly direction, surrounding material, tool access, intended antirotation and any claimed capture. Note that printer-specific fit and physical installation remain untested. Include hardware identifiers/spec references if known; no shopping or sourcing workflow is necessary.

## 10. G16 — Mounting and attachment systems

**Purpose:** attach a small generic object or plate to another surface or fixture. Emphasize load direction, installation/removal, and what actually constrains the object. No complete wall organizer, modular product or rated mount.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G16-001 — French cleat | Make two short plates with complementary angled ledges. Show the supported piece lowering onto the wall-side cleat and lifting off again. Identify gravity-dependent retention and the absence of upward/lateral lock unless added. |
| G16-002 — Keyhole hanger | Reuse G13 keyhole slot or G01 keyhole profile as relevant. Make a plate with a wide entry opening and narrow neck plus a headed screw/stud envelope. Show insertion and sliding engagement, then reverse removal. No wall anchors or load claims. |
| G16-003 — Hook-over-edge mount | Make a simple J- or U-shaped hook engaging the top edge of a plain plate or bar. Show hanging and lift-off. Specify the mating edge dimensions as demo inputs and identify unconstrained directions. |
| G16-004 — Rail-mounted slide-on plate | Reuse G01/G05 rail geometry where appropriate; add a simple flat mounting face to the carriage if necessary. Show axial insertion and transverse capture. Keep a simple stop or leave open-ended; explicitly state which. |
| G16-005 — Pegboard hook | Use a small generic perforated test plate and a matching single or double hook with a clear insertion rotation and seating surface. Use stated nominal panel thickness/hole geometry; do not claim compatibility with every commercial pegboard. Show removal without collision. |
| G16-006 — Magnetic attachment plate | Use two small flat plates with a magnet recess and corresponding magnet or ferrous target envelope. Reuse G15 magnet pocket. Show mating faces and orientation/polarity convention if applicable. Attraction is not positive mechanical locking; no force claim or actual hardware required. |

**Validation:** check actual assembly/removal paths, capture directions, seating/contact, surrounding clearances, and any required hardware specification. Treat every mount as an unrated conceptual example, not a load-bearing installation design.

## 11. G17 — Ergonomics and user interaction

**Purpose:** provide reusable shapes that people can grip, press, pull or locate by touch. These are static interface features, not complete moving actuators. Use generic hand-operated feature shapes; no body-specific fitting or human-factors certification.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G17-001 — Ribbed rotary knob | Make a simple cylindrical grip with shallow axial ribs around its exterior, using a repeat or radial array. Preserve a plain central mounting region. Show smooth and ribbed examples if helpful. No shaft, indexer or transmission required. |
| G17-002 — Knurled / textured thumbwheel | Build a small disk with a repeatable coarse grip texture or crossed grooves suitable for a printable concept. Keep edges comfortable and geometry clean. Label whether the pattern is actual diamond knurl geometry or simply grip ribs; avoid dense nonprintable micro-detail. |
| G17-003 — Winged thumb grip | Make a plain central hub with two rounded opposing wings or a lobed outline. Show the contact surfaces and intended turning direction. No actual thread required; G09 will address threaded mechanisms later. |
| G17-004 — Pull tab and finger loop | Make a rounded protruding tab or a short loop on a flat sample. If a loop is chosen, model the opening, root and access; if a tab is chosen, provide a grip lip. One basic implementation is sufficient. Explain pull direction and possible snagging/weak root. |
| G17-005 — Recessed finger grip | Reuse G13 finger notch where equivalent, or subtract a shallow concave access region from a small edge sample. Show clearance for approaching the edge, preserve remaining wall thickness and avoid sharp internal edges. |
| G17-006 — Tactile locator and thumb ramp | Add one rounded raised marker and a sloped finger contact surface to a plain plate. Show intended approach direction and distinguish the static locating feature from an actuator. If two separate samples improve clarity, keep them as simple variants of this entry. |

**Validation:** inspect access, feature dimensions, rounded edges, root/remaining thickness, surface continuity and expected print resolution. Note limitations in grip/access across users. Do not claim universal comfort, accessibility compliance or verified actuation effort.

## 12. G18 — Printability and manufacturing patterns

**Purpose:** demonstrate changes to geometry or part organization that can improve FDM manufacturing. Show before/after samples and intended print orientation. Preserve the existing print and fit rules; these examples explain design choices, not a new set of process settings.

| Proposed ID / concept | Blender construction and minimum demonstration |
|---|---|
| G18-001 — Self-supporting horizontal opening | Reuse G13 teardrop/arched opening as canonical. Compare a circular horizontal bore with a teardrop or chamfered roof that preserves the required functional envelope. Orient both samples for inspection. Do not hardcode a universal overhang angle; use existing guidance if present. |
| G18-002 — Chamfer instead of unsupported ledge | Model a small stepped block with a horizontal underside, then a variant with a sloped underside transitioning between the same relevant endpoints. Show intended print direction and any resulting envelope changes. Do not claim support-free success without appropriate evidence. |
| G18-003 — Short bridge over an open slot | Build two supports joined by a thin horizontal roof over a small open gap. Parameterize span and roof geometry as demo inputs. Show bridge direction, access and unsupported region. No universal maximum bridge length or slicer setting. |
| G18-004 — Sacrificial membrane / breakaway roof | Create a simple stepped or recessed hole with a thin removable bridge membrane where useful for supporting subsequent layers, alongside a membrane-free reference. Specify tool access and intended post-print removal; mark consumable geometry clearly. Use existing process guidance or mark unresolved. Do not silently leave the membrane in the final functional model. |
| G18-005 — Split-part orientation improvement | Use a plain L-shaped or overhanging sample that can be separated into two simpler components. Show unsplit versus split geometry and independent print poses. Reference an existing simple G01 joint for reconnection if required, without redesigning the joint. No complete product. |
| G18-006 — First-layer edge relief / elephant-foot accommodation | Show a plain vertical mating edge and a small relieved/chamfered edge near the intended build plate. Use only existing guidance for any calibrated relief size; otherwise use a clearly schematic feature with unresolved fit. Distinguish geometric relief from slicer compensation and never modify compensation settings. |

**Validation:** preserve the functional interface and inspect actual print poses, unsupported spans, overhangs, support-removal access and any post-processing. If existing authorized slicer workflow is available, inspect representative slices without changing profiles. Otherwise mark as preliminary printability assessment. No invented overhang limits, bridge limits, layer counts, nozzle values or clearance defaults. A CAD model alone is not a verified support-free print.

## 13. Validation — proportionate to a concept gallery

Reuse the existing validation infrastructure rather than building a new engineering framework. Each completed native reference needs evidence appropriate to its purpose; the small examples do not require simulation, exhaustive design optimization, production qualification or complicated fixtures.

| Check | Required evidence |
|---|---|
| Geometry | Evaluated printable solid(s), correct units/dimensions, mesh integrity, expected connected components, no accidental helper geometry in exports. Check relevant minimum sections against existing guidance where defined. |
| Fit | Applicable original fit-policy reference and resolved parameter mapping; otherwise explicitly unresolved. No new fit policies. |
| Assembly | For multipart examples, actual insertion order and accessible path. Sample the rigid assembly path as appropriate, rather than checking only endpoints. |
| Motion | For moving examples, intended DOF, start/end states and sufficient intermediate checks to reveal interference. Note expected contacts and any remaining unconstrained DOF. |
| Retention | State what physically constrains the part; demonstrate geometric blocking when claimed. Friction, gravity, magnetism and spring bias are distinct from positive capture. |
| Compliance | Identify flexible region, intended deflection, material/orientation assumptions and unresolved physical performance. Schematic deformation is not simulation. |
| Printability | Document print pose, likely support/bridge issues, functional surface orientation and post-processing access. Actual slicing only if available without changing existing settings. |
| Physical test | Pending unless there is actual, traceable physical evidence. A digital pass never establishes load rating, fatigue life, retention force or print success. |

For a static feature, assembly/motion/retention can be genuinely not applicable. For a canonical alias, link to the actual canonical asset and evidence; validate only the new context if any. Use the established validation status vocabulary and evidence paths. Do not mark a blocked or unresolved entry complete as print-ready.

Prefer the actual small reference geometry as a test coupon. Where physical testing would be useful, add a brief test instruction: print with existing settings, inspect the relevant feature, assemble or exercise the intended action, and record observations. Do not require physical printing, hardware purchases, exhaustive parameter sweeps, or fabricated results as part of the Codex session.

Suggested observations by gallery:

- G05: insertion, free travel, binding, play, cross-axis capture and stop contact.
- G06: visible root defects, deformation, recovery and cracking; no unapproved force or cycle requirements.
- G07: seating, permitted advance, blocked direction and repeatable indexing; distinguish detents from locks.
- G14: inspect fusion and root geometry; optional simple comparative physical test in the future, not a claimed strength test today.
- G15: hardware seating and access, antirotation, insertion/retention and removal where intended.
- G16: engagement, seating and deliberate removal; no load testing or rated mounting claim.
- G17: grip, access and visible print resolution.
- G18: inspect underside/bridge quality, access for removal, interface preservation and fit after printing.

## 14. Central catalog — make intent-based lookup useful

Extend the existing central registry and catalog. Keep established gallery and pattern IDs stable. Proposed IDs in this brief are provisional until reconciled with the actual registry. If a concept already exists, add a catalog alias or a cross-gallery reference rather than duplicating the canonical geometry or changing its ID. Make aliases searchable by both colloquial wording and established mechanical terminology.

Examples of useful intent mappings (resolve to the actual IDs/assets after discovery):

| Future user request | Relevant gallery / concept |
|---|---|
| Make this part slide back and forth but not pull out sideways | G05 captive dovetail or T-track guide |
| Make this slide stop at the end | G05 travel stop |
| Make these two tubes extend without rotating | G05 telescoping square tubes |
| Make this piece flex and spring back | G06 cantilever or serpentine flexure |
| Make this wheel click into different positions | G07 rotary detent |
| Only let this slider go in one direction | G07 linear ratchet and pawl |
| Make this hold its position until I remove a pin | G07 index pin and hole array |
| Make this bracket less prone to bending | G14 gusset or rib, subject to load and material |
| Make this screw post stronger | G14 reinforced boss; G15 hardware seat if needed |
| Add a brass threaded insert | G15 heat-set insert seat; existing fit and hardware data |
| Make this nut stay in place while I turn the bolt | G15 captive nut pocket |
| Make this hang on a wall screw | G16 keyhole hanger |
| Make this plate slide onto a mounting rail | G16 rail-mounted plate / G05 guide |
| Give this part a grippy edge so I can turn it | G17 ribbed knob or thumbwheel |
| Give me somewhere to grab and pull this part | G17 pull tab or recessed finger grip |
| Make this sideways hole easier to print | G18 self-supporting opening / G13 canonical opening |
| Avoid support material under this ledge | G18 chamfer or alternative print orientation |
| Split this part so each piece prints in a better orientation | G18 split-part orientation plus existing G01 connection |

For future agents, the catalog should lead to one canonical asset and its concise limitations, not a giant prompt containing all examples. Search by desired behavior, inspect the reference, adapt it to the model, apply original fit rules, and validate the adaptation. A validated reference does not automatically validate a resized or repurposed part.

## 15. Skill integration — minimal, generic and progressive disclosure

Inspect existing skills first. If Phase 1 already points to the central registry and provides a sufficient lookup workflow, a catalog update alone may satisfy this requirement. Do not add redundant skill prose for every new gallery.

If a change is necessary, make a small targeted update outside protected tolerance content:

- Modeling skill: extend intent-based discovery to linear guides, flexures, indexing, reinforcement, hardware seats, mounts, tactile features and support-conscious geometry. Instruct agents to inspect the canonical asset and its validation status before adapting it. Prefer the simplest suitable concept over a complex mechanism.
- Printing skill: link to the printability gallery and existing material/orientation/validation workflow. Clarify that demo geometry and unresolved printability concepts are not new printing defaults. Reference the original authoritative tolerance policy without editing or duplicating it.
- Shared guidance: keep standalone basic concepts as the default examples. Add integrated mechanisms only when the requested application actually needs them. Avoid assumptions about a specific product or theme.
- Maintain existing skill conventions, links and discoverability. Do not create a separate competing mechanical skill unless the current skill architecture specifically requires it. Verify the references from the locations where agents actually load the skills.

Do not modify user preferences, calibration, fit-policy text, fit utilities, printer/material profiles or previously validated parts to make the new examples pass. Verify protected files/sections again after all edits and record the results.

## 16. Roadmap boundary

Preserve the established 24-gallery roadmap, but record the user's preference for simple, generic examples in the remaining foundational galleries as well.

| Phase | Scope | Status to record |
|---|---|---|
| Existing foundations | G01 joints; G02 hinges; G03 latches; G04 actuators; G13 cutouts | Discover actual status; do not infer completion from the prior handoffs alone |
| This batch | G05, G06, G07, G14, G15, G16, G17, G18 | Update per gallery and per pattern based on actual completed assets/evidence |
| Next foundational batch | G08 clamps; G09 threads; G10 gears; G11 linkages; G12 bearings and articulation | Planned; basic standalone concept examples only, unless user later changes scope |
| Systems phase | G19 enclosures; G20 storage; G21 positioning; G22 counters; G23 feeding; G24 modular products | Deferred; compose the existing canonical primitives into elaborate systems later |

Do not start building G08–G12 or G19–G24 in this session. Do not count a small concept fixture as completion of a systems gallery. Do not create empty Blender galleries for roadmap placeholders. The expected result if the existing five galleries and this batch are complete is 13 of 24 galleries, not the entire library.

## 17. Execution checkpoints and completion criteria

1. **Discovery:** confirm actual workspace, current gallery IDs, prior canonical assets, skill files, fit source and protected-content baseline. Report any blockers, without assuming prior implementations.
2. **Pilot:** establish the simplest representative concept or alias in each gallery. Verify it opens in Blender, has correct scale and is discoverable via catalog. Keep the visual conventions consistent with earlier galleries.
3. **Build:** complete the remaining simple concepts gallery by gallery. Save real Blender files, scripts/source and relevant views. Reuse assets and record aliases rather than cloning them. No integrated product work.
4. **Validate:** execute the applicable checks and record statuses and evidence. Make sure native master geometry is editable/reproducible, motion examples show correct constraints, static examples show their purpose, and no display-only elements are exported.
5. **Catalog and skill references:** register actual assets and aliases, verify links, update roadmap and patch skill references only if necessary. Verify exact preservation of tolerance and calibration content.
6. **Final audit:** reopen or otherwise verify saved gallery files using the available environment; check registry uniqueness and references, verify representative gallery views and exports, and summarize pending tests. Report any pre-existing issue rather than silently modifying earlier patterns.

Completion criteria:

- Every one of the 48 planned entries is accounted for as a native example, canonical alias, or explicitly blocked/pending entry with reason. Do not conflate the catalog count with the number of new models.
- The eight galleries are navigable, generic and visually understandable. Their native geometry is actual reusable Blender geometry, not only diagrams, labels or screenshots.
- No theme-specific objects, complete products, compound demonstrators, or unrelated advanced mechanisms were introduced.
- Each moving example shows its intended motion/retention; each static feature clearly shows the engineering feature. No claims of physical validation without real evidence.
- Existing assets, IDs, calibrated interfaces and skill conventions are preserved. No dangling references.
- Tolerance guidance, calibration, compensation, fit helpers/defaults and tuned slicer settings remain unchanged; report checksums or exact protected-section comparisons.

### Final report format

Provide a compact table of gallery, new native assets, aliases, blocked entries and validation status. Report actual saved paths, registry/catalog changes, exact skill changes (or why none were needed), protected-content verification, outstanding physical tests and any limitations of the MCP/Blender workflow. Separate digital validation from physical status. Include the next planned gallery batch as a roadmap note only; do not start implementing it.

The objective is a dependable, easy-to-browse library of foundational mechanical building blocks. Complexity will come later, when we deliberately combine those blocks into complete systems.
