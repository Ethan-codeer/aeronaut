import * as THREE from "three";
import type { BaseColorAsset } from "@/data/aircraft-liveries";

export function releaseLiveryTexture(texture: THREE.Texture) {
  texture.dispose();
  texture.image?.close?.();
}

export async function loadLiveryTexture(
  source: BaseColorAsset,
  signal: AbortSignal,
) {
  const response = await fetch(
    `${source.baseColor}?v=${source.sha256.slice(0, 16)}`,
    { signal },
  );
  if (!response.ok) throw Error("涂装纹理下载失败");
  const data = await response.arrayBuffer();
  if (data.byteLength !== source.bytes) throw Error("涂装纹理大小校验失败");
  if (crypto.subtle) {
    const signature = new Uint8Array(
      await crypto.subtle.digest("SHA-256", data),
    );
    const checksum = Array.from(signature, (value) =>
      value.toString(16).padStart(2, "0"),
    ).join("");
    if (checksum !== source.sha256) throw Error("涂装纹理完整性校验失败");
  }
  signal.throwIfAborted();
  const blob = new Blob([data], { type: "image/webp" });
  let image: ImageBitmap | HTMLImageElement;
  try {
    image = await createImageBitmap(blob, {
      imageOrientation: "none",
      premultiplyAlpha: "none",
      colorSpaceConversion: "none",
    });
  } catch {
    signal.throwIfAborted();
    const url = URL.createObjectURL(blob);
    const fallback = new Image();
    try {
      fallback.src = url;
      await fallback.decode();
      image = fallback;
    } finally {
      URL.revokeObjectURL(url);
    }
  }

  if (
    signal.aborted ||
    image.width !== source.width ||
    image.height !== source.height
  ) {
    if ("close" in image) image.close();
    signal.throwIfAborted();
    throw Error("涂装纹理尺寸校验失败");
  }
  const texture = new THREE.Texture(image);
  texture.flipY = false;
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 2;
  texture.needsUpdate = true;
  return texture;
}
