"use client";

import { useState } from "react";
import Link from "next/link";
import {
  collectionPath,
  exhibits,
  flyingHonu,
  specialPath,
  themes,
  type Exhibit,
  type SpecialPhoto,
} from "@/data/special";
import { getAirline } from "@/data/airlines";
import { modelStudies } from "@/data/special/models";
import {
  liveryExplorerUrl,
  liveryRightsStatement,
} from "@/data/aircraft-liveries";
import styles from "./collection.module.css";

function Photo({
  photo,
  alt,
  priority = false,
}: {
  photo: SpecialPhoto;
  alt: string;
  priority?: boolean;
}) {
  return (
    <figure className={styles.photo}>
      <img
        src={photo.file}
        alt={alt}
        loading={priority ? "eager" : "lazy"}
        decoding="async"
      />
      <figcaption>
        <a href={photo.source}>摄影 · {photo.attribution}</a> ·{" "}
        <a href={photo.licenseUrl ?? photo.source}>{photo.license}</a> · WebP{" "}
        {photo.note}
      </figcaption>
    </figure>
  );
}
const route = (s: Exhibit) => "/world/liveries/" + s.id;
const name = (s: Exhibit) => s.nameEn.split(" — ").at(-1);
const operator = (s: Exhibit) =>
  getAirline(s.airlineSlug)?.nameZh ?? "新西兰航空";
const aircraft = (s: Exhibit) => s.aircraftSlug.toUpperCase();
const left = (s: Exhibit) =>
  s.photos.find((p) => p.side === "left") ?? s.photos[0];

export function Featured() {
  return (
    <aside className={styles.feature}>
      <div>
        <span>FEATURED SPECIAL LIVERIES</span>
        <h2>飞往夏威夷的三只海龟</h2>
        <Link href={specialPath}>特别涂装专题 · Beyond the Ordinary ↗</Link>
      </div>
      <Photo
        photo={left(flyingHonu[0])}
        alt="全日空 JA381A 蓝色飞行海龟实机摄影"
      />
    </aside>
  );
}

export function CollectionHero({ compare = false }: { compare?: boolean }) {
  const [side, setSide] = useState<SpecialPhoto["side"]>("left");
  const [selected, setSelected] = useState(0);
  const focus = flyingHonu[selected];
  return (
    <section className={styles.hero}>
      <div className="container">
        <Link
          className={styles.back}
          href={compare ? specialPath : "/world/liveries"}
        >
          ← {compare ? "特别涂装专题" : "涂装博物馆"}
        </Link>
        <header>
          <div>
            <span>
              {compare ? "ANA / AIRBUS A380-800" : "SPECIAL LIVERY COLLECTION"}
            </span>
            <h1>{compare ? "Flying Honu" : "Beyond the Ordinary"}</h1>
          </div>
          <div>
            {compare ? (
              <>
                <p>成田至檀香山 · NRT — HNL</p>
                <p>天空、海洋、落日，三种夏威夷的颜色。</p>
              </>
            ) : (
              <>
                <p lang="en">Every livery tells a story.</p>
                <Link href={collectionPath}>
                  飞行海龟系列 · 对比三架 A380 ↗
                </Link>
              </>
            )}
          </div>
        </header>
        {compare && (
          <div className={styles.switcher}>
            <b>
              实机摄影对照 ·{" "}
              {side === "left" ? "成田同组侧视照片" : "不同拍摄角度与时期"}
            </b>
            <div>
              {(["left", "right"] as const).map((s) => (
                <button
                  key={s}
                  type="button"
                  aria-pressed={side === s}
                  onClick={() => setSide(s)}
                >
                  {s === "left" ? "左侧 Port" : "右侧 Starboard"}
                </button>
              ))}
            </div>
          </div>
        )}
        <div className={styles.trio}>
          {flyingHonu.map((s, i) => {
            const photo = s.photos.find((p) => p.side === side);
            return (
              <article key={s.id} style={{ borderColor: s.themeColors[0] }}>
                {photo && (
                  <Photo
                    priority
                    photo={photo}
                    alt={
                      s.nameEn +
                      " " +
                      s.registration +
                      (side === "left" ? " 左侧实拍" : " 右侧实拍")
                    }
                  />
                )}
                <div className={styles.label}>
                  {compare ? (
                    <button
                      type="button"
                      onClick={() => setSelected(i)}
                      aria-pressed={i === selected}
                    >
                      {name(s)}
                    </button>
                  ) : (
                    <Link href={route(s)}>{name(s)} ↗</Link>
                  )}
                  <b>{s.registration}</b>
                </div>
                <p>
                  {s.nameZh} · {s.design}
                </p>
              </article>
            );
          })}
        </div>
        {compare && (
          <div className={styles.focus} aria-live="polite">
            <div>
              <span>{focus.registration}</span>
              <h2>{focus.nameEn}</h2>
              <Link href={route(focus)}>藏品详情与来源 ↗</Link>
            </div>
            <div>
              <p>{focus.story}</p>
              <p lang="en">{focus.storyEn}</p>
            </div>
          </div>
        )}
        <footer>
          {compare ? (
            <>
              <Link href="/atlas/a380-800">A380-800 机型百科 ↗</Link>
              <Link href="/world/airlines/ana">全日空 ANA ↗</Link>
            </>
          ) : (
            <Link href={collectionPath}>完整系列 · Flying Honu ↗</Link>
          )}
          <small>航空摄影档案 · 系列彩绘尚未开放三维展示</small>
        </footer>
      </div>
    </section>
  );
}

