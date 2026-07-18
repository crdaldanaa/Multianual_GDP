import { getYearSeries, type YearSeriesResponse } from '../api/client';
import { useApiCall, type HookState } from './useApiCall';

export function useYearSeries(year: number): HookState<YearSeriesResponse> {
  return useApiCall(() => getYearSeries(year), [year]);
}
