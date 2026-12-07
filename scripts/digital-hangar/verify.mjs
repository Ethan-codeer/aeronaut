import assert from "node:assert/strict";
import { execFile } from "node:child_process";
import { createHash } from "node:crypto";
import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { parseArgs, promisify } from "node:util";
import { NodeIO, Primitive } from "@gltf-transform/core";
import { ALL_EXTENSIONS } from "@gltf-transform/extensions";
import { getBounds } from "@gltf-transform/functions";
import validator from "gltf-validator";
import { MeshoptDecoder } from "meshoptimizer";
import sharp from "sharp";

const slugs = [
  "a320neo",
  "a350-900",
  "a380-800",
  "737-max-8",
  "747-8i",
  "787-9",
  "c919",
  "e195-e2",
];
const renders = [
  "front-quarter.webp",
  "side.webp",
  "front.webp",
  "top.webp",
  "rear-quarter.webp",
];
const assemblies = [
  "Fuselage",
  "Wing",
  "Vertical tail",
  "Horizontal tail",
  "Engine",
  "Gear",
];
const maxGLBBytes = 16 * 1024 * 1024;
const rootDirectory = fileURLToPath(new URL("../../", import.meta.url));
const { values, positionals } = parseArgs({
  allowPositionals: true,
  options: {
    "base-url": { type: "string" },
    blender: { type: "string" },
    decoded: { type: "string" },
    report: { type: "string" },
  },
});
const selections = positionals.length ? [...new Set(positionals)] : slugs;
for (const slug of selections) {
  assert(slugs.includes(slug), `Unknown aircraft: ${slug}`);
}
if (values.decoded) await mkdir(values.decoded, { recursive: true });

function sha256(bytes) {
  return createHash("sha256").update(bytes).digest("hex");
}

async function verifyServed(slug, name, hash, expectedType) {
  if (!values["base-url"]) return;
  const url = new URL(
    `/models/digital-hangar/${slug}/${name}`,
    values["base-url"],
  );
  const response = await fetch(url, { signal: AbortSignal.timeout(15_000) });
  assert.equal(response.status, 200, `${url.pathname}: HTTP status`);
  assert.equal(
    new URL(response.url).origin,
    url.origin,
    `${url.pathname}: HTTP origin`,
  );
  assert.match(
    response.headers.get("content-type") ?? "",
    expectedType,
    `${url.pathname}: HTTP content type`,
  );
  const bytes = Buffer.from(await response.arrayBuffer());
  assert.equal(sha256(bytes), hash, `${url.pathname}: served SHA-256`);
}

function measure(bounds, axes) {
  return Object.fromEntries(
    Object.entries(axes).map(([dimension, axis]) => [
      dimension,
      bounds.max[axis] - bounds.min[axis],
    ]),
  );
}

function checkDimensions(actual, nominal, context) {
  for (const key of ["span", "height", "length"]) {
    // Allow modest differences from aerials, tires and curved wingtip extremities.
    const tolerance = Math.max(0.08, nominal[key] * 0.01);
    assert(
      Math.abs(actual[key] - nominal[key]) <= tolerance,
      `${context}: ${key} ${actual[key].toFixed(3)} m differs from ${nominal[key]} m by more than ${tolerance.toFixed(3)} m`,
    );
  }
}

function verifyMetadata(metadata, catalogEntry, slug) {
  assert.equal(metadata.slug, slug, `${slug}: metadata identity`);
  assert(metadata.name?.trim(), `${slug}: missing aircraft name`);
  assert.equal(metadata.license, "CC0-1.0", `${slug}: asset license`);
  for (const key of ["span", "height", "length", "diameter"]) {
    const metres = metadata.dimensions?.[key];
    assert(Number.isFinite(metres) && metres > 0, `${slug}: invalid ${key}`);
  }
  assert(metadata.sources?.length > 0, `${slug}: missing provenance`);
  for (const source of metadata.sources) {
    assert(source.title?.trim(), `${slug}: source needs a title`);
    assert.equal(new URL(source.url).protocol, "https:", `${slug}: source URL`);
  }
  assert(
    metadata.notes?.length && metadata.notes.every((note) => note.trim()),
    `${slug}: missing modeling notes`,
  );
  assert.deepEqual([...metadata.renders].sort(), [...renders].sort());
  assert.deepEqual(metadata.coordinates, {
    units: "metres",
    up: "+Y",
    forward: "-Z",
  });
  assert(catalogEntry, `${slug}: missing from the viewer catalog`);
  assert.equal(
    catalogEntry.name,
    metadata.name,
    `${slug}: catalog aircraft name`,
  );
  assert.deepEqual(
    catalogEntry.renders,
    metadata.renders,
    `${slug}: catalog renders`,
  );
  for (const tier of ["balanced", "ultra"]) {
    for (const key of ["bytes", "sha256", "triangles", "textures"]) {
      assert.equal(
        catalogEntry.variants[tier][key],
        metadata.variants[tier][key],
        `${slug}/${tier}: catalog ${key}`,
      );
    }
  }
}

