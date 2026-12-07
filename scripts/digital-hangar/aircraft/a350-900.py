"""Airbus A350-900 in the standard Trent XWB-84 configuration."""

from math import cos, pi, sin


SPEC = {
    "name": "Airbus A350-900",
    "length": 66.80,
    "span": 64.75,
    "height": 17.05,
    "diameter": 5.96,
    "sources": [
        {
            "title": "Airbus A350-900 | Dimensions",
            "url": "https://www.aircraft.airbus.com/en/aircraft/a350/a350-900",
            "evidence": "Overall length 66.80 m, geometric span 64.75 m, height 17.05 m, and main gear track 10.60 m.",
        },
        {
            "title": "Airbus A350 Aircraft Characteristics, July 2026, figs 2-2-0-991-001-A01 and 7-2-0-991-001-A01",
            "url": "https://mediaassets.airbus.com/pm_38_916_916746-gxtwm2qvq4.pdf?fileName=a350-aircraft-characteristics-airport-and-maintenance-planning.pdf",
            "evidence": "Three-view contours, 5.96 m planning shell width, 6.09 m shell height, 18.79 m tailplane span, engine positions, gear dimensions and tires.",
        },
    ],
    "notes": [
        "Standard A350-900 with 10.60 m main gear track and two four-wheel main bogies.",
        "The airport-planning drawing gives a 5.96 m shell width. Airbus lists a 5.94 m fuselage width on the product page.",
        "Station curves follow the planning three-view, including the 65.26 m fuselage shell, canted windscreen mask and blended swept winglets.",
        "Airfoil thickness, the wing-body fairing cross-sections, and small exterior fittings are visual approximations.",
    ],
    # Distance from nose, half-width, crown, keel, widest-section height.
    "body": (
        (0.00, 0.00, -1.42, -1.42, -1.42),
        (0.14, .45, -.88, -1.99, -1.44),
        (.44, .74, -.54, -2.14, -1.34),
        (.81, 1.00, -.22, -2.31, -1.24),
        (1.22, 1.22, .13, -2.45, -1.13),
        (1.73, 1.42, .55, -2.58, -1.01),
        (2.30, 1.64, 1.17, -2.71, -.84),
        (3.21, 1.91, 1.88, -2.85, -.68),
        (4.15, 2.16, 2.30, -2.94, -.49),
        (5.16, 2.40, 2.60, -3.01, -.36),
        (6.35, 2.63, 2.82, -3.04, -.21),
        (7.49, 2.79, 2.99, -3.04, -.11),
        (8.81, 2.91, 3.05, -3.04, -.04),
        (10.72, 2.98, 3.05, -3.04, 0),
        (19.56, 2.98, 3.05, -3.04, 0),
        (26.00, 2.98, 3.05, -3.04, 0),
        (35.20, 2.98, 3.05, -3.04, 0),
        (45.05, 2.98, 3.05, -3.04, 0),
        (49.34, 2.94, 3.05, -2.82, .03),
        (51.80, 2.80, 3.00, -2.39, .13),
        (53.76, 2.54, 2.93, -1.97, .29),
        (55.82, 2.17, 2.81, -1.49, .49),
        (57.93, 1.71, 2.66, -.99, .66),
        (60.07, 1.22, 2.46, -.44, .85),
        (62.12, .78, 2.15, .10, 1.03),
        (63.65, .54, 1.94, .49, 1.16),
        (64.60, .33, 1.70, .83, 1.23),
        (65.06, .16, 1.49, 1.09, 1.27),
        (65.26, 0.00, 1.30, 1.30, 1.30),
    ),
    # Semi-span, leading-edge station, chord, elevation, thickness/chord.
    "wing": (
        (0.00, 19.57, 17.70, -1.82, .137),
        (2.96, 22.11, 13.58, -1.36, .130),
        (4.00, 23.01, 12.72, -1.33, .125),
        (5.00, 23.79, 12.05, -1.22, .121),
        (7.86, 25.99, 9.85, -.97, .116),
        (10.50, 27.98, 8.10, -.74, .108),
        (12.75, 29.55, 7.43, -.54, .104),
        (15.00, 31.10, 6.76, -.34, .101),
        (17.02, 32.61, 6.47, -.16, .098),
        (20.00, 34.57, 5.23, .11, .093),
        (23.00, 36.70, 4.32, .39, .087),
        (26.00, 38.77, 3.55, .67, .083),
        (28.00, 40.12, 2.93, .88, .078),
        (29.50, 41.26, 2.49, 1.09, .073),
        (30.30, 41.99, 2.11, 1.31, .068),
        (31.00, 42.75, 1.71, 1.62, .065),
        (31.56, 43.40, 1.35, 2.00, .059),
        (31.97, 44.08, .95, 2.44, .053),
        (32.24, 44.79, .69, 2.99, .048),
        (32.375, 46.10, .58, 3.64, .038),
    ),
    "tail": (
        (0.00, 55.90, 8.17, 1.25, .101),
        (1.22, 56.56, 7.54, 1.36, .099),
        (2.59, 57.75, 6.73, 1.51, .094),
        (4.01, 58.89, 5.96, 1.65, .087),
        (5.73, 60.25, 4.95, 1.80, .080),
        (7.22, 61.45, 4.15, 1.94, .073),
        (8.37, 62.52, 3.71, 2.05, .067),
        (9.10, 63.68, 3.00, 2.13, .055),
        (9.395, 64.34, 2.46, 2.15, .043),
    ),
    "fin": (
        (2.07, 53.76, 8.88, .112),
        (2.44, 54.51, 8.03, .105),
        (3.04, 55.18, 7.59, .099),
        (5.06, 57.12, 6.54, .090),
        (7.04, 59.02, 5.56, .086),
        (9.00, 60.85, 4.63, .083),
        (10.48, 62.38, 3.80, .073),
        (11.19, 63.13, 3.50, .060),
        (11.39, 63.60, 3.20, .048),
    ),
    "engines": ((10.50, 22.00, -2.93, 7.96, 1.93),),
    "fan_blades": 22,
    "windows": (
        (8.37, 16.92, .58, .70),
        (20.37, 36.72, .59, .70),
        (38.75, 51.34, .58, .72),
    ),
    "window_size": (.27, .43),
    "doors": (
        (6.84, .67, 1.26, 1.96),
        (18.85, .66, 1.23, 1.98),
        (37.97, .70, 1.24, 1.99),
        (52.45, .86, 1.17, 1.93),
    ),
    "cargo": (
        (14.24, -1.67, 3.12, 1.56),
        (44.9, -1.63, 2.63, 1.51),
        (50.12, -1.35, 1.31, .87),
    ),
    "windscreen_panels": (),
    "gear": ((0, 4.63, .525, 1, .748), (5.30, 33.295, .700, 2, 1.735)),
    "gear_axle_spacing": (0, 2.04),
}


