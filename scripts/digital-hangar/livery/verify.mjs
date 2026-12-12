import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { readFile, readdir } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { NodeIO } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";
import { MeshoptDecoder } from "meshoptimizer";
import sharp from "sharp";
import { aircraftSlugs as aircraft } from "../fleet.mjs";

const root = fileURLToPath(new URL("../../../", import.meta.url));
const tiers = ["balanced", "ultra"];
const fuselage = [
  [32, 24, 2016, 200],
  [32, 224, 2016, 400],
];
const islands = {
  paint_fuselage: fuselage,
  paint_fuselage_belly: fuselage,
  paint_vertical_tail: [
    [32, 448, 480, 736],
    [512, 448, 960, 736],
  ],
  paint_engine: [
    [1000, 448, 1460, 628],
    [1510, 448, 1970, 628],
  ],
  paint_winglet: [[1000, 680, 1150, 760]],
};
const materialSlots = Object.keys(islands);
const liveryKey = (entry) => entry.liverySlug ?? entry.airlineSlug;
const json = async (file) => JSON.parse(await readFile(file, "utf8"));
const hash = (bytes) => createHash("sha256").update(bytes).digest("hex");
const sorted = (items) => [...items].sort();
const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ "meshopt.decoder": MeshoptDecoder });

function recordUVs(primitive, slot, bounds, world, label) {
  const uv = primitive.getAttribute("TEXCOORD_0");
  assert(uv?.getType() === "VEC2", `${label}: missing UV pairs`);
  assert.equal(
    uv.getCount(),
    primitive.getAttribute("POSITION").getCount(),
    label,
  );
  const indices = primitive.getIndices();
  const count = indices?.getCount() ?? uv.getCount();
  const pair = [];
  const point = [];
  const positions = primitive.getAttribute("POSITION");
  const corners = [];
  let previousRegion = -1;
  for (let i = 0; i < count; i++) {
    const vertex = indices ? indices.getScalar(i) : i;
    uv.getElement(vertex, pair);
    positions.getElement(vertex, point);
    const x = pair[0] * 2048;
    const y = pair[1] * 1024;
    // Allow one atlas pixel for quantization.
    const region = islands[slot].findIndex(
      ([x0, y0, x1, y1]) =>
        x >= x0 - 1 && x <= x1 + 1 && y >= y0 - 1 && y <= y1 + 1,
    );
    assert(region >= 0, `${label}: (${x}, ${y}) lies outside its atlas region`);
    if (i % 3)
      assert.equal(
        region,
        previousRegion,
        `${label}: triangle spans atlas islands`,
      );
    previousRegion = region;
    const box = bounds[region];
    box.minU = Math.min(box.minU, x);
    box.minV = Math.min(box.minV, y);
    box.maxU = Math.max(box.maxU, x);
    box.maxV = Math.max(box.maxV, y);
    const [px, py, pz] = point;
    const side = world[0] * px + world[4] * py + world[8] * pz + world[12];
    const aft = world[2] * px + world[6] * py + world[10] * pz + world[14];
    corners[i % 3] = [x, y, side, aft];
    if (i % 3 === 2) {
      const [a, b, c] = corners;
      if (slot !== "paint_winglet") {
        const side = (a[2] + b[2] + c[2]) / 3;
        // Nacelle islands represent each engine's own port and starboard surface.
        if (slot !== "paint_engine" && Math.abs(side) > 0.1) {
          box.sideCount++;
          if (region === Number(side > 0)) box.correctSide++;
        }
        for (const [start, end] of [
          [a, b],
          [b, c],
          [c, a],
        ]) {
          const dx = end[0] - start[0];
          const dz = end[3] - start[3];
          if (Math.abs(dx) < 1 || Math.abs(dz) < 0.02) continue;
          box.edgeCount++;
          if (region === Number(dx * dz < 0)) box.forwardEdge++;
        }
      }
      box.area +=
        Math.abs(
          (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]),
        ) / 2;
    }
  }
}

