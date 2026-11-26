# Mechanical design library validation

The [Phase 2 report](phase2.md) covers the eight foundational galleries, their isolated readbacks, diagnostic slices and protected-guidance comparison. The measurements below document Phase 1.

The engineering checks operate on the generated solids. A second pass opens an isolated copy of each saved Blender project and compares the native print meshes against the recorded geometry hashes. All physical trials remain pending.

| Gallery | Sampled motion, retention and mesh data | Isolated readback and print-only append |
|---|---|---|
| G02 · Hinges | [Digital measurements](G02-digital.json) | [Saved file](G02-full-readback.json) |
| G03 · Closures | [Digital measurements](G03-digital.json) | [Saved file](G03-full-readback.json) |
| G04 · Actuators | [Digital measurements](G04-digital.json) | [Saved file](G04-full-readback.json) |
| G13 · Cut features | [Digital measurements](G13-digital.json) | [Saved file](G13-full-readback.json) |
| A02–A04 · Applications | [Digital measurements](A-digital.json) | [Saved file](A-full-readback.json) |

**Geometry and motion.** Each part has a signed volume, triangle count, bounding box, connected-shell count and float32 mesh digest. Saved Blender masters are checked for winding, open or nonmanifold edges, degenerate triangles and nonadjacent triangle crossings. Pairwise intersection volumes are measured at the listed samples. A displaced-retention probe succeeds when the attempted movement enters its blocking solid. Each phase lists intended elastic contact separately. An empty probe list means the report documents the retention mechanism without an independent blocking test. Sampling establishes the tested positions only. Material behaviour and forces require a separate test. [Cross-library audit](library-audit.json)

**Lid closures and actuator panel.** Both front closures were measured through release and swing against the same wall set and an 80 × 50 × 24 mm storage witness above the captive floor. The structural hook zone was compared against its initial shape throughout the motion. The A03 tests check actual contact between each moving driver and the common flag with a small diagnostic displacement, alongside its travel and return. [Application interface measurements](application-interfaces.json)

**Manufacturing.** OrcaSlicer measured the exported 20 mm cube at 20 mm on each axis. Four temporary diagnostic plates used the existing Bambu Lab P1S PETG HF profile from the G01 matched pilot. The recorded wall paths cover a hinge leaf, the two button-latch pieces, an integral button web and the round/teardrop controls. The archive records the input settings hash, mesh repair reports, layer counts and toolpath feature counts. These tests leave manufacturing fit, strength, ease of release and longevity open. [Slice results](slice-witnesses.json) · [Physical trial plan](physical-trials.md)

**Fit and source protection.** SHA-256 baselines cover the original G01 reference, guides, coupons and profiles. The reference revision records the published G01 files updated for the enclosure study. The integration report identifies the catalog links added to the modeling skills and guide index. [Original baseline](protected-baseline.json) · [Reference revision](reference-revision.json) · [Guide edits](guide-integration.json)

**Discovery dry run.** A reviewer started at the installed durable FDM skill with two requests. The request for a screwless enclosure with a curved lid led to A02, G03-008, G02-002, J20 and J21. The protected service button led to G04-010 and G13-013, with G04-002 for optional coil return. The reviewer resolved the Blender files, MASTER names, construction sources, fit dependency and per-gallery evidence. The reviewer also flagged a missing validation index during assembly of the documentation. This page supplies that index and the final audit checks its links.

**Designs requiring particular follow-up.** G02-009 needs the target's approved print-in-place separation inputs and an actual separation trial. G03-010 and G04-008 share the same stepped track and show two prescribed cycles. Actual automatic branch selection under spring force is unresolved. G02-006, G03-006, G03-008 and G04-003 use illustrative deflections. G02-007 requires a preload and slip test. A02 uses A01-scale fixtures and requires a clearance check for the target components and their insertion path. The G13-008 seat uses the selected manufacturer's TC-M3x5.7 dimensions. Polymer displacement and retention require the physical insert. [CNC Kitchen dimension drawing](https://cdn.shopify.com/s/files/1/0654/4821/4767/files/Poster_Dimensions-Guidlines.pdf?v=1751444185)
