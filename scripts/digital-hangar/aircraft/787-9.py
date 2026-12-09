"""Boeing 787-9 Dreamliner exterior with GEnx-1B nacelles."""

from math import atan2, cos, pi, sin

from windshield import windshields


# Two individual panes on the starboard side, from the centreline outward.
WINDSHIELDS = (
    ((1.46, 88), (1.55, 73), (1.97, 53), (2.52, 59), (2.20, 88)),
    ((2.05, 52), (2.42, 42), (2.98, 34), (3.34, 34), (3.44, 42),
     (3.17, 47), (2.61, 58)),
)


SPEC = {
    "name": "Boeing 787-9 Dreamliner",
    "length": 62.81,
    "span": 60.12,
    "height": 17.02,
    "diameter": 5.77,
    "sources": [
        {
            "title": "Boeing 787 Airplane Characteristics for Airport Planning, Rev Q, sections 2.2.2–2.7.1",
            "url": "https://www.boeing.com/content/dam/boeing/v2/airports/acaps/787_ACAP_Rev_Q.pdf",
            "evidence": "The 787-9 three-view confirms 62.81 m overall length, 62.00 m fuselage length, 60.12 m span, 17.02 m height, 5.77 m shell width, 5.94 m shell height, 19.81 m tailplane span, and GEnx inlet and landing gear positions.",
        },
        {
            "title": "GE Aerospace GEnx engine technical specifications",
            "url": "https://www.geaerospace.com/commercial/aircraft-engines/genx",
            "evidence": "GEnx-1B has a 111.1 in fan and 18 composite fan blades.",
        },
    ],
    "notes": [
        "The long, sloped flight-deck nose and upswept tail cone follow the 787-9 side profile.",
        "The high-aspect-ratio wing uses continuous spanwise dihedral and a curved raked tip. Tip clearance follows Boeing's parked range.",
        "The GEnx-1B installation has a scalloped bypass nozzle, an aft core exhaust, and separate wing pylons.",
        "Airfoil sections, precise scallop shape, window placement, and small fittings are visual approximations.",
    ],
    # Distance from nose, half-width, crown, keel, height of widest section.
    "body": (
        (0, 0, -1.16, -1.16, -1.16),
        (.13, .31, -.76, -1.49, -1.15),
        (.36, .52, -.49, -1.69, -1.12),
        (.67, .72, -.24, -1.85, -1.05),
        (1.07, .95, .12, -2.02, -.94),
        (1.57, 1.19, .55, -2.20, -.81),
        (2.15, 1.47, 1.00, -2.37, -.65),
        (2.79, 1.73, 1.47, -2.50, -.52),
        (3.48, 1.99, 1.85, -2.62, -.37),
        (4.39, 2.25, 2.19, -2.73, -.25),
        (5.54, 2.51, 2.53, -2.84, -.13),
        (6.77, 2.71, 2.76, -2.92, -.05),
        (8.01, 2.84, 2.91, -2.96, -.01),
        (9.62, 2.885, 2.97, -2.97, 0),
        (19.42, 2.885, 2.97, -2.97, 0),
        (29.48, 2.885, 2.97, -2.97, 0),
        (38.96, 2.885, 2.97, -2.97, 0),
        (45.92, 2.885, 2.97, -2.97, 0),
        (48.02, 2.83, 2.96, -2.83, .03),
        (50.42, 2.67, 2.89, -2.55, .10),
        (52.90, 2.40, 2.75, -2.07, .21),
        (54.94, 2.09, 2.57, -1.66, .29),
        (56.79, 1.65, 2.35, -1.13, .38),
        (58.27, 1.29, 2.13, -.73, .46),
        (59.38, 1.00, 1.88, -.34, .55),
        (60.30, .72, 1.60, -.01, .65),
        (61.02, .48, 1.27, .22, .71),
        (61.64, .28, 1.05, .43, .73),
        (62.00, 0, .75, .75, .75),
    ),
    # Spanwise station, leading edge, chord, static elevation, thickness ratio.
    "wing": (
        (0, 19.80, 14.14, -1.28, .146),
        (2.885, 21.54, 12.15, -1.10, .137),
        (4.18, 22.65, 11.11, -1.00, .129),
        (5.05, 23.56, 10.25, -.90, .125),
        (7.97, 25.70, 8.30, -.64, .117),
        (9.91, 27.09, 7.16, -.46, .110),
        (12.00, 28.49, 6.15, -.21, .106),
        (14.08, 29.94, 5.43, .04, .100),
        (16.95, 31.94, 4.68, .37, .095),
        (20.00, 34.02, 3.95, .73, .089),
        (23.00, 36.10, 3.29, 1.10, .083),
        (25.86, 38.13, 2.52, 1.46, .076),
        (27.42, 39.24, 1.98, 1.72, .069),
        (28.56, 40.32, 1.57, 1.98, .060),
        (29.28, 41.19, 1.15, 2.22, .053),
        (29.70, 42.00, .73, 2.46, .048),
        (29.94, 42.76, .36, 2.68, .042),
        (30.06, 43.24, .12, 2.80, .038),
    ),
    "tail": (
        (0, 52.66, 7.15, 1.12, .112),
        (1.81, 53.82, 6.09, 1.38, .107),
        (3.05, 54.99, 4.89, 1.50, .101),
        (4.60, 56.28, 4.32, 1.66, .094),
        (6.25, 57.85, 3.45, 1.84, .086),
        (7.96, 59.38, 2.67, 2.00, .075),
        (9.27, 60.58, 2.02, 2.16, .065),
        (9.905, 61.32, 1.49, 2.24, .050),
    ),
    "fin": (
        (2.25, 48.42, 9.22, .115),
        (2.92, 49.31, 8.44, .109),
        (3.21, 50.78, 7.08, .101),
        (3.78, 52.19, 5.94, .095),
        (5.30, 53.82, 5.03, .088),
        (7.70, 56.11, 3.73, .077),
        (10.10, 58.42, 2.85, .068),
        (11.56, 59.86, 2.05, .058),
        (12.02, 60.57, 1.54, .051),
        (12.25, 61.48, .76, .048),
    ),
    "engines": ((9.91, 20.80, -2.15, 5.55, 1.84),),
    "chevrons": 12,
    "fan_blades": 18,
    "windows": (
        (8.23, 13.26, .51, .75), (14.33, 17.03, .51, .75),
        (19.74, 34.54, .60, .75),
        (36.58, 47.92, .60, .75),
    ),
    "window_size": (.275, .46),
    "doors": ((6.30, .66, 1.06, 1.95), (18.36, .66, 1.06, 1.95),
              (35.43, .66, 1.06, 1.95), (49.66, .66, 1.06, 1.95)),
    "cargo": ((11.00, -1.47, 2.69, 1.70), (43.31, -1.47, 2.69, 1.70)),
    "cockpit": False,
    "gear": ((0, 5.41, .48, 1, .84), (4.90, 31.24, .69, 2, 1.22)),
}