async function model(slug, tier, recorded) {
  const label = `${slug}/${tier}`;
  const bytes = await readFile(
    join(root, "public/models/digital-hangar", slug, tier + ".glb"),
  );
  assert.equal(recorded.sha256, hash(bytes), label + " digest");
  assert.equal(recorded.bytes, bytes.length, label + " size");
  const gltf = (await io.readBinary(bytes)).getRoot();
  assert(
    gltf
      .listExtensionsRequired()
      .some((e) => e.extensionName === "EXT_meshopt_compression"),
    label + " compression",
  );
  assert.equal(gltf.listTextures().length, 0, label + " embedded textures");
  const bounds = {};
  const assemblies = {
    paint_fuselage: "Fuselage",
    paint_fuselage_belly: "Fuselage",
    paint_vertical_tail: "Vertical tail",
    paint_engine: "Engine",
    paint_winglet: "Wing",
  };
  for (const node of gltf.listNodes()) {
    for (const primitive of node.getMesh()?.listPrimitives() ?? []) {
      const slot = primitive.getMaterial()?.getName();
      if (!slot?.startsWith("paint_")) continue;
      assert(Object.hasOwn(islands, slot), label + " unknown slot " + slot);
      assert.equal(
        node.getName(),
        assemblies[slot],
        label + " slot assembly " + slot,
      );
      bounds[slot] ??= islands[slot].map(() => ({
        minU: Infinity,
        minV: Infinity,
        maxU: -Infinity,
        maxV: -Infinity,
        area: 0,
        sideCount: 0,
        correctSide: 0,
        edgeCount: 0,
        forwardEdge: 0,
      }));
      recordUVs(
        primitive,
        slot,
        bounds[slot],
        node.getWorldMatrix(),
        `${label}/${slot}`,
      );
    }
  }
  for (const slot of materialSlots.filter((name) => name !== "paint_winglet")) {
    assert(bounds[slot], `${label}: missing ${slot}`);
    for (const box of bounds[slot]) {
      assert(box.area > 1, `${label}/${slot}: collapsed or absent UV island`);
      if (slot !== "paint_engine") {
        assert(
          box.sideCount && box.correctSide / box.sideCount > 0.98,
          `${label}/${slot}: port/starboard UV assignment (${box.correctSide}/${box.sideCount})`,
        );
      }
      assert(
        box.edgeCount && box.forwardEdge / box.edgeCount > 0.98,
        `${label}/${slot}: reversed artwork orientation (${box.forwardEdge}/${box.edgeCount})`,
      );
    }
  }
  return bounds;
}

function compareTiers(a, b, slug) {
  assert.deepEqual(
    sorted(Object.keys(a)),
    sorted(Object.keys(b)),
    slug + " tier slots",
  );
  for (const [slot, regions] of Object.entries(a)) {
    regions.forEach((box, i) => {
      const other = b[slot][i];
      // LOD tessellation can move extrema slightly. Both must cover the same atlas islands.
      for (const axis of ["minU", "minV", "maxU", "maxV"]) {
        assert(
          Math.abs(box[axis] - other[axis]) <= 8,
          `${slug}/${slot} island ${i} LOD bounds differ at ${axis}: ${box[axis]} vs ${other[axis]}`,
        );
      }
    });
  }
}

async function entriesOrEmpty(dir) {
  try {
    return await readdir(dir, { withFileTypes: true });
  } catch (error) {
    if (error.code === "ENOENT") return [];
    throw error;
  }
}

