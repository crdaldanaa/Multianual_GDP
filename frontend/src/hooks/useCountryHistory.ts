import { getCountryHistory, type CountryHistoryResponse } from '../api/client';
import { useApiCall, type HookState } from './useApiCall';

export function useCountryHistory(countryCode: string | null): HookState<CountryHistoryResponse> {
  return useApiCall(
    () => (countryCode ? getCountryHistory(countryCode) : Promise.resolve({ kind: 'empty' as const })),
    [countryCode],
  );
}
