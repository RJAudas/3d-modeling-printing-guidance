# Organize Blender product projects

Use one working `.blend` per product. Keep assembly views, variants, fit studies and experiments in named scenes. Preserve the existing design when exploring an alternative. Keep backups, recovered files, staging copies and component builds separate from the designated master. Print setups can have their own STLs and 3MFs. A separate product or an explicit request for a separate project can have another master.

This convention applies to product work. Keep the reference galleries, named MASTER collections, study IDs and generated library manifests in their existing layout.

## Keep a scene manifest

Put `SCENES.md` next to the working file. Use one row per saved scene, one Primary row for the usual design, and the exact Blender scene names. Escape table pipes with `\|`. Keep useful preview and export links relative to the project. For new folders, wait for an actual model before listing scenes.

```markdown
# Blender scenes

**Master** `Storage Box.blend`

| Exact scene | Role | What it contains | Why open it | Edit scope and shared data | Exports |
| --- | --- | --- | --- | --- | --- |
| 01 Assembly | Primary | Box with sliding lid | Check the preferred design | Edit the common base here. Recheck 02 | [Box](3mf/box.3mf) |
| 02 Snap lid | Variant | Second lid on the same base | Compare release effort | Edit the independent lid only | [Lid](stl/snap-lid.stl) |
| 03 Section | Study | Section through the slide | Check running clearance | Inspect here. Edit the slide in 01 | — |
| 04 Original lid | Archive | First lid before the fit change | Compare the original seat | Preserve unchanged | — |
```

## Route an edit

1. Read the project instructions and manifest. Identify the requested design, its source scene and affected consumers. If the manifest is missing or stale, inspect the saved scenes and any live changes. File dates, backup suffixes and the current viewport alone are insufficient to pick the master.
2. Check the expected filepath, scene name and target objects immediately before mutation. Select a different scene deliberately when needed. Inspect linked data before editing. Share common parts, copy objects for independent poses and copy the affected datablocks for variant-only geometry. Keep one writer per file.
3. Recheck affected scenes and exports, including unchanged variants that share edited parts. Update the manifest alongside the model when scene names, purposes, edit scope, sharing, preferred design or output mappings change. Confirm it matches the saved file. Report the master and the relevant scene names.

The [Blender assembly skill](https://github.com/RJAudas/codex-skills/tree/master/.agents/skills/coordinate-blender-assemblies) includes a read-only scene checker. The [3D project scaffolder](https://github.com/RJAudas/codex-skills/tree/master/.agents/skills/scaffold-3d-projects) includes a blank manifest for both Personal and Etsy projects.
