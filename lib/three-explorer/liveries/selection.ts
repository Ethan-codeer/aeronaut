/**
 * Keep the last usable resource attached until the full replacement is ready.
 * The caller owns the initial material state and applies a texture atomically.
 */
export function createTextureSelection<T, Resource>(
  load: (source: T, signal: AbortSignal) => Promise<Resource>,
  apply: (resource: Resource | null) => void,
  release: (resource: Resource) => void,
) {
  let active: Resource | null = null;
  let pending: AbortController | null = null;
  let disposed = false;

  return {
    async select(source: T | null): Promise<boolean> {
      if (disposed) return false;
      pending?.abort();
      if (!source) {
        pending = null;
        apply(null);
        if (active) release(active);
        active = null;
        return true;
      }

      const request = new AbortController();
      pending = request;
      let loaded: Resource | null = null;
      try {
        loaded = await load(source, request.signal);
        if (request.signal.aborted || disposed) return false;
        apply(loaded);
        if (active) release(active);
        active = loaded;
        loaded = null;
        return true;
      } catch (error) {
        if (request.signal.aborted || disposed) return false;
        throw error;
      } finally {
        if (loaded) release(loaded);
        if (pending === request) pending = null;
      }
    },
    dispose() {
      disposed = true;
      pending?.abort();
      pending = null;
      if (active) {
        apply(null);
        release(active);
        active = null;
      }
    },
  };
}
