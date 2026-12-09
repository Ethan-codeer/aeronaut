"use client";

import { useState } from "react";
import Link from "next/link";
import {
  liveryRightsStatement,
  type AircraftLivery,
} from "@/data/aircraft-liveries";
import styles from "./livery-selector.module.css";

export type ConceptLivery = {
  id: string;
  name: string;
  colors: { paint: string; accent: string };
};

const labels = {
  standard: "标准",
  special: "特别",
  historical: "历史",
  concept: "概念",
};

export function LiverySelector({
  real,
  concepts,
  active,
  loading,
  error,
  onSelect,
  onRetry,
}: {
  real: AircraftLivery[];
  concepts: ConceptLivery[];
  active: string;
  loading: string | null;
  error: string;
  onSelect: (id: string) => void;
  onRetry: () => void;
}) {
  const [category, setCategory] = useState<keyof typeof labels | "all">("all");
  const selected = real.find((livery) => livery.airlineSlug === active);
  const choices = real.filter(
    (livery) => category === "all" || category === livery.category,
  );
  const categories = [...new Set(real.map((livery) => livery.category))];
  const showConcepts =
    concepts.length > 0 && (category === "all" || category === "concept");

  if (!real.length && !concepts.length) return null;

  return (
    <section className={styles.selector} aria-label="飞机涂装">
      <div className={styles.heading}>
        <h3>飞机涂装</h3>
        {categories.length + Number(concepts.length > 0) > 1 && (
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
              {concepts.length > 0 && (
                <option value="concept">{labels.concept}</option>
              )}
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
            aria-pressed={active === livery.airlineSlug}
            onClick={() => onSelect(livery.airlineSlug)}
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
        {showConcepts &&
          concepts.map((entry) => (
            <button
              type="button"
              key={entry.id}
              aria-pressed={active === entry.id}
              onClick={() => onSelect(entry.id)}
            >
              <span>
                <i
                  aria-hidden="true"
                  style={{ backgroundColor: entry.colors.paint }}
                />
                {entry.name}
              </span>
              <small>原创概念配色</small>
            </button>
          ))}
      </div>
      {loading && (
        <p role="status">
          正在载入{" "}
          {real.find((entry) => entry.airlineSlug === loading)?.nameZh ??
            "涂装"}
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
          {selected.era} ·{" "}
          <Link href={`/world/liveries/${selected.museumLiverySlug}`}>
            探索涂装故事 ↗
          </Link>
        </p>
      )}
      {real.length > 0 && <small lang="en">{liveryRightsStatement}</small>}
    </section>
  );
}