function auditIssues(issues, label) {
  const relevant = issues.messages.filter(({ severity }) => severity < 2);
  assert.equal(issues.numErrors, 0, `${label}: ${JSON.stringify(relevant)}`);
  return {
    warnings: issues.numWarnings,
    warningCodes: [...new Set(relevant.map(({ code }) => code))],
  };
}

async function verifyVariant(io, directory, metadata, tier) {
  const label = `${metadata.slug}/${tier}`;
  const bytes = await readFile(join(directory, `${tier}.glb`));
  const recorded = metadata.variants?.[tier];
  assert(recorded, `${label}: missing variant metadata`);
  assert.equal(bytes.length, recorded.bytes, `${label}: byte count`);
  assert(
    bytes.length <= maxGLBBytes,
    `${label}: exceeds the viewer's 16 MiB download ceiling`,
  );
  assert.equal(sha256(bytes), recorded.sha256, `${label}: SHA-256`);
  await verifyServed(
    metadata.slug,
    `${tier}.glb`,
    recorded.sha256,
    /^(model\/gltf-binary|application\/octet-stream)(?:;|$)/i,
  );
  const original = await validator.validateBytes(bytes, {
    uri: `${label}.glb`,
  });
  const source = auditIssues(original.issues, label);
  const document = await io.readBinary(bytes);
  const root = document.getRoot();
  const compression = root
    .listExtensionsRequired()
    .find((extension) => extension.extensionName === "EXT_meshopt_compression");
  assert(compression, `${label}: Meshopt compression is required`);
  assert.equal(root.listScenes().length, 1, `${label}: one aircraft scene`);
  const [scene] = root.listScenes();
  assert.equal(root.listCameras().length, 0, `${label}: unexpected camera`);
  assert.equal(
    root.listAnimations().length,
    0,
    `${label}: unexpected animation`,
  );
  assert.equal(
    root.listTextures().length,
    0,
    `${label}: expected solid materials`,
  );
  assert.equal(recorded.textures, 0, `${label}: texture count`);
  const materialNames = root
    .listMaterials()
    .map((material) => material.getName());
  assert(
    materialNames.length > 1 && materialNames.every(Boolean),
    `${label}: named shared materials needed`,
  );
  assert.equal(
    new Set(materialNames).size,
    materialNames.length,
    `${label}: duplicate materials`,
  );

  let triangles = 0;
  let drawCalls = 0;
  const parts = new Map();
  scene.traverse((node) => {
    const mesh = node.getMesh();
    if (!mesh) return;
    parts.set(node.getName(), node);
    for (const primitive of mesh.listPrimitives()) {
      assert.equal(primitive.getMode(), Primitive.Mode.TRIANGLES, label);
      const position = primitive.getAttribute("POSITION");
      assert(position?.getCount() > 0, `${label}: missing vertices`);
      assert(primitive.getAttribute("NORMAL"), `${label}: missing normals`);
      assert(primitive.getMaterial(), `${label}: missing material`);
      const triangleCorners =
        primitive.getIndices()?.getCount() ?? position.getCount();
      assert.equal(triangleCorners % 3, 0, `${label}: partial triangle`);
      triangles += triangleCorners / 3;
      drawCalls += 1;
    }
  });
  assert(triangles > 0, `${label}: empty scene`);
  assert.equal(triangles, recorded.triangles, `${label}: triangle count`);
  assert.equal(
    materialNames.length,
    recorded.materials,
    `${label}: material count`,
  );
  assert.equal(drawCalls, recorded.primitives, `${label}: primitive count`);
  for (const name of assemblies)
    assert(parts.has(name), `${label}: missing ${name}`);
  const bounds = getBounds(scene);
  const dimensions = measure(bounds, { span: 0, height: 1, length: 2 });
  checkDimensions(dimensions, metadata.dimensions, label);
  const tail = getBounds(parts.get("Vertical tail"));
  const gear = getBounds(parts.get("Gear"));
  const midLength = (bounds.min[2] + bounds.max[2]) / 2;
  assert(tail.min[2] > midLength, `${label}: the tail must face +Z`);
  assert(gear.min[2] < midLength, `${label}: the nose gear must face -Z`);
  assert(
    tail.max[1] > gear.max[1] && gear.min[1] < tail.min[1],
    `${label}: model must stand upright along +Y`,
  );

  // Khronos' validator can inspect the container, but it cannot decode Meshopt.
  compression.dispose();
  const buffer = root.listBuffers()[0] ?? document.createBuffer();
  for (const accessor of root.listAccessors()) accessor.setBuffer(buffer);
  const decoded = await io.writeBinary(document);
  const roundTrip = await validator.validateBytes(decoded, {
    uri: `${label}-decoded.glb`,
  });
  const uncompressed = auditIssues(roundTrip.issues, `${label} (decoded)`);
  if (values.decoded) {
    await writeFile(
      join(values.decoded, `${metadata.slug}-${tier}.glb`),
      decoded,
    );
  }
  return {
    bytes: bytes.length,
    sha256: recorded.sha256,
    triangles,
    drawCalls,
    materials: materialNames,
    dimensions,
    bounds,
    gltfValidation: { source, uncompressed },
  };
}

