"use client";

import Link from "next/link";
import {
  useState,
  useRef,
  useEffect,
  useCallback,
  type ComponentType,
} from "react";
import { liveryKey, readExplorerQuery } from "@/data/aircraft-liveries";
import {
  hangarAssets,
  hangarPath,
  type ModelQuality,
} from "@/lib/three-explorer/digital-hangar";
import type { ViewerClient } from "./viewer-client";
import { HangarPoster } from "./poster";
import styles from "./explorer.module.css";

export function ThreeExplorer() {
  const [slug, setSlug] = useState("747-8i");
  const [initialQuality, setInitialQuality] =
    useState<ModelQuality>("balanced");
  const [initialLivery, setInitialLivery] = useState("");
  const asset =
    hangarAssets.find((entry) => entry.slug === slug) ?? hangarAssets[0];
  const [Debug, setDebug] = useState<ComponentType<{
    onExit: () => void;
  }> | null>(null);
  const [Viewer, setViewer] = useState<ComponentType<
    Parameters<typeof ViewerClient>[0]
  > | null>(null);
  const [busy, setBusy] = useState<"viewer" | "debug" | null>(null);
  const [error, setError] = useState("");
  const generation = useRef(0);
  useEffect(
    () => () => {
      generation.current++;
    },
    [],
  );
  const [startedAt, setStartedAt] = useState(0);

  const activate = useCallback(async (target: "viewer" | "debug") => {
    const request = ++generation.current;
    setBusy(target);
    setError("");
    setStartedAt(performance.now());
    try {
      if (target === "viewer") {
        const loaded = await import("./viewer-client");
        if (request === generation.current)
          setViewer(() => loaded.ViewerClient);
      } else {
        const loaded = await import("./debug/panel");
        if (request === generation.current) {
          setViewer(null);
          setDebug(() => loaded.PerformancePanel);
        }
      }
    } catch {
      if (request === generation.current) setError("查看器组件加载失败。");
    } finally {
      if (request === generation.current) setBusy(null);
    }
  }, []);

  const updateQuery = useCallback(
    (quality: ModelQuality, livery: string) => {
      setInitialLivery(livery);
      setInitialQuality(quality);
      const url = new URL(window.location.href);
      url.searchParams.set("aircraft", slug);
      url.searchParams.set("quality", quality);
      if (livery) url.searchParams.set("livery", livery);
      else url.searchParams.delete("livery");
      window.history.replaceState(window.history.state, "", url);
    },
    [slug],
  );

  useEffect(() => {
    let closed = false;
    queueMicrotask(() => {
      if (closed) return;
      const query = readExplorerQuery(window.location.search);
      if (!query) return;
      setSlug(query.slug);
      setInitialQuality(query.quality);
      setInitialLivery(query.livery ? liveryKey(query.livery) : "");
      if (query.livery) {
        void activate("viewer");
      } else {
        const url = new URL(window.location.href);
        if (url.searchParams.has("livery")) {
          url.searchParams.delete("livery");
          window.history.replaceState(window.history.state, "", url);
        }
      }
    });
    return () => {
      closed = true;
    };
  }, [activate]);

  function close() {
    generation.current++;
    setBusy(null);
    setViewer(null);
    setDebug(null);
    setError("");
  }

  if (Debug) return <Debug onExit={close} />;
  return (
    <div className={styles.explorer}>
      {asset && (
        <>
          <div className={styles.secondaryControls}>
            <label>
              机型
              <select
                value={asset.slug}
                onChange={(e) => {
                  close();
                  setSlug(e.target.value);
                  setInitialLivery("");
                  setInitialQuality("balanced");
                  const url = new URL(window.location.href);
                  url.searchParams.set("aircraft", e.target.value);
                  url.searchParams.delete("livery");
                  url.searchParams.delete("quality");
                  window.history.replaceState(window.history.state, "", url);
                }}
              >
                {hangarAssets.map((entry) => (
                  <option key={entry.slug} value={entry.slug}>
                    {entry.name}
                  </option>
                ))}
              </select>
            </label>
            <Link
              href={`/atlas/${asset.slug === "747-8i" ? "747-8" : asset.slug}`}
            >
              查看机型百科 ↗
            </Link>
          </div>
          {Viewer ? (
            <Viewer
              key={asset.slug}
              asset={asset}
              startedAt={startedAt}
              initialQuality={initialQuality}
              initialLivery={initialLivery}
              onSelection={updateQuery}
              onClose={close}
            />
          ) : (
            <HangarPoster key={asset.slug} asset={asset}>
              <div className={styles.activate}>
                <button
                  className="button primary"
                  disabled={busy !== null}
                  onClick={() => void activate("viewer")}
                >
                  {busy === "viewer" ? "正在下载 3D 组件…" : "启用3D探索 ↗"}
                </button>
                {busy === "viewer" && (
                  <button className={styles.cancel} onClick={close}>
                    取消
                  </button>
                )}
              </div>
            </HangarPoster>
          )}
          <section className={styles.source}>
            <h2>模型来源与授权</h2>
            <p>原创 Blender 外观重建，采用原创中性展示涂装。</p>
            <div className={styles.sourceLinks}>
              <a href={hangarPath(asset, "metadata.json")}>
                当前机型的参考资料、尺寸及统计 ↗
              </a>
              <a href="/models/digital-hangar/LICENSE.txt">CC0 1.0 ↗</a>
            </div>
          </section>
        </>
      )}
      {error && <p role="alert">{error} 可重试或继续查看渲染图。</p>}
      <details className={styles.debugEntry}>
        <summary>开发者性能调试</summary>
        <p>使用独立的基准资产测量渲染帧率、帧时和 DPR。</p>
        <button
          className="button secondary"
          disabled={busy !== null}
          onClick={() => void activate("debug")}
        >
          {busy === "debug" ? "正在加载调试器…" : "进入性能调试模式"}
        </button>
        {busy === "debug" && (
          <button className="button secondary" onClick={close}>
            取消调试加载
          </button>
        )}
      </details>
    </div>
  );
}
