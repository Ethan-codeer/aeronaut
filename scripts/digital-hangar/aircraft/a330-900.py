"""A330-900 with Trent 7000 engines and swept neo wingtip extensions."""

from math import cos, pi, sin

import bpy

from geometry import interpolate, stations
from windshield import windshields


AIRPORT_PLANNING = "https://mediaassets.airbus.com/pm_38_947_947445-4pkcw1ooov.pdf?fileName=ac-a330-dec-2026.pdf"


SPEC = {
    "name": "Airbus A330-900",
    "length": 63.69,
    "span": 64.00,
    "height": 16.79,
    "diameter": 5.64,
    "sources": [
        {
            "title": "Airbus A330-900 technical specifications",
            "url": "https://www.aircraft.airbus.com/en/aircraft/a330/a330-900",
            "evidence": "63.69 m length, 64.00 m span, 16.79 m height, 5.64 m fuselage width and Trent 7000 engines.",
        },
        {
            "title": "Airbus A330 Aircraft Characteristics, December 2026, figure 2-2-0-991-011-A01",
            "url": AIRPORT_PLANNING + "#page=66",
            "evidence": "A330-900 side, front and plan views, 62.84 m fuselage shell, wing and tail profiles, 19.40 m tailplane span and nacelle station.",
        },
        {
            "title": "Airbus A330-900 ground clearances, figure 2-3-0-991-035-A01",
            "url": AIRPORT_PLANNING + "#page=77",
            "evidence": "Door placement and representative fuselage, nacelle and swept wingtip ground clearances.",
        },
        {
            "title": "Airbus A330-900 landing gear footprint, figure 7-2-0-991-055-A01",
            "url": AIRPORT_PLANNING + "#page=558",
            "evidence": "10.684 m main gear center track, 1.981 m axle spacing, 1.397 m wheel track and 1400 mm main tires.",
        },
        {
            "title": "Rolls-Royce Trent 7000 product description",
            "url": "https://www.rolls-royce.com/products-and-services/civil-aerospace/widebody/trent-7000.aspx",
            "evidence": "Trent 7000 engine configuration and external reference imagery.",
        },
    ],
    "notes": [
        "Independently sampled A330-900 pressure shell with a wide constant-section barrel, four cabin doors per side and an upswept tail cone.",
        "The 63.69 m overall length reaches the trailing corner of the horizontal stabilizer. The fuselage ends at 62.84 m.",
        "The wing has a swept trailing-edge break, four flap-track fairings per side and blended wingtip extensions that sweep aft as they turn up.",
        "The Trent 7000 installation has a separate fan cowl, bypass nozzle, exposed exhaust plug and pylon. Airfoils, fairing sections, nacelle surfaces and representative windows are visual approximations.",
    ],
    # Distance aft of nose, half-width, crown, keel, and widest-section height.
    "body": (
        (0.00, .00, -.53, -.53, -.53),
        (.14, .35, -.24, -.90, -.56),
        (.36, .59, -.04, -1.14, -.60),
        (.66, .83, .17, -1.36, -.62),
        (1.06, 1.08, .39, -1.60, -.63),
        (1.57, 1.30, .69, -1.85, -.61),
        (2.11, 1.50, 1.04, -2.06, -.55),
        (2.81, 1.71, 1.37, -2.28, -.45),
        (3.66, 1.95, 1.68, -2.49, -.34),
        (4.58, 2.16, 1.94, -2.63, -.22),
        (5.69, 2.37, 2.19, -2.74, -.12),
        (6.81, 2.54, 2.41, -2.80, -.04),
        (8.05, 2.67, 2.61, -2.82, .02),
        (9.26, 2.77, 2.74, -2.82, .05),
        (10.80, 2.82, 2.82, -2.82, .07),
        (19.06, 2.82, 2.82, -2.82, .07),
        (31.94, 2.82, 2.82, -2.82, .07),
        (41.87, 2.82, 2.82, -2.82, .07),
        (45.40, 2.80, 2.82, -2.67, .11),
        (47.38, 2.73, 2.82, -2.45, .17),
        (49.26, 2.61, 2.82, -2.14, .26),
        (51.33, 2.43, 2.81, -1.72, .40),
        (53.42, 2.18, 2.78, -1.20, .61),
        (55.57, 1.89, 2.75, -.65, .87),
        (57.37, 1.55, 2.72, -.08, 1.15),
        (59.18, 1.19, 2.68, .46, 1.44),
        (60.72, .79, 2.60, .97, 1.69),
        (61.81, .45, 2.49, 1.44, 1.88),
        (62.49, .24, 2.35, 1.79, 2.02),
        (62.84, .00, 2.11, 2.11, 2.11),
    ),
    "wing": (
        (0.00, 20.62, 14.06, -1.44, .139),
        (1.75, 21.86, 12.36, -1.37, .138),
        (2.82, 22.58, 10.55, -1.30, .134),
        (4.28, 23.62, 9.63, -1.18, .125),
        (6.15, 24.91, 8.47, -1.00, .118),
        (7.46, 25.83, 7.69, -.88, .114),
        (9.37, 27.16, 6.48, -.71, .109),
        (10.88, 28.15, 6.15, -.58, .104),
        (12.45, 29.15, 5.71, -.42, .101),
        (14.21, 30.27, 5.35, -.25, .098),
        (17.65, 32.43, 4.72, .05, .093),
        (20.00, 33.91, 4.29, .25, .089),
        (23.00, 35.83, 3.62, .50, .084),
        (26.00, 37.72, 2.94, .75, .078),
        (28.90, 39.15, 1.78, 1.02, .070),
        (29.77, 39.84, 1.46, 1.12, .067),
        (30.51, 40.66, 1.14, 1.28, .063),
        (31.09, 41.50, .87, 1.49, .060),
        (31.54, 42.30, .62, 1.76, .057),
        (31.84, 43.13, .38, 2.03, .054),
        (32.00, 43.77, .20, 2.24, .050),
    ),
    "tail": (
        (0.00, 54.55, 6.93, 1.66, .106),
        (1.41, 55.24, 6.43, 1.86, .104),
        (2.75, 56.28, 5.68, 2.04, .099),
        (4.50, 57.50, 5.05, 2.23, .091),
        (6.00, 58.50, 4.57, 2.37, .083),
        (7.63, 59.58, 3.94, 2.50, .075),
        (8.87, 60.48, 3.10, 2.60, .067),
        (9.48, 61.16, 2.44, 2.64, .058),
        (9.70, 61.67, 2.02, 2.65, .050),
    ),
    "fin": (
        (2.62, 51.10, 9.16, .116),
        (2.82, 51.68, 8.62, .112),
        (3.14, 52.42, 7.80, .108),
        (3.63, 53.14, 7.33, .103),
        (4.59, 54.20, 6.50, .097),
        (6.04, 55.60, 5.51, .090),
        (7.64, 57.15, 4.60, .082),
        (9.21, 58.62, 3.85, .074),
        (10.63, 59.93, 3.49, .065),
        (11.22, 60.40, 3.20, .060),
        (11.44, 60.56, 3.10, .055),
    ),
    # The intake lip is 21.05 m aft of the nose. This length is for the fan cowl.
    "engines": ((9.37, 21.14, -2.75, 5.59, 1.86),),
    "fan_blades": 20,
    "cockpit": False,
    "window_size": (.29, .40),
    "windows": ((7.06, 16.71, .546, .82), (18.90, 34.95, .546, .82),
                (36.89, 49.90, .546, .83)),
    "doors": ((5.90, .73, 1.15, 1.96), (17.73, .82, 1.15, 1.96),
              (35.83, .82, .94, 1.82), (51.15, .86, 1.13, 1.94)),
    "cargo": ((9.29, -1.41, 2.70, 1.56), (44.31, -1.52, 2.60, 1.52),
              (47.38, -1.37, 1.25, .91)),
    "gear": ((0, 6.67, .525, 1, .710), (5.342, 32.045, .700, 2, 1.397)),
    "gear_axle_spacing": (0, 1.981),
    "flap_track_fairings": (
        (7.46, 29.87, -1.24, 5.10, .68, .65),
        (10.88, 30.61, -.90, 5.17, .64, .62),
        (14.21, 31.82, -.56, 5.27, .59, .57),
        (17.65, 33.30, -.25, 5.12, .53, .51),
    ),
}


