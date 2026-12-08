# Beyond the White asset standard

The V1.4 Blender coordinates remain metres with +Y forward, +X starboard and +Z up. Retain the original airframe station curves except where evidence justifies a local change. Update the engine tuples and any custom exhaust or fairing keyed to them together. Document unchanged stations, reference pages, old and new coordinates, and the limits of photographic estimates.

Each geometry module may set `cockpit=False` and define individual panes using either its current custom construction or a shared `windshields(builder, panels, surround=None)` function imported from `windshield`. Panels are sequences of (distance from nose in metres, angle in degrees above starboard horizontal) points around a pane, authored starboard and mirrored across centreline. A panel's entire surface is mapped onto the real shell. Use points near angle 90 for central panes and range from 90 down towards the side. Use a separate optional polygon for the aircraft-specific painted surround. Leave real gaps between panes. Provide independent exact reference links and geometry review data per slug under `docs/v1.4.1/aircraft/<slug>.md`.

## Painting a livery

Keep one shared Base Color atlas per livery and UV compatibility between both mesh tiers. Use source SVGs with `viewBox="0 0 2048 1024"` stored at `assets/liveries/<aircraft-slug>/<airline-slug>.svg`. Publish optimized WebP at 2048×1024 and 4096×2048. Use the actual Blender UV template `assets/liveries/<aircraft-slug>/uv-template.svg` when placing artwork. Authored raster assets, runtime, manifests and rendering are assembled centrally. Coordinate definitions in SVG raster convention y down:

| Region | x | y | orientation |
| --- | --- | --- | --- |
| Port fuselage | 32–2016 | 24–200 | nose left, crown top |
| Starboard fuselage | 32–2016 | 224–400 | nose right, crown top |
| Port vertical tail | 32–480 | 448–736 | forward left, tip top |
| Starboard vertical tail | 512–960 | 448–736 | forward right, tip top |
| Port nacelles | 1000–1460 | 448–628 | inlet left, top up |
| Starboard nacelles | 1510–1970 | 448–628 | inlet right, top up |
| Winglets | 1000–1150 | 680–760 | flat color swatch |

Outer atlas padding is authored by extending local color at least 8 SVG pixels past each island. Base paint defaults to white for artwork, glass and exposed metal remain separate. Body vertical UV uses elliptical angular position, with middle line at the widest section. Fin mapping uses actual longitudinal/elevation bounds and must follow the reference outline exported by Blender. Nacelle artwork centered around the midpoint of each local engine region uses the same pattern per side. Use independently readable left/right wordmarks and match color along the top and bottom seams. Do not use photo projection.

Optional `assets/liveries/<aircraft-slug>/candidates.json` is an array of entries as follows. Pending candidates may omit source SVG. Render/public generation includes only reviewed entries with complete source, appropriate redistribution rights and a legitimate aircraft match.

```json
{
  "airlineSlug": "example",
  "nameZh": "中文名称",
  "nameEn": "Airline",
  "era": "2024–present",
  "registration": null,
  "scope": "fleet-standard",
  "category": "standard",
  "museumLiverySlug": null,
  "brandColor": "#123456",
  "sources": [
    { "kind": "fleet", "url": "https://example.com", "title": "Model and fleet" },
    { "kind": "appearance", "url": "https://example.com", "title": "Appearance and period" },
    { "kind": "rights", "url": "https://example.com", "title": "Source or rights terms" }
  ],
  "rightsStatus": "cleared",
  "rightsNote": "Explain independently redrawn elements, public-domain or licensed components, and any trademark conditions. Do not claim airline marks as CC0.",
  "verificationStatus": "verified",
  "verifiedAt": "2026-12-08"
}
```

Use `rightsStatus: "pending-review"` or `verificationStatus: "pending"` for unresolved combinations even if the appearance is known. Do not download unrelated third-party artwork into the public directory. A photo license does not itself clear a depicted mark. Lead owns shared code and templates. Model workers own only their aircraft module, review notes and livery source folder, excluding generated UV templates.
