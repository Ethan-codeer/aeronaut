// @vitest-environment jsdom
import { afterEach, it, expect } from "vitest";
import { render, screen, cleanup, fireEvent } from "@testing-library/react";
import {
  CollectionHero,
  Gallery,
  SpecialDetail,
  Studio,
} from "@/components/liveries/showcase";
import { flyingHonu } from "@/data/special";
afterEach(cleanup);
it("uses the three correct sides and retains the selected story", () => {
  const { container } = render(<CollectionHero compare />);
  fireEvent.click(screen.getByRole("button", { name: "Kai" }));
  for (const [label, side] of [
    ["右侧 Starboard", "right"],
    ["左侧 Port", "left"],
  ]) {
    fireEvent.click(screen.getByRole("button", { name: label }));
    expect(
      [...container.querySelectorAll("img")].map((e) => e.getAttribute("src")),
    ).toEqual(
      flyingHonu.map((s) => s.photos.find((p) => p.side === side)?.file),
    );
    expect(
      screen.getByRole("heading", { name: "Flying Honu — Kai" }),
    ).toBeTruthy();
  }
  expect(container.querySelector("canvas")).toBeNull();
});
it("combines history and 3D availability without making pending entries clickable in 3D", () => {
  render(<Gallery />);
  expect(screen.getAllByRole("article")).toHaveLength(8);
  fireEvent.change(screen.getByRole("combobox", { name: "主题与历史" }), {
    target: { value: "历史涂装" },
  });
  expect(screen.getAllByRole("article")).toHaveLength(3);
  fireEvent.click(screen.getByRole("button", { name: "仅看三维藏品" }));
  expect(screen.getAllByRole("article")).toHaveLength(1);
  expect(
    screen.getByRole("link", { name: /在三维模型中查看/ }).getAttribute("href"),
  ).toContain("livery=lufthansa-retro");
  fireEvent.click(screen.getByRole("button", { name: "重置筛选" }));
  expect(screen.getAllByRole("article")).toHaveLength(8);
});
it("separates photo documentation from six-view Blender review", () => {
  const { container, rerender } = render(<SpecialDetail id="ana-r2d2" />);
  expect(container.querySelector('a[href*="3d-explorer"]')).toBeNull();
  rerender(<Studio id="3d-a330-900-condor" />);
  expect(screen.getAllByRole("button")).toHaveLength(6);
  fireEvent.click(screen.getByRole("button", { name: "右侧" }));
  expect(screen.getByRole("img").getAttribute("src")).toContain(
    "gallery/right.webp",
  );
});
