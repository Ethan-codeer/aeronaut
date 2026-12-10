"""Boeing 777-300ER exterior in its GE90-115B configuration."""

from math import cos, pi, sin

import bpy

from geometry import interpolate
from windshield import windshields


WINDSHIELDS = (
    ((1.42, 88), (1.52, 69), (1.87, 57), (2.35, 65), (2.32, 88)),
    ((1.93, 56), (2.33, 43), (2.65, 42), (2.88, 50), (2.43, 64)),
    ((2.70, 41), (3.15, 36), (3.47, 37), (3.40, 47), (2.94, 49)),
)

SPEC = {
    "name": "Boeing 777-300ER",
    "length": 73.86,
    "span": 64.80,
    "height": 18.50,
    "diameter": 6.20,
    "sources": [
        {
            "title": "Boeing 777-200LR/-300ER/777F Airplane Characteristics for Airport Planning, Rev G, sections 2.2.2, 2.3.2, 2.7 and 7.3",
            "url": "https://www.boeing.com/content/dam/boeing/v2/airports/acaps/777-200LR-300ER-F_Rev_G.pdf",
            "evidence": "Boeing's three-view gives 73.86 m overall length, 73.08 m fuselage length, 64.80 m span, 6.20 m shell width and depth, 21.53 m tail span, 10.97 m main gear span, 31.22 m wheelbase and an inlet at station 25.76 m. The model uses 18.50 m for nominal height within the published parked range.",
        },
        {
            "title": "GE Aerospace GE90 engine, GE90-115B product and installation",
            "url": "https://www.geaerospace.com/commercial/aircraft-engines/ge90",
            "evidence": "GE confirms the GE90-115B installation on the 777-300ER and shows its nacelle and composite fan arrangement.",
        },
        {
            "title": "Swiss 777-300ER exterior at Geneva, Wikimedia Commons photograph",
            "url": "https://commons.wikimedia.org/wiki/File:Boeing_777-300ER,_Geneva_Airport,_Le_Grand-Saconnex_(BL7C0540).jpg",
            "evidence": "Reference for cockpit framing, nacelle silhouette and three-axle main gear; no image content is included in the model.",
        },
    ],
    "notes": [
        "The 777-300ER has a full-diameter single-deck pressure shell, six cockpit panes and a broad tapered tail cone.",
        "The 64.80 m swept wing includes independently editable raked tips, with no upright winglets.",
        "The GE90-115B installation has an enlarged round inlet, a 22-blade fan, a smooth bypass lip and a separate hot-stream nozzle.",
        "Each main bogie has three axles and six wheels. Five cabin door pairs distinguish the passenger -300ER model.",
        "Skin stations and wing outlines were sampled from Boeing reference views. Airfoil thickness, parked flex, detailed seals and internal shapes are visual approximations.",
    ],
    # Longitudinal station, half-width, crown, keel, widest-section Z.
    "body": (
        (0, 0, -.74, -.74, -.74),
        (.17, .37, -.26, -1.22, -.72),
        (.43, .65, .08, -1.47, -.67),
        (.83, .96, .36, -1.67, -.64),
        (1.33, 1.21, .70, -1.90, -.57),
        (1.88, 1.47, 1.07, -2.12, -.48),
        (2.62, 1.74, 1.41, -2.32, -.40),
        (3.48, 2.01, 1.76, -2.53, -.33),
        (4.50, 2.30, 2.10, -2.73, -.24),
        (5.75, 2.58, 2.45, -2.90, -.15),
        (7.05, 2.85, 2.76, -3.02, -.07),
        (8.52, 3.04, 3.00, -3.08, -.02),
        (9.88, 3.10, 3.10, -3.10, 0),
        (27.00, 3.10, 3.10, -3.10, 0),
        (40.00, 3.10, 3.10, -3.10, 0),
        (54.22, 3.10, 3.10, -3.10, 0),
        (55.50, 3.08, 3.09, -3.04, .02),
        (57.55, 2.96, 3.09, -2.78, .07),
        (59.80, 2.77, 3.04, -2.34, .15),
        (62.08, 2.53, 2.97, -1.84, .24),
        (64.38, 2.20, 2.69, -1.29, .38),
        (66.54, 1.77, 2.39, -.76, .53),
        (68.52, 1.33, 2.10, -.27, .67),
        (70.18, .88, 1.96, .13, .80),
        (71.53, .57, 1.87, .46, .93),
        (72.43, .30, 1.76, .65, 1.03),
        (72.87, .13, 1.57, .78, 1.10),
        (73.08, 0, 1.12, 1.12, 1.12),
    ),
    # Semispan, leading edge, chord, parked elevation, thickness ratio.
    "wing": (
        (0, 24.58, 15.55, -1.77, .164),
        (3.10, 26.89, 13.24, -1.71, .151),
        (4.41, 27.93, 12.20, -1.57, .144),
        (6.20, 29.12, 11.01, -1.35, .138),
        (7.69, 30.11, 10.02, -1.18, .132),
        (9.61, 31.53, 8.70, -.95, .121),
        (11.36, 32.79, 7.94, -.77, .110),
        (13.64, 34.28, 7.34, -.51, .102),
        (16.02, 35.86, 6.55, -.26, .097),
        (19.10, 38.05, 5.46, .08, .090),
        (21.97, 39.93, 4.56, .41, .081),
        (24.55, 41.72, 3.77, .73, .075),
        (27.23, 43.40, 3.08, 1.07, .065),
        (29.22, 44.79, 2.48, 1.36, .056),
        (30.01, 45.39, 2.38, 1.49, .055),
        (30.70, 45.78, 2.38, 1.63, .050),
        (31.50, 46.58, 2.08, 1.82, .048),
        (32.03, 47.53, 1.33, 2.00, .044),
        (32.27, 48.23, .82, 2.09, .040),
        (32.40, 48.80, .34, 2.13, .038),
    ),
    "tail": (
        (0, 62.55, 8.54, .62, .123),
        (1.24, 63.55, 7.96, .76, .119),
        (2.20, 64.50, 7.43, .92, .112),
        (3.43, 65.62, 6.71, 1.11, .105),
        (5.20, 67.12, 5.83, 1.39, .094),
        (7.38, 68.98, 4.69, 1.73, .083),
        (9.20, 70.49, 3.73, 2.00, .072),
        (10.30, 71.40, 2.70, 2.16, .059),
        (10.67, 72.05, 1.81, 2.21, .051),
        (10.765, 72.56, 1.07, 2.23, .047),
    ),
    "fin": (
        (2.23, 58.61, 10.33, .120),
        (3.02, 60.04, 9.17, .111),
        (3.43, 61.39, 7.96, .102),
        (4.12, 62.48, 7.13, .093),
        (5.61, 63.90, 6.25, .086),
        (7.39, 65.65, 5.13, .078),
        (9.11, 67.40, 4.10, .067),
        (11.03, 69.32, 2.92, .059),
        (12.20, 70.52, 2.18, .048),
        (12.64, 71.11, 1.78, .042),
        (12.84, 71.71, 1.24, .037),
    ),
    "engines": ((9.61, 25.76, -2.79, 5.12, 1.98),),
    "fan_blades": 22,
    "windows": (
        (8.03, 15.52, .52, .48), (18.05, 31.93, .52, .48),
        (33.91, 44.85, .52, .48), (47.30, 58.87, .52, .48),
    ),
    "window_size": (.235, .34),
    "doors": (
        (6.75, .44, 1.13, 1.91), (17.10, .44, 1.13, 1.91),
        (32.80, .44, 1.13, 1.91), (46.40, .44, 1.13, 1.91),
        (59.70, .44, 1.13, 1.91),
    ),
    "cargo": ((11.78, -1.60, 2.68, 1.78), (51.38, -1.61, 2.68, 1.76), (56.49, -1.46, 1.06, 1.11)),
    "cockpit": False,
    "gear": ((0, 5.89, .546, 1, .90), (5.485, 37.11, .660, 3, 1.43)),
    "gear_axle_spacing": (1, 1.48),
    "flap_track_fairings": (
        (7.36, 35.06, -1.70, 5.55, .65, .61),
        (10.77, 36.39, -1.33, 4.95, .55, .52),
        (14.04, 37.88, -1.05, 4.19, .45, .47),
        (18.86, 40.21, -.66, 3.42, .37, .35),
    ),
}


