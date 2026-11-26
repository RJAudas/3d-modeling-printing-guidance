# Open snap seats for a lid at 50% print size

**Print the open rear hinge with the front catch first.** Two short seats on the back of the lid each wrap 150° around a wall journal, leaving 210° open. You can guide the lid on at an angle, swing it closed, and engage one flat shoulder at the front. This pair saves **21 minutes (21.0%)** against the physically approved four-hook rim. Its remaining question is how well the two front corners resist peeling with the side hooks removed. [Editable Blender study](open-snap-comparison.blend) · [Hybrid print plate](03-open-hinge-and-front-lock.3mf)

![Three matched rim pairs with actual joint sections, times and filament use](comparison.png)

## Matched OrcaSlicer plates

| Wall and lid pair | Estimated plate time | Saved vs. approved | PETG HF | Retention |
| --- | ---: | ---: | ---: | --- |
| [Approved open groove, r003](01-approved-open-groove.3mf) | 1 h 40 min 11 s | Baseline | 25.96 g | Four flat shoulders. Printed and approved at this scale. |
| [Four rounded seats](02-four-open-beads.3mf) | 1 h 13 min 04 s | 27 min 07 s · 27.1% | 23.24 g | Four compliant detents. The beads can ride back over the lips. |
| [Open rear hinge and front catch](03-open-hinge-and-front-lock.3mf) | 1 h 19 min 11 s | 21 min 00 s · 21.0% | 24.60 g | Two rear bearings and the approved front hook. Corner retention awaits a print. |

Each plate contains one wall perimeter and one lid perimeter, with the catches at their actual half-scale spacing. Open the desired 3MF at its saved scale. The wall stands upright and the lid prints seam-down. All three use the same Bambu Lab P1S profile, 0.4 mm nozzle, PETG HF, 0.20 mm layers, four perimeter loops and supports disabled. The estimates include printer startup. The shared profile carries the control's 70 °C bed-temperature advisory. [Slice settings, times and file hashes](slice-results.json)

The comparison uses the latest physically approved **rim pair**. The subsequent five-piece assembly uses the same four-hook lock and has an archived estimate of 10 h 10 min with its shaped lid, four walls and supports. The 21-minute saving was measured on rim slices. The complete assembly would need its own hinge integration and slice to estimate that saving. The rear journals extend 3 mm behind the approved wall rim, so check rear clearance and room to tilt the complete lid before transferring them. Approved rim trial (`boney-chest/assembly/trials/four-side-lock-demo-half-r003/README.md` in the external guide project) · Five-piece assembly record (`boney-chest/assembly/trials/five-piece-open-lock-half-r001/README.md` in the external guide project)

## How the partial seat works

![Four sections showing angled entry, rear seating, rotation and the front shoulder](hinge-assembly.png)

The wall carries the 4.10 mm round journals. The lid carries the concave seats, with 0.22 mm nominal radial clearance and 0.24 mm axial clearance at each cheek. Each rear journal is 12 mm long. Hold the front of the lid about 25° above the rim, feed the rear seats over both journals, then rotate down and press directly above the front hook. The cheeks limit sideways travel. The front shoulder blocks the opening rotation that would let the seats withdraw. This adapts the open bearing shown in the pinless snap-fit hinge reference. [G02-002 in the hinge catalog](../../mechanical-design-library/galleries/G02/catalog.md#g02-002)

The four-bead trial tests the rounded lip alone. Press its lid straight down. Each bead is on a 1.40 mm shank. The lip reaches about 0.75 mm inward past the bead’s widest point. Pulling at one edge can flex that shank and roll the lip back over the bead. That geometry suits a removable lid better than a permanent closure. The hybrid spends an extra 6 min 07 s of print time to retain the flat front shoulder.

Open scenes **01–03** in Blender to inspect the actual editable pairs. Frame **60** is fully seated. Scrub from frame **1** to see installation. The animation shows rigid placement. Scene **04** shows the rear and front cuts from the assembly illustration.

## Checks and physical trial

- **Geometry.** Each of the six print members is one closed solid. All three seated pairs have zero interference. The hybrid rear seats clear the sampled 9 mm angled feed. The modeled closing path clears with 1.92 mm of prescribed front-hook deflection and allows recovery when seated. Both cheeks block a 0.60 mm axial shift at the 25° pose. The four rounded beads have a clear insertion and withdrawal path with 1.00 mm of prescribed inward deflection. These displacements check geometry. Force, spring recovery and fatigue need a physical test. [Motion results](motion-results.json)
- **Toolpaths.** Cross-sections through the sliced paths show 0.748 mm of retaining overlap at the rounded seats and rear journals, and 1.69 mm at the flat shoulders. The rounded shanks and the front hook have three extrusion tracks at the sampled heights. The rear journal pedestals have five. OrcaSlicer reported zero mesh repairs. Each new layer island above 0.01 mm² overlaps the layer below in the sampled 0.20 mm sections. [Toolpath measurements](toolpath-results.json)
- **Physical fit.** Only the approved reference has a confirmed print. On the hybrid, first check that both rear seats engage without spreading the walls. Close the front and feel for full engagement. Check seam play, then pull up at each front corner, each side and the rear in turn without pressing the hook. Compare with the approved rim under the same hand load. Look for corner lift, release, whitening and permanent bend at the hook root or rear seats. On the rounded pair, try both straight pull and corner peel, then reseat it several times to check whether the fit loosens. Neither candidate has a measured pull-out force.

### Rebuilding with the reference trials

The editable Blend and sliced plates are standalone. The build scripts reuse the original trial geometry and Orca template. Set `OPEN_SNAP_QA_DIR` to the directory containing the r002 and r003 reference trials. With NumPy, manifold3d, Blender and OrcaSlicer available, run `build_study.py`, `slice_trials.py`, `verify_motion.py` and `verify_toolpaths.py` with Python, then run Blender in background mode with `--factory-startup --python blender_study.py`. The intermediate meshes are recreated in `.work`. [Geometry](build_study.py) · [Slicer and mesh readback](slice_trials.py) · [Motion and sections](verify_motion.py) · [G-code section checks](verify_toolpaths.py) · [Blender scenes](blender_study.py)

