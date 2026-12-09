import { readdir, readFile, writeFile } from "node:fs/promises";

const root = new URL("../../public/models/digital-hangar/", import.meta.url);
const entries = [];
for (const directory of await readdir(root, { withFileTypes: true })) {
  if (!directory.isDirectory()) continue;
  const json = new URL(`${directory.name}/metadata.json`, root);
  const { slug, name, variants, renders, uvVersion } = JSON.parse(
    await readFile(json, "utf8"),
  );
  const tier = (key) => {
    const { bytes, sha256, triangles, textures } = variants[key];
    return { bytes, sha256, triangles, textures };
  };
  entries.push({
    slug,
    name,
    renders,
    uvVersion,
    variants: { balanced: tier("balanced"), ultra: tier("ultra") },
  });
}
entries.sort((a, b) => a.slug.localeCompare(b.slug));
await writeFile(
  new URL("../../data/digital-hangar.json", import.meta.url),
  JSON.stringify(entries, null, 2) + "\n",
);
