# Digital Hangar asset contract

Blender scene uses metres and Z up. Nose points toward +Y, starboard toward +X. Body datum is z=0 and y=0 is mid-length. The standard Blender GLB export maps Blender +Z to glTF +Y (vertical) and Blender +Y to glTF −Z (nose).

Each aircraft module is scripts/digital-hangar/aircraft/<slug>.py with a SPEC dict and optional details(builder) function. Read the builder contract in schema.md. Use independent manufacturer-informed station curves and wing section tables, including real exterior dimensions, salient features and reference citations.

Master path assets/digital-hangar/<slug>.blend, with named/editable Blender geometry and object collections. Web directory public/models/digital-hangar/<slug>/ includes ultra.glb, balanced.glb, front-quarter.webp, side.webp, front.webp, top.webp, rear-quarter.webp, and metadata.json with measurements, source URLs, licensing, export statistics and quality evidence. Use a neutral ivory painted shell, slate-grey underside/fin markings, smoked windows, satin aluminium leading edges and intake lip, dark engine interiors, rubber tires and small red/green navigation lights. Keep materials shared and no external texture dependencies. Color accents are allowed where needed for readability.

LOD budgets are goals. Reduce sampled surfaces and minor hardware in Balanced while preserving silhouette; no tessellation to pad counts. Export at real scale, with only model geometry, then optimize with Meshopt. Bench models and legacy fallbacks stay in place.
