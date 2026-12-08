"""Editable exterior geometry in metres, +Y forward and +Z up."""
import math
from collections import defaultdict

import bpy
import bmesh
from mathutils import Vector

PI = math.pi

MATERIALS = {
    "paint": ("AeronautPaint", (.83, .87, .90), .13, .31),
    "accent": ("AeronautAccent", (.075, .15, .219), .18, .39),
    "belly": ("AeronautBelly", (.44, .52, .58), .29, .41),
    "wing": ("WingSkin", (.53, .60, .66), .42, .39),
    "metal": ("SatinAluminium", (.56, .64, .70), .78, .28),
    "fan": ("FanTitanium", (.23, .28, .32), .68, .36),
    "dark": ("EngineInterior", (.038, .047, .055), .21, .53),
    "glass": ("SmokedGlazing", (.021, .04, .058), .42, .21),
    "cockpit": ("cockpit_glass", (.021, .04, .058), .42, .21),
    "trim": ("WindowTrim", (.22, .29, .34), .41, .35),
    "seam": ("Sealant", (.25, .30, .33), .08, .6),
    "rubber": ("TireRubber", (.018, .021, .025), .0, .7),
    "red": ("PortNavigationLight", (.62, .024, .033), .16, .25),
    "green": ("StarboardNavigationLight", (.015, .43, .17), .16, .25),
    "white": ("TailNavigationLight", (.85, .9, 1.0), .16, .22),
}


def interpolate(rows, x):
    """Shape-preserving cubic Hermite interpolation across measured stations."""
    i = next((i for i in range(len(rows) - 1) if x <= rows[i + 1][0]), len(rows) - 2)
    x0, x1 = rows[i][0], rows[i + 1][0]
    t = min(1, max(0, (x - x0) / (x1 - x0)))
    span = x1 - x0
    values = []
    for column in range(1, len(rows[0])):
        def slope(j):
            return (rows[j + 1][column] - rows[j][column]) / (rows[j + 1][0] - rows[j][0])

        d = slope(i)
        def tangent(adjacent):
            if not 0 <= adjacent < len(rows) - 1:
                return d
            a = slope(adjacent)
            return 2 * a * d / (a + d) if a * d > 0 else 0

        a = rows[i][column]
        b = rows[i + 1][column]
        values.append((2*t**3 - 3*t*t + 1)*a + (t**3 - 2*t*t + t)*span*tangent(i - 1)
                      + (-2*t**3 + 3*t*t)*b + (t**3 - t*t)*span*tangent(i + 1))
    return values


def stations(rows, step):
    return [a[0] + (b[0] - a[0]) * i / count
            for a, b in zip(rows, rows[1:])
            for count in [max(1, math.ceil((b[0] - a[0]) / step))]
            for i in range(count)] + [rows[-1][0]]


