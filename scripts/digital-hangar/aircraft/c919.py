"""COMAC C919 with the production wing, flight deck and LEAP-1C installation."""

from math import cos, pi, sin


SPEC = {
    "name": "COMAC C919",
    "length": 38.90,
    "span": 35.80,
    "height": 11.95,
    "diameter": 3.96,
    "sources": [
        {
            "title": "COMAC C919 product profile and manufacturer side view",
            "url": "https://english.comac.cc/products/ca/dtp/images/P020250211384719901175.jpg",
            "evidence": "Scaled side proportions for the radome, pressure shell, fin, tail cone, nacelles, cockpit and four exits on the viewed side.",
        },
        {
            "title": "COMAC C919 program overview",
            "url": "https://english.comac.cc/products/ca/",
            "evidence": "Manufacturer exterior reference and baseline aircraft identification.",
        },
        {
            "title": "COMAC C919 published specifications",
            "url": "https://en.wikipedia.org/wiki/Comac_C919#Specifications",
            "evidence": "Secondary dimensional cross-check for 38.90 m length, 35.80 m span, 11.95 m height and a 3.96 m wide, 4.166 m tall fuselage.",
        },
        {
            "title": "COMAC Express C919 B-658M exterior photograph",
            "url": "https://commons.wikimedia.org/wiki/File:B-658M_-_COMAC_Express_-_COMAC_C919_-_MSN_00017_-_VGHS.jpg",
            "evidence": "Production aircraft with raised wingtips, underwing flap-track fairings and twin-wheel landing gear. Photo is visual reference only.",
        },
        {
            "title": "China Eastern C919 B-919A at the Singapore Airshow",
            "url": "https://commons.wikimedia.org/wiki/File:(SGP-Singapore)_China_Eastern_Airlines_Comac_C919-100ER_B-919A_@_Singapore_Airshow_2024-02-25_(2).jpg",
            "evidence": "Close identification of two flight-deck window panes per side. Photo is visual reference only.",
        },
    ],
    "notes": [
        "Rounded low radome, four-pane windscreen and broad cabin barrel follow the manufacturer side profile and exact-variant photographs.",
        "The aft belly upsweep, swept dorsal fin, and raised tips distinguish the C919 in side and quarter views.",
        "The illustrated baseline is a neutral exterior with the production twin LEAP-1C installation and two overwing exits per side.",
        "Cross-sections, airfoil thickness, engine and gear station coordinates, and fittings are reconstructed from public references.",
    ],
    # Distance from nose, half-width, crown, keel, height of maximum width.
    "body": (
        (0.00, 0.00, -.87, -.87, -.87),
        (.09, .29, -.62, -1.13, -.88),
        (.25, .50, -.41, -1.34, -.86),
        (.51, .71, -.14, -1.59, -.81),
        (.82, .88, .23, -1.77, -.71),
        (1.16, 1.04, .61, -1.90, -.64),
        (1.57, 1.21, .95, -1.98, -.55),
        (2.06, 1.38, 1.29, -2.03, -.44),
        (2.64, 1.55, 1.56, -2.06, -.34),
        (3.32, 1.70, 1.77, -2.08, -.22),
        (4.00, 1.82, 1.93, -2.08, -.13),
        (4.85, 1.91, 2.04, -2.08, -.06),
        (5.85, 1.97, 2.08, -2.08, .00),
        (7.25, 1.98, 2.083, -2.083, .00),
        (13.55, 1.98, 2.083, -2.083, .00),
        (19.20, 1.98, 2.083, -2.083, .00),
        (24.65, 1.98, 2.083, -2.083, .00),
        (26.00, 1.97, 2.083, -2.07, .01),
        (27.55, 1.90, 2.081, -1.99, .05),
        (29.05, 1.81, 2.06, -1.78, .11),
        (30.55, 1.67, 1.99, -1.53, .23),
        (32.05, 1.47, 1.87, -1.13, .39),
        (33.55, 1.21, 1.73, -.75, .51),
        (34.95, .92, 1.62, -.33, .61),
        (36.15, .65, 1.54, -.02, .73),
        (37.30, .37, 1.45, .42, .87),
        (38.00, .21, 1.36, .65, .99),
        (38.55, .12, 1.29, .80, 1.02),
        (38.78, .07, 1.22, .89, 1.03),
        (38.90, 0.00, 1.04, 1.04, 1.04),
    ),
    "wing": (
        (0.00, 12.06, 7.91, -1.24, .150),
        (1.86, 13.38, 7.00, -1.19, .144),
        (2.50, 13.92, 6.54, -1.16, .139),
        (3.72, 14.65, 5.65, -1.11, .130),
        (5.43, 15.57, 4.70, -.98, .117),
        (7.48, 16.63, 3.65, -.80, .110),
        (9.20, 17.52, 3.04, -.62, .104),
        (11.50, 18.68, 2.33, -.43, .098),
        (13.85, 19.88, 1.68, -.18, .092),
        (15.42, 20.69, 1.28, .07, .081),
        (16.40, 21.24, 1.00, .30, .073),
        (17.02, 21.72, .80, .57, .066),
        (17.47, 22.22, .64, .88, .056),
        (17.73, 22.73, .43, 1.23, .047),
        (17.86, 23.22, .24, 1.50, .043),
        (17.90, 23.49, .09, 1.62, .033),
    ),
    "tail": (
        (0.00, 31.55, 6.17, .81, .117),
        (1.53, 32.28, 5.47, .87, .109),
        (2.48, 33.12, 4.85, .91, .105),
        (3.72, 34.13, 4.00, .97, .097),
        (5.10, 35.25, 3.12, 1.04, .088),
        (6.26, 36.17, 2.38, 1.10, .079),
        (6.76, 36.65, 1.91, 1.13, .070),
        (6.90, 36.82, 1.59, 1.14, .056),
    ),
    "fin": (
        (1.23, 29.00, 7.94, .113),
        (1.94, 29.75, 6.95, .109),
        (2.22, 31.28, 5.51, .102),
        (2.75, 32.03, 4.94, .098),
        (3.75, 32.81, 4.42, .091),
        (4.87, 33.73, 3.86, .084),
        (5.97, 34.69, 3.20, .079),
        (6.95, 35.55, 2.40, .074),
        (7.54, 36.10, 1.96, .067),
        (7.82, 36.45, 1.63, .055),
        (7.94, 36.76, 1.24, .041),
    ),
    "engines": ((5.43, 12.18, -1.99, 4.99, 1.23),),
    "fan_blades": 18,
    "flap_track_fairings": (
        (6.36, 18.68, -1.12, 2.58, .53, .48),
        (9.14, 19.62, -.86, 2.03, .43, .38),
        (11.66, 20.04, -.58, 1.62, .32, .29),
    ),
    "windows": (
        (6.60, 14.65, .53, .49),
        (17.34, 29.24, .53, .49),
    ),
    "window_size": (.285, .382),
    "doors": (
        (5.02, .43, .99, 2.00),
        (15.39, .44, .61, 1.26),
        (16.52, .44, .61, 1.26),
        (31.04, .43, .93, 1.94),
    ),
    "cargo": ((9.75, -1.16, 1.93, 1.03), (27.14, -1.05, 1.82, .99)),
    "cockpit": False,
    "gear": ((0, 5.02, .36, 1, .44), (3.87, 19.44, .53, 1, .59)),
}


