"use client";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import {
  hangarPath,
  hangarViews,
  type HangarAsset,
  type ModelQuality,
  type DisplayMode,
} from "@/lib/three-explorer/digital-hangar";
import { anatomyParts } from "@/data/anatomy";
import {
  createExplorer,
  type ExplorerHandle,
  type ViewerMetrics,
} from "@/lib/three-explorer/runtime";
import {
  viewLabels,
  formatMiB,
  type ViewName,
} from "@/lib/three-explorer/policy";
import styles from "./explorer.module.css";
import { liveriesForAircraft } from "@/data/aircraft-liveries";
import { LiverySelector, type ConceptLivery } from "./livery-selector";

const noConcepts: ConceptLivery[] = [];

export function ViewerClient({
  onClose,
  startedAt,
  asset,
  onPart,
  part,
  liveries = noConcepts,
  initialQuality = "balanced",
  initialLivery = "",
  onSelection,
}: {
  onClose: () => void;
  asset: HangarAsset;
  onPart?: (part: string | null) => void;
  part?: string | null;
  liveries?: ConceptLivery[];
  initialQuality?: ModelQuality;
  initialLivery?: string;
  onSelection?: (quality: ModelQuality, livery: string) => void;
  startedAt: number;
}) {
  const container = useRef<HTMLDivElement>(null),
    canvas = useRef<HTMLCanvasElement>(null),
    handle = useRef<ExplorerHandle | null>(null);
  const [phase, setPhase] = useState("准备图形环境"),
    [progress, setProgress] = useState(0),
    [metrics, setMetrics] = useState<ViewerMetrics | null>(null),
    [error, setError] = useState(""),
    [view, setView] = useState<ViewName>("overview"),
    [quality, setQuality] = useState<ModelQuality>(initialQuality),
    [mode, setMode] = useState<DisplayMode>("studio"),
    [activeLivery, setActiveLivery] = useState(""),
    [loadingLivery, setLoadingLivery] = useState<string | null>(null),
    [liveryError, setLiveryError] = useState(""),
    [attempt, setAttempt] = useState(0),
    [autoRotate, setAutoRotate] = useState(false);
  const variant = asset.variants[quality];
  const url = hangarPath(asset, `${quality}.glb`);
  const requestedLivery = useRef(initialLivery);
  const liveryRequest = useRef(0);
  const realLiveries = useMemo(
    () => liveriesForAircraft(asset.slug),
    [asset.slug],
  );
  const chooseLivery = useCallback(
    async (id: string) => {
      const renderer = handle.current;
      if (!renderer) return;
      const attempt = ++liveryRequest.current;
      requestedLivery.current = id;
      setLoadingLivery(id || null);
      setLiveryError("");
      const real = realLiveries.find((entry) => entry.airlineSlug === id);
      const concept = liveries.find((entry) => entry.id === id);
      try {
        const applied = concept
          ? renderer.setPalette({
              AeronautPaint: concept.colors.paint,
              AeronautAccent: concept.colors.accent,
            })
          : await renderer.setLivery(real?.textures[quality] ?? null);
        if (attempt !== liveryRequest.current || handle.current !== renderer)
          return;
        if (!applied) throw Error("涂装切换失败");
        setActiveLivery(id);
        onSelection?.(quality, real ? id : "");
      } catch {
        if (attempt === liveryRequest.current && handle.current === renderer)
          setLiveryError("未能载入这套涂装，当前外观仍可使用。");
      } finally {
        if (attempt === liveryRequest.current && handle.current === renderer)
          setLoadingLivery(null);
      }
    },
    [liveries, onSelection, quality, realLiveries],
  );

  useEffect(() => {
    const stage = container.current;
    const target = canvas.current;
    if (!stage || !target) return;
    const controller = new AbortController();
    let closed = false;
    void Promise.resolve()
      .then(() => {
        if (closed) return;
        return createExplorer({
          startedAt,
          canvas: target,
          container: stage,
          url,
          expectedBytes: variant.bytes,
          expectedSha256: variant.sha256,
          expectedTextures: variant.textures,
          initialQuality: quality === "ultra" ? "high" : "balanced",
          views: hangarViews,
          studio: true,
          onPart,
          signal: controller.signal,
          onProgress: (n, total) => {
            if (!closed)
              setProgress(Math.min(100, Math.round((n / total) * 100)));
          },
          onPhase: (p) => {
            if (!closed) setPhase(p);
          },
          onMetrics: (m) => {
            if (!closed) setMetrics(m);
          },
          onFatal: (message) => {
            if (!closed) {
              controller.abort();
              setError(message);
            }
          },
        });
      })
      .then((value) => {
        if (!value) return;
        if (closed) {
          value.dispose();
          return;
        }
        handle.current = value;
        if (requestedLivery.current) void chooseLivery(requestedLivery.current);
      })
      .catch((reason) => {
        if (!closed && !controller.signal.aborted)
          setError(
            reason instanceof Error
              ? reason.message
              : "3D初始化失败，请使用2D展示。",
          );
      });
    return () => {
      closed = true;
      liveryRequest.current++;
      controller.abort();
      handle.current?.dispose();
      handle.current = null;
    };
  }, [startedAt, variant, url, quality, attempt, onPart, chooseLivery]);
  function changeQuality(value: ModelQuality) {
    setMetrics(null);
    setProgress(0);
    setPhase("下载 GLB 模型");
    setError("");
    setView("overview");
    setAutoRotate(false);
    setMode("studio");
    liveryRequest.current++;
    if (!error && loadingLivery === null)
      requestedLivery.current = activeLivery;
    setActiveLivery("");
    setLoadingLivery(null);
    setLiveryError("");
    onSelection?.(
      value,
      realLiveries.some(
        (entry) => entry.airlineSlug === requestedLivery.current,
      )
        ? requestedLivery.current
        : "",
    );
    onPart?.(null);
    setQuality(value);
    setAttempt((n) => n + 1);
  }
  const ready = !!metrics && !error;
  function changeView(value: ViewName) {
    handle.current?.view(value);
    setView(value);
  }
  return (
    <>
      <div
        className={styles.stage}
        ref={container}
        aria-busy={!ready && !error}
      >
        <canvas
          key={`${url}:${attempt}`}
          ref={canvas}
          className={styles.canvas}
          style={{ visibility: error ? "hidden" : "visible" }}
          tabIndex={ready ? 0 : -1}
          role="img"
          aria-label={`可旋转的${asset.name}模型；左右方向键旋转，加减键缩放，Home重置`}
          onKeyDown={(e) => {
            if (!ready) return;
            if (
              ["ArrowLeft", "ArrowRight", "+", "=", "-", "Home"].includes(e.key)
            ) {
              e.preventDefault();
              if (e.key === "ArrowLeft") handle.current?.rotate(-0.12);
              else if (e.key === "ArrowRight") handle.current?.rotate(0.12);
              else if (e.key === "Home") changeView("overview");
              else handle.current?.zoom(e.key === "-" ? 1.18 : 0.85);
            }
          }}
        />
        {!ready && !error && (
          <div className={styles.loading} role="status">
            <span className={styles.spinner} />
            <h2>{phase}</h2>
            <div
              role="progressbar"
              aria-label="模型下载进度"
              aria-valuemin={0}
              aria-valuemax={100}
              aria-valuenow={progress}
              className={styles.progress}
            >
              <span style={{ width: `${progress}%` }} />
            </div>
            <p>GLB {progress}% · 模型下载后仍需解析与提交首帧</p>
            <button onClick={onClose}>取消并返回2D</button>
          </div>
        )}
        {error && (
          <>
            <img
              src={hangarPath(asset, asset.renders[0])}
              alt={`${asset.name} 静态预览`}
              className={styles.poster}
            />
            <div className={styles.error} role="alert">
              <b>已切换至2D展示</b>
              <p>{error}</p>
              <div>
                <button onClick={() => changeQuality("balanced")}>
                  重试 Balanced
                </button>
                <button onClick={onClose}>保留2D</button>
              </div>
            </div>
          </>
        )}
        {ready && (
          <div className={styles.stageBadge}>
            WEBGL 2 ·{" "}
            {metrics.state === "benchmark"
              ? "5秒测量中"
              : metrics.state === "paused"
                ? "已暂停"
                : autoRotate
                  ? "自动旋转"
                  : "按需渲染"}
          </div>
        )}
      </div>
      {!error && (
        <>
          <div className={styles.toolbar} aria-label="观察视角">
            {(Object.keys(viewLabels) as ViewName[]).map((v) => (
              <button
                key={v}
                disabled={!ready}
                aria-pressed={view === v}
                onClick={() => changeView(v)}
              >
                {viewLabels[v]}
              </button>
            ))}
            <button disabled={!ready} onClick={() => changeView("overview")}>
              重置视角
            </button>
          </div>
          <div className={styles.secondaryControls}>
            <div>
              <button
                disabled={!ready}
                aria-label="放大模型"
                onClick={() => handle.current?.zoom(0.85)}
              >
                ＋ 放大
              </button>
              <button
                disabled={!ready}
                aria-label="缩小模型"
                onClick={() => handle.current?.zoom(1.18)}
              >
                − 缩小
              </button>
              <button
                disabled={!ready}
                onClick={() => handle.current?.rotate(-0.16)}
              >
                向左旋转
              </button>
              <button
                disabled={!ready}
                onClick={() => handle.current?.rotate(0.16)}
              >
                向右旋转
              </button>
            </div>
            <label>
              画质
              <select
                value={quality}
                disabled={!ready}
                onChange={(e) => changeQuality(e.target.value as ModelQuality)}
              >
                <option value="balanced">
                  Balanced ·{" "}
                  {asset.variants.balanced.triangles.toLocaleString()} 面
                </option>
                <option value="ultra">
                  Ultra · {asset.variants.ultra.triangles.toLocaleString()} 面
                </option>
              </select>
            </label>
            <label>
              展示
              <select
                value={mode}
                disabled={!ready}
                onChange={(e) => {
                  const next = e.target.value as DisplayMode;
                  setMode(next);
                  handle.current?.display(next);
                }}
              >
                <option value="studio">Studio</option>
                <option value="clay">Clay</option>
                <option value="wireframe">Wireframe</option>
              </select>
            </label>
            <button
              disabled={!ready}
              aria-pressed={autoRotate}
              onClick={() => {
                const next = !autoRotate;
                setAutoRotate(next);
                handle.current?.autoRotate(next);
              }}
            >
              {autoRotate ? "停止自动旋转" : "自动旋转"}
            </button>
            <button onClick={onClose}>退出3D并释放资源</button>
          </div>
          {ready && (
            <LiverySelector
              real={realLiveries}
              concepts={liveries}
              active={activeLivery}
              loading={loadingLivery}
              error={liveryError}
              onSelect={(id) => void chooseLivery(id)}
              onRetry={() => void chooseLivery(requestedLivery.current)}
            />
          )}
          <p className={styles.hint}>
            单指拖动旋转，双指捏合缩放或平移，鼠标右键拖动平移。画布外可滚动页面。键盘方向键、＋/−、Home也可操作。默认不自动旋转。
          </p>
          {onPart && (
            <div className={styles.toolbar} aria-label="高亮飞机结构">
              {anatomyParts
                .filter((entry) =>
                  [
                    "body",
                    "wing",
                    "engine",
                    "vertical",
                    "horizontal",
                    "gear",
                  ].includes(entry.id),
                )
                .map((entry) => (
                  <button
                    key={entry.id}
                    disabled={!ready}
                    aria-pressed={part === entry.id}
                    onClick={() => handle.current?.selectPart(entry.id)}
                  >
                    {entry.name}
                  </button>
                ))}
            </div>
          )}
          {metrics && (
            <details className={styles.diagnostics}>
              <summary>本次浏览器的实测读数与资源估算</summary>
              <p>
                {quality === "ultra" ? "Ultra" : "Balanced"} ·
                DPR按当前档位与像素预算限制。切换模型精度会释放上一档资源。
              </p>
              <div className={styles.metrics}>
                <div>
                  <span>模型下载</span>
                  <b>{metrics.downloadMs.toFixed(0)} ms</b>
                </div>
                <div>
                  <span>GLB解析</span>
                  <b>{metrics.parseMs.toFixed(0)} ms</b>
                </div>
                <div>
                  <span>启用至首帧提交</span>
                  <b>{metrics.firstFrameMs.toFixed(0)} ms</b>
                </div>
                <div>
                  <span>每帧绘制调用</span>
                  <b>{metrics.drawCalls}</b>
                </div>
                <div>
                  <span>提交三角面</span>
                  <b>{metrics.triangles.toLocaleString()}</b>
                </div>
                <div>
                  <span>纹理对象</span>
                  <b>{metrics.textures}</b>
                </div>
                <div>
                  <span>RGBA纹理含Mip估算</span>
                  <b>{formatMiB(metrics.textureBytes)} MiB</b>
                </div>
                {metrics.liveryLoadMs !== undefined && (
                  <div>
                    <span>涂装载入</span>
                    <b>{metrics.liveryLoadMs.toFixed(0)} ms</b>
                  </div>
                )}
                <div>
                  <span>几何缓冲估算</span>
                  <b>{formatMiB(metrics.geometryBytes)} MiB</b>
                </div>
                <div>
                  <span>单套帧缓冲估算</span>
                  <b>{formatMiB(metrics.framebufferBytes)} MiB</b>
                </div>
                <div>
                  <span>绘制缓冲尺寸</span>
                  <b>
                    {metrics.pixelWidth} × {metrics.pixelHeight}
                  </b>
                </div>
                <div>
                  <span>当前DPR</span>
                  <b>{metrics.dpr.toFixed(2)}</b>
                </div>
                <div>
                  <span>5秒提交帧率</span>
                  <b>
                    {metrics.benchmarkFps === null
                      ? "尚未测量"
                      : `${metrics.benchmarkFps.toFixed(1)} fps`}
                  </b>
                </div>
                <div>
                  <span>资源MIME</span>
                  <b>{metrics.mime}</b>
                </div>
              </div>
              <button
                className={styles.measure}
                disabled={
                  metrics.state === "benchmark" || metrics.state === "paused"
                }
                onClick={() => {
                  setAutoRotate(false);
                  handle.current?.benchmark();
                }}
              >
                {metrics.state === "benchmark"
                  ? "正在测量，请保持页面可见…"
                  : "运行5秒渲染测量"}
              </button>
              <p>
                帧率通过可见页面的 requestAnimationFrame
                及渲染提交计数计算，先预热0.5秒；不是GPU计时或真实设备验收证明。首帧为CPU提交时刻，不保证已被屏幕呈现。显存无法由浏览器精确读取；上方估算未包含驱动、双缓冲及浏览器开销。启用至首帧计时包含3D组件代码加载、模型下载与初始化；解析与下载耗时另外列出。
              </p>
              <button
                className={styles.download}
                onClick={() => {
                  const blob = new Blob(
                    [
                      JSON.stringify(
                        {
                          timestamp: new Date().toISOString(),
                          userAgent: navigator.userAgent,
                          viewport: {
                            width: innerWidth,
                            height: innerHeight,
                            dpr: devicePixelRatio,
                          },
                          model: asset.slug,
                          quality,
                          metrics,
                          scope:
                            "This browser only; no device certification or exact GPU memory claim",
                        },
                        null,
                        2,
                      ),
                    ],
                    { type: "application/json" },
                  );
                  const url = URL.createObjectURL(blob);
                  const a = document.createElement("a");
                  a.href = url;
                  a.download = "aeronaut-3d-device-measurement.json";
                  a.click();
                  setTimeout(() => URL.revokeObjectURL(url), 1000);
                }}
              >
                导出本次读数 JSON
              </button>
            </details>
          )}
        </>
      )}
    </>
  );
}