def details(builder):
    windshields(builder, WINDSHIELDS)

    # Blended belly fairing between the inner main bays and the pressure shell.
    sections = (
        (23.89, .16, -2.94, .06), (25.58, 1.35, -2.86, .31),
        (27.69, 2.73, -2.62, .64), (30.85, 3.40, -2.32, .94),
        (35.51, 3.80, -2.28, 1.06), (38.68, 3.68, -2.32, .97),
        (41.26, 2.92, -2.40, .75), (43.96, 1.92, -2.72, .42),
        (45.11, .16, -3.02, .05),
    )
    ring = 72 if builder.ultra else 44
    angles = [2 * pi * i / ring for i in range(ring)]
    vertices = [(width * cos(angle), builder.y(d), z + height * sin(angle))
                for d, width, z, height in sections for angle in angles]
    faces = builder.strips(len(sections), ring)
    faces.extend((tuple(reversed(range(ring))), tuple(range(len(vertices) - ring, len(vertices)))))
    builder.mesh("Fuselage", "777 wing-to-body fairing", vertices, faces, ["belly"], closed=True)

    wing = builder.spec["wing"]
    split_station = 30.08
    split_section = (split_station, *interpolate(wing, split_station))
    root_wing = tuple(row for row in wing if row[0] < split_station) + (split_section,)
    tip_wing = (split_section,) + tuple(row for row in wing if row[0] > split_station)

    for side, label in ((-1, "Port"), (1, "Starboard")):
        # Keep the common hinge geometry and split the wing skin at the raked extension.
        bpy.data.objects.remove(builder.parts["Wing"].objects[f"{label} wing"], do_unlink=True)
        builder.foil("Wing", f"{label} wing", root_wing, side)
        builder.foil("Wing", f"{label} raked wingtip", tip_wing, side)

        x, d, z, length, radius = builder.spec["engines"][0]
        center = (side * x, builder.y(d), z)
        engine = builder.parts["Engine"].objects
        cowl_name = f"{label} engine 1 nacelle and bypass duct"
        bpy.data.objects.remove(engine[cowl_name], do_unlink=True)
        # GE90 bypass nacelle with a full shoulder and rounded, smooth exhaust lip.
        cowl = (
            (0, .850, 0), (-.017, .909, 0), (-.012, .954, 0), (.020, .974, 1),
            (.075, .993, 1), (.178, 1, 1), (.298, .997, 1), (.437, .975, 1),
            (.570, .932, 1), (.702, .872, 1), (.815, .803, 1), (.910, .745, 0),
            (.976, .712, 0), (1, .698, 0), (1, .651, 2), (.930, .642, 2),
            (.820, .647, 2), (.690, .689, 2), (.559, .735, 2), (.421, .782, 2),
            (.306, .833, 2), (.177, .851, 2), (.071, .852, 0), (0, .850, 0),
        )
        builder.revolved("Engine", cowl_name, center,
                         [(p * length, r * radius, material) for p, r, material in cowl],
                         ["metal", "paint", "dark"])
        fan = engine[f"{label} engine 1 swept fan blades"]
        for vertex in fan.data.vertices:
            vertex.co.x = center[0] + (vertex.co.x - center[0]) * 1.024
            vertex.co.z = z + (vertex.co.z - z) * 1.024

        core = ((-.46, .555, 1), (-.08, .520, 0), (.32, .467, 0),
                (.65, .400, 0), (.70, .373, 1), (.58, .344, 1),
                (.25, .358, 1), (-.46, .555, 1))
        exit_center = (side * x, builder.y(d + length), z)
        builder.revolved("Engine", f"{label} GE90 hot-stream nozzle", exit_center,
                         [(p, r * radius, m) for p, r, m in core], ["metal", "dark"])
        plug = ((-.44, .10, 1), (.11, .233, 0), (.55, .196, 0),
                (.94, .138, 0), (1.28, .060, 0), (1.34, .004, 1))
        builder.revolved("Engine", f"{label} GE90 turbine plug", exit_center,
                         [(p, r * radius, m) for p, r, m in plug], ["fan", "dark"])

        x, d, radius, _, _ = builder.spec["gear"][1]
        height = builder.ground + radius * 1.20
        offset = builder.spec["gear_axle_spacing"][1]
        points = [(side * x, builder.y(d) + dy, height) for dy in (-offset, 0, offset)]
        builder.tubes("Gear", f"{label} three-axle truck beam", points, .16, "metal", 14 if builder.ultra else 10)

    builder.revolved("Fuselage", "Tail-cone APU exhaust", (0, builder.y(72.74), 1.11),
                     ((0, .11, 0), (.24, .097, 0), (.27, .068, 1), (.18, .061, 1), (0, .11, 0)),
                     ["metal", "dark"])
