"""Boeing 767-300ER with the original wingtip and GE CF6-80C2 nacelles."""

from math import cos, pi, sin

import bpy

from windshield import windshields


WINDSHIELDS = (
    ((1.49, 88), (1.56, 70), (1.88, 59), (2.27, 63), (2.24, 88)),
    ((1.94, 57), (2.31, 45), (2.63, 44), (2.77, 52), (2.32, 62)),
    ((2.69, 43), (3.02, 39), (3.27, 39), (3.22, 50), (2.82, 51)),
)

SPEC = {
    "name": "Boeing 767-300ER",
    "length": 54.94,
    "span": 47.57,
    "height": 15.85,
    "diameter": 5.03,
    "sources": [
        {
            "title": "Boeing 767 Airplane Characteristics for Airport Planning, Rev K, sections 2.2.2, 2.3.2, 2.4.3, 2.7 and 7.3",
            "url": "https://www.boeing.com/content/dam/boeing/v2/airports/acaps/767_REV_K.pdf",
            "evidence": "Boeing gives 54.94 m length, 47.57 m original span, 5.03 m shell width, 5.41 m shell depth, 18.62 m stabilizer span, 9.30 m main gear span, 22.76 m wheelbase and GE inlet at station 18.54 m. Nominal 15.85 m height lies within the parked range of 15.39–16.03 m.",
        },
        {
            "title": "GE Aerospace CF6 engine family, CF6-80C2 product specifications",
            "url": "https://www.geaerospace.com/commercial/aircraft-engines/cf6",
            "evidence": "GE's technical table identifies the CF6-80C2. Boeing lists that engine series for the -300ER and labels its nacelle position and projected diameter.",
        },
        {
            "title": "Air Europa 767-300ER exterior, Wikimedia Commons photograph",
            "url": "https://commons.wikimedia.org/wiki/File:Air_Europa_767-300ER.jpg",
            "evidence": "Visual cross-check for the classic Boeing nose, smooth wingtips and the two-axle main gear. No photo is used as a texture.",
        },
    ],
    "notes": [
        "The original 47.57 m wing ends in a rounded conventional tip. Retrofitted blended winglets and the 767-400ER raked tip are outside this configuration.",
        "The GE CF6-80C2 installation uses a short fan cowl with a projecting smooth hot-stream nozzle and plug.",
        "The original passenger door layout includes two overwing exit pairs and two-axle main bogies. Other 767 operators selected different door or engine configurations.",
        "Airfoil sections, exact static deflection, panel fasteners and internal engine shapes are visual approximations based on the published exterior drawings.",
    ],
    "body": (
        (0, 0, -.51, -.51, -.51),
        (.16, .28, -.22, -.85, -.53),
        (.44, .55, .16, -1.15, -.51),
        (.85, .82, .50, -1.41, -.46),
        (1.34, 1.09, .87, -1.65, -.41),
        (1.93, 1.36, 1.28, -1.87, -.34),
        (2.63, 1.65, 1.65, -2.08, -.27),
        (3.46, 1.92, 1.96, -2.26, -.19),
        (4.38, 2.15, 2.25, -2.43, -.13),
        (5.41, 2.34, 2.49, -2.57, -.06),
        (6.38, 2.46, 2.64, -2.66, -.02),
        (7.50, 2.515, 2.705, -2.705, 0),
        (18.00, 2.515, 2.705, -2.705, 0),
        (28.00, 2.515, 2.705, -2.705, 0),
        (39.27, 2.515, 2.705, -2.705, 0),
        (40.81, 2.49, 2.70, -2.64, .02),
        (42.52, 2.37, 2.68, -2.36, .05),
        (44.28, 2.19, 2.60, -2.00, .11),
        (46.04, 1.94, 2.48, -1.61, .17),
        (47.66, 1.67, 2.32, -1.25, .24),
        (49.09, 1.36, 2.14, -.94, .32),
        (50.38, 1.04, 1.98, -.66, .43),
        (51.59, .75, 1.84, -.39, .56),
        (52.60, .52, 1.64, -.15, .66),
        (53.38, .30, 1.49, .07, .75),
        (53.67, .16, 1.39, .23, .76),
        (53.83, 0, .77, .77, .77),
    ),
    "wing": (
        (0, 17.50, 11.81, -1.71, .159),
        (2.515, 18.44, 10.87, -1.60, .153),
        (3.69, 19.58, 9.89, -1.48, .145),
        (5.13, 20.57, 9.05, -1.33, .138),
        (6.65, 21.63, 8.14, -1.17, .128),
        (7.92, 22.47, 7.64, -1.05, .122),
        (9.28, 23.38, 7.12, -.91, .115),
        (10.46, 24.22, 6.77, -.78, .110),
        (12.66, 25.74, 6.08, -.55, .102),
        (14.94, 27.34, 5.32, -.28, .094),
        (17.45, 29.09, 4.49, .02, .085),
        (19.73, 30.68, 3.73, .30, .075),
        (21.86, 32.05, 3.12, .59, .065),
        (23.08, 32.77, 2.82, .77, .055),
        (23.56, 33.18, 2.54, .84, .051),
        (23.73, 33.44, 2.30, .86, .047),
        (23.785, 33.66, 2.14, .87, .043),
    ),
    "tail": (
        (0, 44.35, 8.13, .62, .116),
        (1.57, 45.43, 7.18, .84, .108),
        (2.94, 46.66, 6.18, 1.00, .102),
        (4.52, 48.06, 5.15, 1.27, .090),
        (6.27, 49.54, 4.08, 1.51, .078),
        (7.74, 50.79, 3.29, 1.73, .063),
        (8.74, 51.73, 2.52, 1.85, .055),
        (9.14, 52.20, 2.10, 1.91, .048),
        (9.31, 52.78, 1.39, 1.94, .043),
    ),
    "fin": (
        (2.14, 41.54, 9.53, .122),
        (2.69, 42.20, 9.05, .115),
        (2.90, 43.67, 7.67, .106),
        (3.48, 45.08, 6.48, .098),
        (4.44, 46.12, 5.80, .090),
        (5.96, 47.53, 4.99, .081),
        (7.54, 49.00, 4.13, .072),
        (9.12, 50.45, 3.35, .063),
        (10.47, 51.70, 2.61, .053),
        (11.24, 52.50, 2.16, .047),
        (11.48, 52.95, 1.99, .043),
    ),
    "engines": ((7.92, 18.54, -2.09, 3.87, 1.395),),
    "fan_blades": 38,
    "windows": (
        (6.72, 15.53, .51, .50), (17.65, 21.19, .51, .50),
        (23.73, 41.53, .51, .50),
    ),
    "window_size": (.23, .34),
    "doors": (
        (5.61, .48, .99, 1.83), (16.66, .48, .95, 1.83),
        (21.88, .49, .57, 1.03), (22.84, .49, .57, 1.03),
        (42.63, .48, 1.05, 1.83),
    ),
    "cargo": ((12.32, -1.28, 1.76, 1.72), (37.36, -1.28, 1.85, 1.72), (40.72, -1.16, .92, 1.22)),
    "cockpit": False,
    "gear": ((0, 4.55, .47, 1, .82), (4.65, 27.31, .584, 2, 1.08)),
    "gear_axle_spacing": (1, 1.32),
    "flap_track_fairings": (
        (6.43, 25.27, -1.98, 4.55, .55, .53),
        (8.90, 26.45, -1.55, 3.70, .47, .46),
        (11.60, 28.01, -1.33, 3.65, .40, .38),
        (15.10, 30.23, -.92, 2.85, .31, .32),
    ),
}


