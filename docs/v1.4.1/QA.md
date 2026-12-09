# Livery verification

## Viewer regression

The December 8 component tests used the production Three.js viewer, its React controls, one packed A320neo in two mesh tiers and two locally generated striped WebPs. The synthetic artwork stayed in the test workspace. A Three.js observer recorded object identities, material assignments and camera matrices after a manual rotation and zoom. Screenshots confirmed that the visible paint changed.

| Browser | Viewport | Result |
| --- | --- | --- |
| Chromium 156.0.8078.79 | 1032 px desktop | Both desktop regression sequences passed |
| WebKit 26.5 | 1032 px desktop | Both desktop regression sequences passed |
| WebKit 26.5 | 768 px, emulated iPad Mini | Touch selection, rendering, exit and viewport width passed |
| WebKit 26.5 | 390 px, emulated iPhone 13 | Touch selection, rendering, exit and viewport width passed |

The desktop tests opened a normal aircraft URL and confirmed that the poster loaded without a model or Base Color request. A valid livery deep link loaded one Balanced GLB and one 2048 × 1024 map. Switching paint retained the scene, camera, world and projection matrices, mesh geometries and materials on unpainted surfaces. All five A320neo paint slots used one shared texture. Explicit Ultra selection loaded one Ultra GLB and the 4096 × 2048 map for the active livery.

A forced HTTP 503 left the previous paint applied. Retry succeeded. A delayed request followed by selection of Default White finished with neutral materials and no stale map. Exiting removed the canvas. Each touch run requested one Balanced GLB and exactly two 2K textures across two paint selections. Mobile coverage used Playwright device emulation on Linux WebKit.

## Reproducing asset checks

Run both checks from the repository root. Each command accepts one or more aircraft slugs to limit the check.

```sh
node scripts/digital-hangar/verify.mjs
node scripts/digital-hangar/livery/verify.mjs
```

The first command validates the compressed and decoded glTFs, catalog statistics, axes, dimensions, editable master headers and five neutral renders per aircraft. Its optional `--blender` argument opens the editable masters. The second reads every indexed paint triangle in both tiers, checks assembly ownership, atlas bounds, island continuity, area, longitudinal direction and agreement between mesh tiers. For published liveries it checks source review records, independently rasterizes the checked-in SVG, compares it to both downloadable textures, and verifies preview metadata, SHA-256 digests and museum links.

## Evidence links

All 32 distinct fleet, appearance and rights URLs cited by the eight release entries returned HTTP 200 on December 9. The responses included the named airline fleet pages, aircraft photographs, logo records and copyright guidance. The individual URLs and review notes are recorded with each livery.

## Production export

The December 9 asset check passed for eight aircraft, 16 compressed GLBs, 40 neutral views, 16 airline Base Color textures and 24 airline previews. Blender reopened all eight master files. The full decode, dimensions, triangle counts, filenames, hashes and master inspection results are in [ASSET-VALIDATION.json](ASSET-VALIDATION.json). The catalog published eight liveries across six aircraft. Both C919 and 787-9 passed the geometry and paint UV checks with the neutral finish available.

Chromium checked the museum deep link, served manifest and SHA-256 of every Base Color and preview for all eight entries over HTTP on the local production export. Starting from the museum gallery, it opened the Lufthansa 747-8i story and entered the 3D viewer. Selecting Korean Air, then Lufthansa again, downloaded three selected 2K textures and a single Balanced GLB. The observer confirmed the camera matrices, geometries, materials on unpainted parts and texture-object count stayed stable. The two canvas images differed. The return link opened the matching Lufthansa 747-8i story.

Desktop WebKit and its iPad Mini and iPhone 13 touch profiles passed the same round trip and paint switch. Every run reported two renderer texture objects before and after replacement and a 10.67 MiB mipmapped Base Color estimate. These single-run timings came from the local production export with software graphics.

| Profile | First-frame submission | Initial Lufthansa texture | Switch to Korean Air |
| --- | ---: | ---: | ---: |
| Chromium desktop | 937 ms | 1287 ms | 68 ms |
| WebKit desktop | 2178 ms | 533 ms | 98 ms |
| WebKit, emulated iPad Mini | 1797 ms | 496 ms | 72 ms |
| WebKit, emulated iPhone 13 | 1847 ms | 559 ms | 122 ms |

Both desktop engines also repeated the HTTP 503, retry and late-request cancellation cases on the production 747-8i using its Lufthansa and Korean Air textures. A subsequent change to Ultra loaded exactly one Ultra GLB and one 4K Lufthansa map. Each test exited successfully and released the canvas.