def details(builder):
    """Build the windscreen surround and three flap-track fairings on each side."""
    from geometry import interpolate, stations

    for side, label in [(-1, "Port"), (1, "Starboard")]:
        def panel(title, start, end, lower, upper, offset, material):
            length_samples = 32 if builder.ultra else 18
            height_samples = 7
            vertices = []
            for i in range(length_samples):
                s = start + (end - start) * i / (length_samples - 1)
                terminal = max(0, (s - .72) / .28)
                for j in range(height_samples):
                    t = lower + (upper - lower) * j / (height_samples - 1)
                    sweep = .34 * (.44 + .56 * s) * (t - .5)
                    d = 2.25 + 2.43 * s**1.48 + sweep
                    a = pi / 2 - 1.07 * s + .14 * sin(pi * s) * (t - .5)
                    d += .60 * (t - .5) * (1 - .78 * terminal)
                    angle = a + .22 * (t - .5) * sin(pi * .5 * s) * (1 - .72 * terminal)
                    vertices.append(builder.body_point(d, angle if side > 0 else pi - angle, offset))
            faces = builder.strips(length_samples, height_samples, False)
            builder.mesh(
                "Fuselage", f"{label} {title}", vertices,
                [face[::-1] for face in faces] if side < 0 else faces, [material],
            )

        panel("painted windscreen surround", .0, 1.0, .0, 1.0, .025, "dark")
        for index, (start, end) in enumerate(((.023, .355), (.392, .661), (.700, .920)), 1):
            panel(f"windscreen pane {index}", start, end, .16, .84, .044, "glass")

        for index, (x, start, length, z, radius) in enumerate((
            (7.86, 32.18, 4.86, -1.48, .35),
            (12.75, 33.04, 4.92, -.98, .31),
            (17.02, 34.70, 5.07, -.56, .28),
        ), 1):
            profile = ((0, .015, 0), (.12, .68, 0), (.27, .98, 0), (.46, 1, 0),
                       (.61, .87, 0), (.79, .57, 0), (.94, .19, 0), (1, .015, 0))
            builder.revolved("Wing", f"{label} flap-track fairing {index}",
                             (side * x, builder.y(start), z),
                             [(s * length, width * radius, material)
                              for s, width, material in profile], ["belly"])

    # The center fairing is shallow and narrow on this single-deck airframe.
    rows = (
        (19.62, .04, -2.55, .05), (21.05, 2.35, -2.41, .50),
        (23.98, 3.12, -2.21, .88), (27.28, 3.49, -2.20, 1.05),
        (31.18, 3.65, -2.19, 1.12), (34.54, 3.62, -2.22, 1.09),
        (37.06, 3.41, -2.28, 1.00), (39.47, 3.00, -2.38, .82),
        (41.30, 2.28, -2.48, .62), (42.66, .05, -2.54, .05),
    )
    columns = 80 if builder.ultra else 48
    distances = stations(rows, .42 if builder.ultra else .86)
    vertices = []
    for distance in distances:
        width, center, radius = interpolate(rows, distance)
        vertices.extend(
            (width * cos(2 * pi * j / columns), builder.y(distance),
             center + radius * sin(2 * pi * j / columns))
            for j in range(columns)
        )
    faces = builder.strips(len(distances), columns)
    faces.extend([tuple(range(columns - 1, -1, -1)),
                  tuple(range(len(vertices) - columns, len(vertices)))])
    builder.mesh("Fuselage", "Wing-body and landing gear fairing", vertices,
                 faces, ["belly"], closed=True)
