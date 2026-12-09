import records from "./liveries.json";
import { aircraftLiveries } from "./aircraft-liveries";
import { getAircraft } from "./aircraft";
import { getAirline } from "./airlines";
import type { AirlineMedia } from "./airlines";
export interface Livery {
  slug: string;
  airlineSlug: string | null;
  organizationName?: string;
  country?: string;
  nameEn?: string;
  modelId?: string;
  liveryId?: string;
  concept?: boolean;
  manufacturer: string;
  scope: "fleet-standard" | "individual-aircraft";
  introducedYear: number | null;
  era: string;
  name: string;
  category: string;
  aircraftModel: string;
  aircraftSlug: string | null;
  design: string;
  story: string;
  period: null;
  periodNote: string;
  registration: string | null;
  photoDate: string | null;
  media: AirlineMedia | null;
  mediaStatus: string;
  sources: { label: string; url: string }[];
  verifiedAt: string;
}
const archive = records as Livery[];
export const liveries = [
  ...archive,
  ...aircraftLiveries.flatMap((entry): Livery[] => {
    if (archive.some((livery) => livery.slug === entry.museumLiverySlug))
      return [];
    const aircraftSlug =
      entry.aircraftSlug === "747-8i" ? "747-8" : entry.aircraftSlug;
    const aircraft = getAircraft(aircraftSlug);
    if (!aircraft) return [];
    return [
      {
        slug: entry.museumLiverySlug,
        airlineSlug: getAirline(entry.airlineSlug)?.slug ?? null,
        organizationName: entry.nameZh,
        nameEn: entry.nameEn,
        name: `${entry.nameZh} · ${aircraft.model}`,
        aircraftSlug,
        aircraftModel: `${aircraft.manufacturer} ${aircraft.model}`,
        manufacturer: aircraft.manufacturer,
        scope: entry.scope,
        category:
          entry.category === "standard"
            ? "标准涂装"
            : entry.category === "special"
              ? "特别涂装"
              : "历史涂装",
        introducedYear: null,
        era: entry.era,
        period: null,
        periodNote: entry.era,
        design:
          entry.design ?? "在机身、垂尾、短舱和翼尖查看该机型的涂装布局。",
        story:
          entry.story ?? "此藏品按相应子型号的航司资料与实际涂装影像整理。",
        registration: entry.registration,
        photoDate: null,
        media: null,
        mediaStatus: "3D 模型渲染",
        sources: entry.sources.map(({ title, url }) => ({ label: title, url })),
        verifiedAt: entry.verifiedAt,
      },
    ];
  }),
];
export const getLivery = (slug: string) =>
  liveries.find((l) => l.slug === slug);
export const liveriesForAirline = (slug: string) =>
  liveries.filter((l) => l.airlineSlug === slug);

export const getLiveryOrganization = (l: Livery): string =>
  (l.airlineSlug ? getAirline(l.airlineSlug)?.nameZh : undefined) ||
  l.organizationName ||
  l.manufacturer;
export const getLiveryCountry = (l: Livery): string =>
  (l.airlineSlug ? getAirline(l.airlineSlug)?.country : undefined) ||
  l.country ||
  "未核实";
