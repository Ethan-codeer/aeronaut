"""Two-sided paint UVs shared by the editable master and both GLB tiers."""
import math
from pathlib import Path
from xml.sax.saxutils import escape

from geometry import interpolate

ATLAS_WIDTH = 2048
ATLAS_HEIGHT = 1024
REGIONS = {
    "fuselage": ((32,24,2016,200),(32,224,2016,400)),
    "vertical_tail": ((32,448,480,736),(512,448,960,736)),
    "engine": ((1000,448,1460,628),(1510,448,1970,628)),
    "winglet": ((1000,680,1150,760),),
}

SLOTS = {
    "paint_fuselage": "AeronautPaint",
    "paint_fuselage_belly": "AeronautBelly",
    "paint_vertical_tail": "AeronautAccent",
    "paint_engine": "AeronautPaint",
    "paint_winglet": "AeronautAccent",
}


def clamp(value):
    return min(1, max(0, value))


def island(region, side, u, v):
    x0,y0,x1,y1 = REGIONS[region][side]
    return x0 + (x1-x0)*clamp(u), y0 + (y1-y0)*clamp(v)


def point(body, region, side, coordinate, engine=None):
    x,y,z = coordinate
    distance = body.length / 2 - y
    if region == "fuselage":
        _, top, bottom, center = interpolate(body.body_rows, distance)
        z_range = top-center if z >= center else center-bottom
        angle = math.asin(min(1,max(-1,(z-center)/z_range))) if z_range > .0001 else 0
        u, v = distance / body.length, .5-angle / math.pi
    elif region == "vertical_tail":
        fin = body.spec["fin"]
        nose = min(row[1] for row in fin)
        end = max(row[1]+row[2] for row in fin)
        u, v = (distance-nose)/(end-nose), (fin[-1][0]-z)/(fin[-1][0]-fin[0][0])
    elif region == "engine":
        _,inlet,height,length,radius = engine
        u = (distance-inlet)/length
        v = .5-math.asin(min(1,max(-1,(z-height)/(radius*1.035))))/math.pi
    else:
        return island(region, 0, .5, .5)
    return island(region,side,1-u if side else u,v)


def region_for(name, material):
    if name == "Pressure shell and tail cone" and material in {"AeronautPaint","AeronautBelly"}:
        return "fuselage_belly" if material == "AeronautBelly" else "fuselage"
    if name == "Vertical stabilizer and rudder" and material == "AeronautAccent":
        return "vertical_tail"
    if name.endswith("nacelle and bypass duct") and material == "AeronautPaint":
        return "engine"
    if material == "AeronautAccent" and (" wing" in name or " wingtip" in name):
        return "winglet"
    if "wingtip fence" in name and material == "WingSkin":
        return "winglet"
    return None


def apply_paint_uv(aircraft):
    import bpy

    paint = {}
    for identifier, previous in SLOTS.items():
        material = bpy.data.materials[previous].copy()
        material.name = identifier
        paint[identifier.removeprefix("paint_")] = material
    for collection in aircraft.parts.values():
        for obj in collection.objects:
            mesh = obj.data
            targets = [region_for(obj.name,m.name) for m in mesh.materials]
            if not any(targets):
                continue
            layer = mesh.uv_layers.new(name="Livery")
            nodes = mesh.materials
            for index, target in enumerate(targets):
                if target:
                    nodes[index] = paint[target]
            engine = aircraft.spec["engines"][int(obj.name.split()[2])-1] if "engine" in targets else None
            for poly in mesh.polygons:
                target = targets[poly.material_index]
                if not target:
                    continue
                region = "fuselage" if target == "fuselage_belly" else target
                center_x = 0
                if engine:
                    center_x = engine[0] * (-1 if obj.name.startswith("Port") else 1)
                side = int(poly.center.x > center_x)
                for loop in poly.loop_indices:
                    coordinate = mesh.vertices[mesh.loops[loop].vertex_index].co
                    px,py = point(aircraft,region,side,coordinate,engine)
                    layer.data[loop].uv = (px/ATLAS_WIDTH,1-py/ATLAS_HEIGHT)


def write_template(aircraft, output):
    """Export sampled mesh UV contours and the glazing positions drawn on the shell."""
    path = Path(output)
    path.parent.mkdir(parents=True,exist_ok=True)
    markup = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 1024">',
              f'<title>{escape(aircraft.spec["name"])} Blender UV template</title>',
              '<rect width="2048" height="1024" fill="#f2f7fb"/>']
    for region, panels in REGIONS.items():
        for side,(x0,y0,x1,y1) in enumerate(panels):
            label = f"{region} {'starboard' if side else 'port'}" if len(panels)>1 else region
            markup.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="#fff" stroke="#8aa6b9"/>')
            markup.append(f'<text x="{x0+5}" y="{y1+17}" font-size="14" font-family="sans-serif">{label}</text>')
    for obj in aircraft.parts["Fuselage"].objects:
        if not any(key in obj.name.lower() for key in ("glazing","cockpit","seal")):
            continue
        if not obj.name.startswith(("Port","Starboard")):
            continue
        side = int(obj.name.startswith("Starboard"))
        points = [point(aircraft,"fuselage",side,v.co) for v in obj.data.vertices]
        if "cab" in obj.name.lower() and "glazing" in obj.name.lower():
            for x,y in sorted({(round(x,0),round(y,0)) for x,y in points}):
                markup.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1" fill="#104d71"/>')
        elif points:
            xs,ys = zip(*points)
            markup.append(f'<rect x="{min(xs):.1f}" y="{min(ys):.1f}" width="{max(xs)-min(xs):.1f}" height="{max(ys)-min(ys):.1f}" fill="none" stroke="#6b92ab" stroke-width="1"/>')
    fin = aircraft.parts["Vertical tail"].objects.get("Vertical stabilizer and rudder")
    if fin and fin.data.uv_layers.active:
        for poly in fin.data.polygons:
            if poly.index % 11 or fin.data.materials[poly.material_index].name != "paint_vertical_tail":
                continue
            uv = fin.data.uv_layers.active.data
            points = " ".join(f"{uv[i].uv.x*ATLAS_WIDTH:.1f},{(1-uv[i].uv.y)*ATLAS_HEIGHT:.1f}" for i in poly.loop_indices)
            markup.append(f'<polygon points="{points}" fill="none" stroke="#87aaba" stroke-width=".38"/>')
    markup.append('</svg>')
    path.write_text("\n".join(markup)+"\n")
