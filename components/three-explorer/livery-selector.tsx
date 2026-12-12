"use client";

import { useState } from "react";
import Link from "next/link";
import {
  liveryRightsStatement,
  liveryKey,
  type AircraftLivery,
} from "@/data/aircraft-liveries";
import { categoriesFor } from "@/data/special/models";
import styles from "./livery-selector.module.css";

const labels = {
  standard: "标准",
  special: "特别",
  historical: "历史",
};

export function LiverySelector({
  real,
  active,
  loading,
  error,
  onSelect,
  onRetry,
}: {
  real: AircraftLivery[];
  active: string;
  loading: string | null;
  error: string;
  onSelect: (id: string) => void;
  onRetry: () => void;
}) {
  const [category, setCategory] = useState<keyof typeof labels | "all">("all");
  const selected = real.find((livery) => liveryKey(livery) === active);
  const choices = real.filter(
    (livery) => category === "all" || categoriesFor(livery).includes(category),
  );
  const categories = [...new Set(real.flatMap(categoriesFor))];
  if (!real.length) return null;

  return (
    <section className={styles.selector} aria-label="飞机涂装">
      <div className={styles.heading}>
        <h3>飞机涂装</h3>
        {categories.length > 1 && (
          <label>
            分类
            <select
              value={category}
              onChange={(event) =>
                setCategory(event.target.value as typeof category)
              }
            >
              <option value="all">全部</option>
              {categories.map((name) => (
                <option key={name} value={name}>
                  {labels[name]}
                </option>
              ))}
            </select>
          </label>
        )}
      </div>
      <div className={styles.choices}>
        <button
          type="button"
          aria-pressed={!active}
          onClick={() => onSelect("")}
        >
          Default White
        </button>
        {choices.map((livery) => (
          <button
            type="button"
            key={livery.id}
            aria-pressed={active === liveryKey(livery)}
            onClick={() => onSelect(liveryKey(livery))}
          >
            <img
              alt=""
              width={160}
              height={100}
              src={livery.preview}
              loading="lazy"
            />
            <span>
              <i
                aria-hidden="true"
                style={{ backgroundColor: livery.brandColor }}
              />
              {livery.nameZh}
            </span>
          </button>
        ))}
      </div>
      {loading && (
        <p role="status">
          正在载入{" "}
          {real.find((entry) => liveryKey(entry) === loading)?.nameZh ?? "涂装"}
          …
        </p>
      )}
      {error && (
        <p role="alert">
          {error}{" "}
          <button type="button" onClick={onRetry}>
            重试涂装
          </button>
        </p>
      )}
      {selected && (
        <p>
          {selected.registration && <strong>{selected.registration} · </strong>}
          {selected.era} ·{" "}
          <Link href={`/world/liveries/${selected.museumLiverySlug}`}>
            探索涂装故事 ↗
          </Link>
        </p>
      )}
      {categories.includes("special") && (
        <Link href="/world/liveries/special">特别涂装专题 ↗</Link>
      )}
      {real[0]?.aircraftSlug === "a380-800" && (
        <Link href="/world/liveries/collections/ana-flying-honu">
          Flying Honu · 对比三架实机照片 ↗
        </Link>
      )}
      {real[0]?.aircraftSlug === "787-9" && (
        <Link href="/world/liveries/special">787-9 · 特别涂装摄影档案 ↗</Link>
      )}
      <small lang="en">{liveryRightsStatement}</small>
    </section>
  );
}
