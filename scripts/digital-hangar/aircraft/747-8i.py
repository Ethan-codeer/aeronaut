"""Boeing 747-8 Intercontinental exterior with four GEnx-2B engines."""

from math import cos, pi, sin

from windshield import windshields


# Three individual panes on the starboard upper deck, from the centreline outward.
WINDSHIELDS = (
    ((4.42, 89), (4.59, 75), (4.95, 63), (5.37, 73), (4.98, 89)),
    ((5.03, 62), (5.54, 52), (5.89, 65), (5.44, 72)),
    ((5.63, 51), (6.23, 47), (6.28, 58), (5.97, 64)),
)


SPEC = {
    "name": "Boeing 747-8 Intercontinental",
    "length": 76.25,
    "span": 68.40,
    "height": 19.36,
    "diameter": 6.50,
    "sources": [
        {
            "title": "Boeing 747-8 Airplane Characteristics for Airport Planning, Rev E, sections 2.2.2–2.7.1",
            "url": "https://www.boeing.com/content/dam/boeing/v2/airports/acaps/747-8_Rev_E.pdf",
            "evidence": "Passenger three-view confirms 76.25 m overall length, 68.40 m span, 6.50 m cabin shell, 21.99 m tailplane span, four engines, five gear assemblies, and main-deck door positions. Height 19.36 m is within Boeing's 18.97–19.51 m ground clearance range.",
        },
        {
            "title": "GE Aerospace GEnx engine technical specifications",
            "url": "https://www.geaerospace.com/commercial/aircraft-engines/genx",
            "evidence": "GEnx-2B has a 104.7 in fan and 18 composite fan blades.",
        },
    ],
    "notes": [
        "The Intercontinental passenger nose and stretched upper deck are one continuous pressure shell with separate upper- and main-deck glazing rows.",
        "The model uses four GEnx-2B nacelles with scalloped bypass nozzles and a twin-wheel nose gear, plus two four-wheel wing and two four-wheel body bogies.",
        "The raked wing extension and raised horizontal tailplane follow the airport planning three-view in the clean, parked configuration.",
        "Airfoil sections, local fairings, window placement, and small exterior fittings are visual approximations.",
    ],
    # Distance from nose, half-width, crown, keel, height of widest section.
    "body": (
        (0.00, 0, .04, .04, .04),
        (.12, .39, .39, -.30, .06),
        (.35, .65, .72, -.61, .07),
        (.68, .91, 1.02, -.89, .08),
        (1.18, 1.19, 1.37, -1.23, .09),
        (1.95, 1.53, 1.77, -1.59, .09),
        (2.95, 1.88, 2.25, -1.98, .05),
        (3.90, 2.16, 2.73, -2.30, .04),
        (4.65, 2.35, 3.18, -2.52, .03),
        (5.28, 2.52, 3.68, -2.66, .02),
        (6.08, 2.69, 4.05, -2.80, .01),
        (7.02, 2.86, 4.31, -2.92, .00),
        (8.25, 3.01, 4.41, -3.08, .00),
        (9.44, 3.12, 4.43, -3.18, .00),
        (11.36, 3.22, 4.43, -3.31, .00),
        (13.25, 3.25, 4.43, -3.38, .00),
        (20.85, 3.25, 4.43, -3.39, .00),
        (23.70, 3.25, 4.38, -3.39, .00),
        (26.22, 3.25, 4.23, -3.39, .00),
        (28.67, 3.25, 4.03, -3.39, .00),
        (31.16, 3.25, 3.77, -3.39, .00),
        (33.48, 3.25, 3.50, -3.39, .00),
        (35.66, 3.25, 3.39, -3.39, .00),
        (47.80, 3.25, 3.39, -3.39, .00),
        (51.63, 3.25, 3.39, -3.36, .01),
        (55.24, 3.24, 3.40, -3.22, .05),
        (58.10, 3.19, 3.46, -2.94, .12),
        (60.75, 3.04, 3.48, -2.49, .24),
        (63.30, 2.76, 3.43, -1.99, .40),
        (65.77, 2.36, 3.37, -1.52, .53),
        (67.82, 1.90, 3.42, -1.03, .70),
        (69.87, 1.42, 3.48, -.54, .96),
        (71.75, .93, 3.52, -.08, 1.31),
        (72.86, .65, 3.41, .33, 1.58),
        (73.63, .44, 3.18, .85, 1.87),
        (74.05, .26, 2.85, 1.48, 2.13),
        (74.22, 0, 2.22, 2.22, 2.22),
    ),
    # Spanwise station, leading edge, chord, vertical datum, thickness ratio.
    "wing": (
        (0, 22.10, 15.34, -1.38, .142),
        (3.25, 24.42, 13.58, -1.20, .138),
        (4.25, 25.38, 13.08, -1.17, .135),
        (7.05, 28.17, 11.26, -1.06, .126),
        (9.86, 31.04, 9.34, -.90, .118),
        (11.93, 33.04, 7.34, -.77, .110),
        (13.18, 34.23, 6.67, -.68, .104),
        (15.15, 35.98, 6.19, -.52, .098),
        (18.04, 38.60, 5.55, -.32, .091),
        (21.18, 41.31, 4.83, -.09, .083),
        (24.20, 44.03, 3.94, .14, .077),
        (27.26, 46.51, 3.48, .38, .072),
        (29.40, 48.36, 2.91, .51, .069),
        (31.18, 50.10, 2.45, .59, .063),
        (32.08, 51.16, 2.17, .63, .057),
        (32.87, 52.31, 1.70, .68, .051),
        (33.55, 53.63, 1.16, .72, .045),
        (34.02, 54.70, .53, .77, .038),
        (34.20, 55.21, .13, .79, .036),
    ),
    "tail": (
        (0, 62.20, 8.56, 1.94, .112),
        (1.97, 63.61, 7.64, 2.20, .107),
        (3.20, 64.61, 7.09, 2.32, .101),
        (5.10, 66.38, 5.75, 2.51, .095),
        (7.40, 68.57, 4.65, 2.72, .085),
        (9.37, 70.60, 3.88, 2.94, .073),
        (10.62, 72.00, 3.56, 3.07, .063),
        (10.995, 72.63, 3.27, 3.12, .048),
    ),
    "fin": (
        (2.93, 58.25, 14.13, .104),
        (3.46, 59.05, 13.08, .100),
        (3.78, 60.61, 11.37, .096),
        (4.45, 62.02, 10.20, .091),
        (5.80, 63.57, 9.28, .086),
        (8.00, 66.16, 7.65, .078),
        (10.25, 68.78, 6.02, .070),
        (12.26, 70.88, 4.82, .061),
        (13.37, 72.09, 4.07, .050),
        (13.58, 72.37, 3.88, .047),
    ),
    "engines": ((11.93, 27.25, -3.26, 5.24, 1.61), (21.18, 35.66, -2.11, 5.24, 1.61)),
    "chevrons": 12,
    "fan_blades": 18,
    "windows": (
        (1.38, 8.54, .515, .30),
        (10.70, 21.91, .515, .30),
        (23.93, 27.53, .515, .30),
        (28.76, 33.71, .975, .30),
        (35.73, 45.34, .515, .30),
        (47.48, 59.96, .515, .30),
        (9.64, 14.15, .515, 3.05),
        (16.26, 26.25, .515, 3.05),
    ),
    "window_size": (.25, .37),
    "doors": (
        (9.50, .30, 1.19, 1.93), (22.90, .30, 1.19, 1.93),
        (34.70, .30, 1.19, 1.93), (46.30, .30, 1.19, 1.93),
        (60.80, .30, 1.19, 1.93), (15.34, 3.03, 1.01, 1.80),
    ),
    "cargo": ((13.76, -1.96, 2.79, 1.62), (50.67, -1.96, 2.79, 1.62),
              (54.28, -1.85, 1.17, .98)),
    "cockpit": False,
    "gear": ((0, 7.74, .50, 1, .89), (5.495, 34.33, .65, 2, .99), (1.915, 37.40, .65, 2, .99)),
}


def details(builder):
    """Add the upper-deck glazing and the wing-body landing gear fairing."""
    windshields(builder, WINDSHIELDS)

    sections = (
        (20.8, .02, -2.91, .02), (22.15, 1.75, -2.77, .48),
        (24.28, 2.86, -2.46, .92), (27.26, 3.73, -2.24, 1.23),
        (31.8, 4.18, -2.17, 1.30), (36.6, 4.06, -2.18, 1.30),
        (40.35, 3.47, -2.40, 1.05), (43.6, 2.79, -2.64, .79),
        (45.65, 1.77, -2.78, .60), (47.0, .02, -2.98, .02),
    )
    ring = 80 if builder.ultra else 48
    angles = [2 * pi * index / ring for index in range(ring)]
    vertices = [(width * cos(angle), builder.y(d), z + height * sin(angle))
                for d, width, z, height in sections for angle in angles]
    faces = builder.strips(len(sections), ring)
    faces.extend((tuple(reversed(range(ring))), tuple(range(len(vertices) - ring, len(vertices)))))
    builder.mesh("Fuselage", "Wing-body and landing gear fairing", vertices, faces, ["belly"], closed=True)
