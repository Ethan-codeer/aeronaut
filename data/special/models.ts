import { aircraftLiveries, type AircraftLivery } from "../aircraft-liveries";

const studies = [
  {
    id: "747-8i-lufthansa-retro",
    type: "anniversary",
    heritage: true,
    operator: "汉莎航空",
  },
  {
    id: "a330-900-condor",
    type: "identity",
    heritage: false,
    operator: "神鹰航空",
  },
] as const;

export function categoriesFor(entry: AircraftLivery) {
  const study = studies.find((s) => s.id === entry.id);
  const categories = new Set([entry.category]);
  if (study) categories.add("special");
  if (study?.heritage) categories.add("historical");
  return [...categories];
}
export const modelStudies = studies.flatMap((study) => {
  const entry = aircraftLiveries.find(
    (l) =>
      l.id === study.id &&
      l.rightsStatus === "cleared" &&
      l.verificationStatus === "verified",
  );
  if (!entry) return [];
  const directory = entry.preview.slice(0, entry.preview.lastIndexOf("/"));
  return [
    {
      ...study,
      entry,
      views: [
        ["左前方", entry.preview],
        ["右前方", directory + "/gallery/front-right.webp"],
        ["左侧", entry.imagery.side.path],
        ["右侧", directory + "/gallery/right.webp"],
        ["垂尾", entry.imagery.tail.path],
        ["前机身", directory + "/gallery/detail.webp"],
      ],
    },
  ];
});
