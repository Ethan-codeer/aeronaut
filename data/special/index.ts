import type { AirlineMedia } from "../airlines";
import { aircraftAsset } from "@/lib/three-explorer/digital-hangar";
import honu from "./honu.json";
import jet from "./jet.json";
import international from "./international.json";

export const collectionPath = "/world/liveries/collections/ana-flying-honu";
export const specialPath = "/world/liveries/special";
export const themes = {
  theme: "主题彩绘",
  collaboration: "品牌联名",
  expo: "世博会",
  anniversary: "周年纪念",
  identity: "品牌系列",
};
export type SpecialPhoto = AirlineMedia & {
  side: "left" | "right";
  note?: string;
};
interface Research {
  id: string;
  registration: string;
  subtype: string;
  engines: string;
  introducedYear: number | null;
  retiredYear: number | null;
  liveryStatus: "historical" | "active" | "unknown";
  periodNote: string;
  design: string;
  story: string;
  storyEn: string;
  sources: { label: string; url: string }[];
  rightsNote: string;
  photos: SpecialPhoto[];
}

const subjects = [
  [
    "ana-flying-honu-lani",
    "a380-800",
    "ana",
    "Flying Honu — Lani",
    "飞行海龟 · 蓝天",
    "theme",
    "#2081cc",
  ],
  [
    "ana-flying-honu-kai",
    "a380-800",
    "ana",
    "Flying Honu — Kai",
    "飞行海龟 · 海洋",
    "theme",
    "#009788",
  ],
  [
    "ana-flying-honu-ka-la",
    "a380-800",
    "ana",
    "Flying Honu — Lā",
    "飞行海龟 · 落日",
    "theme",
    "#ed7728",
  ],
  [
    "ana-r2d2",
    "787-9",
    "ana",
    "R2-D2 ANA Jet",
    "全日空星球大战主题机",
    "collaboration",
    "#3265c3",
  ],
  [
    "emirates-expo-2020",
    "a380-800",
    "emirates",
    "Dubai Expo 2020",
    "迪拜世博会 · 全机身彩绘",
    "expo",
    "#0271aa",
  ],
  [
    "air-new-zealand-all-black",
    "787-9",
    "air-new-zealand",
    "All Black",
    "新西兰航空 · 全黑银蕨",
    "theme",
    "#343c46",
  ],
] as const;

const archive = [...honu, ...jet, ...international] as Research[];
export const exhibits = subjects.map(
  ([id, aircraftSlug, airlineSlug, nameEn, nameZh, specialType, color]) => {
    const source = archive.find((r) => r.id === id);
    if (!source) throw new Error("Missing special livery record " + id);
    const featured = id.startsWith("ana-flying-honu-");
    return {
      ...source,
      id,
      schemaVersion: 1,
      aircraftSlug,
      airlineSlug,
      nameEn,
      nameZh,
      category: "special",
      specialType,
      scope: "individual-aircraft",
      themeColors: [color],
      collectionId: featured ? "ana-flying-honu" : null,
      featured,
      targetUvVersion: aircraftAsset(aircraftSlug)?.uvVersion,
      verifiedAt: "2026-12-12",
      verificationStatus: "documented",
      rightsStatus: "pending-review",
      publicTexture: false,
      textures: null,
      preview: null,
    } as const;
  },
);
export type Exhibit = (typeof exhibits)[number];
export const flyingHonu = exhibits.filter(
  (s) => s.collectionId === "ana-flying-honu",
);
export const exhibitBySlug = (slug: string) =>
  exhibits.find((r) => r.id === slug);
