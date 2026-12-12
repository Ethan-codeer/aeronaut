import Link from "next/link";
import { notFound } from "next/navigation";
import { exhibitBySlug } from "@/data/special";
import { modelStudies } from "@/data/special/models";
import { SpecialDetail, Studio } from "@/components/liveries/showcase";
import {
  legacyLiveries,
  liveries,
  getLivery,
  getLiveryOrganization,
} from "@/data/liveries";
import {
  aircraftLiveries,
  liveryExplorerUrl,
  liveryRightsStatement,
} from "@/data/aircraft-liveries";
import { getAirline } from "@/data/airlines";
import { PageHeading } from "@/components/ui";
import { LicensedPhoto } from "@/components/licensed-photo";
export function generateStaticParams() {
  return [...liveries.map((l) => l.slug), ...legacyLiveries.keys()].map(
    (slug) => ({ slug }),
  );
}
export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  return { title: getLivery((await params).slug)?.name || "涂装未找到" };
}
export default async function Livery({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const l = getLivery((await params).slug);
  if (!l) notFound();
  const a = l.airlineSlug ? getAirline(l.airlineSlug) : undefined;
  const organization = getLiveryOrganization(l);
  const models = aircraftLiveries.filter(
    (entry) => entry.museumLiverySlug === l.slug,
  );
  return (
    <div className="container page-content">
      <Link href="/world/liveries" className="back-link">
        ← 返回涂装博物馆
      </Link>
      <PageHeading
        eyebrow={`${l.category} / ${a?.nameEn ?? organization}`}
        title={l.name}
        description={`${organization} · ${l.aircraftModel}`}
      />
      {exhibitBySlug(l.slug) ? (
        <SpecialDetail id={l.slug} />
      ) : modelStudies.some((m) => m.entry.museumLiverySlug === l.slug) ? (
        <Studio id={l.slug} />
      ) : models.length > 0 && !l.media ? (
        <figure className="paper-panel">
          <img
            src={models[0].preview}
            alt={`${l.aircraftModel} 的 ${organization} 涂装 Blender 渲染`}
            width={960}
            height={600}
          />
          <figcaption>Blender 模型渲染</figcaption>
        </figure>
      ) : (
        <LicensedPhoto
          media={l.media}
          alt={`${organization} ${l.name} ${l.aircraftModel}代表图片`}
        />
      )}
      <div className="detail-layout section">
        <article className="paper-panel reading-panel">
          <h2>视觉设计</h2>
          <p>{l.design}</p>
          <h2>背景故事</h2>
          <p>{l.story}</p>
          {a && (
            <>
              <h2>关于这家航司</h2>
              <p>{a.history}</p>
              <Link href={`/world/airlines/${a.slug}`} className="text-link">
                {a.nameZh}百科 ↗
              </Link>
            </>
          )}
          <h2>继续探索</h2>
          <div className="related-links">
            {models.map((entry) => (
              <Link href={liveryExplorerUrl(entry)} key={entry.id}>
                在三维模型中查看
                {models.length > 1
                  ? ` · ${entry.aircraftSlug.toUpperCase()}`
                  : ""}{" "}
                ↗
              </Link>
            ))}
            {l.aircraftSlug && (
              <Link href={`/atlas/${l.aircraftSlug}`}>对应机型百科 ↗</Link>
            )}
            <Link href="/academy/tails">看机尾猜航司 ↗</Link>
          </div>
        </article>
        <aside className="paper-panel reading-panel">
          <h2>藏品资料</h2>
          <p>代表性机型：{l.aircraftModel}</p>
          <p>使用时期：{l.periodNote}</p>
          <p>具体注册号：{l.registration ?? "未独立核实或不适用"}</p>
          <p>
            档案范围：
            {l.concept
              ? "原创概念涂装，不代表真实运营"
              : l.scope === "fleet-standard"
                ? `机队标准涂装${l.media ? "（照片为代表机型）" : ""}`
                : "特定飞机或特别主题涂装"}
          </p>
          {l.photoDate && (
            <p>原图拍摄日期字段：{l.photoDate}（不等于使用期）</p>
          )}
          <p>
            资料整理：{l.verifiedAt}
            。设计特点为图片与来源摘要。
          </p>
          <h2>来源与版权</h2>
          {models.length > 0 && (
            <>
              <p lang="en">{liveryRightsStatement}</p>
              {models.map((entry) => (
                <p key={entry.id}>{entry.rightsNote}</p>
              ))}
            </>
          )}
          {l.sources.map((s) => (
            <a
              className="text-link"
              href={s.url}
              key={s.url}
              target="_blank"
              rel="noreferrer"
            >
              {s.label} ↗
            </a>
          ))}
        </aside>
      </div>
    </div>
  );
}
