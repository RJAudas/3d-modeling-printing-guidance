# Reusable MTG chest

Start with a saved Blender scene containing one closed chest solid. This kit produces an editable Blender chest and an OrcaSlicer project with embedded toolpaths for the Bambu Lab P1S, 0.4 mm nozzle. [Open the finished plain example](example/finished/chest.blend) · [Open its sliced project](example/finished/chest.3mf) · [Read its plate and fit report](example/finished/report.json).

## Convert a chest

1. Save the Blender source. If using MCP, read the endpoint's current filepath, scene, source object name, units, evaluated dimensions and unsaved state together. Save any intended sculpt edits. Use the reference and example in separate processes if both are open. The build uses an isolated background Blender process and the saved file.
2. Start from [the example layout](example/layout.json). Set `scene` and `object` exactly. The mesh must be one connected, outward-facing solid, with Z up, its front toward −Y and its underside at the bottom. Repair a copy when the input fails this check. If decorations extend far to one side or below the chest, specify `datum_mm: [x, y, z]` at the center of the underside in world millimetres. The default uses the XY bounds center and lowest Z. For unitless Blender scenes, set `mm_per_unit` explicitly.
3. Set the rows, columns, spacing, default count and any overrides. Bay `"1,2"` is the second column of the first row. Positive Y goes toward the back, positive X toward the right. Set the actual sleeve width and height, the card count and measured stack depth for your sleeves, and the free space to leave behind the stack. Give the measurement a name. A caliper or ruler measurement of the intended deck replaces the illustrative 72 mm per 100 cards in the example.
4. Set `max_finished_mm` to the allowed X, Y and Z dimensions. Omit that field only if the exterior has no project limit. Run the build into a new output folder. It publishes **chest.blend**, **chest.3mf** and **report.json** together after checking the slice.

From the template directory in PowerShell, reproduce the example with:

```powershell
python chest.py build --input example/plain-input.blend --config example/layout.json --output "$env:TEMP/mtg-chest-example"
```

For another chest, substitute its saved file and layout. Choose a fresh output path for each independent build. Open the finished blend to edit it. Use the **Source** scene in the plain example to see its original blank. The assembly scene has separate shell, cam, card bay, modeled support and reinforcement collections. Toggle the supports or modifier object's eye in the Outliner to inspect them. For source files with additional scenes, the converter retains those scenes alongside the finished assembly.

The tested Windows setup uses Python 3.12 x64 with NumPy, Blender 5.2 and OrcaSlicer. The geometry kernel for this Python version is included under `vendor`. For another Python platform, supply NumPy and manifold3d 3.5.4 in that interpreter. The two application paths default to their standard Windows Program Files locations. Override them with `--blender` and `--orca` or the `BLENDER` and `ORCA` environment variables. The template builds offline with these dependencies installed.

## Layout and fit

The tub and upright V23 holder keep their sleeve cross-section. The holder sits in the front groove. Loaded cards occupy the chamber behind it. The tub, dock seat, arch body and arch lid change length together through the middle. Their ends, rear pivot, thumb catch, groove for the installed holder and paired topper detents translate at the original scale. The minimum middle section protects the detents. Below a 42 mm chamber, the bay retains extra space. The report records the resulting chamber and requested stack depth for every bay. Check the V23 pocket with the actual commander sleeve when departing from the 67 × 92 mm reference.

Spacing in X is between 74 mm tub bodies. Row spacing in Y is between dock footprints. The checker reserves a thumb approach and sweeps each loaded bay around its rear pin with every other bay occupied. A shorter tub needs more tilt to raise its front catch. The 100- and 60-card examples use about 8° and 11.32° respectively before sliding forward 10 mm and lifting out. Remove the shell before releasing a tub. The arch and holder can come out with the tub.

The converter fits the original exterior by uniform enlargement around the underside datum. It checks solid stock around the cavity, joints and roof. A narrow or offset chest may reach the limit even when its initial bounding box looks large enough. A size failure reports the conflict. Change the layout, source alignment, finished size limit or print strategy explicitly if needed. The P1S bed, exclusion zone, height, brim and prime tower can impose another limit on individual pieces.