def details(builder):
    windshields(builder, WINDSHIELDS)

    # Well-defined low fairing enclosing the classic 767 wing root and wheel wells.
    sections = (
        (16.72, .16, -2.61, .06), (18.71, 1.33, -2.49, .34),
        (20.29, 2.34, -2.28, .57), (22.64, 2.83, -2.12, .73),
        (26.84, 2.94, -2.06, .77), (29.65, 2.62, -2.12, .66),
        (31.48, 2.02, -2.31, .46), (32.70, 1.05, -2.49, .26),
        (33.19, .16, -2.63, .07),
    )
    ring = 68 if builder.ultra else 42
    angles = [2 * pi * i / ring for i in range(ring)]
    vertices = [(width * cos(angle), builder.y(d), z + height * sin(angle))
                for d, width, z, height in sections for angle in angles]
    faces = builder.strips(len(sections), ring)
    faces.extend((tuple(reversed(range(ring))), tuple(range(len(vertices) - ring, len(vertices)))))
    builder.mesh("Fuselage", "767 wing-to-body fairing", vertices, faces, ["belly"], closed=True)

    for side, label in ((-1, "Port"), (1, "Starboard")):
        x, d, z, length, radius = builder.spec["engines"][0]
        center = (side * x, builder.y(d), z)
        engine = builder.parts["Engine"].objects
        cowl_name = f"{label} engine 1 nacelle and bypass duct"
        bpy.data.objects.remove(engine[cowl_name], do_unlink=True)
        cowl = (
            (0, .897, 0), (-.014, .934, 0), (-.009, .971, 0), (.027, .984, 1),
            (.120, 1, 1), (.262, 1, 1), (.421, .987, 1), (.575, .968, 1),
            (.715, .934, 1), (.840, .894, 1), (.922, .857, 0), (.985, .834, 0),
            (1, .818, 0), (1, .764, 2), (.910, .757, 2), (.790, .766, 2),
            (.661, .790, 2), (.530, .824, 2), (.389, .865, 2), (.285, .891, 2),
            (.160, .900, 2), (.065, .898, 0), (0, .897, 0),
        )
        builder.revolved("Engine", cowl_name, center,
                         [(p * length, r * radius, material) for p, r, material in cowl],
                         ["metal", "paint", "dark"])
        # The shorter CF6 duct has a tighter fan row and a separate turbine cowl.
        fan = engine[f"{label} engine 1 swept fan blades"]
        for vertex in fan.data.vertices:
            vertex.co.x = center[0] + (vertex.co.x - center[0]) * 1.085
            vertex.co.z = z + (vertex.co.z - z) * 1.085
        exhaust = (side * x, builder.y(d + length), z + .04)
        core = ((-.66, .649, 2), (-.26, .643, 2), (.11, .612, 0), (.54, .556, 0),
                (.95, .477, 0), (1.31, .417, 0), (1.35, .388, 1), (1.21, .364, 1),
                (.77, .382, 1), (-.66, .649, 2))
        builder.revolved("Engine", f"{label} CF6 hot-stream nozzle", exhaust,
                         [(p, r * radius, m) for p, r, m in core], ["metal", "dark", "wing"])
        plug = ((-.50, .067, 1), (.36, .25, 0), (1.02, .207, 0), (1.48, .145, 0),
                (1.81, .063, 0), (1.88, .004, 1))
        builder.revolved("Engine", f"{label} CF6 turbine plug", exhaust,
                         [(p, r * radius, m) for p, r, m in plug], ["fan", "dark"])

        x, d, radius, _, _ = builder.spec["gear"][1]
        height = builder.ground + radius * 1.21
        offset = builder.spec["gear_axle_spacing"][1] / 2
        points = [(side * x, builder.y(d) + dy, height) for dy in (-offset, offset)]
        builder.tubes("Gear", f"{label} two-axle truck beam", points, .13, "metal", 14 if builder.ultra else 10)

    builder.revolved("Fuselage", "Tail-cone APU exhaust", (0, builder.y(53.36), .77),
                     ((0, .10, 0), (.33, .079, 0), (.36, .061, 1), (.25, .055, 1), (0, .10, 0)),
                     ["metal", "dark"])
