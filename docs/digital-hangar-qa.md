# Digital Hangar verification

From the repository root, after installing dependencies with Node 22, run the asset checks.

```sh
node scripts/digital-hangar/verify.mjs --blender blender --report /tmp/digital-hangar-verification.json
```

The verifier checks eight editable Blender masters, sixteen Meshopt GLBs and forty distinct WebP renders. It compares decoded world-space length, wingspan and height with the cited nominal dimensions. Each dimension has a tolerance of 1 percent or 0.08 m, whichever is larger. Named aircraft parts identify the nose and vertical axis independently of the model's extents. The report records per-variant dimensions, triangles, primitive counts, material names, bytes, SHA-256 and any Khronos validator warnings.

To inspect the meshes in another viewer, add `--decoded /tmp/digital-hangar-decoded`. The verifier writes uncompressed GLBs there after the Meshopt round-trip. To check specific models, pass their slugs, for example `a350-900 747-8i`. The `--blender blender` option opens each master and checks its editability, metre units and bounds.

The v1.4.0 run opened all eight masters in Blender 4.3.2. All sixteen compressed and decoded GLBs passed the Khronos validator with zero errors or warnings. Decoded dimensions differed from the documented aircraft envelopes by at most 0.023 percent. The forty WebP files measured 1200 × 750 and showed the expected aircraft without cropping. [Asset verification report](digital-hangar-asset-checks.json)

## Static export and browser

```sh
npm run build
npm run preview:ipad
```

In another shell, check the same-origin URLs and bytes served by the build.

```sh
TEST_BASE_URL=http://localhost:4173 npm run test:routes
node scripts/digital-hangar/verify.mjs --base-url http://localhost:4173
```

- Start at `/lab/3d-explorer`. Check that the static images are usable and no GLB appears in Network before activation. Select a different aircraft and check that the poster and Atlas link follow the selection.
- Activate the selected model. Check the Balanced GLB, camera presets, reset, keyboard rotation and zoom, and Studio, Clay and Wireframe. Switch to Ultra, check its download, then close the viewer and check that the poster returns.
- Use an Atlas page to check structure highlighting, its description and the dictionary link. Open the separate developer benchmark from the Explorer.
- Simulate a failed Ultra download. Verify the fallback image and Balanced retry. On a touch viewport, check the page outside the canvas still scrolls, controls wrap cleanly, and the viewer can close.

`/atlas/747-8` is the existing Atlas route for the `747-8i` asset. Desktop Chromium and Linux WebKit can exercise their real WebGL runtimes with desktop and touch-sized viewports. A physical iPad is needed to measure Safari frame rates, thermal behavior and multi-touch ergonomics on that hardware.