def details(builder):
    """Add the glazing, compact wing-body fairing and turbine exhaust sections."""
    windshields(builder, WINDSHIELDS)

    sections = (
        (18.95, .02, -2.72, .02), (20.18, 1.48, -2.59, .37),
        (22.48, 2.57, -2.27, .76), (25.51, 3.30, -2.18, .90),
        (30.79, 3.35, -2.18, .90), (34.22, 2.95, -2.35, .74),
        (36.51, 2.15, -2.58, .49), (37.65, .02, -2.74, .02),
    )
    ring = 72 if builder.ultra else 44
    angles = [2 * pi * index / ring for index in range(ring)]
    vertices = [(width * cos(angle), builder.y(d), z + height * sin(angle))
                for d, width, z, height in sections for angle in angles]
    faces = builder.strips(len(sections), ring)
    faces.extend((tuple(reversed(range(ring))), tuple(range(len(vertices) - ring, len(vertices)))))
    builder.mesh("Fuselage", "Blended wing-body fairing", vertices, faces, ["belly"], closed=True)

    for side, label in ((-1, "Port"), (1, "Starboard")):
        # The inner turbine continues aft of the scalloped bypass duct.
        x, d, z, length, radius = builder.spec["engines"][0]
        center = (side * x, builder.y(d + length), z)
        core_profile = [(-.63, .67, 1), (-.16, .63, 0), (.24, .60, 0),
                        (.70, .51, 0), (.74, .45, 1), (.48, .43, 1),
                        (-.04, .44, 1), (-.63, .67, 1)]
        core = builder.revolved("Engine", f"{label} GEnx turbine exhaust nozzle", center,
                                [(p, r * radius, m) for p, r, m in core_profile], ["metal", "dark"])
        for vertex in core.data.vertices:
            tail = center[1] - vertex.co.y
            if tail > .48:
                angle = atan2(vertex.co.z - z, vertex.co.x - center[0])
                tooth = (1 + cos(12 * angle)) / 2
                vertex.co.y += .13 * tooth * (tail - .48) / .26
        builder.revolved("Engine", f"{label} GEnx turbine plug", center,
                         [(-.48, .12 * radius, 1), (.08, .27 * radius, 0),
                          (.53, .25 * radius, 0), (1.04, .16 * radius, 0),
                          (1.62, .02 * radius, 0), (1.66, .002, 1)], ["fan", "dark"])
