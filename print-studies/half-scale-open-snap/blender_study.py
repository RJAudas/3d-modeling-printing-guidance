"""Build the inspection scenes from the same physical-millimetre meshes sent to OrcaSlicer."""
import json
import sys
from pathlib import Path
from math import radians
import bpy
import numpy as np
from mathutils import Matrix, Vector

OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(OUT.parents[1]/"joint-reference"/"scripts"))
from blender_scene import base_scene, camera, group, label, mesh, obj, place_group, rect

WORK = OUT/".work"
CODES = ("control", "round", "hybrid")
NAMES = ("Approved open groove", "Four rounded seats", "Open hinge + front catch")
COLORS = ("teal", "bronze")
PARTS = ("Wall", "Lid")
PIVOT = Vector((0, 38.36837, 3.5))
FILE = OUT/"open-snap-comparison.blend"


def read_mesh(path, name, color):
    with np.load(path) as data:
        return mesh(name, {k: data[k].tolist() for k in ("v","f")}, color)


def hinge_pose(angle, feed=0):
    return (Matrix.Translation(PIVOT) @ Matrix.Rotation(radians(-angle), 4, "X")
            @ Matrix.Translation(-PIVOT) @ Matrix.Translation((0, -feed, 0)))


def move(lid, transform, frame):
    lid.rotation_mode = "QUATERNION"
    lid.location, lid.rotation_quaternion, lid.scale = transform.decompose()
    lid.keyframe_insert(data_path="location", frame=frame)
    lid.keyframe_insert(data_path="rotation_quaternion", frame=frame)


def assembly_scene(code, index, meshes):
    scene = bpy.data.scenes.new(f"0{index+1} · {NAMES[index]}")
    base_scene(scene)
    bpy.context.window.scene = scene
    parts = group(f"{index+1} · Print members · millimetres", scene.collection)
    members = []
    for part, geometry in meshes.items():
        item = obj(parts, f"{code} · {part} rim", geometry)
        item["print_member"] = part
        members.append(item)
    view = group(f"{index+1} · View", scene.collection)
    camera(scene, view, 0, 0, 137)
    scene.camera.location = (118, -145, 83)
    scene.camera.rotation_euler = (Vector((0,4,3))-scene.camera.location).to_track_quat("-Z","Y").to_euler()
    scene.frame_end = 65
    if code == "hybrid":
        keys = [(1, "Offer rear seats", hinge_pose(25,9)),
                (22,"Seat both journals",hinge_pose(25)),(44,"Lower front",hinge_pose(7)),
                (60,"Front shoulder engaged",Matrix.Identity(4))]
    else:
        keys = [(1,"Align above wall",Matrix.Translation((0,0,14))),
                (35,"Press evenly",Matrix.Translation((0,0,5))),
                (60,"Fully seated",Matrix.Identity(4))]
    for frame, note, t in keys:
        move(members[1],t,frame)
        scene.timeline_markers.new(note,frame=frame)
    # Bake each frame about the journal axis to preserve the running clearance.
    if code == "hybrid":
        for frame in range(1, 61):
            feed = float(np.interp(frame, [1,22,60], [9,0,0]))
            angle = float(np.interp(frame, [1,22,44,60], [25,25,7,0]))
            move(members[1],hinge_pose(angle,feed),frame)
    scene.frame_set(60)
    scene["assembly_motion"] = "Rigid placement illustration. Wall flex during engagement is evaluated separately."
    return scene


def hinge_sequence():
    scene = bpy.data.scenes.new("04 · How the open hinge seats")
    base_scene(scene)
    scene.view_settings.exposure = .65
    scene.render.resolution_x, scene.render.resolution_y = 1840, 940
    c = group("Hybrid · four actual mesh sections", scene.collection)
    camera(scene,c,0,0,230)
    rect(c,"Ground",-116,-61,232,122,-2,"ink")
    label(c,"ASSEMBLY SECTIONS    /    HALF SCALE",-109,52.5,2.5,"accent")
    label(c,"Feed the rear seats, then close the front",-109,42.5,7.7)
    label(c,"Each section is cut through the model at the illustrated pose.",-109,35.3,3.15,"muted")
    for x,color,word in [(72,"teal","Wall"),(94,"bronze","Lid")]:
        rect(c,word+" swatch",x,35,3,2.4,.1,color)
        label(c,word,x+4,35,2.8)
    headings=("Offer at 25°","Slide onto the pin","Swing the lid down","Engage the front")
    ends=("REAR","REAR","REAR","FRONT")
    notes=("Leave the front raised.","Seat both rear journals.","The pin stays in the seat.","Flat faces resist lifting.")
    for i,x in enumerate((-82.5,-27.5,27.5,82.5)):
        rect(c,"Section field",x-26,-37.5,52,65,-1,"tile")
        label(c,f"{i+1}   /   {ends[i]}",x-23,20.4,2.55,"accent")
        label(c,headings[i],x-23,14.7,3.95)
        for j,part in enumerate(PARTS):
            geom=read_mesh(WORK/f"hinge-step-{i}-{j}.npz",f"Hybrid section {i+1} · {part}",COLORS[j])
            o=obj(c,f"Step {i+1} · {part}",geom)
            o.matrix_world=Matrix.Translation((x-2.0,-19.7,.25)) @ Matrix.Scale(2.18,4)
        label(c,notes[i],x-23,-34,2.8,"paper")
    label(c,"The rear seat wraps 150° around a 4.10 mm journal. End cheeks limit sideways travel.",-109,-46.6,3.5)
    label(c,"The front hook supplies the one-way shoulder. Corner peel and pull-out strength still need a physical test.",-109,-53.8,2.85,"muted")
    return scene