async function validateEntry(entry, candidate, museum) {
  const { id, aircraftSlug, airlineSlug } = entry;
  const coat = liveryKey(entry);
  const label = `${aircraftSlug}/${coat}`;
  assert.equal(id, aircraftSlug + "-" + coat, label + " identity");
  assert.match(
    airlineSlug,
    /^[a-z0-9]+(?:-[a-z0-9]+)*$/,
    label + " airline slug",
  );
  assert.equal(entry.schemaVersion, 1, label);
  assert.match(coat, /^[a-z0-9]+(?:-[a-z0-9]+)*$/, label + " livery slug");
  assert(
    ["standard", "special", "historical"].includes(entry.category) &&
      !entry.concept,
    label + " invalid airline livery category",
  );
  assert(
    entry.scope === "fleet-standard" ||
      (entry.scope === "individual-aircraft" && entry.registration),
    label + " invalid livery scope",
  );
  assert.equal(entry.uvVersion, aircraftSlug + "-v1", label);
  assert.deepEqual(
    sorted(entry.materialSlots),
    sorted(materialSlots),
    label + " slot map",
  );
  assert.equal(
    candidate.rightsStatus,
    "cleared",
    label + " source rights status",
  );
  assert.equal(
    candidate.verificationStatus,
    "verified",
    label + " source verification",
  );
  for (const key of [
    "nameZh",
    "nameEn",
    "airlineSlug",
    "liverySlug",
    "era",
    "registration",
    "scope",
    "category",
    "brandColor",
    "sources",
    "rightsStatus",
    "rightsNote",
    "verificationStatus",
    "verifiedAt",
  ]) {
    assert.deepEqual(
      entry[key],
      candidate[key],
      `${label}: ${key} disagrees with candidate`,
    );
  }
  const story = museum.find(
    (row) =>
      row.slug === candidate.museumLiverySlug &&
      row.aircraftSlug ===
        (aircraftSlug === "747-8i" ? "747-8" : aircraftSlug) &&
      row.airlineSlug === airlineSlug &&
      row.scope === candidate.scope &&
      (row.scope !== "individual-aircraft" ||
        row.registration === candidate.registration),
  );
  assert.equal(
    entry.museumLiverySlug,
    story?.slug ?? "3d-" + id,
    label + " museum route",
  );
  if (story) {
    assert.equal(story.airlineSlug, airlineSlug, label + " museum airline");
    assert.equal(
      story.aircraftSlug === "747-8" ? "747-8i" : story.aircraftSlug,
      aircraftSlug,
      label + " museum aircraft",
    );
  }
  assert(entry.rightsNote?.trim(), label + " missing rights note");
  assert.match(
    entry.verifiedAt,
    /^\d{4}-\d{2}-\d{2}$/,
    label + " verification date",
  );
  for (const kind of ["fleet", "appearance", "rights"]) {
    assert(
      entry.sources.some((s) => s.kind === kind),
      label + " missing " + kind + " evidence",
    );
  }
  for (const source of entry.sources) {
    assert(source.title?.trim(), label + " source title");
    const url = new URL(source.url);
    assert.equal(url.protocol, "https:", label + " source protocol");
    assert(
      !/(^|\.)example\.(com|org|net)$/.test(url.hostname),
      label + " placeholder source",
    );
  }
  const original = await readFile(
    join(root, "assets/liveries", aircraftSlug, coat + ".svg"),
    "utf8",
  );
  assert.match(
    original,
    /viewBox\s*=\s*["']0\s+0\s+2048\s+1024["']/,
    label + " source viewBox",
  );
  // Rasterize the checked-in SVG independently. WebP compression makes byte comparison unsuitable.
  const reference = await sharp(Buffer.from(original))
    .resize(256, 128)
    .flatten({ background: "#ffffff" })
    .removeAlpha()
    .raw()
    .toBuffer();
  const url = "/liveries/" + label;
  const directory = join(root, "public", url);
  assert.deepEqual(
    await json(join(directory, "manifest.json")),
    entry,
    label + " manifest differs from registry",
  );
  for (const [tier, suffix, width] of [
    ["balanced", "2k", 2048],
    ["ultra", "4k", 4096],
  ]) {
    const texture = entry.textures[tier];
    assert.equal(
      texture.baseColor,
      url + "/basecolor-" + suffix + ".webp",
      label,
    );
    const bytes = await readFile(join(root, "public", texture.baseColor));
    assert.equal(hash(bytes), texture.sha256, label + " " + tier + " digest");
    assert.equal(bytes.length, texture.bytes, label + " " + tier + " bytes");
    const meta = await sharp(bytes).metadata();
    assert.equal(meta.format, "webp", label);
    const actual = await sharp(bytes)
      .resize(256, 128)
      .removeAlpha()
      .raw()
      .toBuffer();
    assert.equal(
      actual.length,
      reference.length,
      label + " source image channels",
    );
    let difference = 0;
    for (let i = 0; i < actual.length; i++)
      difference += Math.abs(actual[i] - reference[i]);
    assert(
      difference / actual.length < 4,
      label + " public texture differs from checked-in artwork",
    );
    assert.deepEqual(
      [meta.width, meta.height, texture.width, texture.height],
      [width, width / 2, width, width / 2],
      label + " resolution",
    );
  }
  assert.equal(entry.preview, url + "/preview.webp", label + " preview URL");
  const views = new Set();
  for (const name of ["preview", "side", "tail"]) {
    const bytes = await readFile(join(directory, name + ".webp"));
    const { format, width, height } = await sharp(bytes).metadata();
    assert.equal(format, "webp", label + " preview encoding");
    assert.deepEqual(
      [width, height],
      [960, 600],
      label + " preview dimensions",
    );
    const sha256 = hash(bytes);
    assert(!views.has(sha256), label + " duplicate preview " + name);
    views.add(sha256);
    assert.deepEqual(
      entry.imagery[name],
      {
        path: url + "/" + name + ".webp",
        width,
        height,
        bytes: bytes.length,
        sha256,
      },
      label + " preview metadata",
    );
  }
}

await MeshoptDecoder.ready;
const selected = process.argv.slice(2);
const registry = await json(join(root, "data/aircraft-liveries/catalog.json"));
assert.equal(
  new Set(registry.map((entry) => entry.id)).size,
  registry.length,
  "Duplicate registry ID",
);
for (const entry of registry)
  assert(
    aircraft.includes(entry.aircraftSlug),
    "Unknown registry aircraft " + entry.aircraftSlug,
  );
const museum = await json(join(root, "data/liveries.json"));
const catalog = await json(join(root, "data/digital-hangar.json"));
assert.deepEqual(
  sorted(catalog.map((entry) => entry.slug)),
  sorted(aircraft),
  "Aircraft inventory",
);
const failures = [];
for (const slug of selected.length ? new Set(selected) : aircraft) {
  try {
    assert(aircraft.includes(slug), "Unknown aircraft " + slug);
    const metadata = await json(
      join(root, "public/models/digital-hangar", slug, "metadata.json"),
    );
    assert.equal(metadata.uvVersion, slug + "-v1", slug + " model UV version");
    const record = catalog.find((entry) => entry.slug === slug);
    assert.equal(
      record.uvVersion,
      metadata.uvVersion,
      slug + " registry UV version",
    );
    const variants = [];
    for (const tier of tiers) {
      assert.equal(
        record.variants[tier].sha256,
        metadata.variants[tier].sha256,
        slug + " catalog hash",
      );
      variants.push(await model(slug, tier, metadata.variants[tier]));
    }
    compareTiers(...variants, slug);
    const sourceDir = join(root, "assets/liveries", slug);
    const template = await readFile(join(sourceDir, "uv-template.svg"), "utf8");
    assert.match(template, /<svg\b/, slug + " UV template");
    const files = await entriesOrEmpty(sourceDir);
    const candidates = files.some((f) => f.name === "candidates.json")
      ? await json(join(sourceDir, "candidates.json"))
      : [];
    assert.equal(
      new Set(candidates.map(liveryKey)).size,
      candidates.length,
      slug + " duplicate candidates",
    );
    const live = registry.filter((entry) => entry.aircraftSlug === slug);
    assert.deepEqual(
      sorted(live.map(liveryKey)),
      sorted(
        candidates
          .filter(
            (c) =>
              c.rightsStatus === "cleared" &&
              c.verificationStatus === "verified",
          )
          .map(liveryKey),
      ),
      slug + " verified inventory",
    );
    const directories = await entriesOrEmpty(
      join(root, "public/liveries", slug),
    );
    assert.deepEqual(
      sorted(directories.filter((f) => f.isDirectory()).map((f) => f.name)),
      sorted(live.map(liveryKey)),
      slug + " orphaned or absent published livery",
    );
    for (const entry of live) {
      const candidate = candidates.find(
        (c) => liveryKey(c) === liveryKey(entry),
      );
      assert(candidate, entry.id + " missing source record");
      await validateEntry(entry, candidate, museum);
    }
    console.log(
      `${slug}: both paint UV tiers and ${live.length} published liveries verified`,
    );
  } catch (error) {
    failures.push(slug + ": " + error.message);
  }
}
for (const failure of failures) console.error(failure);
if (failures.length) process.exitCode = 1;
