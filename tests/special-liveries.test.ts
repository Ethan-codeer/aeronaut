import { describe, it, expect } from "vitest";
import { existsSync } from "node:fs";
import sharp from "sharp";
import { exhibits, flyingHonu } from "@/data/special";
import { getLivery } from "@/data/liveries";
import { aircraftAsset } from "@/lib/three-explorer/digital-hangar";
import {
  aircraftLiveries,
  liveryExplorerUrl,
  readExplorerQuery,
} from "@/data/aircraft-liveries";
import { categoriesFor, modelStudies } from "@/data/special/models";
import { createTextureSelection } from "@/lib/three-explorer/liveries/selection";

const ids = [
  ["ana-flying-honu-lani", "JA381A", "a380-800", "ana", "970"],
  ["ana-flying-honu-kai", "JA382A", "a380-800", "ana", "970"],
  ["ana-flying-honu-ka-la", "JA383A", "a380-800", "ana", "970"],
  ["ana-r2d2", "JA873A", "787-9", "ana", "1000"],
  ["emirates-expo-2020", "A6-EEU", "a380-800", "emirates", "7270"],
  ["air-new-zealand-all-black", "ZK-NZE", "787-9", "air-new-zealand", "1000"],
];
async function decode(file: string) {
  expect(file).toMatch(/^\/(images\/special|liveries)\/[a-z0-9/-]+\.webp$/);
  const { info } = await sharp("public" + file)
    .raw()
    .toBuffer({ resolveWithObject: true });
  expect(info.width).toBeGreaterThanOrEqual(900);
}
describe("Beyond the Ordinary", () => {
  it.each(ids)(
    "documents %s separately from cleared textures",
    async (id, registration, aircraftSlug, airlineSlug, engine) => {
      const s = exhibits.find((s) => s.id === id)!;
      expect(s).toMatchObject({
        schemaVersion: 1,
        registration,
        aircraftSlug,
        airlineSlug,
        category: "special",
        scope: "individual-aircraft",
        targetUvVersion: aircraftSlug + "-v1",
        publicTexture: false,
        rightsStatus: "pending-review",
        textures: null,
        preview: null,
      });
      expect(s.engines).toContain(engine);
      expect(getLivery(id)?.registration).toBe(registration);
      expect(aircraftAsset(aircraftSlug)?.uvVersion).toBe(s.targetUvVersion);
      expect(Object.keys(aircraftAsset(aircraftSlug)!.variants).sort()).toEqual(
        ["balanced", "ultra"],
      );
      expect(s.storyEn.length).toBeGreaterThan(40);
      expect(s.sources.length).toBeGreaterThan(1);
      expect(s.sources.every((a) => a.url.startsWith("https://"))).toBe(true);
      expect(s.photos.length).toBeGreaterThan(0);
      for (const p of s.photos) {
        expect(p.file).toBe("/images/special/" + id + "-" + p.side + ".webp");
        expect(p.source).toMatch(/^https:/);
        expect(p.licenseUrl).toMatch(/^https:/);
        expect(p.attribution).toBeTruthy();
        await decode(p.file);
      }
      expect(
        aircraftLiveries.some(
          (l) => l.registration === registration || l.museumLiverySlug === id,
        ),
      ).toBe(false);
      expect(existsSync("public/liveries/" + aircraftSlug + "/" + id)).toBe(
        false,
      );
      expect(
        readExplorerQuery("?aircraft=" + aircraftSlug + "&livery=" + id)
          ?.livery,
      ).toBeUndefined();
    },
  );
  it("separates historical state from theme and keeps museum aliases", () => {
    expect(exhibits).toHaveLength(6);
    expect(flyingHonu.map((s) => s.registration)).toEqual([
      "JA381A",
      "JA382A",
      "JA383A",
    ]);
    for (const s of flyingHonu)
      expect(s.photos.map((p) => p.side).sort()).toEqual(["left", "right"]);
    expect(
      exhibits
        .filter((s) => s.liveryStatus === "historical")
        .map((s) => s.registration),
    ).toEqual(["JA873A", "A6-EEU"]);
    expect(getLivery("ana-a380")?.registration).toBe("JA381A");
    expect(getLivery("emirates-expo")?.registration).toBe("A6-EEU");
  });
  it("uses both LODs and six real views on the two previously cleared exhibits", async () => {
    expect(modelStudies).toHaveLength(2);
    for (const { entry, views } of modelStudies) {
      expect(categoriesFor(entry)).toContain("special");
      if (entry.registration === "D-ABYT")
        expect(categoriesFor(entry)).toContain("historical");
      expect(new Set(views.map((v) => v[1])).size).toBe(6);
      for (const [, file] of views) await decode(file);
      for (const quality of ["balanced", "ultra"] as const) {
        const query = liveryExplorerUrl(entry)
          .split("?")[1]
          .replace("balanced", quality);
        expect(readExplorerQuery(query)).toMatchObject({
          livery: { id: entry.id },
          quality,
        });
        await decode(entry.textures[quality].baseColor);
      }
    }
  });
  it("releases all old resources during 21 sequential and three racing selections", async () => {
    const live = new Set<object>();
    let current: { id: string } | null = null;
    const ctl = createTextureSelection(
      async (id: string) => {
        const result = { id };
        live.add(result);
        return result;
      },
      (r) => {
        current = r;
      },
      (r) => {
        expect(live.delete(r)).toBe(true);
      },
    );
    for (let i = 0; i < 21; i++) {
      expect(await ctl.select(flyingHonu[i % 3].id)).toBe(true);
      expect(live.size).toBe(1);
    }
    expect(await Promise.all(flyingHonu.map((s) => ctl.select(s.id)))).toEqual([
      false,
      false,
      true,
    ]);
    expect(current).toEqual({ id: flyingHonu[2].id });
    ctl.dispose();
    expect(live.size).toBe(0);
  });
});
