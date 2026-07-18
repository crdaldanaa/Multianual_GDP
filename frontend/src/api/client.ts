import { API_BASE_URL } from '../config';
import type { components } from './schema';

export type CountryHistoryResponse = components['schemas']['CountryHistoryResponse'];
export type ComparisonResponse = components['schemas']['ComparisonResponse'];
export type YearSeriesResponse = components['schemas']['YearSeriesResponse'];
export type LastUpdateResponse = components['schemas']['LastUpdateResponse'];

export type ApiResult<T> =
  | { kind: 'success'; data: T }
  | { kind: 'empty' }
  | { kind: 'error'; message: string };

async function get<T>(path: string): Promise<ApiResult<T>> {
  let response: Response;
  try {
    response = await fetch(`${API_BASE_URL}${path}`);
  } catch {
    return { kind: 'error', message: 'No se pudo conectar con la API' };
  }
  if (response.status === 404) {
    return { kind: 'empty' };
  }
  if (!response.ok) {
    return { kind: 'error', message: `Error ${response.status} al consultar la API` };
  }
  return { kind: 'success', data: (await response.json()) as T };
}

export function getCountryHistory(countryCode: string): Promise<ApiResult<CountryHistoryResponse>> {
  return get(`/countries/${encodeURIComponent(countryCode)}`);
}

export function compareCountries(codes: string[]): Promise<ApiResult<ComparisonResponse>> {
  const params = new URLSearchParams();
  codes.forEach((code) => params.append('codes', code));
  return get(`/countries/compare?${params.toString()}`);
}

export function getYearSeries(year: number): Promise<ApiResult<YearSeriesResponse>> {
  return get(`/years/${year}`);
}

export function getLastUpdate(): Promise<ApiResult<LastUpdateResponse>> {
  return get('/metadata');
}
