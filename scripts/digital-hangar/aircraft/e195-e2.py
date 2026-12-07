"""Embraer ERJ 190-400 (E195-E2) with Pratt & Whitney geared turbofans."""

from math import cos, pi, sin


SPEC = {
    "name": "Embraer E195-E2",
    "length": 41.603,
    "span": 35.124,
    "height": 10.71,
    "diameter": 3.01,
    "sources": [
        {
            "title": "EASA IM.A.071, Embraer ERJ 190, issue 29, section 5",
            "url": "https://www.easa.europa.eu/en/downloads/7382/en",
            "evidence": "ERJ 190-400 dimensions, 103 m² wing area, PW1921/PW1923 engine family, twin-wheel tricycle gear and tire sizes on pages 40 and 42.",
        },
        {
            "title": "Helvetic Airways E195-E2 seat plan",
            "url": "https://www.helvetic.com/img/page_teasers/Subpage/20/HEL_E195-E2_134seats_Seatplan.png",
            "evidence": "Production cabin front and aft doors and paired overwing exits on both sides.",
        },
        {
            "title": "Azul Embraer E195-E2 PS-AEF exterior photograph",
            "url": "https://commons.wikimedia.org/wiki/File:Embraer_E195-E2_(ERJ_190-400_STD)_PS-AEF.jpg",
            "evidence": "Nose, separated windscreen facets, long cabin, fin, engine profiles and landing gear arrangement. Photo is visual reference only.",
        },
        {
            "title": "Embraer E195-E2 underside and intake photograph",
            "url": "https://commons.wikimedia.org/wiki/File:Embaer_195-E2,_Paris_Air_Show_2019,_Le_Bourget_(SIAE0868).jpg",
            "evidence": "High-aspect wing, low raked tips, three flap-track fairings per side and large geared-fan intakes. Photo is visual reference only.",
        },
    ],
    "notes": [
        "Uses the EASA issue 29 ERJ 190-400 metric dimensions. Published commercial profiles list a different overall height and length.",
        "The narrow pressure shell uses a nominal 3.01 m width with a reconstructed cross-section and a dropped nose with four individually framed windscreens.",
        "The E2 wing has a high aspect ratio, low raked tips and a slender tapered outboard panel. The large close-coupled PW1900G cowls and aft tailplane follow variant photographs.",
        "Door, gear, nacelle and wing station coordinates, shell section shapes and fittings are reconstructed from public references.",
    ],
    # Distance from nose, half-width, crown, keel, height of maximum width.
    "body": (
        (0.00, 0.00, -1.17, -1.17, -1.17),
        (.10, .22, -.96, -1.37, -1.19),
        (.29, .38, -.63, -1.51, -1.15),
        (.56, .53, -.29, -1.61, -1.01),
        (.90, .67, .08, -1.68, -.87),
        (1.28, .82, .43, -1.73, -.70),
        (1.76, .98, .79, -1.75, -.51),
        (2.35, 1.13, 1.17, -1.76, -.31),
        (2.95, 1.25, 1.41, -1.76, -.17),
        (3.55, 1.35, 1.55, -1.76, -.03),
        (4.30, 1.43, 1.60, -1.76, .08),
        (5.20, 1.48, 1.61, -1.76, .14),
        (6.72, 1.505, 1.61, -1.76, .16),
        (12.00, 1.505, 1.61, -1.76, .16),
        (18.70, 1.505, 1.61, -1.76, .16),
        (24.35, 1.505, 1.61, -1.76, .16),
        (30.28, 1.505, 1.61, -1.76, .16),
        (33.05, 1.49, 1.60, -1.71, .18),
        (34.75, 1.42, 1.56, -1.57, .21),
        (36.17, 1.30, 1.50, -1.32, .29),
        (37.51, 1.10, 1.40, -1.01, .38),
        (38.71, .87, 1.28, -.62, .47),
        (39.69, .61, 1.17, -.22, .50),
        (40.50, .36, 1.05, .12, .57),
        (41.07, .21, .95, .39, .63),
        (41.42, .10, .85, .53, .68),
        (41.603, 0.00, .70, .70, .70),
    ),
    "wing": (
        (0.00, 15.73, 6.80, -1.13, .146),
        (1.47, 16.45, 6.21, -1.09, .138),
        (2.38, 16.76, 5.50, -1.05, .131),
        (3.55, 17.22, 4.56, -.99, .123),
        (5.22, 17.95, 3.54, -.87, .116),
        (7.36, 18.89, 2.94, -.75, .109),
        (9.64, 19.92, 2.40, -.60, .102),
        (11.87, 20.93, 1.81, -.43, .095),
        (13.95, 21.87, 1.35, -.25, .085),
        (15.38, 22.54, .96, -.08, .077),
        (16.34, 23.01, .75, .06, .067),
        (16.90, 23.35, .54, .18, .061),
        (17.31, 23.70, .33, .30, .052),
        (17.49, 23.91, .15, .39, .044),
        (17.562, 24.03, .055, .44, .035),
    ),
    "tail": (
        (0.00, 35.80, 5.28, .58, .115),
        (1.15, 36.41, 4.72, .63, .108),
        (2.26, 37.20, 4.02, .68, .100),
        (3.54, 38.08, 3.21, .75, .092),
        (4.70, 38.91, 2.49, .83, .082),
        (5.58, 39.51, 1.91, .88, .072),
        (6.02, 39.85, 1.53, .90, .065),
        (6.18, 40.01, 1.31, .91, .052),
    ),
    "fin": (
        (.70, 33.86, 5.75, .120),
        (1.31, 34.45, 5.32, .111),
        (1.62, 35.10, 4.78, .104),
        (2.15, 35.68, 4.32, .098),
        (3.19, 36.36, 3.84, .091),
        (4.33, 37.10, 3.34, .085),
        (5.50, 37.86, 2.57, .077),
        (6.27, 38.39, 2.05, .066),
        (6.62, 38.67, 1.78, .055),
        (6.73, 38.94, 1.52, .045),
    ),
    "engines": ((5.13, 15.32, -2.11, 4.32, 1.22),),
    "fan_blades": 20,
    "geared_fan": True,
    "flap_track_fairings": (
        (6.20, 20.17, -1.06, 2.15, .48, .43),
        (9.11, 21.06, -.82, 1.76, .38, .33),
        (12.14, 21.83, -.57, 1.45, .29, .26),
    ),
    "windows": (
        (6.90, 18.57, .77, .51),
        (21.23, 36.06, .77, .51),
    ),
    "window_size": (.34, .40),
    "doors": (
        (5.62, .40, .80, 1.80),
        (19.22, .45, .54, 1.14),
        (20.40, .45, .54, 1.14),
        (36.64, .43, .76, 1.73),
    ),
    "cargo": ((10.47, -.89, 1.90, .91), (32.87, -.80, 1.65, .89)),
    "cockpit": False,
    "gear": ((0, 5.32, .343, 1, .36), (3.71, 21.50, .534, 1, .55)),
}