async function verifyRenders(directory, slug) {
  const seen = new Set();
  const results = [];
  for (const name of renders) {
    const bytes = await readFile(join(directory, name));
    const hash = sha256(bytes);
    assert(!seen.has(hash), `${slug}: repeated render ${name}`);
    seen.add(hash);
    const image = sharp(bytes);
    const { format, width, height } = await image.metadata();
    assert.equal(format, "webp", `${slug}/${name}: image format`);
    assert.equal(width, 1200, `${slug}/${name}: image width`);
    assert.equal(height, 750, `${slug}/${name}: image height`);
    const { channels } = await image.stats();
    assert(
      channels.slice(0, 3).some(({ stdev }) => stdev > 5),
      `${slug}/${name}: blank-looking image`,
    );
    await verifyServed(slug, name, hash, /^image\/webp(?:;|$)/i);
    results.push({ name, width, height, bytes: bytes.length, sha256: hash });
  }
  return results;
}

async function verifyMasterHeader(file) {
  const bytes = await readFile(file);
  const plain = bytes.subarray(0, 7).toString() === "BLENDER";
  const compressed =
    bytes.subarray(0, 4).equals(Buffer.from([0x28, 0xb5, 0x2f, 0xfd])) ||
    bytes.subarray(0, 2).equals(Buffer.from([0x1f, 0x8b]));
  assert(plain || compressed, `${file}: expected a Blender file`);
  return { bytes: bytes.length, sha256: sha256(bytes) };
}

async function openMasters(files) {
  const script = `
import bpy
import json
import sys
from mathutils import Vector

for filename in sys.argv[sys.argv.index("--") + 1:]:
    bpy.ops.wm.open_mainfile(filepath=filename, load_ui=False, use_scripts=False)
    scene = bpy.context.scene
    mesh_objects = [obj for obj in scene.objects if obj.type == "MESH" and obj.data.vertices]
    depsgraph = bpy.context.evaluated_depsgraph_get()
    bounds = [[float("inf")] * 3, [float("-inf")] * 3]
    for obj in mesh_objects:
        evaluated = obj.evaluated_get(depsgraph)
        for point in evaluated.bound_box:
            position = evaluated.matrix_world @ Vector(point)
            for axis in range(3):
                bounds[0][axis] = min(bounds[0][axis], position[axis])
                bounds[1][axis] = max(bounds[1][axis], position[axis])
    print("HANGAR_MASTER " + json.dumps({
        "file": filename,
        "meshObjects": len(mesh_objects),
        "namedCollections": [col.name for col in bpy.data.collections if col.objects],
        "unitSystem": scene.unit_settings.system,
        "unitScale": scene.unit_settings.scale_length,
        "bounds": {"min": bounds[0], "max": bounds[1]},
    }), flush=True)
`;
  const { stdout } = await promisify(execFile)(
    values.blender,
    [
      "--background",
      "--factory-startup",
      "--disable-autoexec",
      "--threads",
      "1",
      "--python-exit-code",
      "1",
      "--python-expr",
      script,
      "--",
      ...files,
    ],
    { timeout: 120_000 },
  );
  const prefix = "HANGAR_MASTER ";
  return new Map(
    stdout
      .split("\n")
      .filter((line) => line.startsWith(prefix))
      .map((line) => JSON.parse(line.slice(prefix.length)))
      .map(({ file, ...result }) => [file, result]),
  );
}