const items = [
  ...exhibits.map((s) => ({
    title: s.nameEn,
    operator: operator(s),
    aircraft: aircraft(s),
    type: themes[s.specialType],
    registration: s.registration,
    historical: s.liveryStatus === "historical",
    href: route(s),
    photo: left(s),
    model: null,
  })),
  ...modelStudies.map(({ entry, operator, type, heritage }) => ({
    title: entry.nameZh,
    operator,
    aircraft: entry.aircraftSlug.toUpperCase(),
    type: themes[type],
    registration: entry.registration,
    historical: heritage || entry.category === "historical",
    href: "/world/liveries/" + entry.museumLiverySlug,
    photo: null,
    model: entry,
  })),
];

export function Gallery() {
  const [filters, setFilters] = useState({
    operator: "",
    aircraft: "",
    type: "",
    modelsOnly: false,
  });
  const visible = items.filter(
    (i) =>
      (!filters.modelsOnly || i.model !== null) &&
      (!filters.operator || filters.operator === i.operator) &&
      (!filters.aircraft || filters.aircraft === i.aircraft) &&
      (!filters.type ||
        (filters.type === "历史涂装" ? i.historical : i.type === filters.type)),
  );
  return (
    <section className={styles.gallery}>
      <span>SPECIAL LIVERIES</span>
      <h2>特别涂装馆</h2>
      <div className={styles.filters}>
        {(["operator", "aircraft", "type"] as const).map((field, index) => (
          <label key={field}>
            {["航司", "机型", "主题与历史"][index]}
            <select
              value={filters[field]}
              onChange={(e) =>
                setFilters({ ...filters, [field]: e.currentTarget.value })
              }
            >
              <option value="">全部</option>
              {[
                ...new Set(items.map((i) => i[field])),
                ...(field === "type" && items.some((i) => i.historical)
                  ? ["历史涂装"]
                  : []),
              ].map((v) => (
                <option key={v}>{v}</option>
              ))}
            </select>
          </label>
        ))}
        <button
          type="button"
          aria-pressed={filters.modelsOnly}
          onClick={() =>
            setFilters({ ...filters, modelsOnly: !filters.modelsOnly })
          }
        >
          仅看三维藏品
        </button>
        <button
          type="button"
          onClick={() =>
            setFilters({
              operator: "",
              aircraft: "",
              type: "",
              modelsOnly: false,
            })
          }
        >
          重置筛选
        </button>
        <b role="status">
          {visible.length} / {items.length} 件
        </b>
      </div>
      <div className={styles.cards}>
        {visible.map((i) => (
          <article key={i.href}>
            {i.photo ? (
              <Photo
                photo={i.photo}
                alt={i.registration + " " + i.title + " 实机照片"}
              />
            ) : (
              <figure className={styles.photo}>
                <img
                  src={i.model.preview}
                  loading="lazy"
                  alt={i.title + " 模型渲染"}
                />
                <figcaption>Blender · Cycles</figcaption>
              </figure>
            )}
            <div>
              <span>
                {i.aircraft}　/　{i.registration}
              </span>
              <h3>
                <Link href={i.href}>{i.title} ↗</Link>
              </h3>
              <p>
                {i.operator} · {i.type}
                {i.historical ? " · 历史涂装" : ""}
              </p>
              {i.model ? (
                <Link
                  className={styles.action}
                  href={liveryExplorerUrl(i.model)}
                >
                  在三维模型中查看 ↗
                </Link>
              ) : (
                <Link className={styles.action} href={i.href}>
                  查看实机档案 ↗
                </Link>
              )}
            </div>
          </article>
        ))}
      </div>
      {!visible.length && <p>没有符合这些条件的藏品，请调整筛选。</p>}
    </section>
  );
}
export function Notice() {
  return (
    <p className={styles.notice} lang="en">
      {liveryRightsStatement}
    </p>
  );
}
export function SpecialDetail({ id }: { id: string }) {
  const s = exhibits.find((item) => item.id === id)!;
  return (
    <>
      <div className={styles.board}>
        {s.photos.map((photo) => (
          <div key={photo.file}>
            <h3>
              {photo.side === "left" ? "左侧 · Port" : "右侧 · Starboard"}
            </h3>
            <Photo photo={photo} alt={s.nameEn + " · " + photo.side} priority />
          </div>
        ))}
      </div>
      <div className={styles.caption}>
        <span>
          {s.registration}　/　{s.subtype}　/　{s.engines}
        </span>
        <p>
          {themes[s.specialType]} ·{" "}
          {s.liveryStatus === "historical"
            ? "历史涂装"
            : s.liveryStatus === "active"
              ? "近期可见"
              : "当前状态未确认"}{" "}
          · 实机摄影档案
        </p>
        <p lang="en">{s.storyEn}</p>
        {s.featured && (
          <Link href={collectionPath}>对比 Flying Honu 三架飞机 ↗</Link>
        )}
        <Link href={specialPath}>全部特别涂装 ↗</Link>
        <p>{s.rightsNote} 这套彩绘的三维纹理仍待权利审核。</p>
        <Notice />
      </div>
    </>
  );
}
export function Studio({ id }: { id: string }) {
  const [index, setIndex] = useState(0);
  const study = modelStudies.find((m) => m.entry.museumLiverySlug === id);
  if (!study) return null;
  const { views, entry } = study;
  return (
    <section className={styles.studio}>
      <img
        src={views[index][1]}
        alt={entry.nameZh + " · " + views[index][0] + " 模型渲染"}
      />
      <div className={styles.switcher}>
        {views.map(([label], i) => (
          <button
            key={label}
            aria-pressed={i === index}
            type="button"
            onClick={() => setIndex(i)}
          >
            {label}
          </button>
        ))}
      </div>
      <p>Blender · Cycles　/　{entry.registration}</p>
      <Link href={liveryExplorerUrl(entry)}>在三维模型中查看 ↗</Link>
      <Link href={specialPath}>特别涂装专题 ↗</Link>
    </section>
  );
}
