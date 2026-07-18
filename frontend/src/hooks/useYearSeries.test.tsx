import { renderHook, waitFor } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { useYearSeries } from './useYearSeries';

function mockFetchOnce(response: Partial<Response>) {
  vi.stubGlobal(
    'fetch',
    vi.fn().mockResolvedValue({
      ok: true,
      status: 200,
      json: async () => ({}),
      ...response,
    }),
  );
}

afterEach(() => {
  vi.unstubAllGlobals();
});

describe('useYearSeries', () => {
  it('pasa de loading a success con un 200', async () => {
    mockFetchOnce({ ok: true, status: 200, json: async () => ({ year: 2020, countries: [] }) });

    const { result } = renderHook(() => useYearSeries(2020));

    expect(result.current.status).toBe('loading');
    await waitFor(() => expect(result.current.status).toBe('success'));
    expect(result.current).toMatchObject({ status: 'success', data: { year: 2020, countries: [] } });
  });

  it('pasa de loading a empty con un 404 (año sin datos)', async () => {
    mockFetchOnce({ ok: false, status: 404 });

    const { result } = renderHook(() => useYearSeries(1800));

    await waitFor(() => expect(result.current.status).toBe('empty'));
  });

  it('pasa de loading a error con un 500', async () => {
    mockFetchOnce({ ok: false, status: 500 });

    const { result } = renderHook(() => useYearSeries(2020));

    await waitFor(() => expect(result.current.status).toBe('error'));
  });
});
