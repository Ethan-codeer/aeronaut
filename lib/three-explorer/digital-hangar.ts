import entries from "@/data/digital-hangar.json";
import { viewPresets } from "./policy";

export type ModelQuality = "balanced" | "ultra";
export type DisplayMode = "studio" | "clay" | "wireframe";
export type HangarAsset = {
  slug: string;
  name: string;
  renders: string[];
  uvVersion?: string;
  variants: Record<
    ModelQuality,
    { bytes: number; sha256: string; triangles: number; textures: number }
  >;
};
export const hangarAssets: readonly HangarAsset[] = entries;
export function aircraftAsset(slug: string) {
  return hangarAssets.find(
    (entry) => entry.slug === (slug === "747-8" ? "747-8i" : slug),
  );
}
export function hangarPath(asset: HangarAsset, file: string) {
  return `/models/digital-hangar/${asset.slug}/${file}`;
}
export const hangarViews: typeof viewPresets = {
  overview: { position: [-1.15, 0.65, -1.45], target: [0, 0, 0] },
  nose: { position: [-0.17, 0.13, -0.96], target: [0, 0, -0.35] },
  wing: { position: [-1.25, 0.7, -0.04], target: [-0.22, 0, 0] },
  engine: { position: [-0.44, -0.055, -0.35], target: [-0.15, -0.06, -0.025] },
  top: { position: [0, 1.9, 0.01], target: [0, 0, 0] },
};
