import { createHash } from "node:crypto";
import { mkdir, readFile, readdir, writeFile } from "node:fs/promises";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "sharp";

const root = resolve(dirname(fileURLToPath(import.meta.url)), "../../..");
const sourceRoot = join(root, "assets/liveries");
const publicRoot = join(root, "public/liveries");
const paintSlots = [
  "paint_fuselage",
  "paint_fuselage_belly",
  "paint_vertical_tail",
  "paint_engine",
  "paint_winglet",
];
const [action, selected] = process.argv.slice(2);
if (
  !["prepare", "finalize", "catalog"].includes(action) ||
  (action === "catalog" ? selected : !selected)
) {
  throw Error(
    "Usage: node scripts/digital-hangar/livery/pack.mjs prepare <aircraft> | finalize <aircraft> | catalog",
  );
}

const json = async (path) => JSON.parse(await readFile(path, "utf8"));
const sha256 = (bytes) => createHash("sha256").update(bytes).digest("hex");
const geometry = await json(join(root, "data/digital-hangar.json"));
const museum = await json(join(root, "data/liveries.json"));
const rightsReviewed = ({ rightsStatus, verificationStatus }) =>
  rightsStatus === "cleared" && verificationStatus === "verified";
const catalog = [];
for (const aircraft of selected ? [{ slug: selected }] : geometry) {
  const slug = aircraft.slug;
  const { uvVersion } = await json(
    join(root, "public/models/digital-hangar", slug, "metadata.json"),
  );
  if (!uvVersion || (action === "catalog" && aircraft.uvVersion !== uvVersion)) {
    throw Error(`Geometry and catalog UV versions disagree for ${slug}`);
  }
  const folder = join(sourceRoot, slug);
  if (!(await readdir(folder)).includes("candidates.json")) continue;
  const candidates = await json(join(folder, "candidates.json"));
  for (const candidate of candidates.filter(rightsReviewed)) {
    const { airlineSlug, liverySlug = airlineSlug, museumLiverySlug } = candidate;
    const slugPattern = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;
    if (
      !slugPattern.test(airlineSlug) ||
      !slugPattern.test(liverySlug) ||
      !["standard", "special", "historical"].includes(candidate.category) ||
      candidate.concept ||
      !candidate.rightsNote ||
      !candidate.verifiedAt ||
      !["fleet", "appearance", "rights"].every((kind) =>
        candidate.sources?.some(
          (source) => source.kind === kind && /^https:\/\//.test(source.url),
        ),
      )
    ) {
      throw Error(`Incomplete provenance for ${slug}/${liverySlug}`);
    }
    const prefix = `/liveries/${slug}/${liverySlug}`;
    const dest = join(publicRoot, slug, liverySlug);
    const input = await readFile(join(folder, `${liverySlug}.svg`));
    const textures = {};
    await mkdir(dest, { recursive: true });
    for (const [quality, file, width] of [
      ["balanced", "basecolor-2k.webp", 2048],
      ["ultra", "basecolor-4k.webp", 4096],
    ]) {
      const height = width / 2;
      const path = join(dest, file);
      if (action === "prepare") {
        await sharp(input, { density: width === 4096 ? 144 : 72 })
          .resize(width, height, { fit: "fill" })
          .flatten({ background: "#ffffff" })
          .webp({ quality: 96, smartSubsample: true, effort: 5 })
          .toFile(path);
      }
      const bytes = await readFile(path);
      textures[quality] = {
        baseColor: `${prefix}/${file}`,
        sha256: sha256(bytes),
        bytes: bytes.length,
        width,
        height,
      };
    }
    if (action === "prepare") {
      console.log(slug, liverySlug);
      continue;
    }
    const imagery = {};
    for (const view of ["preview", "side", "tail"]) {
      const bytes = await readFile(join(dest, `${view}.webp`));
      const { width, height, format } = await sharp(bytes).metadata();
      if (format !== "webp" || width !== 960 || height !== 600)
        throw Error(`Invalid preview for ${slug}/${liverySlug}`);
      imagery[view] = {
        path: `${prefix}/${view}.webp`,
        width,
        height,
        bytes: bytes.length,
        sha256: sha256(bytes),
      };
    }
    const atlasSlug = slug === "747-8i" ? "747-8" : slug;
    const museumEntry = museum.find(
      (entry) =>
        entry.slug === museumLiverySlug &&
        entry.aircraftSlug === atlasSlug &&
        entry.airlineSlug === airlineSlug &&
        entry.scope === candidate.scope &&
        (candidate.scope !== "individual-aircraft" ||
          entry.registration === candidate.registration),
    );
    const id = `${slug}-${liverySlug}`;
    const manifest = {
      ...candidate,
      id,
      schemaVersion: 1,
      aircraftSlug: slug,
      uvVersion,
      museumLiverySlug: museumEntry?.slug ?? `3d-${id}`,
      textures,
      materialSlots: paintSlots,
      imagery,
      preview: imagery.preview.path,
    };
    await writeFile(
      join(dest, "manifest.json"),
      JSON.stringify(manifest, null, 2) + "\n",
    );
    catalog.push(manifest);
  }
}
if (action === "catalog") {
  await writeFile(
    join(root, "data/aircraft-liveries/catalog.json"),
    JSON.stringify(catalog, null, 2) + "\n",
  );
  console.log(`Published catalog contains ${catalog.length} verified sets`);
}
