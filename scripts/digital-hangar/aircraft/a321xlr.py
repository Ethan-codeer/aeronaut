"""A321XLR with Airbus Cabin Flex exits and CFM LEAP-1A engines."""

from windshield import windshields


AIRPORT_PLANNING = "https://mediaassets.airbus.com/pm_38_916_916230-7u6neg4lfg.pdf?fileName=aca32101-jul-2026.pdf"


SPEC = {
    "name": "Airbus A321XLR",
    "length": 44.51,
    "span": 35.80,
    "height": 11.76,
    "diameter": 3.95,
    "sources": [
        {
            "title": "Airbus A321XLR technical specifications",
            "url": "https://www.aircraft.airbus.com/en/aircraft/a320-family/a321xlr",
            "evidence": "Overall dimensions, external appearance and rear centre tank configuration.",
        },
        {
            "title": "Airbus A321 Aircraft Characteristics, July 2026, figure 2-2-0-991-012-A01",
            "url": AIRPORT_PLANNING + "#page=73",
            "evidence": "A321neo-ACF and XLR three-views, 4.14 m fuselage depth, 12.45 m tailplane span, 2.43 m Sharklet rise, and gear and nacelle stations.",
        },
        {
            "title": "Airbus A321neo-XLR ground clearances, figure 2-3-0-991-049-A01",
            "url": AIRPORT_PLANNING + "#page=83",
            "evidence": "Exit and cargo door arrangement, nacelle ground clearance and belly fairing.",
        },
        {
            "title": "Airbus A321neo-XLR landing gear footprint, figure 7-2-0-991-039-A01",
            "url": AIRPORT_PLANNING + "#page=420",
            "evidence": "7.590 m main track, dual 1270 mm main tires per side and 30-inch nose tires.",
        },
        {
            "title": "Airbus delivers first A321XLR to Iberia",
            "url": "https://www.airbus.com/en/newsroom/press-releases/2024-10-airbus-delivers-first-a321xlr-to-iberia",
            "evidence": "Confirms the CFM LEAP-1A installation for the first Iberia A321XLR.",
        },
        {
            "title": "Iberia A321XLR EC-OIL on approach to Washington Dulles",
            "url": "https://commons.wikimedia.org/wiki/File:Iberia_Airbus_A321XLR_EC-OIL_IAD_VA1.jpg",
            "evidence": "Reference photograph for the XLR intake, exposed nozzle, main gear fittings and Sharklets.",
        },
    ],
    "notes": [
        "The A321XLR shell uses the long A321 barrel, the rear tapered shell and the Airbus Cabin Flex layout, with paired overwing exits and a cabin exit aft of the wing.",
        "The swept single Sharklets blend upward outboard of the 16.29 m main wing panel. The main gear carries one axle and two tires per side, as shown in the XLR pavement footprint.",
        "The model shows a representative Airbus Cabin Flex layout. Exit activation and window blanking vary by operator. The rear centre tank is internal.",
        "Airfoil thickness, gear fittings, nacelle contour and belly-fairing sections are visual approximations from planning views and service photographs.",
    ],
    "body": (
        (0.00, .000, -.62, -.62, -.62),
        (.12, .268, -.42, -1.03, -.66),
        (.27, .430, -.25, -1.23, -.68),
        (.53, .631, -.08, -1.44, -.66),
        (.89, .828, .12, -1.59, -.60),
        (1.25, .986, .28, -1.73, -.48),
        (1.73, 1.169, .69, -1.87, -.32),
        (2.19, 1.330, 1.05, -1.97, -.18),
        (2.69, 1.478, 1.33, -2.02, -.06),
        (3.25, 1.607, 1.56, -2.06, .01),
        (3.91, 1.721, 1.76, -2.07, .06),
        (4.68, 1.823, 1.91, -2.07, .08),
        (5.59, 1.910, 2.01, -2.07, .09),
        (6.56, 1.965, 2.06, -2.07, .09),
        (7.37, 1.975, 2.07, -2.07, .09),
        (18.70, 1.975, 2.07, -2.07, .09),
        (27.10, 1.975, 2.07, -2.07, .09),
        (32.50, 1.969, 2.07, -2.05, .09),
        (33.96, 1.940, 2.07, -1.94, .11),
        (35.43, 1.867, 2.07, -1.72, .15),
        (36.78, 1.755, 2.07, -1.44, .21),
        (38.15, 1.594, 2.05, -1.12, .32),
        (39.50, 1.403, 2.01, -.80, .46),
        (40.73, 1.158, 1.96, -.50, .61),
        (41.78, .921, 1.88, -.20, .74),
        (42.71, .670, 1.78, .08, .85),
        (43.51, .413, 1.65, .32, .93),
        (44.02, .237, 1.53, .51, .99),
        (44.37, .121, 1.37, .71, 1.03),
        (44.51, .000, 1.04, 1.04, 1.04),
    ),
    "wing": (
        (0.00, 15.75, 7.76, -.98, .139),
        (1.16, 16.37, 7.00, -.92, .137),
        (1.97, 17.08, 6.07, -.88, .133),
        (2.55, 17.40, 5.80, -.82, .130),
        (4.87, 18.56, 4.65, -.63, .124),
        (5.75, 19.03, 4.24, -.56, .120),
        (6.67, 19.52, 3.87, -.49, .113),
        (8.30, 20.34, 3.54, -.35, .107),
        (10.28, 21.41, 3.12, -.18, .102),
        (11.91, 22.24, 2.68, -.04, .097),
        (14.21, 23.45, 2.19, .16, .089),
        (16.29, 24.50, 1.64, .45, .083),
        (16.78, 24.78, 1.49, .52, .085),
        (17.13, 25.04, 1.39, .60, .086),
        (17.40, 25.29, 1.26, .76, .089),
        (17.58, 25.57, 1.10, 1.02, .092),
        (17.70, 25.87, .97, 1.43, .088),
        (17.79, 26.27, .82, 1.87, .082),
        (17.85, 26.69, .64, 2.33, .076),
        (17.88, 27.10, .46, 2.76, .070),
        (17.90, 27.54, .18, 3.05, .064),
    ),
    "tail": (
        (0.00, 37.61, 4.70, 1.04, .107),
        (1.08, 38.52, 4.18, 1.13, .105),
        (1.68, 39.12, 3.37, 1.20, .099),
        (2.78, 39.78, 3.02, 1.31, .094),
        (4.01, 40.65, 2.68, 1.44, .085),
        (5.21, 41.48, 2.22, 1.55, .081),
        (5.97, 42.04, 1.61, 1.64, .076),
        (6.225, 42.44, 1.24, 1.67, .068),
    ),
    "fin": (
        (1.90, 34.97, 7.51, .120),
        (2.07, 35.75, 6.75, .114),
        (2.18, 36.47, 6.12, .110),
        (2.49, 37.05, 5.56, .103),
        (3.12, 37.72, 5.06, .098),
        (4.22, 38.69, 4.34, .088),
        (5.56, 39.87, 3.46, .081),
        (6.87, 40.98, 2.68, .075),
        (7.70, 41.71, 2.08, .068),
        (7.94, 42.04, 1.69, .060),
    ),
    # The first cowl row extends 0.016 lengths forward of the mesh datum.
    "engines": ((5.75, 15.47, -2.02, 4.24, 1.30),),
    "fan_blades": 18,
    "cockpit": False,
    "window_size": (.267, .354),
    "windows": ((6.17, 18.12, .535, .66), (18.68, 26.26, .535, .66),
                (28.00, 34.89, .535, .67)),
    "doors": (
        (5.07, .58, .88, 1.92),
        (18.72, .50, .59, 1.09),
        (19.57, .50, .59, 1.09),
        (27.01, .55, .91, 1.86),
        (36.48, .64, .93, 1.91),
    ),
    "cargo": ((8.09, -1.12, 1.79, 1.24), (29.53, -1.03, 1.80, 1.19),
              (33.04, -.96, .94, .88)),
    "gear": ((0, 5.07, .381, 1, .500), (3.795, 21.97, .635, 1, .927)),
    "flap_track_fairings": (
        (4.87, 21.49, -.98, 2.57, .47, .51),
        (8.30, 22.09, -.56, 2.32, .39, .43),
        (11.91, 23.44, -.25, 1.95, .32, .38),
    ),
}


