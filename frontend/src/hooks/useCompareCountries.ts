import { compareCountries, type ComparisonResponse } from '../api/client';
import { useApiCall, type HookState } from './useApiCall';

export function useCompareCountries(countryCodes: string[]): HookState<ComparisonResponse> {
  return useApiCall(
    () => (countryCodes.length >= 2 ? compareCountries(countryCodes) : Promise.resolve({ kind: 'empty' as const })),
    [countryCodes.join(',')],
  );
}