def details(builder):
    windshields(builder, (
        ((1.45, 88), (1.93, 88), (2.36, 62), (2.48, 51),
         (2.14, 48), (1.86, 61)),
        ((2.22, 44), (2.58, 49), (2.92, 38), (3.02, 31),
         (2.95, 25), (2.61, 26), (2.42, 33)),
        ((2.98, 38), (3.27, 33), (3.55, 27), (3.57, 21),
         (3.48, 17), (3.22, 18), (3.00, 24)),
    ), surround=(
        (1.38, 90), (1.99, 90), (2.36, 66), (2.63, 51), (3.02, 41),
        (3.46, 32), (3.72, 24), (3.69, 17), (3.52, 13.5), (3.15, 14),
        (2.77, 17), (2.46, 23), (2.17, 34), (1.91, 46), (1.66, 65),
    ))
    wing_body_fairing(builder)
    trent_7000_nacelles(builder)


def wing_body_fairing(builder):
    rows = (
        (19.60, .03, -2.02, .03), (20.85, 1.78, -2.12, .45),
        (22.47, 2.74, -2.19, .71), (26.13, 3.30, -2.17, 1.12),
        (29.38, 3.46, -2.19, 1.27), (32.05, 3.45, -2.23, 1.26),
        (35.76, 3.34, -2.24, 1.13), (38.20, 3.11, -2.21, .89),
        (40.10, 2.66, -2.17, .70), (41.82, .90, -2.10, .26),
        (42.37, .03, -2.02, .03),
    )
    columns = 64 if builder.ultra else 40
    distances = stations(rows, .46 if builder.ultra else .91)
    vertices = []
    for distance in distances:
        width, elevation, radius = interpolate(rows, distance)
        vertices.extend(
            (width * cos(2 * pi * j / columns), builder.y(distance),
             elevation + radius * sin(2 * pi * j / columns))
            for j in range(columns)
        )
    faces = builder.strips(len(distances), columns)
    faces.extend([tuple(range(columns - 1, -1, -1)),
                  tuple(range(len(vertices) - columns, len(vertices)))])
    builder.mesh("Fuselage", "A330neo wing-body and landing gear fairing",
                 vertices, faces, ["belly"], closed=True)


