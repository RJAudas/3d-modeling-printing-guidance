# Phase 2 validation and physical trials

All 48 entries have a saved local study. Forty own native masters and eight point to a canonical master in another gallery. Each native master was appended into an empty Blender scene. Each local source view was compared with the geometry hash of the master it identifies. Hardware and display meshes are excluded from native master exports. [Illustrated guide](../../GALLERY.md) · [Machine-readable audit](phase2-audit.json)

| Gallery | Native | Canonical studies | Blocked | Digital evidence | What to check on a physical example |
|---|---:|---:|---:|---|---|
| G05 · Slides | 6 | 0 | 0 | [Travel and capture](G05-digital.json) · [Saved file](G05-full-readback.json) | Bind the running allowance. Feel for binding and play along the stroke, check lift-out and verify the end stop. |
| G06 · Springs | 5 | 1 | 0 | [Roots and schematic poses](G06-digital.json) · [Saved file](G06-full-readback.json) | Inspect roots, open turns and layer orientation. Displace by hand and observe recovery, whitening or cracks. |
| G07 · Indexing | 6 | 0 | 0 | [Flank travel and blocking](G07-digital.json) · [Saved file](G07-full-readback.json) | Advance one tooth, test reverse travel with the pawl engaged, and compare a detent with an inserted pin. |
| G14 · Reinforcement | 6 | 0 | 0 | [Plain and reinforced geometry](G14-digital.json) · [Saved file](G14-full-readback.json) | Inspect fusion at ribs, fillets and webs. Use matched controls and a defined load direction for a later comparison. |
| G15 · Hardware | 3 | 3 | 0 | [Seats and hardware paths](G15-digital.json) · [Saved file](G15-full-readback.json) | Measure the actual hardware. Check seating, antirotation, backside access and removal with the intended tool. |
| G16 · Mounts | 4 | 2 | 0 | [Mount installation and release](G16-digital.json) · [Saved file](G16-full-readback.json) | Install and release on a matched fixture. Check gravity dependence, lateral play and any unintended escape. |
| G17 · Grips | 5 | 1 | 0 | [Grip geometry and gauges](G17-digital.json) · [Saved file](G17-full-readback.json) | Inspect texture resolution and test finger access and edge feel with the intended user. |
| G18 · Manufacturing | 5 | 1 | 0 | [Print poses and comparison solids](G18-digital.json) · [Saved file](G18-full-readback.json) | Compare underside quality, bridge sag, membrane removal, the split seam and first-layer edge fit. |

## Slice evidence

Thirteen representative studies were sliced in OrcaSlicer with the existing P1S PETG HF diagnostic profile. All six G18 studies are covered. The temporary plates kept the input project settings and reported zero mesh repairs. At the transverse section 9 mm along the cantilever, the side-printed leaf has four extrusion tracks on the layer at 3 mm. The first deposited material at the center of the bridge slot is at 7.2 mm. The sacrificial web has one center-crossing layer at 5.2 mm, and the cleared control leaves that opening empty. These are toolpath observations. Bridge quality, post-processing, retention, force and fatigue still require physical trials. [Per-object toolpaths and profile hash](phase2-slices.json)

## Fit and source protection

The 74 prior registry records were compared with their pre-build hashes. The preservation check rehashed 66 standalone files including earlier gallery assets, fit guidance and calibration artifacts. It recovered the exact pre-edit byte streams of four guidance files. Three received discovery-only text edits: the installed and maintained durable FDM skill and the general printing guide index. The product-specific skill was checked without an edit. [Pre-build baseline](phase2-protected-before.json) · [Exact guide changes and post-build checks](phase2-protection.json)

The eight gallery files were built in separate background Blender processes. The pilot checks, full-file readbacks and screenshot records are grouped by gallery in this directory. Nominal contact surfaces describe the geometry of an interface. Use the original fit definitions and measurements for running fits, compliant parts or specific hardware. A physical trial is pending for every Phase 2 entry.

