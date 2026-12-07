"use client";

import { useState } from "react";
import {
  hangarPath,
  type HangarAsset,
} from "@/lib/three-explorer/digital-hangar";
import styles from "./explorer.module.css";

const angles: Record<string, string> = {
  "front-quarter.webp": "左前方",
  "side.webp": "正侧",
  "front.webp": "正前",
  "top.webp": "俯视",
  "rear-quarter.webp": "左后方",
};

export function HangarPoster({
  asset,
  children,
  fallback,
}: {
  asset: HangarAsset;
  children: React.ReactNode;
  fallback?: string;
}) {
  const [angle, setAngle] = useState(asset.renders[0]);
  return (
    <>
      <div className={styles.stage}>
        <img
          className={styles.poster}
          src={hangarPath(asset, angle)}
          alt={`${asset.name} · ${angles[angle]} Blender 渲染`}
          width={1200}
          height={750}
          key={angle}
          onError={
            fallback
              ? (event) => {
                  if (event.currentTarget.getAttribute("src") !== fallback) {
                    event.currentTarget.src = fallback;
                    event.currentTarget.alt = `${asset.name} · 静态参考图`;
                  }
                }
              : undefined
          }
        />
        {children}
      </div>
      <div className={styles.toolbar} aria-label="静态预览视角">
        {asset.renders.map((file) => (
          <button
            key={file}
            aria-pressed={file === angle}
            onClick={() => setAngle(file)}
          >
            {angles[file]}
          </button>
        ))}
      </div>
    </>
  );
}
