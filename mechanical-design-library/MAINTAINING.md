# Maintaining the Blender library

Start in the repository root with Python 3.10 or newer. Browsing the saved projects, finding patterns, regenerating the catalogs and checking links require no geometry packages.

## Refresh the guides

The [registry](pattern-registry.json) is generated from the [joint manifest](../joint-reference/joint-manifest.json) and the gallery manifests under `galleries/`. Edit the corresponding builder for changes to geometry, fit status and installation notes. Edit [the catalog generator](scripts/catalogs.py) for selection routes. The [gallery generator](scripts/phase2_guides.py) updates all 122 study links in [GALLERY.md](../GALLERY.md). It also regenerates the Phase 2 navigation rows and the two marked sections. The other captions are hand-authored.

```powershell
python -B mechanical-design-library/scripts/catalogs.py
python -B mechanical-design-library/scripts/phase2_guides.py
python -B mechanical-design-library/scripts/audit_library.py --quick
```

The quick audit checks links, ID resolution, artifacts, stored checksums and saved validation records. The full audit also rebuilds the Phase 2 solids in memory and checks their mesh hashes. Both forms are read-only by default. Use `--write-reports` with the full audit to refresh the aggregate receipts.

## Rebuild geometry

The tested setup uses Blender 5.2, Python 3.12, NumPy 2.5.0 and manifold3d 3.5.4. Install the geometry packages into a separate Python environment. For Windows x64 with CPython 3.12 and NumPy already installed, the chest template also ships a compatible manifold3d binary. You can set `$env:PYTHONPATH = (Resolve-Path 'templates/mtg-chest/vendor').Path` in a temporary PowerShell session. Preview conversion uses Pillow. Diagnostic slicing uses OrcaSlicer and the existing J12 plate settings.

- **G01** has a [separate build and readback procedure](../joint-reference/README.md#rebuild-and-verify).
- **G02–G04, G13 and A02–A04** use the original generator. A pilot writes its input, manifest and measurements under `.work/pilot`. A full build writes the input under `.work/full` and refreshes that gallery’s manifest and measurements. Use a working copy when comparing revisions.
- **G05–G07 and G14–G18** use [the gallery publisher](scripts/phase2_publish.py). It builds and reopens a temporary file before publishing the project, manifest and measurements together. Build G05 before G16 when the rail changes. The rail-mounted plate reuses G05-003.

From `mechanical-design-library/`, start with a pilot. Supply the Blender executable for your installation.

```powershell
$blender = 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe'
python -B scripts/build.py --group G02 --pilot
& $blender -b --factory-startup -Y --python-exit-code 1 --python-expr "import bpy,runpy; bpy.ops.wm.read_factory_settings(use_empty=True); runpy.run_path('scripts/blender_file.py')['build']('.work/pilot/G02.json','.work/G02-review.blend')"
python -B scripts/phase2_publish.py $blender --group G05 --pilot
```

For the original galleries, omit `--pilot` and use the full payload to build the complete file. For a Phase 2 release, omit `--pilot` from the publisher command and run `python -B scripts/phase2_previews.py $blender --groups G05` for the changed group. The front-page close-ups can be rendered with `& $blender -b --factory-startup -Y --python-exit-code 1 --python scripts/previews.py -- --featured`.

## Check a release

From the library folder, run `python -B scripts/check_portability.py $blender` to reopen the 13 projects in that folder in isolation and refresh their append and readback reports. G01 has its own verification command. The scripts `slice_samples.py <orca-exe> <blender-exe>` and `phase2_slices.py <orca-exe>` refresh the diagnostic slice records. Regenerate the guides, then run `python -B scripts/audit_library.py`. Review any difference from the protected historical baseline before publishing. A new geometry revision needs its own evidence.

The audit uses repository-local records by default. For the original external inputs, set `GUIDE_PROJECT_ROOT` to the separate guide project and `CODEX_SKILLS_DIR` to the installed skills directory. Set `GUIDANCE_RECORDED_REPO` if the recorded guide links refer to a different checkout. The historical integration scripts describe past changes to those documents and are separate from the rebuild.

[Validation index](validation/README.md) · [Roadmap](roadmap.md) · [Original handoffs](../docs/history/)
