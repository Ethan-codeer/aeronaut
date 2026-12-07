# Aircraft module interface

Define SPEC with these keys:

* name, length, span, height, diameter, sources (list of dicts with title and url; include dimension provenance and what was directly confirmed), notes (list of modeling characteristics and approximations).
* body: tuple of (distance from nose, half-width, upper skin z, lower skin z), metres. First and last widths zero. Intermediate sections are interpolated with a shape-preserving cubic. Around each ring z uses the midpoint and a separate upper/lower height if a fifth value for the widest-section z is supplied.
* wing: tuple of (spanwise x, leading edge distance from nose, chord, vertical datum z, thickness ratio), ordered from root to tip. Include bend and tip transitions, more rows where curvature changes.
* tail: horizontal stabilizer sections, same schema as wing.
* fin: (z above body datum, leading edge distance from nose, chord, thickness ratio), ordered from root to tip.
* engines: starboard tuples (x, inlet distance from nose, center z, length, outer radius). Twins get one tuple and quads get two. Optional chevrons (integer), fan_blades (integer), geared_fan (bool), flatten_nacelle (0–0.25). Center z and radius refer to nacelle front.
* windows: tuples (start distance from nose, end distance from nose, spacing, z). Use multiple rows for upper-deck windows.
* doors: tuples (distance from nose, center z, width, height); symmetric.
* gear: tuples (x, distance from nose, tire radius, axle count, track width). x=0 produces nose gear only; positive x mirrors. Ground z is max(fin z) minus overall aircraft height.
* optional cargo: tuples (distance from nose, center z, width, height), starboard only.
* optional gear_axle_spacing: metres between axles, one entry per gear row. Omit for the generic tire-radius spacing.
* optional ventral_wingtip: secondary blade sections in wing coordinates.
* optional flap_track_fairings: (x, forward distance from nose, center z, length, width, height), mirrored.
* optional cockpit: tuple (start distance from nose, end distance, glass band center z, glass height, aft sweep), meters. Windscreen surface follows the fuselage. Set False to supply custom glazing through details(builder).
* optional raked detail function details(builder), called after generic systems. Builder exposes spec, tier, and body_point(distance, angle, offset=0), returning local (x,y,z) Blender coordinates, where angle=0 is starboard and pi/2 is top. Use named collections/materials through the builder or bpy as needed. Avoid overlapping coplanar surfaces.

No shared edits from model agents. Write module, optional sources/assets under your slug, and record findings. Main agent owns shared tooling and exports; 3 CPU cores and ~10 GB RAM, so keep research and test exports lightweight.
