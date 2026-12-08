"""Airbus A380-800 with Trent 900 nacelles and a full-length double deck."""

from math import cos, pi, sin


SPEC = {
    "name": "Airbus A380-800",
    "length": 72.72,
    "span": 79.75,
    "height": 24.09,
    "diameter": 7.14,
    "sources": [
        {
            "title": "Airbus A380 | Aircraft overview",
            "url": "https://www.airbus.com/en/products-services/commercial-aircraft/passenger-aircraft/a380",
            "evidence": "Manufacturer overview confirms a full double deck, approximately 73 m overall length and nearly 80 m wingspan.",
        },
        {
            "title": "Airbus A380 Aircraft Characteristics, December 2026, figs 2-2-0-991-001-A01, 2-12-0-991-009-A01, and 7-2-0-991-003-A01",
            "url": "https://mediaassets.airbus.com/pm_38_947_947448-2ahmdopq8d.pdf?fileName=airbus-commercial-aircraft-ac-a380-dec-2026.pdf",
            "evidence": "Three-view contours, 79.75 m span, 7.14 m fuselage width, 30.37 m tailplane span, Trent 900 nacelle profiles and the 22-wheel gear footprint.",
        },
    ],
    "notes": [
        "Overall dimensions follow the catalog datum. Airbus’s airport-planning side-view projection is 72.73 m and varies with aircraft weight and attitude.",
        "Double passenger decks, five main-deck and three upper-deck exits per side, two wing bogies, and two three-axle body bogies.",
        "Small tip fences extend above and below the wing. Four Trent 900s use separate inboard and outboard stations.",
        "Fuselage, wing and empennage station curves follow the Airbus planning three-view. Airfoil thickness and flap-track cowling profiles are visual approximations.",
    ],
    # Distance from nose, half-width, crown, keel, widest-section height.
    "body": (
        (0.00, 0.00, -1.79, -1.79, -1.79),
        (.17, .42, -1.32, -2.14, -1.66),
        (.44, .77, -.95, -2.42, -1.48),
        (.81, 1.10, -.45, -2.68, -1.33),
        (1.21, 1.41, -.02, -2.95, -1.16),
        (1.73, 1.68, .36, -3.15, -.95),
        (2.32, 1.91, .76, -3.31, -.77),
        (3.20, 2.25, 1.52, -3.51, -.59),
        (4.10, 2.48, 2.21, -3.69, -.42),
        (5.12, 2.72, 2.79, -3.84, -.27),
        (6.38, 2.97, 3.26, -3.95, -.11),
        (7.62, 3.13, 3.58, -4.02, .00),
        (9.18, 3.32, 3.86, -4.13, .04),
        (10.83, 3.45, 4.02, -4.17, .04),
        (13.35, 3.56, 4.19, -4.22, .04),
        (15.25, 3.57, 4.20, -4.21, .04),
        (24.48, 3.57, 4.20, -4.23, .04),
        (34.14, 3.57, 4.20, -4.24, .04),
        (44.58, 3.57, 4.20, -4.21, .04),
        (48.39, 3.50, 4.20, -3.81, .10),
        (52.11, 3.39, 4.16, -3.28, .20),
        (54.23, 3.18, 4.03, -2.96, .31),
        (56.28, 2.89, 3.82, -2.55, .44),
        (58.39, 2.49, 3.60, -2.11, .58),
        (60.30, 2.05, 3.35, -1.67, .71),
        (62.42, 1.57, 3.05, -1.15, .86),
        (64.66, 1.12, 2.78, -.59, 1.02),
        (66.61, .77, 2.52, -.05, 1.19),
        (68.26, .50, 2.20, .47, 1.28),
        (69.57, .27, 1.93, .91, 1.36),
        (70.17, .13, 1.65, 1.14, 1.40),
        (70.40, 0.00, 1.42, 1.42, 1.42),
    ),
    # Semi-span, leading-edge station, chord, elevation, thickness/chord.
    "wing": (
        (0.00, 15.74, 22.74, -2.72, .145),
        (3.57, 18.54, 18.83, -2.27, .138),
        (5.00, 19.90, 17.11, -1.92, .134),
        (7.00, 21.61, 15.54, -1.58, .128),
        (9.36, 23.56, 13.84, -1.19, .123),
        (12.00, 25.66, 13.22, -.81, .116),
        (13.49, 27.04, 12.58, -.64, .112),
        (14.80, 28.11, 11.97, -.49, .110),
        (17.65, 30.29, 11.02, -.20, .104),
        (21.87, 33.35, 9.56, .20, .096),
        (25.70, 36.16, 8.47, .53, .090),
        (29.00, 38.76, 7.49, .79, .086),
        (33.00, 41.56, 6.42, 1.10, .080),
        (36.00, 43.81, 5.46, 1.32, .074),
        (38.00, 45.35, 4.80, 1.48, .070),
        (39.00, 46.32, 4.28, 1.55, .064),
        (39.57, 46.92, 3.89, 1.60, .055),
        (39.875, 47.25, 3.56, 1.62, .045),
    ),
    "tail": (
        (0.00, 55.83, 14.39, 1.62, .125),
        (1.68, 57.12, 11.86, 1.70, .114),
        (3.05, 59.01, 10.23, 1.81, .108),
        (5.65, 61.06, 8.87, 2.03, .098),
        (8.25, 63.10, 7.52, 2.26, .088),
        (10.70, 65.04, 6.20, 2.47, .078),
        (12.75, 66.71, 5.22, 2.65, .067),
        (14.25, 68.02, 4.50, 2.78, .056),
        (15.185, 68.94, 3.78, 2.85, .045),
    ),
    "fin": (
        (2.82, 53.94, 13.08, .120),
        (3.63, 54.35, 12.26, .114),
        (4.02, 55.29, 11.28, .108),
        (6.12, 57.66, 9.73, .101),
        (9.04, 60.57, 8.14, .091),
        (12.07, 63.60, 6.52, .082),
        (14.92, 66.35, 4.91, .072),
        (16.99, 68.06, 4.28, .059),
        (17.64, 68.76, 3.96, .050),
    ),
    # The lip extends 0.016 engine lengths ahead of each mesh station.
    "engines": (
        (14.80, 22.36, -3.32, 8.06, 1.88),
        (25.70, 30.07, -2.12, 7.88, 1.88),
    ),
    "fan_blades": 24,
    "windows": (
        (7.92, 15.08, .65, -.37),
        (17.90, 31.11, .64, -.37),
        (33.95, 44.78, .64, -.36),
        (47.92, 52.61, .65, -.35),
        (13.05, 19.03, .66, 2.44),
        (22.47, 38.59, .65, 2.44),
        (41.79, 47.29, .66, 2.44),
        (50.71, 53.76, .64, 2.44),
    ),
    "window_size": (.26, .37),
    "doors": (
        (6.44, -.38, 1.18, 2.06),
        (16.54, -.38, 1.24, 2.06),
        (32.63, -.37, 1.19, 2.07),
        (46.69, -.36, 1.24, 2.09),
        (53.75, -.35, 1.18, 2.07),
        (20.92, 2.42, 1.14, 1.98),
        (40.31, 2.42, 1.14, 1.98),
        (49.21, 2.42, 1.14, 1.98),
    ),
    "cargo": (
        (13.25, -2.48, 2.69, 1.66),
        (48.31, -2.31, 2.72, 1.57),
        (53.06, -1.79, 1.16, .92),
    ),
    "cockpit": False,
    "gear": (
        (0.00, 4.97, .525, 1, 1.05),
        (6.228, 33.58, .700, 2, 1.70),
        (2.632, 36.85, .700, 3, 1.70),
    ),
    "gear_axle_spacing": (0, 1.70, 1.55),
}


