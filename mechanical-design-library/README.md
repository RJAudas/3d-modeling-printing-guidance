# Mechanical design reference library for 3D printing

Start with the [intent catalog](catalog.md) to choose a mechanism, or open the [assembly project](phase1-assemblies.blend) to inspect a complete application. The [registry](pattern-registry.json) maps every ID to its file, collection, dependencies and evidence. The original [joint reference project](../joint-reference/README.md) supplies J01–J21 and A01.

The [illustrated scene gallery](../GALLERY.md) shows every gallery overview and numbered study. Phase 2 adds eight standalone galleries with six concepts each. A source ID on a study identifies the canonical collection to append. All local illustrations open with their gallery file.

| File | What to inspect |
|---|---|
| [G02 · Hinges and pivots](G02-hinges-and-pivots.blend) | Eleven hinges, from a removable headed pin to a two-pivot link and a stopped hinge. |
| [G03 · Locks, latches and catches](G03-locks-latches-and-catches.blend) | Twelve closures. Compare a blocking shoulder, tactile detent, magnetic strike and stepped push-push track. |
| [G04 · Buttons and actuators](G04-buttons-and-actuators.blend) | Ten controls with distinct user inputs, outputs, guide geometry and return strategies. |
| [G05 · Slides and linear guides](G05-slides-and-linear-guides.blend) | Compare lift-out and captive guides, a round or square sliding interface, and a positive travel stop. |
| [G06 · Springs and compliant mechanisms](G06-springs-and-compliant-mechanisms.blend) | Inspect flexible roots, support conditions, clear turns and schematic deflection. |
| [G07 · Ratchets, detents and indexing](G07-ratchets-detents-and-indexing.blend) | Compare a blocking tooth, a rounded detent and a manually withdrawn locating pin. |
| [G13 · Holes, cutouts and pockets](G13-holes-cutouts-and-pockets.blend) | Sixteen features with stock, cutters, sample solids and mating examples. |
| [G14 · Structural reinforcement](G14-structural-reinforcement.blend) | Compare rib, gusset, boss, fillet, flange and corrugation with their plain samples. |
| [G15 · Fasteners and hardware integration](G15-fasteners-and-hardware-integration.blend) | Inspect seats and installation access for inserts, nuts, bolts, magnets, pins and bearings. |
| [G16 · Mounting and attachment systems](G16-mounting-and-attachment-systems.blend) | Follow entry and removal paths for six unrated mounting examples. |
| [G17 · Ergonomics and user interaction](G17-ergonomics-and-user-interaction.blend) | Inspect grip ribs, a textured rim, wings, finger access and tactile features. |
| [G18 · Printability and manufacturing patterns](G18-printability-and-manufacturing-patterns.blend) | Compare actual bridge, membrane, slope, split and first-layer geometries. |
| [Phase 1 assemblies](phase1-assemblies.blend) | A02 interchangeable lid closures, A03 interchangeable actuator cartridges, A04 eight separate feature trials. |

## Inspect and adapt a pattern

1. Open the file and select the numbered study in Blender's Scene menu. The overview and study cards use scaled display copies. Phase 2 presents installation, travel, sections and controls directly on the cards. Phase 1 also offers Sequence scenes for moving examples.
2. Use **File → Append → Collection** and select, for example, **G03-008 MASTER**. These collections contain the printable part geometry at native size. One coordinate unit represents one millimetre. Hardware, gauges, construction tools and illustrations live outside the MASTER.
3. For alternate configurations, inspect the numbered **VAR** collection. Filter its objects on the Boolean custom property `export_solid` before making a print export. The A03 variants use the same receiver and output witness. A screw, magnet and coil shown as a proxy need a corresponding physical component.
4. Locate the construction source through the registry. Preserve both sides of the mating datum, the lead-in, backing material and removal path when adapting the design. Evaluate the assembly sequence on the actual target, including the finger, tool, component and storage envelopes.
5. Bind the target printer, material and fit class through the maintained fit policy (`skill_packages/design-durable-fdm-parts/SKILL.md#guide-entry-seat-progressively-and-retain-deliberately` in the external guide project). The nominal bearing and seating surfaces in these studies illustrate contact. An unresolved manufacturing allowance leaves the design digital-only for that fit.

## Read the evidence

The validation folder contains per-pattern sampled assembly and motion checks, displaced-retainer probes, mesh measurements, isolated Blender readback and print-only append results. Each study's manifest lists its export members. Coordinates and displacements are in millimetres, angular inputs in degrees and overlap volumes in cubic millimetres. Compliant intersections record where elastic motion is required. Physical force, wear and fatigue require trials.

[Evidence summary](validation/README.md) · [Trial procedures](validation/physical-trials.md) · [Known coverage and roadmap](roadmap.md) · [Rendered assembly overview](previews/A.png)

For Phase 2, the [validation report](validation/phase2.md) links gallery checks, diagnostic slices and outstanding physical trials. An unresolved allowance means that the model illustrates nominal datums. Select a running, hardware or compliant fit using the original policy and relevant measurements before adapting the interface.

## Rebuild

The library audit checks the files in this checkout. To also verify the original external guidance and protected inputs, set `GUIDE_PROJECT_ROOT` to the separate guide project and `CODEX_SKILLS_DIR` to the installed skills directory. Use `GUIDANCE_RECORDED_REPO` if the archived guide edits link to a different checkout location.

The geometry stage uses Python 3.12, NumPy, manifold3d and the neighboring G01 construction modules. From this library directory run `python -B scripts/build.py` with those dependencies available. This writes intermediate mesh payloads in `.work/full`, the gallery manifests and digital measurements. Use `--group G02` or another registry group for a single rebuild.

Start Blender 5.2 with an empty scene and call `scripts/blender_file.py` with the payload and a fresh output path. For a background rebuild, the following command creates an empty scene before invoking the same builder. Replace the executable path and output filename as appropriate.

```powershell
& 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe' -b --factory-startup --python-exit-code 1 --python-expr "import bpy,runpy; bpy.ops.wm.read_factory_settings(use_empty=True); runpy.run_path('scripts/blender_file.py')['build']('.work/full/G02.json','G02-review.blend')"
```

Run `python -B scripts/catalogs.py` after building all galleries. Run `scripts/check_portability.py` with the Blender executable to check each published file from an isolated directory. `scripts/slice_samples.py` takes the OrcaSlicer and Blender executable paths and generates the diagnostic slice and scale evidence. Each saved project opens independently of the generators and the other galleries.

For Phase 2, run `scripts/phase2_publish.py <blender-exe>` with the same Python environment. Use `--pilot` for the one-entry checkpoints, then run the full build in gallery order so the G16 rail study can resolve the G05 source. Run `phase2_previews.py <blender-exe>` for the WebP images and `phase2_slices.py <orca-exe>` for diagnostic toolpaths. Finish with `catalogs.py`, `phase2_guides.py` and `audit_library.py` from the scripts directory.