class Aircraft:
    def __init__(self, spec, tier):
        self.spec = spec
        self.tier = tier
        self.ultra = tier == "ultra"
        self.parts = {}
        self.materials = {}
        self.length = spec["length"]
        self.body_rows = [(*row, (row[2] + row[3]) / 2) if len(row) == 4 else row
                          for row in spec["body"]]
        self.ground = spec["fin"][-1][0] - spec["height"]
        for key, (name, color, metallic, roughness) in MATERIALS.items():
            material = bpy.data.materials.new(name)
            material.diffuse_color = (*color, 1)
            material.use_nodes = True
            shader = material.node_tree.nodes.get("Principled BSDF")
            shader.inputs["Base Color"].default_value = (*color, 1)
            shader.inputs["Metallic"].default_value = metallic
            shader.inputs["Roughness"].default_value = roughness
            if key in {"paint", "glass", "accent"}:
                shader.inputs["Coat Weight"].default_value = .28
                shader.inputs["Coat Roughness"].default_value = .2
            self.materials[key] = material

    def mesh(self, part, name, vertices, faces, slots, indices=None, closed=False):
        if part not in self.parts:
            collection = bpy.data.collections.new(part)
            bpy.context.scene.collection.children.link(collection)
            self.parts[part] = collection
        data = bpy.data.meshes.new(name)
        data.from_pydata(vertices, [], faces)
        data.update()
        for key in slots:
            data.materials.append(self.materials[key])
        for polygon in data.polygons:
            polygon.use_smooth = True
            if indices is not None:
                polygon.material_index = indices[polygon.index]
        if closed:
            bm = bmesh.new()
            bm.from_mesh(data)
            bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
            bm.to_mesh(data)
            bm.free()
        obj = bpy.data.objects.new(name, data)
        self.parts[part].objects.link(obj)
        return obj

    def y(self, d):
        return self.length / 2 - d

    def body_point(self, distance, angle, offset=0):
        width, crown, keel, center = interpolate(self.body_rows, distance)
        sine, cosine = math.sin(angle), math.cos(angle)
        return ((width + offset)*cosine, self.y(distance),
                center + ((crown - center if sine >= 0 else center - keel) + offset)*sine)

    def skin(self, distance, z, side, offset=.012):
        _, crown, keel, center = interpolate(self.body_rows, distance)
        relative = (z - center) / max(.001, crown - center if z >= center else center - keel)
        angle = math.asin(min(.998, max(-.998, relative)))
        return self.body_point(distance, angle if side > 0 else PI - angle, offset)

    def tubes(self, part, name, points, radius, material, sides=8):
        vertices = []
        for i, point in enumerate(points):
            point = Vector(point)
            axis = Vector(points[min(i + 1, len(points) - 1)]) - Vector(points[max(0, i - 1)])
            axis.normalize()
            up = Vector((0, 0, 1)) if abs(axis.z) < .9 else Vector((0, 1, 0))
            u = axis.cross(up).normalized()
            v = axis.cross(u)
            vertices.extend(point + radius*(u*math.cos(2*PI*j/sides) + v*math.sin(2*PI*j/sides))
                            for j in range(sides))
        faces = self.strips(len(points), sides)
        faces += [tuple(range(sides - 1, -1, -1)), tuple(range(len(vertices) - sides, len(vertices)))]
        return self.mesh(part, name, vertices, faces, [material], closed=True)

    @staticmethod
    def strips(rows, columns, closed=True):
        return [(i*columns+j, i*columns+(j+1)%columns,
                 (i+1)*columns+(j+1)%columns, (i+1)*columns+j)
                for i in range(rows-1) for j in range(columns if closed else columns-1)]

    def fuselage(self):
        ring = 144 if self.ultra else 88
        distances = stations(self.body_rows, .24 if self.ultra else .50)
        verts = [self.body_point(d, 2*PI*j/ring) for d in distances[1:-1] for j in range(ring)]
        faces = self.strips(len(distances)-2, ring)
        materials = []
        for i in range(len(distances)-3):
            for j in range(ring):
                angle = 2*PI*(j+.5)/ring
                materials.append(1 if math.sin(angle) < -.53 else 0)
        for d, base, reverse in [(distances[0], 0, True), (distances[-1], len(verts)-ring, False)]:
            end = len(verts)
            verts.append(self.body_point(d, 0))
            for j in range(ring):
                face = (base+j, base+(j+1)%ring, end)
                faces.append(face[::-1] if reverse else face)
                materials.append(1 if math.sin(2*PI*(j+.5)/ring) < -.53 else 0)
        self.mesh("Fuselage", "Pressure shell and tail cone", verts, faces,
                  ["paint", "belly"], materials, True)

    def capsule_loop(self, d, z, w, h, corner, samples, side, offset):
        points = []
        for i, (sx, sz) in enumerate([(1, 1), (-1, 1), (-1, -1), (1, -1)]):
            for n in range(samples):
                a = (i + n/(samples-1))*PI/2
                points.append(self.skin(d+sx*(w/2-corner)+corner*math.cos(a),
                                        z+sz*(h/2-corner)+corner*math.sin(a), side, offset))
        return points[::-1] if side > 0 else points

    def glazing_and_doors(self):
        for side, label in [(-1, "Port"), (1, "Starboard")]:
            vertices, faces, indices = [], [], []
            for start, end, pitch, z in self.spec["windows"]:
                for i in range(math.floor((end-start)/pitch)+1):
                    d = start+i*pitch
                    if any(abs(dd-d) < ww*.58+.16 and abs(zz-z) < hh*.55
                           for dd, zz, ww, hh in self.spec["doors"]):
                        continue
                    count = 6 if self.ultra else 4
                    w, h = self.spec.get("window_size", (.28, .38))
                    outer = self.capsule_loop(d, z, w, h, min(w,h)*.40, count, side, .016)
                    inner = self.capsule_loop(d, z, w-.042, h-.042, min(w,h)*.33, count, side, .022)
                    base = len(vertices)
                    n = len(outer)
                    vertices.extend(outer+inner)
                    for j in range(n):
                        k = (j+1)%n
                        faces.append((base+j,base+k,base+n+k,base+n+j))
                        indices.append(0)
                    faces.append(tuple(range(base+n,base+2*n)))
                    indices.append(1)
            self.mesh("Fuselage", f"{label} cabin glazing", vertices, faces, ["trim", "glass"], indices)
            for series, doors in [("Cabin", self.spec["doors"]),
                                  ("Cargo", self.spec.get("cargo", ()) if side > 0 else ())]:
                for i, (d, z, w, h) in enumerate(doors):
                    loop = self.capsule_loop(d, z, w, h, min(w,h)*.19, 9 if self.ultra else 5, side, .014)
                    self.tubes("Fuselage", f"{label} {series} door {i+1} seal",
                               [*loop, loop[0]], .012, "seam", 6)
                    if series == "Cabin":
                        self.tubes("Fuselage", f"{label} cabin door {i+1} handle",
                                   [self.skin(d+w*.26,z-.09,side,.031),
                                    self.skin(d+w*.41,z-.09,side,.031)], .024, "metal")
        if self.spec.get("cockpit") is False:
            return
        d0, d1, z, h, sweep = self.spec.get("cockpit", (self.length*.046, self.length*.105,
                                                        self.spec["diameter"]*.36,.55,.36))
        facets = self.spec.get("windscreen_panels", ((0,.36,.98),(.38,.72,.88),(.75,1,.68)))
        for side, label in [(-1, "Port"), (1, "Starboard")]:
            for i, (start,stop,depth) in enumerate(facets):
                vertices = []
                n = 23 if self.ultra else 13
                for a in range(n):
                    s = a/(n-1)
                    for b in range(6):
                        t = b/5
                        horizontal = start+(stop-start)*s
                        d = d0+(d1-d0)*horizontal + sweep*t*(1-.45*horizontal)
                        center = z + .15*math.sin(horizontal*PI) - .16*horizontal**2
                        zz = center+h*depth*(t-.5)*(1-.21*max(0,(s-.72)/.28))
                        offset = .024 + .016*math.sin(PI*s)*math.sin(PI*t)
                        vertices.append(self.skin(d,zz,side,offset))
                faces = self.strips(n, 6, False)
                self.mesh("Fuselage", f"{label} cockpit windscreen {i+1}", vertices,
                          faces if side > 0 else [f[::-1] for f in faces], ["glass"])

    def foil(self, part, title, rows, side=1, vertical=False, control=None):
        # Thickness distribution and mild washout are evaluated on the authored planform.
        n = 96 if self.ultra else 60
        points = stations(rows, .48 if self.ultra else .92)
        vertices = []
        for p in points:
            data = interpolate(rows, p)
            left = max(rows[0][0],p-.028)
            right = min(rows[-1][0],p+.028)
            slope = (interpolate(rows,right)[2]-interpolate(rows,left)[2])/(right-left) if not vertical else 0
            norm = math.hypot(1,slope)
            d, c = data[:2]
            datum, thickness = (0, data[2]) if vertical else data[2:]
            for j in range(n):
                theta = 2*PI*j/n
                u = .5*(1-math.cos(theta))
                t = 5*thickness*(.2969*math.sqrt(u)-.1260*u-.3516*u*u+.2843*u**3-.1015*u**4)
                offset = c*(math.copysign(t, math.sin(theta)) + .052*u*(1-u))
                if vertical:
                    vertices.append((offset, self.y(d+c*u), p))
                else:
                    washout = min(1, abs(p)/max(abs(rows[-1][0]), .1))*.024*u*c
                    vertices.append((side*(p-offset*slope/norm), self.y(d+c*u), datum+offset/norm-washout))
        faces = self.strips(len(points), n)
        faces.extend([tuple(range(n-1,-1,-1)), tuple(range(len(vertices)-n,len(vertices)))])
        indices = []
        for p in points[:-1]:
            for j in range(n):
                u = .5*(1-math.cos(2*PI*(j+.5)/n))
                idx = 1 if u < .055 else 0
                if vertical or (part == "Wing" and p > self.spec["span"]*.477):
                    idx = 2 if u > .055 else 1
                indices.append(idx)
        self.mesh(part, title, vertices, faces,
                  ["wing", "metal", "accent" if vertical or part == "Wing" else "belly"],
                  [*indices, 0, 0], True)

        if control:
            for label, start, stop, u in control:
                path = []
                for i in range(25 if self.ultra else 15):
                    p = start+(stop-start)*i/(24 if self.ultra else 14)
                    d, c, datum, thickness = interpolate(rows, p)
                    t = 5*thickness*(.2969*math.sqrt(u)-.1260*u-.3516*u*u+.2843*u**3-.1015*u**4)
                    washout = p/rows[-1][0]*.024*u*c
                    path.append((side*p,self.y(d+c*u),datum+c*(t+.052*u*(1-u))-washout+.018))
                self.tubes(part, f"{title} {label} hinge", path, .017, "seam", 6)

    def revolved(self, part, name, center, rows, slots, axis="y", flatten=0, chevrons=0):
        ring = 120 if self.ultra else 72
        x,y,z = center
        vertices = []
        for d,r,_ in rows:
            for j in range(ring):
                a = j*2*PI/ring
                zz = math.sin(a)*r
                if zz < 0:
                    zz *= 1-flatten*min(1,abs(math.sin(a))*2)
                if axis == "y":
                    scallop = .5*(1+math.cos(a*chevrons)) if chevrons else 0
                    dist = d - min(.2,abs(rows[-1][0]-rows[0][0])*.075)*scallop if abs(d-.999)<.0001 else d
                    vertices.append((x+math.cos(a)*r,y-dist,z+zz))
                else:
                    vertices.append((x+d,y+math.cos(a)*r,z+zz))
        faces = self.strips(len(rows),ring)
        material = [slot for _,_,slot in rows[:-1] for _ in range(ring)]
        return self.mesh(part,name,vertices,faces,slots,material,closed=True)

    def engines(self):
        for side,label in [(-1,"Port"),(1,"Starboard")]:
            for i, (x,d,z,length,r) in enumerate(self.spec["engines"], 1):
                title = f"{label} engine {i}"
                center = (x*side,self.y(d),z)
                # Closed cowl cross section wraps through intake, fan duct and exhaust.
                sections = [
                    (0,.82,0),(-.016,.90,0),(0,.96,0),(.034,.99,1),(.09,1.025,1),
                    (.18,1.035,1),(.28,1.02,1),(.42,.992,1),(.57,.938,1),
                    (.70,.864,2),(.82,.782,2),(.92,.71,2),(.999,.67,0),
                    (.999,.60,2),(.88,.598,2),(.74,.61,2),(.56,.67,2),
                    (.40,.74,2),(.26,.79,2),(.13,.824,2),(.05,.824,0),(0,.82,0),
                ]
                if self.ultra:
                    sections = [(a,b,m) for first, second in zip(sections,sections[1:])
                                for a,b,m in (first, ((first[0]+second[0])/2,(first[1]+second[1])/2,first[2]))]+sections[-1:]
                cowl = self.revolved("Engine", f"{title} nacelle and bypass duct", center,
                              [(a*length,b*r,m) for a,b,m in sections],
                              ["metal","paint","dark"],
                              flatten=self.spec.get("flatten_nacelle",0))
                teeth = self.spec.get("chevrons", 0)
                if teeth:
                    for vertex in cowl.data.vertices:
                        relative = (center[1]-vertex.co.y)/length
                        if relative > .9:
                            angle = math.atan2(vertex.co.z-z, vertex.co.x-center[0])
                            vertex.co.y += length*.052*((relative-.9)/.099)**2*(.5+.5*math.cos(teeth*angle))
                self.revolved("Engine", f"{title} spinner", center,
                              [(a*length,b*r,m) for a,b,m in [
                                  (.13,.003,0),(.158,.12,0),(.197,.19,0),(.252,.23,0),
                                  (.32,.255,1),(.43,.25,1),(.46,.005,1)]], ["fan","dark"])
                self.revolved("Engine", f"{title} fan backplate", center,
                              [(a*length,b*r,0) for a,b in [(.377,.003),(.377,.765),(.39,.765),(.39,.003)]], ["dark"])
                blades = self.spec.get("fan_blades", 24)
                vertices, faces = [], []
                n = 22 if self.ultra else 12
                chord_samples = 12 if self.ultra else 8
                direction = 1 if side > 0 else -1
                for blade in range(blades):
                    base = len(vertices)
                    for j in range(n):
                        f = j/(n-1)
                        rr = (.22+.58*f)*r
                        for k in range(chord_samples):
                            a = 2*PI*k/chord_samples
                            chord = .5-.5*math.cos(a)
                            bend = (-.12+.65*f*f + (chord-.5)*(.60-.34*f))*direction
                            theta = 2*PI*blade/blades+bend
                            axial = (.27-.054*f + (.077-.028*f)*(chord-.5)+.013*math.sin(a))*length
                            vertices.append((center[0]+rr*math.cos(theta),center[1]-axial,z+rr*math.sin(theta)))
                    faces.extend(tuple(base+v for v in face) for face in self.strips(n,chord_samples))
                    faces.extend([tuple(range(base+chord_samples-1,base-1,-1)),
                                  tuple(range(len(vertices)-chord_samples,len(vertices)))])
                self.mesh("Engine", f"{title} swept fan blades",vertices,faces,["fan"],closed=True)
                lead, chord, height, _ = interpolate(self.spec["wing"], x)
                pylon_y = max(lead+.04*chord,d+.45*length)
                rows = [(z+.55*r,pylon_y-.21*length,.93*length,.20),
                        (z+.95*r,pylon_y-.10*length,1.02*length,.16),
                        (height+.06,pylon_y+.10*length,.87*length,.13)]
                self.foil("Engine",f"{title} pylon",rows,vertical=True)
                # Vertical foil is authored at centerline, then placed at its engine station.
                self.parts["Engine"].objects[f"{title} pylon"].location.x = side*x

    def gear(self):
        for i, (x,d,r,axles,track) in enumerate(self.spec["gear"],1):
            for side,label in ([(-1,"Port"),(1,"Starboard")] if x else [(1,"Nose")]):
                xw = side*x
                hub = self.ground+r
                y = self.y(d)
                attach = interpolate(self.spec["wing"], x)[2]-.1 if x > self.spec["diameter"]*.54 else -.86*abs(self.spec["body"][len(self.spec["body"])//2][3])
                top = (xw-side*.20,y-.22,attach)
                axle = (xw,y,hub+.16*r)
                title = f"{label} gear {i}"
                self.tubes("Gear",f"{title} main strut",[top,axle],r*.24,"metal",20 if self.ultra else 12)
                self.tubes("Gear",f"{title} shock piston",[axle,(xw,y,hub+.65*r)],r*.32,"fan",18)
                self.tubes("Gear",f"{title} drag brace",[(xw,y+r*2,attach*.94),(xw,y,hub+r*.85)],r*.12,"metal",12)
                spacings = self.spec.get("gear_axle_spacing", ())
                spacing = spacings[i-1] if len(spacings) >= i else 2.48*r
                for a in range(axles):
                    yy = y + (a-(axles-1)/2)*spacing
                    self.tubes("Gear",f"{title} bogie {a+1}",[axle,(xw,yy,hub)],r*.28,"dark",14) if axles > 1 else None
                    self.tubes("Gear",f"{title} axle {a+1}",[(xw-track*.69,yy,hub),(xw+track*.69,yy,hub)],r*.17,"metal",16)
                    for j in [-1,1]:
                        center = (xw+j*track/2,yy,hub)
                        profile = [(-.30,.46,0),(-.31,.67,0),(-.29,.83,0),(-.23,.965,0),
                                   (-.15,1,0),(-.06,1,0),(-.04,.987,0),(-.024,1,0),
                                   (.025,1,0),(.04,.987,0),(.06,1,0),(.15,1,0),(.23,.965,0),
                                   (.29,.83,0),(.31,.67,0),(.30,.46,1),(.31,.44,1),
                                   (.31,.16,2),(.32,.004,2)]
                        self.revolved("Gear",f"{title} wheel {a+1}/{j}",center,
                                      [(w*r,v*r,m) for w,v,m in profile],
                                      ["rubber","metal","fan"],axis="x")
                panel_x=xw+side*r*.68
                bottom=max(hub+r*.45,attach-r*2.1)
                vertices=[(panel_x,y+r*.85,attach),(panel_x,y-r*.68,attach),
                          (panel_x+side*r*.54,y-r*.59,bottom),
                          (panel_x+side*r*.59,y+r*.64,bottom-r*.1)]
                self.mesh("Gear",f"{title} door",vertices,[(0,1,2,3)],["belly"])

    def small_details(self):
        for idx,d in enumerate((self.length*.30,self.length*.49,self.length*.66)):
            root = self.body_point(d,PI/2)
            x,y,z = root
            height = min(.34,self.length*.0068)
            vertices=[(x-.035,y+.21,z),(x+.035,y+.21,z),(x+.027,y-.29,z),
                      (x-.027,y-.29,z),(x,y-.16,z+height)]
            self.mesh("Fuselage",f"Dorsal antenna {idx+1}",vertices,
                      [(0,1,2,3),(0,4,1),(1,4,2),(2,4,3),(3,4,0)],["belly"],closed=True)
        for side,key in [(-1,"red"),(1,"green")]:
            for i, (x,d,z,length,width,height) in enumerate(self.spec.get("flap_track_fairings",()), 1):
                center = (side*x,self.y(d),z)
                profile = [(0,.015,0),(.10,.50,0),(.25,.87,0),(.43,1,0),
                           (.57,.95,0),(.76,.61,0),(.91,.26,0),(1,.01,0)]
                fairing = self.revolved("Wing",f"{key} side flap track fairing {i}",center,
                                        [(a*length,b*width/2,m) for a,b,m in profile],["wing"])
                for vertex in fairing.data.vertices:
                    vertex.co.z = z+(vertex.co.z-z)*height/width
            x,d,c,z,_ = self.spec["wing"][-1]
            center=(side*(x-.07),self.y(d+c*.24)+.07,z)
            self.revolved("Wing",f"{key.title()} navigation lens",center,
                          [(0,.001,0),(.045,.062,0),(.115,.049,0),(.18,.001,0)],[key])

    def build(self):
        self.fuselage()
        self.glazing_and_doors()
        for side,label in [(-1,"Port"),(1,"Starboard")]:
            wing = self.spec["wing"]
            tip = wing[-1][0]
            root = wing[0][0]
            blade_start = lambda t: root+(tip-root)*t
            controls = [("inboard flap",blade_start(.08),blade_start(.36),.69),
                        ("outboard flap",blade_start(.39),blade_start(.65),.73),
                        ("aileron",blade_start(.68),blade_start(.91),.76)]
            self.foil("Wing",f"{label} wing",wing,side,control=controls)
            if "ventral_wingtip" in self.spec:
                self.foil("Wing",f"{label} ventral wingtip",self.spec["ventral_wingtip"],side)
            tail = self.spec["tail"]
            self.foil("Horizontal tail",f"{label} horizontal stabilizer",tail,side,
                      control=[("elevator",tail[0][0]+.06,tail[-1][0]-.12,.73)])
        self.foil("Vertical tail","Vertical stabilizer and rudder",self.spec["fin"],vertical=True)
        self.engines()
        self.gear()
        self.small_details()

    def web_meshes(self):
        # One node per anatomical assembly. More granular components stay in the master.
        for name, collection in self.parts.items():
            meshes = [ob for ob in collection.objects if ob.type == "MESH" and len(ob.data.polygons)]
            if not meshes:
                continue
            bpy.ops.object.select_all(action="DESELECT")
            for obj in meshes:
                obj.select_set(True)
            bpy.context.view_layer.objects.active = meshes[0]
            bpy.ops.object.join()
            meshes[0].name = name
            # Consolidate Blender's repeated material slots after join.
            data = meshes[0].data
            materials = list(dict.fromkeys(data.materials))
            remapped = [materials.index(data.materials[p.material_index]) for p in data.polygons]
            data.materials.clear()
            for material in materials:
                data.materials.append(material)
            for polygon, index in zip(data.polygons,remapped):
                polygon.material_index = index
