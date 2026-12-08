import { expect, it, vi } from "vitest";
import { createTextureSelection } from "@/lib/three-explorer/liveries/selection";

function fixtures() {
  const transfers = new Map<
    string,
    {
      resolve: (value: string) => void;
      reject: (reason: Error) => void;
      signal: AbortSignal;
    }
  >();
  const apply = vi.fn();
  const release = vi.fn();
  const controller = createTextureSelection(
    (id: string, signal) =>
      new Promise<string>((resolve, reject) => {
        transfers.set(id, { resolve, reject, signal });
      }),
    apply,
    release,
  );
  return { controller, transfers, apply, release };
}

it("keeps the prior texture visible until the winning selection fully loads", async () => {
  const { controller, transfers, apply, release } = fixtures();
  const initial = controller.select("initial");
  transfers.get("initial")!.resolve("old");
  expect(await initial).toBe(true);
  const slow = controller.select("slow");
  const fast = controller.select("fast");
  expect(transfers.get("slow")!.signal.aborted).toBe(true);
  expect(apply.mock.calls).toEqual([["old"]]);
  transfers.get("fast")!.resolve("new");
  await expect(fast).resolves.toBe(true);
  transfers.get("slow")!.resolve("stale");
  await expect(slow).resolves.toBe(false);
  expect(apply.mock.calls).toEqual([["old"], ["new"]]);
  expect(release.mock.calls).toEqual([["old"], ["stale"]]);
});

it("keeps the active texture on an error and allows retry or white reset", async () => {
  const { controller, transfers, apply, release } = fixtures();
  const first = controller.select("initial");
  transfers.get("initial")!.resolve("old");
  await first;
  const fail = controller.select("next");
  transfers.get("next")!.reject(new Error("HTTP 503"));
  await expect(fail).rejects.toThrow("HTTP 503");
  expect(release).not.toHaveBeenCalled();
  const retry = controller.select("next");
  transfers.get("next")!.resolve("new");
  expect(await retry).toBe(true);
  await controller.select(null);
  expect(apply.mock.calls).toEqual([["old"], ["new"], [null]]);
  expect(release.mock.calls).toEqual([["old"], ["new"]]);
});

it("releases the active and late textures when a viewer is disposed", async () => {
  const { controller, transfers, apply, release } = fixtures();
  const initial = controller.select("initial");
  transfers.get("initial")!.resolve("old");
  await initial;
  const inflight = controller.select("late");
  controller.dispose();
  controller.dispose();
  expect(transfers.get("late")!.signal.aborted).toBe(true);
  transfers.get("late")!.resolve("late");
  expect(await inflight).toBe(false);
  expect(await controller.select("closed")).toBe(false);
  expect(apply.mock.calls).toEqual([["old"], [null]]);
  expect(release.mock.calls).toEqual([["old"], ["late"]]);
});
