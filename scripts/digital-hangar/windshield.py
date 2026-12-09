"""Map independently measured pane contours to the actual pressure shell."""
from math import radians
from mathutils import Vector
from mathutils.geometry import tessellate_polygon


def windshields(builder, panels, surround=None):
    for side, label in ((1, "Starboard"), (-1, "Port")):
        def surface(name, outline, offset, material):
            contour = [Vector((distance, angle, 0)) for distance, angle in outline]
            vertices = []
            seen = {}
            faces = []
            divisions = 7 if builder.ultra else 4

            for triangle in tessellate_polygon([contour]):
                a, b, c = [contour[item] if isinstance(item,int) else item for item in triangle]
                points = {}
                for i in range(divisions + 1):
                    for j in range(divisions + 1 - i):
                        d, angle, _ = a + (b - a) * i / divisions + (c - a) * j / divisions
                        key = (round(d, 6), round(angle, 6))
                        if key not in seen:
                            seen[key] = len(vertices)
                            vertices.append(builder.body_point(
                                d, radians(angle if side > 0 else 180 - angle), offset
                            ))
                        points[i, j] = seen[key]
                for i in range(divisions):
                    for j in range(divisions - i):
                        faces.append((points[i, j], points[i+1, j], points[i, j+1]))
                        if i + j < divisions - 1:
                            faces.append((points[i+1, j], points[i+1, j+1], points[i, j+1]))
            outward = []
            for face in faces:
                a, b, c = [Vector(vertices[i]) for i in face]
                x, y, z = (a + b + c) / 3
                center = builder.body_point(builder.length / 2 - y, 0)[2]
                normal = (b - a).cross(c - a)
                outward.append(face if normal.dot(Vector((x, 0, z-center))) >= 0 else face[::-1])
            builder.mesh("Fuselage", f"{label} cockpit {name}", vertices, outward, [material])

        if surround:
            surface("painted surround", surround, .008, "dark")
        for index, pane in enumerate(panels, 1):
            surface(f"windscreen seal {index}", pane, .016, "trim")
            center_d = sum(point[0] for point in pane) / len(pane)
            center_a = sum(point[1] for point in pane) / len(pane)
            glass = [(center_d + (d-center_d)*.94, center_a + (a-center_a)*.94) for d, a in pane]
            surface(f"windscreen glass {index}", glass, .022, "cockpit")
