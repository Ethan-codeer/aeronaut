import catalog from "./catalog.json";
import {
  aircraftAsset,
  type ModelQuality,
} from "@/lib/three-explorer/digital-hangar";

export const paintSlots = [
  "paint_fuselage",
  "paint_fuselage_belly",
  "paint_vertical_tail",
  "paint_engine",
  "paint_winglet",
] as const;

export type PaintSlot = (typeof paintSlots)[number];

export interface BaseColorAsset {
  baseColor: string;
  sha256: string;
  bytes: number;
  width: number;
  height: number;
}

export interface AircraftLivery {
  schemaVersion: 1;
  id: string;
  aircraftSlug: string;
  airlineSlug: string;
  liverySlug?: string;
  nameZh: string;
  nameEn: string;
  era: string;
  design?: string;
  story?: string;
  scope: "fleet-standard" | "individual-aircraft";
  category: "standard" | "special" | "historical";
  registration: string | null;
  museumLiverySlug: string;
  uvVersion: string;
  brandColor: string;
  preview: string;
  imagery: Record<
    "preview" | "side" | "tail",
    {
      path: string;
      sha256: string;
      bytes: number;
      width: number;
      height: number;
    }
  >;
  materialSlots: PaintSlot[];
  textures: Record<ModelQuality, BaseColorAsset>;
  sources: { kind: string; title: string; url: string }[];
  rightsNote: string;
  rightsStatus: "cleared";
  verificationStatus: "verified";
  verifiedAt: string;
}

export const aircraftLiveries = (catalog as AircraftLivery[]).filter(
  (livery) =>
    livery.rightsStatus === "cleared" &&
    livery.verificationStatus === "verified" &&
    aircraftAsset(livery.aircraftSlug)?.uvVersion === livery.uvVersion,
);

export function liveriesForAircraft(slug: string) {
  return aircraftLiveries.filter((livery) => livery.aircraftSlug === slug);
}

export function liveryKey(livery: AircraftLivery) {
  return livery.liverySlug ?? livery.airlineSlug;
}

export function liveryExplorerUrl(livery: AircraftLivery) {
  const query = new URLSearchParams({
    aircraft: livery.aircraftSlug,
    livery: liveryKey(livery),
    quality: "balanced",
  });
  return `/lab/3d-explorer?${query}`;
}

export function readExplorerQuery(query: string) {
  const params = new URLSearchParams(query);
  const asset = aircraftAsset(params.get("aircraft") ?? "");
  if (!asset) return null;
  const livery = liveriesForAircraft(asset.slug).find(
    (entry) => liveryKey(entry) === params.get("livery"),
  );
  const quality: ModelQuality =
    params.get("quality") === "ultra" ? "ultra" : "balanced";
  return { slug: asset.slug, livery, quality };
}

export const liveryRightsStatement =
  "AERONAUT is an independent aviation education and visualization project. Airline names, logos and liveries belong to their respective rights holders. No affiliation or endorsement is implied.";