def details(builder):
    """Fit the C919's painted flight-deck surround directly to its rounded nose."""
    length_samples = 30 if builder.ultra else 18
    height_samples = 8
    faces = builder.strips(length_samples, height_samples, False)
    for side, label in ((1, "Starboard"), (-1, "Port")):
        for name, start, stop, lower, upper, offset, material in (
            ("windscreen surround", 0, 1, 0, 1, .017, "dark"),
            ("forward windscreen", .023, .593, .11, .87, .033, "glass"),
            ("side windscreen", .623, .955, .14, .83, .033, "glass"),
        ):
            vertices = []
            for i in range(length_samples):
                s = start + (stop - start) * i / (length_samples - 1)
                aft_taper = 1 - .56 * max(0, (s - .80) / .20)
                for j in range(height_samples):
                    t = lower + (upper - lower) * j / (height_samples - 1) - .5
                    distance = 1.31 + 1.91 * s**1.93 + .72 * t * aft_taper
                    angle = pi / 2 - 1.04 * s + .24 * t * sin(pi * s / 2) * aft_taper
                    vertices.append(builder.body_point(distance, angle if side > 0 else pi - angle, offset))
            builder.mesh("Fuselage", f"{label} {name}", vertices,
                         faces if side > 0 else [face[::-1] for face in faces], [material])

        for index, (distance, _, width, _) in enumerate(SPEC["doors"], 1):
            vertices = builder.capsule_loop(distance - width * .16, .49, .16, .24,
                                            .054, 7 if builder.ultra else 4, side, .026)
            builder.mesh("Fuselage", f"{label} door {index} observation window", vertices,
                         [tuple(range(len(vertices)))], ["glass"])

    # Taper the wing-to-belly transition into unaffected pressure-shell stations.
    along = 46 if builder.ultra else 26
    around = 38 if builder.ultra else 22
    vertices = []
    for i in range(along):
        u = i / (along - 1)
        distance = 11.75 + 13.90 * u
        envelope = sin(pi * u)**1.35
        for j in range(around):
            t = j / (around - 1)
            angle = -pi + .43 + (pi - .86) * t
            x, y, z = builder.body_point(distance, angle, -.028)
            blend = envelope * sin(pi * t)**.75
            vertices.append((x + .42 * blend * cos(angle), y, z - .28 * blend * abs(sin(angle))))
    builder.mesh("Wing", "C919 wing-to-body belly fairing", vertices,
                 builder.strips(along, around, False), ["belly"])
