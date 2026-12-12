"""Orthographic studio lineup. Supply three private or cleared UV-compatible WebPs."""
import argparse
from pathlib import Path
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).parent))
from render_review import SLOTS, attach_atlas, load, render_frame, studio_rig


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("slug")
    parser.add_argument("master", type=Path)
    parser.add_argument("textures", nargs=3, type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:])
    bpy.ops.wm.open_mainfile(filepath=str(args.master.resolve()), load_ui=False, use_scripts=False)
    spec = load(args.slug).SPEC
    originals = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    attach_atlas(args.textures[1])
    rig = studio_rig(spec, 2160)
    scene = rig[0]
    scene.render.resolution_y = 600
    # Rows run perpendicular to the camera azimuth. Instance geometry and
    # override the painted slots per object, keeping one master on disk.
    lamps = [o for o in scene.objects if o.type == "LIGHT"]
    for direction, texture in [(1,args.textures[0]), (-1,args.textures[2])]:
        offset = Vector((1, .82, 0)).normalized() * direction * spec["span"] * 1.16
        image = bpy.data.images.load(str(texture.resolve()))
        image.colorspace_settings.name = "sRGB"
        palette = {}
        for name in SLOTS:
            original = bpy.data.materials.get(name)
            if not original:
                continue
            material = original.copy()
            for node in material.node_tree.nodes:
                if node.type == "TEX_IMAGE":
                    node.image = image
            palette[name] = material
        for obj in originals + lamps:
            clone = obj.copy()
            scene.collection.objects.link(clone)
            clone.location += offset
            for slot in clone.material_slots:
                if slot.material and slot.material.name in palette:
                    paint = palette[slot.material.name]
                    slot.link = "OBJECT"
                    slot.material = paint
    bpy.context.view_layer.update()
    corners = [o.matrix_world @ Vector(co) for o in scene.objects
               if o.type == "MESH" and o != rig[2] for co in o.bound_box]
    render_frame(rig,"front-quarter",(-.82,1,.32),args.output,corners=corners)


if __name__ == "__main__":
    main()
