import { getLastUpdate, type LastUpdateResponse } from '../api/client';
import { useApiCall, type HookState } from './useApiCall';

export function useLastUpdate(): HookState<LastUpdateResponse> {
  return useApiCall(() => getLastUpdate(), []);
}