def details(builder):
    windshields(builder, (
        ((1.43, 88.8), (1.93, 88.8), (2.28, 52.0), (1.95, 51.0)),
        ((2.00, 48.0), (2.32, 51.0), (2.73, 36.0), (2.67, 20.0)),
        ((2.78, 21.0), (2.77, 35.0), (3.29, 29.5), (3.37, 25.0),
         (3.35, 17.0), (3.27, 15.5)),
    ), surround=(
        (1.36, 90), (2.01, 90), (2.24, 65), (2.47, 49), (2.84, 39),
        (3.35, 32), (3.46, 25), (3.43, 17), (3.28, 12.5), (2.95, 13.5),
        (2.64, 16), (2.28, 27), (1.94, 43), (1.65, 65),
    ))

    # The long gear fairing tapers into the shell beneath the rear wing root.
    center = (0, builder.y(15.25), -1.73)
    fairing = builder.revolved("Fuselage", "XLR wing-body and gear fairing", center, [
        (0, .020, 0), (1.37, .55, 0), (2.91, .96, 0), (4.27, 1.00, 0),
        (6.44, 1.02, 0), (8.24, .97, 0), (10.42, .74, 0), (11.91, .34, 0),
        (12.49, .020, 0),
    ], ["belly"])
    for vertex in fairing.data.vertices:
        vertex.co.x *= 2.13
        vertex.co.z = center[2] + (vertex.co.z - center[2]) * .49
    leap_exhaust_and_main_gear(builder)


