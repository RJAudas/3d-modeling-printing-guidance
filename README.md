# Mechanical design for 3D printing

Explore **122 mechanical patterns** for FDM printing. Each study shows how the parts meet, what can move and how to take them apart.

**[Browse 136 illustrated scenes](GALLERY.md)** · **[Choose by function](mechanical-design-library/catalog.md)** · **[Reuse a Blender part](mechanical-design-library/README.md#inspect-and-adapt-a-pattern)**

| Guide a slide | Snap on a lid | Limit rotation to one direction |
|---|---|---|
| [![A carriage captured by dovetail flanks](mechanical-design-library/previews/G05-002.png)](GALLERY.md#g05-002) | [![A pivot above its open snap socket](mechanical-design-library/previews/G02-002.png)](GALLERY.md#g02-002) | [![A pawl lifted over a ratchet tooth](mechanical-design-library/previews/G07-002.png)](GALLERY.md#g07-002) |
| [Captive dovetail](mechanical-design-library/galleries/G05/catalog.md#g05-002) keeps the carriage on the rail. Both ends stay open. | [Pinless hinge](mechanical-design-library/galleries/G02/catalog.md#g02-002) lets the lid pivot after the socket snaps over the pin. | [Ratchet and pawl](mechanical-design-library/galleries/G07/catalog.md#g07-002) blocks reverse motion when the pawl engages. |

## Try a pattern in Blender

1. Open a gallery and choose a numbered scene from the **Scene** menu. The 14 gallery files open independently.
2. In your project, use **File → Append → Collection** and select the named **MASTER**. The study illustrations are scaled for viewing. The master uses millimetres.
3. Check the fit notes before printing. The examples use nominal dimensions. Allowances depend on the target printer, material and orientation. [Validation and physical trials](mechanical-design-library/validation/README.md)

Already have an ID? Run `python mechanical-design-library/scripts/lookup.py G15-002` to find the study and the exact collection to append. You can also search by words such as `"pinless hinge"`. [Lookup examples](mechanical-design-library/README.md#find-a-pattern)

## Slicer guidance

Prefer **Arachne** as the default wall generator for single-color and multicolor FDM prints. Use it for new jobs and fit samples unless the user or a validated project specifies another generator. Check object overrides when reusing a 3MF and inspect the sliced paths around thin walls, lettering and mating surfaces.

Always enable a **prime tower** on every plate that prints more than one filament color, including toolchanger prints. Reserve space for the tower when arranging the plate. After slicing, verify in Preview that the tower has extrusion paths at color changes before saving the print-ready 3MF.

## Applied examples

- [Half-scale snap-lid study](print-studies/half-scale-open-snap/README.md) — compare three lid designs with matched print plates.
- [Glue-in magnet pockets](mechanical-design-library/README.md#glue-in-magnet-pockets) — inspect the glue outlet and try a full-size fit strip.
- [MTG chest template](templates/mtg-chest/README.md) — turn a Blender chest model into a printable deck box.