def build():
    if bpy.data.filepath:
        raise RuntimeError("Build from an empty background Blender process.")
    bpy.context.preferences.filepaths.save_version = 0
    board = bpy.context.scene
    board.name = "00 · Compare lid retention"
    for o in list(board.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    base_scene(board)
    board.view_settings.exposure = .65
    boards = group("Study board", board.collection)
    camera(board,boards,0,0,246)
    board.render.resolution_x, board.render.resolution_y = 1968, 1168
    rect(boards,"Ground",-124,-74,248,148,-2,"ink")
    label(boards,"FDM MECHANISM STUDY    /    HALF SCALE",-117,66,2.4,"accent")
    label(boards,"How much of the pin does the lid need?",-117,54.5,7.9)
    label(boards,"Matched wall and lid rims   /   P1S   /   PETG HF   /   0.20 mm layers",-117,47.3,3,"muted")
    for x,color,word in [(77,"teal","Wall"),(97,"bronze","Lid")]:
        rect(boards,word+" swatch",x,47,3,2.4,.1,color)
        label(boards,word,x+4,47,2.8)
    stats=json.loads((OUT/"slice-results.json").read_text())["plates"]
    captions=("Front  /  square retaining shoulder","Front  /  rounded snap lip","Rear  /  open journal seat")
    summaries=("Four broad hooks engage the lid.","All four lips can flex back out.","Two rear journals + one front hook.")
    for i, code in enumerate(CODES):
        meshes = {part:read_mesh(WORK/f"{code}-{j}.npz",f"{code} · {part} geometry",COLORS[j])
                  for j,part in enumerate(PARTS)}
        assembly_scene(code,i,meshes)
        x = (-79,0,79)[i]
        c = group(f"Card {i+1} · {code}",boards)
        rect(c,"Card",x-38,-60,76,101,-1,"tile")
        label(c,NAMES[i],x-35,34,4.6)
        label(c,summaries[i],x-35,29.5,2.55,"muted")
        pose = hinge_pose(25) if code == "hybrid" else Matrix.Translation((0,0,11))
        place_group(c,"Assembly view",meshes,{"Lid":pose},x,15.0,65,28)
        label(c,captions[i],x-35,-3.5,2.6,"accent")
        # All section cuts use identical crop bounds and magnification.
        rect(c,"Section field",x-35,-40.7,70,34.3,-.55,"ink")
        scale=1.68
        for j,part in enumerate(PARTS):
            cut=read_mesh(WORK/f"section-{code}-{j}.npz",f"{code} · real section · {part}",COLORS[j])
            o=obj(c,"Section · "+part,cut)
            o.matrix_world = Matrix.Translation((x-scale,-30.1,.25)) @ Matrix.Scale(scale,4)
        secs=stats[code]["seconds"]
        time_text=f"{secs//3600}:{(secs%3600)//60:02}:{secs%60:02}"
        label(c,time_text,x-35,-50.6,6)
        label(c,f'{stats[code]["grams"]:.2f} g',x+14,-50,3.6,"muted")
        saving=stats["control"]["seconds"]-secs
        line="Approved reference" if not saving else f"{saving//60} min {saving%60:02} s faster"
        label(c,line,x-35,-56.2,2.8,"accent")
    label(boards,"Time estimates include printer startup. Only the approved reference has a confirmed physical fit.",-117,-67,2.8,"muted")
    guide = bpy.data.texts.new("Read me · half-scale snap seats")
    guide.write("The overview uses real planar mesh cuts. Teal is the wall and orange is the lid.\n"
                "Choose 01, 02 or 03 for the editable parts at physical print size. One unit is 1 mm.\n"
                "Frame 60 is seated. Scrub frames 1 to 60 for insertion. In 03, hold the lid 25 degrees up, "
                "slide both rear seats onto the journals, then press the front catch home. Elastic tab bending is omitted from the animation.\n"
                "The ready-to-slice-and-print plates and physical fit checks are alongside this blend.\n")
    sequence = hinge_sequence()
    sequence.render.filepath="//hinge-assembly.png"
    bpy.context.window.scene = board
    for scene in bpy.data.scenes:
        scene.unit_settings.length_unit = "MILLIMETERS"
    for a in bpy.context.screen.areas:
        if a.type == "VIEW_3D":
            sp=a.spaces.active
            sp.overlay.show_overlays=False
            sp.shading.type="SOLID"
            sp.shading.color_type="MATERIAL"
            sp.region_3d.view_perspective="CAMERA"
            sp.region_3d.view_camera_zoom=4
            sp.clip_end=2200
    board.render.filepath="//comparison.png"
    bpy.ops.wm.save_as_mainfile(filepath=str(FILE),compress=True)
    bpy.ops.render.render(write_still=True,scene=board.name)
    bpy.ops.render.render(write_still=True,scene=sequence.name)


if __name__ == "__main__":
    build()

