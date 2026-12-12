// @vitest-environment jsdom
import React from "react";
import { describe, it, expect, vi, afterEach } from "vitest";
import {
  render,
  screen,
  fireEvent,
  waitFor,
  cleanup,
  act,
} from "@testing-library/react";
import { ThreeExplorer } from "../../components/three-explorer/explorer";
import { Atlas3D } from "../../components/atlas-3d";
const fake = vi.hoisted(() => ({
  dispose: vi.fn(),
  view: vi.fn(),
  zoom: vi.fn(),
  rotate: vi.fn(),
  display: vi.fn(),
  benchmark: vi.fn(),
  autoRotate: vi.fn(),
  setLivery: vi.fn(async () => true),
  create: vi.fn(),
  fail: false,
}));
vi.mock("../../lib/three-explorer/runtime", () => ({
  createExplorer: fake.create,
}));
vi.mock("../../data/digital-hangar.json", () => ({
  default: [
    ["747-8i", "Boeing 747-8 Intercontinental"],
    ["c919", "COMAC C919"],
  ].map(([slug, name]) => ({
    slug,
    name,
    uvVersion: `${slug}-v1`,
    renders: [
      "front-quarter.webp",
      "side.webp",
      "front.webp",
      "top.webp",
      "rear-quarter.webp",
    ],
    variants: {
      balanced: {
        bytes: 269568,
        sha256: "balanced",
        triangles: 13300,
        textures: 0,
      },
      ultra: { bytes: 506000, sha256: "ultra", triangles: 50000, textures: 0 },
    },
  })),
}));
vi.mock("../../data/aircraft-liveries/catalog.json", () => ({
  default: [
    {
      id: "747-8i-unreleased",
      aircraftSlug: "747-8i",
      uvVersion: "747-8i-v1",
      airlineSlug: "unreleased",
      nameZh: "未获授权",
      category: "special",
      rightsStatus: "pending-review",
      verificationStatus: "verified",
    },
    {
      id: "747-8i-test-airline",
      aircraftSlug: "747-8i",
      uvVersion: "747-8i-v1",
      airlineSlug: "test-airline",
      nameZh: "测试航司",
      rightsStatus: "cleared",
      verificationStatus: "verified",
      category: "standard",
      museumLiverySlug: "test-airline-story",
      textures: {
        balanced: { baseColor: "/test/2k.webp" },
        ultra: { baseColor: "/test/4k.webp" },
      },
      preview: "/test/preview.webp",
    },
    {
      id: "747-8i-test-airline-retro",
      aircraftSlug: "747-8i",
      uvVersion: "747-8i-v1",
      airlineSlug: "test-airline",
      liverySlug: "test-airline-retro",
      nameZh: "测试航司复古涂装",
      rightsStatus: "cleared",
      verificationStatus: "verified",
      category: "historical",
      museumLiverySlug: "test-airline-retro-story",
      textures: {
        balanced: { baseColor: "/test/retro-2k.webp" },
        ultra: { baseColor: "/test/retro-4k.webp" },
      },
      preview: "/test/retro-preview.webp",
    },
  ],
}));
afterEach(() => {
  cleanup();
  window.history.replaceState(null, "", "/lab/3d-explorer");
  vi.clearAllMocks();
  fake.fail = false;
});
function readyMock() {
  fake.create.mockImplementation(async (o) => {
    if (fake.fail) throw Error("WebGL 2 unavailable");
    o.onProgress(269568, 269568);
    o.onPhase("模型已就绪");
    o.onMetrics({
      downloadMs: 12,
      parseMs: 3,
      firstFrameMs: 30,
      bytes: 269568,
      mime: "model/gltf-binary",
      triangles: 13300,
      drawCalls: 25,
      geometries: 25,
      textures: 0,
      geometryBytes: 253836,
      textureBytes: 23767723,
      framebufferBytes: 4096000,
      pixelWidth: 800,
      pixelHeight: 640,
      dpr: 1,
      benchmarkFps: null,
      benchmarkFrames: 0,
      benchmarkMs: 0,
      renderSubmissionMs: 0.5,
      state: "ready",
    });
    return fake;
  });
}
describe("independent 3D explorer UI with simulated renderer", () => {
  it("offers aircraft selection and five static views before loading 3D", () => {
    readyMock();
    render(<ThreeExplorer />);
    expect(screen.getByRole("button", { name: /启用3D探索/ })).toBeTruthy();
    expect(
      screen
        .getByRole("img", { name: /Boeing 747-8.*Blender 渲染/ })
        .getAttribute("src"),
    ).toBe("/models/digital-hangar/747-8i/front-quarter.webp");
    fireEvent.click(screen.getByRole("button", { name: "俯视" }));
    expect(
      screen.getByRole("button", { name: "俯视" }).getAttribute("aria-pressed"),
    ).toBe("true");
    expect(
      screen
        .getByRole("img", { name: /俯视 Blender 渲染/ })
        .getAttribute("src"),
    ).toBe("/models/digital-hangar/747-8i/top.webp");
    fireEvent.change(screen.getByRole("combobox", { name: "机型" }), {
      target: { value: "c919" },
    });
    expect(
      screen
        .getByRole("img", { name: /COMAC C919.*Blender 渲染/ })
        .getAttribute("src"),
    ).toBe("/models/digital-hangar/c919/front-quarter.webp");
    expect(fake.create).not.toHaveBeenCalled();
  });
  it("activates lazily once under StrictMode, changes views, and releases resources", async () => {
    readyMock();
    render(
      <React.StrictMode>
        <ThreeExplorer />
      </React.StrictMode>,
    );
    fireEvent.click(screen.getByRole("button", { name: /启用3D探索/ }));
    await waitFor(() => expect(fake.create).toHaveBeenCalledTimes(1));
    expect(fake.create).toHaveBeenCalledWith(
      expect.objectContaining({
        initialQuality: "balanced",
        url: "/models/digital-hangar/747-8i/balanced.glb",
        expectedSha256: "balanced",
      }),
    );
    await waitFor(() =>
      expect(
        screen.getByRole("button", { name: "发动机" }).hasAttribute("disabled"),
      ).toBe(false),
    );
    fireEvent.click(screen.getByRole("button", { name: "发动机" }));
    expect(fake.view).toHaveBeenLastCalledWith("engine");
    fireEvent.click(screen.getByRole("button", { name: "重置视角" }));
    expect(fake.view).toHaveBeenLastCalledWith("overview");
    fireEvent.click(screen.getByRole("button", { name: "放大模型" }));
    expect(fake.zoom).toHaveBeenCalledWith(0.85);
    fireEvent.keyDown(screen.getByRole("img", { name: /可旋转/ }), {
      key: "ArrowLeft",
    });
    expect(fake.rotate).toHaveBeenCalledWith(-0.12);
    fireEvent.click(screen.getByRole("button", { name: "退出3D并释放资源" }));
    expect(fake.dispose).toHaveBeenCalledTimes(1);
    expect(screen.getByRole("button", { name: /启用3D探索/ })).toBeTruthy();
  });
  it("falls back to the same model poster on WebGL failure and supports retry", async () => {
    readyMock();
    fake.fail = true;
    render(<ThreeExplorer />);
    fireEvent.click(screen.getByRole("button", { name: /启用3D探索/ }));
    await waitFor(() =>
      expect(screen.getByRole("alert").textContent).toContain(
        "WebGL 2 unavailable",
      ),
    );
    expect(
      screen
        .getByRole("img", { name: /Boeing 747-8.*静态预览/ })
        .getAttribute("src"),
    ).toBe("/models/digital-hangar/747-8i/front-quarter.webp");
    fake.fail = false;
    fireEvent.click(screen.getByRole("button", { name: "重试 Balanced" }));
    await waitFor(() => expect(fake.create).toHaveBeenCalledTimes(2));
    expect(screen.queryByRole("alert")).toBeNull();
    expect(fake.create).toHaveBeenLastCalledWith(
      expect.objectContaining({
        url: "/models/digital-hangar/747-8i/balanced.glb",
      }),
    );
  });
  it("switches display modes and resets their controls when reloading in Ultra", async () => {
    readyMock();
    render(<ThreeExplorer />);
    fireEvent.click(screen.getByRole("button", { name: /启用3D探索/ }));
    await waitFor(() =>
      expect(
        screen
          .getByRole("button", { name: "自动旋转" })
          .hasAttribute("disabled"),
      ).toBe(false),
    );
    fireEvent.click(screen.getByRole("button", { name: "自动旋转" }));
    expect(fake.autoRotate).toHaveBeenLastCalledWith(true);
    fireEvent.click(screen.getByRole("button", { name: "停止自动旋转" }));
    expect(fake.autoRotate).toHaveBeenLastCalledWith(false);
    const display = screen.getByRole("combobox", {
      name: "展示",
    }) as HTMLSelectElement;
    expect(display.value).toBe("studio");
    for (const mode of ["clay", "wireframe"]) {
      fireEvent.change(display, { target: { value: mode } });
      expect(fake.display).toHaveBeenLastCalledWith(mode);
    }
    fireEvent.click(screen.getByRole("button", { name: "机头" }));
    const oldCanvas = screen.getByRole("img", { name: /可旋转/ });
    fireEvent.change(screen.getByRole("combobox", { name: "画质" }), {
      target: { value: "ultra" },
    });
    await waitFor(() => expect(fake.create).toHaveBeenCalledTimes(2));
    expect(fake.dispose).toHaveBeenCalledTimes(1);
    expect(screen.getByRole("img", { name: /可旋转/ })).not.toBe(oldCanvas);
    expect(fake.create.mock.calls[1][0]).toEqual(
      expect.objectContaining({
        initialQuality: "high",
        url: "/models/digital-hangar/747-8i/ultra.glb",
        expectedSha256: "ultra",
      }),
    );
    expect(display.value).toBe("studio");
    expect(
      screen.getByRole("button", { name: "整机" }).getAttribute("aria-pressed"),
    ).toBe("true");
    fireEvent.change(screen.getByRole("combobox", { name: "机型" }), {
      target: { value: "c919" },
    });
    expect(fake.dispose).toHaveBeenCalledTimes(2);
    expect(fake.create).toHaveBeenCalledTimes(2);
    expect(
      screen.getByRole("img", { name: /COMAC C919.*Blender 渲染/ }),
    ).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: /启用3D探索/ }));
    await waitFor(() => expect(fake.create).toHaveBeenCalledTimes(3));
    expect(fake.create).toHaveBeenLastCalledWith(
      expect.objectContaining({
        url: "/models/digital-hangar/c919/balanced.glb",
      }),
    );
  });
  it("restores a shared livery and carries the selection to the other geometry tier", async () => {
    readyMock();
    window.history.replaceState(
      null,
      "",
      "/lab/3d-explorer?aircraft=747-8i&quality=balanced&livery=test-airline",
    );
    render(<ThreeExplorer />);
    await waitFor(() =>
      expect(fake.setLivery).toHaveBeenCalledWith({
        baseColor: "/test/2k.webp",
      }),
    );
    expect(fake.create).toHaveBeenCalledTimes(1);
    expect(
      await screen.findByRole("link", { name: /探索涂装故事/ }),
    ).toBeTruthy();
    fireEvent.click(screen.getByRole("button", { name: "Default White" }));
    await waitFor(() => expect(fake.setLivery).toHaveBeenLastCalledWith(null));
    expect(fake.create).toHaveBeenCalledTimes(1);
    fireEvent.click(screen.getByRole("button", { name: "测试航司" }));
    await waitFor(() =>
      expect(
        screen
          .getByRole("button", { name: "测试航司" })
          .getAttribute("aria-pressed"),
      ).toBe("true"),
    );
    fireEvent.change(screen.getByRole("combobox", { name: "画质" }), {
      target: { value: "ultra" },
    });
    await waitFor(() =>
      expect(fake.setLivery).toHaveBeenLastCalledWith({
        baseColor: "/test/4k.webp",
      }),
    );
    expect(fake.create).toHaveBeenCalledTimes(2);
    expect(window.location.search).toContain("livery=test-airline");
    expect(window.location.search).toContain("quality=ultra");
  });
  it("keeps a historical scheme distinct from its airline's standard scheme", async () => {
    readyMock();
    window.history.replaceState(
      null,
      "",
      "/lab/3d-explorer?aircraft=747-8i&livery=test-airline-retro",
    );
    render(<ThreeExplorer />);
    await waitFor(() =>
      expect(fake.setLivery).toHaveBeenCalledWith({
        baseColor: "/test/retro-2k.webp",
      }),
    );
    const story = await screen.findByRole("link", { name: /探索涂装故事/ });
    expect(story.getAttribute("href")).toBe(
      "/world/liveries/test-airline-retro-story",
    );
    fireEvent.click(screen.getByRole("button", { name: "测试航司" }));
    await waitFor(() =>
      expect(fake.setLivery).toHaveBeenLastCalledWith({
        baseColor: "/test/2k.webp",
      }),
    );
    expect(fake.create).toHaveBeenCalledTimes(1);
    await waitFor(() =>
      expect(new URLSearchParams(window.location.search).get("livery")).toBe(
        "test-airline",
      ),
    );
  });
  it("ignores retired concept links and opens a neutral model", async () => {
    readyMock();
    window.history.replaceState(
      null,
      "",
      "/lab/3d-explorer?aircraft=747-8i&livery=aeronaut-ocean",
    );
    render(<ThreeExplorer />);
    fireEvent.click(screen.getByRole("button", { name: /启用3D探索/ }));
    const white = await screen.findByRole("button", { name: "Default White" });
    expect(white.getAttribute("aria-pressed")).toBe("true");
    expect(fake.setLivery).not.toHaveBeenCalled();
    expect(new URLSearchParams(window.location.search).has("livery")).toBe(false);
  });
  it("exposes only neutral and airline liveries in the Atlas viewer", async () => {
    readyMock();
    render(<Atlas3D slug="747-8" name="747-8" image="/test/747.webp" />);
    fireEvent.click(screen.getByRole("button", { name: /启用此机型 3D/ }));
    await screen.findByRole("button", { name: "测试航司" });
    expect(screen.queryByRole("button", { name: "未获授权" })).toBeNull();
    expect(screen.getByRole("button", { name: "Default White" })).toBeTruthy();
    expect(screen.queryByRole("button", { name: /Ocean|Sunset|概念/ })).toBeNull();
    expect(screen.queryByRole("option", { name: "概念" })).toBeNull();
  });
  it("can cancel the module activation before mounting the renderer", async () => {
    readyMock();
    render(<ThreeExplorer />);
    fireEvent.click(screen.getByRole("button", { name: /启用3D探索/ }));
    const cancel = screen.queryByRole("button", { name: "取消" });
    expect(cancel).toBeTruthy();
    fireEvent.click(cancel!);
    await act(async () => {
      await Promise.resolve();
    });
    expect(fake.create).not.toHaveBeenCalled();
    expect(screen.getByRole("button", { name: /启用3D探索/ })).toBeTruthy();
  });
});