For a layout-only calculation, use `python chest.py layout --config example/layout.json`. To exercise the fitted geometry and sampled paths without producing a print job, use `python chest.py check --input example/plain-input.blend --config example/layout.json`. A large assembly can pass the geometry check and still exceed the print bed. Run `python example/check_layouts.py` to repeat the two-row and fixed-size handoff checks.

## Boney parts carried forward

[The editable Blender library](assets/Chest%20mechanisms.blend) contains the original matched sets. [The mesh archive](assets/reference-meshes.zip) supplies the same millimetre geometry with per-mesh hashes and assembly poses. [The Orca reference](assets/plate-layout.zip) supplies the printer, filament, object and process settings. The build generates plate coordinates, support volumes and reinforcement for each new assembly.

| System | What this kit uses |
| --- | --- |
| Five-piece shell | Four full-size rounded sliding rails and their matched tapered grooves. Each side slides down between the front and back walls. The lid then engages four one-way hooks with the open-groove ledges. The 50% wall and lid ring pair in the library is the printed, approved starting coupon. |
| Underside lock | CAM05 base core, locked wheel, four backed radial bolts, CAM02 center spacer and the CAM03 screw-fastened dock. The new source supplies the visible base perimeter. An integral shoulder carries the shell at its seated height. A 2.4 mm high pilot with a chamfered lead-in registers the opening, with 0.30 mm nominal clearance per side in the example. Larger layouts lengthen the straight bolt sections and their bearings while retaining the wheel, follower, stroke, nose, socket and backing gap. Use four M3 × 8 countersunk screws as in Boney. Turn clockwise **when viewed from below** to retract the bolts before lifting the shell. |
| Card bays | The 24 mm rear-hook tub spring, matched dock catches, two-piece SNUG02 arch and upright PETG V23 holder. The Boney spring root is about 2.2 mm, and the reference arch lid rim is 1.2 mm. Loaded retention, repeated release and the fit of resized arches need physical testing. |
| Supports and reinforcement | Forked trestles follow the new barrel cavity. PETG supports and modeled PLA contact films under the projecting rail toes are placed with each side wall. Four-loop modifiers follow the lid rim and receivers, cam guides and detent anchor, curved wheel slots and tab, dock hoods and catches, and each relocated tub spring. Wall objects use the three-loop Arachne reference settings. Inspect additional decoration for overhangs and add local supports where required. |

**Physical part count.** The source is one solid blank. A finished chest has five shell pieces, eight cam and dock pieces and four parts per bay. The 1 × 2 example has 21 permanent printed parts, the same count as the full Boney arrangement. The shell has four corner joints and four lid catches. Each bay adds one dock latch, one topper seat, one topper lid and one removable holder. The four cam bolt/socket pairs share one control. Modeled supports, PLA interface films and slicer modifier volumes are excluded from the permanent count.

## Review and print

Open the 3MF as a project in Orca. Load **PETG HF in slot 1 and PLA Matte in slot 2**. Review the plate previews, especially the arch roof contacts, wall hook roots, dovetail toes, bolt backing and the two material layers at the wall support films. The inherited PETG/PLA combination triggers Orca's bed-temperature advisory. Compare the plate temperature with the filament and build plate you will use. Confirm that imported decorative details have enough wall behind them and adequate support in their print orientation.

After editing the finished assembly, save it with the assembly scene active. Keep the generated print-group properties with the objects and position supports and local modifiers with their mating features. Create a new sliced project from those saved meshes:

```powershell
python chest.py reslice --input example/finished/chest.blend --output "$env:TEMP/mtg-chest-reslice"
```

The slice report lists named objects per plate, duration, material mass, filament use, warnings and embedded G-code checksums. The build checks mesh readback and reopens the result with Orca. Mesh and sampled travel checks establish digital fit for the tested poses. Physical spring force, loaded retention, print shrinkage, support removal and life of the new chest remain unmeasured. Start early rim comparisons with the matched approved 50% pair. Use final-size interface samples for the tub spring, cam backing and any changed flexible joint.

For a new decorated shell, review five accessible assembly seams, correct front orientation, retained artwork, wall and roof thickness at ornaments, a clear lift with loaded tubs, and the newly generated toolpaths before printing. Unsupported floating decorations and unusual source undercuts require individual review. [Example validation](example/validation.md)

