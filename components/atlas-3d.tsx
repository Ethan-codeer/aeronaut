"use client";

import { useState, useRef, useEffect, type ComponentType } from "react";
import Link from "next/link";
import { anatomyParts } from "@/data/anatomy";
import legacyModels from "@/data/atlas-models.json";
import {
  aircraftAsset,
  hangarPath,
  type HangarAsset,
} from "@/lib/three-explorer/digital-hangar";
import type { ViewerClient } from "./three-explorer/viewer-client";
import { HangarPoster } from "./three-explorer/poster";
import styles from "./three-explorer/explorer.module.css";

export function Atlas3D({
  slug,
  name,
  image,
}: {
  slug: string;
  name: string;
  image: string;
}) {
  const asset = aircraftAsset(slug);
  if (!asset) return null;
  return (
    <section className="section" id="aircraft-3d">
      <span className="eyebrow blue">DIGITAL HANGAR</span>
      <h2>{name} · 飞机结构</h2>
      <AtlasViewer key={slug} asset={asset} slug={slug} image={image} />
    </section>
  );
}

function AtlasViewer({
  asset,
  slug,
  image,
}: {
  asset: HangarAsset;
  slug: string;
  image: string;
}) {
  const [Viewer, setViewer] = useState<ComponentType<
    Parameters<typeof ViewerClient>[0]
  > | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [part, setPart] = useState<string | null>(null);
  const [startedAt, setStartedAt] = useState(0);
  const request = useRef(0);
  useEffect(
    () => () => {
      request.current++;
    },
    [],
  );
  const selected = anatomyParts.find((entry) => entry.id === part);
  const liveries = legacyModels.find(
    (entry) => entry.aircraftSlug === slug,
  )?.liveries;

  async function open() {
    const current = ++request.current;
    setBusy(true);
    setError("");
    setStartedAt(performance.now());
    try {
      const loaded = await import("./three-explorer/viewer-client");
      if (request.current === current) setViewer(() => loaded.ViewerClient);
    } catch {
      if (request.current === current) setError("3D 组件加载失败。");
    } finally {
      if (request.current === current) setBusy(false);
    }
  }

  function close() {
    request.current++;
    setViewer(null);
    setBusy(false);
    setPart(null);
  }

  return (
    <div className={styles.explorer}>
      {Viewer ? (
        <Viewer
          asset={asset}
          onClose={close}
          startedAt={startedAt}
          onPart={setPart}
          part={part}
          liveries={liveries}
        />
      ) : (
        <HangarPoster asset={asset} fallback={image}>
          <div className={styles.activate}>
            <button className="button primary" disabled={busy} onClick={open}>
              {busy ? "准备 3D 查看器…" : "启用此机型 3D ↗"}
            </button>
            {busy && (
              <button className={styles.cancel} onClick={close}>
                取消
              </button>
            )}
            {error && <p role="alert">{error} 可重试或继续查看渲染图。</p>}
          </div>
        </HangarPoster>
      )}
      <article className="paper-panel reading-panel" aria-live="polite">
        <h3>{selected ? `${selected.name} / ${selected.en}` : "飞机结构"}</h3>
        <p>
          {selected?.function ??
            "启用 3D 后点击模型部件，或使用结构按钮查看其作用。"}
        </p>
        {selected && (
          <>
            <p>{selected.principle}</p>
            <Link className="text-link" href={`/dictionary/${selected.term}`}>
              航空词典 · {selected.en} ↗
            </Link>
            <Link className="text-link" href={selected.link}>
              {selected.label} ↗
            </Link>
          </>
        )}
      </article>
      <details className={styles.source}>
        <summary>模型来源与授权</summary>
        <p>
          原创 Blender 外观重建，采用原创中性展示涂装。活动部件以静态外观呈现。
        </p>
        <a href={hangarPath(asset, "metadata.json")}>
          机型参考资料、尺寸及统计 ↗
        </a>
        {" · "}
        <a href="/models/digital-hangar/LICENSE.txt">CC0 1.0 ↗</a>
      </details>
    </div>
  );
}