def details(builder):
    """Add separate windscreen bezels and the E2's low wing carry-through fairing."""
    across = 16 if builder.ultra else 10
    height = 8
    faces = builder.strips(across, height, False)
    panes = ((.024, .574, 1.00), (.615, 1.0, .91))
    for side, label in ((1, "Starboard"), (-1, "Port")):
        for index, (left, right, depth) in enumerate(panes, 1):
            for inset, offset, material in ((0, .014, "trim"), (.061, .030, "glass")):
                vertices = []
                for i in range(across):
                    stripe = inset + (1 - 2 * inset) * i / (across - 1)
                    s = left + (right - left) * stripe
                    aft_taper = 1 - .72 * max(0, (s - .72) / .28)
                    for j in range(height):
                        t = (inset + (1 - 2 * inset) * j / (height - 1) - .5) * depth
                        distance = 1.49 + 2.32 * s**1.62 + .95 * t * aft_taper
                        angle = pi / 2 - 1.13 * s + (.26 * t + .10) * sin(pi * s / 2)
                        vertices.append(builder.body_point(distance, angle if side > 0 else pi - angle, offset))
                builder.mesh("Fuselage", f"{label} windscreen {index} {material}", vertices,
                             faces if side > 0 else [face[::-1] for face in faces], [material])

    along = 44 if builder.ultra else 25
    around = 36 if builder.ultra else 22
    vertices = []
    for i in range(along):
        u = i / (along - 1)
        distance = 15.36 + 13.13 * u
        envelope = sin(pi * u)**1.65 * (1.25 - .52 * u)
        for j in range(around):
            t = j / (around - 1)
            angle = -pi + .33 + (pi - .66) * t
            x, y, z = builder.body_point(distance, angle, -.025)
            blend = envelope * sin(pi * t)**.69
            vertices.append((x + .37 * blend * cos(angle), y, z - .35 * blend * abs(sin(angle))))
    builder.mesh("Wing", "E195-E2 wing-to-body belly fairing", vertices,
                 builder.strips(along, around, False), ["belly"])
