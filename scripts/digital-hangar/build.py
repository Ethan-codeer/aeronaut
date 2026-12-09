"""Run with Blender in background mode to build the master, GLBs and studio views."""
import argparse
import importlib.util
import json
import os
import pathlib
import sys
import time
from mathutils import Vector

import bpy

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from geometry import Aircraft
from paint_uv import apply_paint_uv, write_template


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.context.scene.unit_settings.system = "METRIC"


def studio_rig(spec, size):
    scene = bpy.context.scene
    max_extent = max(spec["span"], spec["length"])
    ground = spec["fin"][-1][0] - spec["height"]
    center = Vector((0, 0, ground + spec["height"] * .5))
    scene.world = bpy.data.worlds.new("Hangar ambient")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes.get("Background").inputs[0].default_value = (.30,.38,.51,1)
    scene.world.node_tree.nodes.get("Background").inputs[1].default_value = .38
    bpy.ops.mesh.primitive_plane_add(size=max_extent*120, location=(0,0,ground-.04))
    floor = bpy.context.object
    floor.name = "Studio cyclorama"
    surface = bpy.data.materials.new("Blue-grey studio floor")
    surface.use_nodes = True
    shader = surface.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (.074,.105,.137,1)
    shader.inputs["Roughness"].default_value = .62
    floor.data.materials.append(surface)
    for name, offset, power, source_size, color in [
        ("Key softbox",(-.52,.55,.70),2300,.82,(.90,.95,1)),
        ("Rear reflection",(.31,-.54,.57),1750,.63,(.72,.84,1)),
        ("Front fill",(.42,.70,.36),1050,.51,(1,.91,.81)),
        ("Overhead softbox",(-.03,-.15,.89),1250,1.10,(1,1,1)),
    ]:
        data = bpy.data.lights.new(name,"AREA")
        data.energy = power*(max_extent/38)**2
        data.shape = "DISK"
        data.size = source_size*max_extent
        data.color = color
        obj = bpy.data.objects.new(name,data)
        scene.collection.objects.link(obj)
        obj.location = center+Vector(offset)*max_extent
        obj.rotation_euler = (center-obj.location).to_track_quat("-Z","Y").to_euler()
    camera = bpy.data.objects.new("Studio camera",bpy.data.cameras.new("Studio camera"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.clip_end = max_extent * 12
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = int(os.getenv("AERONAUT_CYCLES_SAMPLES","16"))
    scene.cycles.adaptive_threshold = .15
    scene.cycles.adaptive_min_samples = 5
    scene.cycles.use_denoising = False
    scene.cycles.max_bounces = 3
    scene.cycles.diffuse_bounces = 1
    scene.render.resolution_x, scene.render.resolution_y = size, round(size*.625)
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "WEBP"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.quality = 90
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = .57

    return scene, camera, floor, max_extent


STUDIO_VIEWS = {
    "front-quarter": (-.84,.84,.37),
    "side": (-1,0,0),
    "front": (0,1,0),
    "top": (0,0,1),
    "rear-quarter": (-.84,-.84,.37),
}


def render_frame(rig, name, direction, output, corners=None, focus=None, width=None):
    scene, camera, floor, extent = rig
    floor.hide_render = name != "front-quarter" and name != "rear-quarter"
    direction = Vector(direction).normalized()
    rotation = (-direction).to_track_quat("-Z","Y")
    if name == "top":
        from mathutils import Quaternion
        rotation = Quaternion((1,0,0),0)
    if focus is None:
        axes = [rotation @ Vector(v) for v in ((1,0,0),(0,1,0))]
        projections = [[p.dot(axis) for p in corners] for axis in axes]
        cx, cy = [(min(p)+max(p))/2 for p in projections]
        w, h = [max(p)-min(p) for p in projections]
        focus = axes[0]*cx + axes[1]*cy
        width = max(w,h*1.6)*1.16
    camera.location = direction*extent*2 + Vector(focus)
    camera.rotation_euler = rotation.to_euler()
    camera.data.ortho_scale = width
    scene.render.filepath = str(output)
    bpy.ops.render.render(write_still=True)


def studio(aircraft, destination, size, views=STUDIO_VIEWS):
    model = [obj for collection in aircraft.parts.values() for obj in collection.objects]
    corners = [obj.matrix_world @ Vector(v) for obj in model for v in obj.bound_box]
    rig = studio_rig(aircraft.spec, size)
    for name, direction in views.items():
        render_frame(rig, name, direction, destination/f"{name}.webp", corners=corners)
    scene = rig[0]
    (destination/"render-settings.json").write_text(json.dumps(dict(
        engine=scene.render.engine, device="CPU", samples=scene.cycles.samples,
        width=scene.render.resolution_x,height=scene.render.resolution_y
    )))


def load(slug):
    module_spec = importlib.util.spec_from_file_location("aircraft_spec",HERE/"aircraft"/f"{slug}.py")
    module = importlib.util.module_from_spec(module_spec)
    module_spec.loader.exec_module(module)
    return module


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("slug")
    parser.add_argument("--work", type=pathlib.Path, required=True)
    parser.add_argument("--render-size",type=int,default=1200)
    parser.add_argument("--skip-renders", action="store_true")
    parser.add_argument("--only-renders", action="store_true")
    parser.add_argument("--template-only", action="store_true")
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    destination = args.work.resolve()/args.slug
    destination.mkdir(parents=True, exist_ok=True)
    module = load(args.slug)
    spec = module.SPEC
    statistics = {}
    for tier in ["ultra","balanced"] if not args.only_renders else ["ultra"]:
        start = time.monotonic()
        reset()
        aircraft = Aircraft(spec,tier)
        aircraft.build()
        if hasattr(module,"details"):
            module.details(aircraft)
        bpy.context.view_layer.update()
        apply_paint_uv(aircraft)
        if tier == "ultra" and not args.only_renders:
            write_template(aircraft, destination/"uv-template.svg")
        if args.template_only:
            return
        if tier == "ultra" and not args.only_renders:
            bpy.context.scene["aircraft"] = spec["name"]
            bpy.context.scene["license"] = "CC0-1.0"
            bpy.context.scene["model_basis"] = json.dumps(spec["sources"], ensure_ascii=False)
            bpy.ops.wm.save_as_mainfile(filepath=str(destination/f"{args.slug}.blend"),compress=True)
        if not args.only_renders:
            aircraft.web_meshes()
            bpy.ops.object.select_all(action="SELECT")
            bpy.ops.export_scene.gltf(filepath=str(destination/f"{tier}.raw.glb"),
                                      export_format="GLB", export_yup=True, export_texcoords=True,
                                      export_materials="EXPORT", use_selection=True)
            statistics[tier] = {"modelingAndExportSeconds":round(time.monotonic()-start,2)}
        if tier == "ultra" and not args.skip_renders:
            studio(aircraft,destination,args.render_size)
    if not args.only_renders:
        metadata = dict(slug=args.slug,name=spec["name"], license="CC0-1.0",
                        uvVersion=f"{args.slug}-v1",
                        dimensions={k:spec[k] for k in ("length","span","height","diameter")},
                        sources=spec["sources"], notes=spec["notes"], variants=statistics,
                        renders=["front-quarter.webp","side.webp","front.webp","top.webp","rear-quarter.webp"])
        (destination/"metadata.json").write_text(json.dumps(metadata,ensure_ascii=False,indent=2)+"\n")


if __name__ == "__main__":
    main()