def leap_exhaust_and_main_gear(builder):
    engine_x, inlet, engine_z, cowl_length, _ = SPEC["engines"][0]
    gear_x, gear_station, tire_radius, _, _ = SPEC["gear"][1]
    gear_y = builder.y(gear_station)
    axle_z = builder.ground + tire_radius
    for side, label in [(-1, "Port"), (1, "Starboard")]:
        title = f"{label} engine 1"
        center = (side * engine_x, builder.y(inlet), engine_z)
        cowl = builder.parts["Engine"].objects[f"{title} nacelle and bypass duct"]
        for face in cowl.data.polygons:
            radial_x = face.center.x - center[0]
            radial_z = face.center.z - center[2]
            external = radial_x * face.normal.x + radial_z * face.normal.z > .20
            aft = center[1] - face.center.y
            if face.material_index == 2 and external and aft < .94 * cowl_length:
                face.material_index = 1
        builder.revolved("Engine", f"{title} LEAP-1A bypass nozzle", center, [
            (4.02, .83, 1), (4.25, .85, 0), (4.48, .81, 0), (4.71, .75, 0),
            (4.82, .74, 1), (4.82, .65, 1), (4.35, .66, 1), (4.02, .83, 1),
        ], ["fan", "dark"])
        builder.revolved("Engine", f"{title} LEAP-1A exhaust plug", center, [
            (3.97, .003, 1), (3.97, .53, 1), (4.55, .51, 1), (4.87, .44, 0),
            (5.12, .35, 0), (5.32, .19, 0), (5.49, .003, 0),
        ], ["fan", "dark"])

        lower = (side * gear_x, gear_y, axle_z + .28)
        upper = (side * (gear_x - .09), gear_y - .10, axle_z + 1.18)
        hinge = (side * (gear_x + .04), gear_y + .31, axle_z + .74)
        builder.tubes("Gear", f"{label} XLR main gear shock sleeve", [lower, upper],
                      .19, "metal", 20 if builder.ultra else 12)
        if builder.ultra:
            builder.tubes("Gear", f"{label} XLR main gear torque link", [upper, hinge, lower],
                          .062, "fan", 12)
