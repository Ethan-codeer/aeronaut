"""Render matched geometry details and Blender material-mounted livery previews."""
import argparse
import json
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build import load, render_frame, studio_rig, STUDIO_VIEWS
from paint_uv import SLOTS


def attach_atlas(texture):
    image = bpy.data.images.load(str(texture.resolve()), check_existing=True)
    image.colorspace_settings.name = "sRGB"
    for name in SLOTS:
        material = bpy.data.materials.get(name)
        if not material:
            continue
        tree = material.node_tree
        shader = tree.nodes.get("Principled BSDF")
        image_node = tree.nodes.new("ShaderNodeTexImage")
        image_node.image = image
        tree.links.new(image_node.outputs["Color"], shader.inputs["Base Color"])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("slug")
    parser.add_argument("--master", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=["geometry","details","livery","collection"], required=True)
    parser.add_argument("--texture", type=Path)
    parser.add_argument("--review-spec", type=Path)
    parser.add_argument("--size", type=int)
    parser.add_argument("--outboard-offset", type=float, default=0,
                        help="Review only: move outboard paint islands down in normalized UV space")
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    args.output.mkdir(parents=True,exist_ok=True)
    spec = json.loads(args.review_spec.read_text()) if args.review_spec else load(args.slug).SPEC
    bpy.ops.wm.open_mainfile(filepath=str(args.master.resolve()), load_ui=False, use_scripts=False)
    size = args.size or (1200 if args.mode == "geometry" else 960)
    corners = [o.matrix_world @ Vector(co) for o in bpy.context.scene.objects
               if o.type == "MESH" for co in o.bound_box]
    rig = studio_rig(spec, size)
    scene = rig[0]

    def shot(name, direction, focus=None, width=None, frame=None):
        render_frame(rig, frame or name, direction, args.output/f"{name}.webp",
                     corners=corners, focus=focus, width=width)

    if args.mode == "geometry":
        for name, direction in STUDIO_VIEWS.items():
            shot(name, direction)
        (args.output/"render-settings.json").write_text(json.dumps({
            "engine":scene.render.engine, "device":"CPU", "samples":scene.cycles.samples,
            "width":scene.render.resolution_x,"height":scene.render.resolution_y,
        }))
        return

    length = spec["length"]
    if args.mode == "details":
        shot("cockpit",(-.66,1,.26),(0,length/2-length*.062,spec["diameter"]*.12),
             max(7,spec["diameter"]*2.05))
        for index, (x,d,z,cowl_length,radius) in enumerate(spec["engines"]):
            name = "engine-outboard" if index else "engine"
            shot(name,(-1,.54,.015),(-x,length/2-d-cowl_length*.42,z+radius*.42),
                 max(cowl_length*1.75,radius*4.6))
        return

    if args.texture is None:
        parser.error("--mode livery requires --texture")
    if args.outboard_offset:
        # In-memory preview only. Never save the master or change production UVs.
        changed = 0
        for obj in scene.objects:
            if not obj.name.endswith("engine 2 nacelle and bypass duct"):
                continue
            mesh = obj.data
            for face in mesh.polygons:
                if mesh.materials[face.material_index].name == "paint_engine":
                    for index in face.loop_indices:
                        uv = mesh.uv_layers.active.data[index].uv
                        uv.y -= args.outboard_offset
                        if not 0 <= uv.y <= 1:
                            raise ValueError("Outboard island exceeds atlas")
                    changed += 1
        if not changed:
            raise ValueError("No outboard paint faces")
    attach_atlas(args.texture)
    if args.mode == "collection":
        shot("right", (1, 0, 0))
        shot("front-right", (.84, .84, .37), frame="front-quarter")
        shot("detail", (-1, .32, .12), (0, length * (.24 if args.slug=="747-8i" else .32), spec["diameter"] * .10),
             max(spec["diameter"] * 3, length * .38))
        return
    shot("preview",STUDIO_VIEWS["front-quarter"],frame="front-quarter")
    shot("side",STUDIO_VIEWS["side"])
    fin = spec["fin"]
    top = fin[-1][0]
    root = fin[0][0]
    tail_d = (fin[-1][1]+fin[-1][2]*.5+fin[0][1]+fin[0][2]*.75)*.5
    shot("tail",(-1,-.18,.12),(0,length/2-tail_d,(top+root)/2),max((top-root)*2.1,length*.20))


if __name__ == "__main__":
    main()