await MeshoptDecoder.ready;
const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ "meshopt.decoder": MeshoptDecoder });
const aircraft = {};
const failures = [];
const masterFiles = [];
const catalog = JSON.parse(
  await readFile(join(rootDirectory, "data/digital-hangar.json"), "utf8"),
);
const catalogBySlug = new Map(catalog.map((entry) => [entry.slug, entry]));
assert.equal(
  catalogBySlug.size,
  catalog.length,
  "Duplicate viewer catalog slugs",
);
if (!positionals.length)
  assert.deepEqual([...catalogBySlug.keys()].sort(), [...slugs].sort());
for (const slug of selections) {
  try {
    const directory = join(rootDirectory, "public/models/digital-hangar", slug);
    const metadataBytes = await readFile(join(directory, "metadata.json"));
    const metadata = JSON.parse(metadataBytes.toString("utf8"));
    verifyMetadata(metadata, catalogBySlug.get(slug), slug);
    await verifyServed(
      slug,
      "metadata.json",
      sha256(metadataBytes),
      /^application\/json(?:;|$)/i,
    );
    const file = join(rootDirectory, "assets/digital-hangar", `${slug}.blend`);
    const master = await verifyMasterHeader(file);
    const balanced = await verifyVariant(io, directory, metadata, "balanced");
    const ultra = await verifyVariant(io, directory, metadata, "ultra");
    assert(
      balanced.triangles < ultra.triangles,
      `${slug}: Balanced triangle savings`,
    );
    assert(balanced.bytes < ultra.bytes, `${slug}: Balanced download savings`);
    checkDimensions(
      balanced.dimensions,
      ultra.dimensions,
      `${slug} LOD agreement`,
    );
    aircraft[slug] = {
      master,
      variants: { balanced, ultra },
      renders: await verifyRenders(directory, slug),
    };
    masterFiles.push({ slug, file, dimensions: metadata.dimensions });
    console.log(
      `${slug}: ${balanced.triangles} Balanced / ${ultra.triangles} Ultra triangles, five WebP views`,
    );
  } catch (error) {
    failures.push(`${slug}: ${error.message}`);
  }
}

if (values.blender && masterFiles.length) {
  const response = await openMasters(masterFiles.map(({ file }) => file));
  for (const { file, slug, dimensions } of masterFiles) {
    try {
      const opened = response.get(file);
      assert(
        opened?.meshObjects > 1,
        `${slug}: missing editable mesh assemblies`,
      );
      assert(
        opened.namedCollections.length > 1,
        `${slug}: missing named collections`,
      );
      assert.equal(opened.unitSystem, "METRIC", `${slug}: Blender unit system`);
      assert.equal(
        opened.unitScale,
        1,
        `${slug}: Blender scene must use metres`,
      );
      checkDimensions(
        measure(opened.bounds, { span: 0, length: 1, height: 2 }),
        dimensions,
        `${slug} master`,
      );
      Object.assign(aircraft[slug].master, opened);
    } catch (error) {
      failures.push(`${slug}: ${error.message}`);
    }
  }
}

if (values.report) {
  const report = { checkedAt: new Date().toISOString(), aircraft, failures };
  await writeFile(values.report, JSON.stringify(report, null, 2) + "\n");
}
for (const failure of failures) console.error(failure);
if (failures.length) process.exitCode = 1;
else
  console.log(
    `Verified ${selections.length} aircraft, ${selections.length * 2} GLBs and ${selections.length * renders.length} renders.`,
  );