def trent_7000_nacelles(builder):
    x, station, z, length, radius = SPEC["engines"][0]
    # Distance from inlet, fraction of maximum cowl radius, and material slot.
    cowl_profile = [
        (.00, .80, 0), (-.09, .89, 0), (-.04, .94, 0),
        (.05, .972, 1), (.21, .993, 1), (.47, 1.02, 1),
        (.87, 1.035, 1), (1.34, 1.032, 1), (1.96, 1.026, 1),
        (2.66, 1.014, 1), (3.32, 1.001, 1), (3.92, .972, 1),
        (4.52, .923, 1), (5.02, .858, 1), (length, .792, 1),
        (length, .738, 2), (5.01, .746, 2), (4.19, .755, 2),
        (3.13, .769, 2), (2.20, .786, 2), (1.22, .804, 2),
        (.67, .814, 2), (.20, .812, 0), (.00, .80, 0),
    ]
    if builder.ultra:
        cowl_profile = [
            row for a, b in zip(cowl_profile, cowl_profile[1:])
            for row in (a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2]))
        ] + cowl_profile[-1:]
    for side, label in [(-1, "Port"), (1, "Starboard")]:
        title = f"{label} engine 1"
        objects = builder.parts["Engine"].objects
        bpy.data.objects.remove(objects[f"{title} nacelle and bypass duct"], do_unlink=True)
        bpy.data.objects.remove(objects[f"{title} pylon"], do_unlink=True)
        center = (side * x, builder.y(station), z)
        builder.revolved("Engine", f"{title} nacelle and bypass duct", center,
                         [(d, r * radius, m) for d, r, m in cowl_profile],
                         ["metal", "paint", "dark"])
        builder.revolved("Engine", f"{title} Trent 7000 bypass nozzle", center, [
            (5.22, 1.42, 1), (5.60, 1.45, 0), (5.83, 1.41, 0),
            (6.11, 1.35, 0), (6.44, 1.28, 0), (6.77, 1.23, 0),
            (6.99, 1.21, 1), (6.99, 1.14, 1), (6.31, 1.13, 1),
            (5.52, 1.14, 1), (5.22, 1.42, 1),
        ], ["fan", "dark"])
        builder.revolved("Engine", f"{title} Trent 7000 hot exhaust plug", center, [
            (5.01, .002, 1), (5.01, .69, 1), (5.77, .78, 1), (6.43, .73, 0),
            (7.04, .63, 0), (7.72, .52, 0), (8.13, .35, 0), (8.43, .15, 0),
            (8.51, .002, 0),
        ], ["fan", "dark"])
        builder.foil("Engine", f"{title} pylon", [
            (z + 1.07, 24.23, 5.13, .174),
            (z + 1.64, 24.80, 5.09, .139),
            (-.59, 26.49, 4.14, .107),
        ], vertical=True)
        objects[f"{title} pylon"].location.x = side * x
