import { useEffect, useState } from 'react';
import type { ApiResult } from '../api/client';

export type HookState<T> =
  | { status: 'loading' }
  | { status: 'success'; data: T }
  | { status: 'empty' }
  | { status: 'error'; message: string };

/** Ejecuta `fetcher` cuando cambian `deps` y expone un estado consistente de carga/vacío/error. */
export function useApiCall<T>(fetcher: () => Promise<ApiResult<T>>, deps: unknown[]): HookState<T> {
  const [state, setState] = useState<HookState<T>>({ status: 'loading' });

  useEffect(() => {
    let cancelled = false;
    setState({ status: 'loading' });

    fetcher().then((result) => {
      if (cancelled) return;
      if (result.kind === 'success') setState({ status: 'success', data: result.data });
      else if (result.kind === 'empty') setState({ status: 'empty' });
      else setState({ status: 'error', message: result.message });
    });

    return () => {
      cancelled = true;
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);

  return state;
}
