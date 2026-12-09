import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile, copyFile } from 'node:fs/promises';
import { resolve, join } from 'node:path';
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, meshopt, prune, weld } from '@gltf-transform/functions';
import { MeshoptEncoder } from 'meshoptimizer';

const [workspace, slug, mode] = process.argv.slice(2);
if (!workspace || !/^[a-z0-9-]+$/.test(slug ?? '')) {
  throw Error('Usage: node scripts/digital-hangar/pack.mjs <work-dir> <aircraft-slug>');
}
const input = resolve(workspace, slug);
const web = resolve('public/models/digital-hangar', slug);
const master = resolve('assets/digital-hangar');
const metadata = JSON.parse(await readFile(join(input, 'metadata.json'), 'utf8'));
const io = new NodeIO()
  .registerExtensions(ALL_EXTENSIONS)
  .registerDependencies({ 'meshopt.encoder': MeshoptEncoder });
await MeshoptEncoder.ready;
await Promise.all([mkdir(web, { recursive: true }), mkdir(master, { recursive: true })]);

for (const tier of ['ultra', 'balanced']) {
  const document = await io.read(join(input, `${tier}.raw.glb`));
  await document.transform(dedup({ keepUniqueNames: true }), weld(), prune({ keepAttributes: true }), meshopt({
    encoder: MeshoptEncoder,
    level: 'medium',
    quantizePosition: 16,
    quantizeNormal: 12,
  }));
  const root = document.getRoot();
  const primitives = root.listMeshes().flatMap((mesh) => mesh.listPrimitives());
  const triangles = primitives.reduce((count, primitive) => (
    count + (primitive.getIndices() ?? primitive.getAttribute('POSITION')).getCount() / 3
  ), 0);
  const bytes = await io.writeBinary(document);
  await writeFile(join(web, `${tier}.glb`), bytes);
  metadata.variants[tier] = {
    ...metadata.variants[tier],
    triangles,
    bytes: bytes.byteLength,
    sha256: createHash('sha256').update(bytes).digest('hex'),
    primitives: primitives.length,
    materials: root.listMaterials().length,
    textures: root.listTextures().length,
  };
}

metadata.coordinates = { units: 'metres', up: '+Y', forward: '-Z' };
await copyFile(join(input, `${slug}.blend`), join(master, `${slug}.blend`));
const templates = resolve('assets/liveries', slug);
await mkdir(templates, { recursive: true });
await copyFile(join(input, 'uv-template.svg'), join(templates, 'uv-template.svg'));
if (mode !== '--geometry-only') {
  for (const render of metadata.renders) {
    await copyFile(join(input, render), join(web, render));
  }
  metadata.preview = await readFile(join(input, 'render-settings.json'), 'utf8')
    .then(JSON.parse)
    .catch((error) => {
      if (error.code !== 'ENOENT') throw error;
      return { engine: 'CYCLES', device: 'CPU', samples: 32, width: 1200, height: 750 };
    });
}
await writeFile(join(web, 'metadata.json'), JSON.stringify(metadata, null, 2) + '\n');
console.log(slug, metadata.variants);
