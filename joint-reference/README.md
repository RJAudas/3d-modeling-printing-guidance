# FDM joint reference library

Open the [Blender project](blender/joint-reference.blend) to explore the mechanisms, or use the [joint selection catalog](joint-catalog.md) to recommend a connection. The catalog starts with the user's objective and gives the assembly path, load direction, remaining motion, and release requirements for each choice.

![Overview of 21 joint examples and an interlocking panel enclosure](previews/overview.png)

## Inspect or reuse a joint

1. Choose a numbered scene in Blender's scene selector. Each study shows the engaged joint, assembly direction, cutaway, and available variants. Multi-stage mechanisms also have a **Motion** scene with timeline markers. The A01 assembly sequence runs from frame 1 to 181. Its rigid animation shows the operating path. The detail scene includes separate flexed poses for the collar and lid releases.
2. In the target project, use **File → Append**, open the reference file, choose **Collection**, and append the named master, for example **J06 MASTER**. Masters use millimetres with identity transforms and retain the assembled datum. The [manifest](joint-manifest.json) lists each collection, object, variant, insertion axis or rotation, fit source, and verification status. Display studies use scaled, rotated meshes for legibility.
3. Rebuild both sides from the same profile when adapting a joint. Measure the target's available travel, bearing stock and interior envelope. Bind fit inputs to the applicable project guidance. An absent fit input remains unresolved. Export the named master parts.
4. For advice, state the joint ID and the condition that makes it suitable. For a model edit, also record the assembly order, blocked and free directions, applicable fit source, and checks performed. A removable emblem can use J06 when its head can enter normally and the emblem has enough sideways travel. If it must stay attached during transport, address the return slide explicitly.

## A01 · Interlocking panel enclosure

[Inspect the enclosure study](previews/panel-enclosure.png). A01 uses seven printed pieces. The two end walls receive four vertical dovetails on the sides. Feed the floor from the open right side. The last wall's underside-open rebate clears the floor on the way down. The externally releasable collar caps both side rails and clips onto the ends. A pivot and independent front latch connect the lid to the collar.

The interface origin is the centre of the base at Z = 0. In millimetres, corner rails are centred at X = ±43 on the Y = ±27 seams. The walls seat at Z = 2 at the rail stops and the collar seats at the Z = 32 rim. The floor occupies Z = 5–7. The lid pivots about X through (0, 38, 39). A 72 × 48 × 23 mm internal gauge checks intrusion into a **demonstration keep-out**. Size the cavity and access opening for the components that must fit inside and the path needed to remove them.

The alternate front, right side and lid add relief only in named exterior zones. Their mechanical solids come from the same [interface definitions](scripts/examples.py). Both assemblies passed the same staged path checks. The [test plan](tests/joint-test-plan.md) describes which operating forces and service steps still need hands-on checks.

## Rebuild and verify

The delivered Blender file is self-contained. Rebuilding uses Python 3.12, NumPy 2.5.0, manifold3d 3.5.4, and Blender 5.2.3 LTS. The ordinary-Python stage constructs the profiles and measures the CSG solids. Blender's Python stage builds the meshes, native assets, study scenes and motion. The workspace's [pilot results](tests/pilot-results.json) and three sliced plates supply the exact-revision coupons for the rebuild.

From this library directory, choose a new output path. The builder checks for a fresh seed and protects existing files. For example, in PowerShell:

```powershell
$meshStage = Join-Path $env:TEMP 'joint-reference-meshes.json'
$newBlend = Join-Path $env:TEMP 'joint-reference-rebuilt.blend'
python -B scripts/build_joint_library.py $meshStage
& 'C:/Program Files/Blender Foundation/Blender 5.2/blender.exe' --background --factory-startup --python-exit-code 1 --python scripts/blender_scene.py -- $meshStage $newBlend
```

To repeat the saved-file check on the delivered library, run Blender in background with **--factory-startup**, the saved file path, **--python-exit-code 1 --python scripts/verify_blend.py**. [Saved-file receipt](tests/saved-file-results.json)

The [constructive geometry](scripts/geometry.py), [joint and enclosure definitions](scripts/examples.py), [catalog text](scripts/catalog_data.py), and [build driver](scripts/build_joint_library.py) are the editable source. Use the [test plan](tests/joint-test-plan.md) for pilot reproduction, applicability, and evidence limits.