def details(builder):
    """Build the flight-deck panes, wingtip fences and flap-track fairings."""
    from windshield import windshields

    # Separate front, side and rear panes. Paint between their seals stays white.
    windshields(builder, (
        ((1.79, 87), (2.21, 87.5), (2.60, 70), (2.59, 66.5),
         (2.26, 61.5), (2.16, 64)),
        ((2.34, 58), (2.70, 64.5), (2.93, 61), (3.06, 55),
         (3.05, 43.5), (2.95, 42), (2.65, 48)),
        ((3.13, 53.5), (3.28, 52.5), (3.57, 47), (3.69, 43),
         (3.65, 36.5), (3.39, 37), (3.13, 41)),
    ))

    for side, label in [(-1, "Port"), (1, "Starboard")]:
        # Stations describe the aerodynamic plate in side elevation. Its outboard
        # face is inside the published geometric span, with a thin rolled root.
        contour = (
            (47.24, 1.61), (47.98, 2.27), (49.17, 2.73), (50.17, 2.74),
            (50.69, 2.66), (50.44, 2.24), (50.29, 1.65), (50.54, .98),
            (50.89, .44), (50.45, .37), (49.70, .51), (48.91, .90), (47.88, 1.28),
        )
        count = len(contour)
        vertices = [
            (side * x, builder.y(d), z)
            for x in (39.77, 39.86)
            for d, z in contour
        ]
        faces = [(i, (i + 1) % count, (i + 1) % count + count, i + count)
                 for i in range(count)]
        faces.extend([tuple(range(count - 1, -1, -1)), tuple(range(count, count * 2))])
        builder.mesh("Wing", f"{label} wingtip fence", vertices, faces,
                     ["paint", "metal"], [1] * count + [0, 0], closed=True)

        for index, (x, start, length, z, radius) in enumerate((
            (9.36, 32.67, 6.16, -1.87, .40),
            (13.49, 34.99, 5.85, -1.43, .42),
            (17.65, 37.00, 5.72, -1.04, .40),
            (21.87, 38.89, 6.19, -.70, .34),
            (25.97, 41.09, 5.67, -.29, .27),
        ), 1):
            profile = ((0, .02, 0), (.12, .59, 0), (.28, .99, 0), (.45, 1, 0),
                       (.59, .88, 0), (.76, .61, 0), (.92, .27, 0), (1, .015, 0))
            builder.revolved("Wing", f"{label} flap-track fairing {index}",
                             (side * x, builder.y(start), z),
                             [(s * length, width * radius, material)
                              for s, width, material in profile], ["belly"])

    # The broad center-section fairing wraps both wing roots and main gear bays.
    rows = (
        (15.72, .06, -2.97, .06), (17.28, 2.24, -2.80, .53),
        (20.40, 3.61, -2.64, 1.01), (24.52, 4.19, -2.62, 1.37),
        (29.44, 4.34, -2.61, 1.70), (33.46, 4.34, -2.62, 1.71),
        (36.49, 4.14, -2.65, 1.62), (39.25, 3.69, -2.70, 1.48),
        (42.18, 2.90, -2.76, 1.22), (45.11, 1.53, -2.85, .68),
        (46.89, .05, -2.91, .05),
    )
    columns = 88 if builder.ultra else 56
    rings = []
    for station, width, center, radius in rows:
        rings.extend(
            (width * cos(2 * pi * j / columns), builder.y(station),
             center + radius * sin(2 * pi * j / columns))
            for j in range(columns)
        )
    faces = builder.strips(len(rows), columns)
    faces.extend([tuple(range(columns - 1, -1, -1)),
                  tuple(range(len(rings) - columns, len(rings)))])
    builder.mesh("Fuselage", "Wing-body and landing gear fairing", rings, faces,
                 ["belly"], closed=True)
