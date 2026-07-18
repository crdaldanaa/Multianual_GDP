import Plot from 'react-plotly.js';
import { useCompareCountries } from '../hooks/useCompareCountries';
import { EmptyState } from './EmptyState';
import { ErrorState } from './ErrorState';
import { LoadingState } from './LoadingState';

interface ComparisonPanelProps {
  countryCodes: string[];
}

export function ComparisonPanel({ countryCodes }: ComparisonPanelProps) {
  const state = useCompareCountries(countryCodes);

  if (countryCodes.length < 2) {
    return <EmptyState message="Elegí al menos 2 países para compararlos." />;
  }
  if (state.status === 'loading') return <LoadingState label="la comparación" />;
  if (state.status === 'empty') return <EmptyState message="No hay datos para los países elegidos." />;
  if (state.status === 'error') return <ErrorState message={state.message} />;

  return (
    <Plot
      data={state.data.countries.map((country) => ({
        type: 'scatter',
        mode: 'lines+markers',
        name: country.country_name,
        x: country.history.map((point) => point.year),
        y: country.history.map((point) => point.growth_rate),
      }))}
      layout={{
        title: { text: 'Comparación de tasas de crecimiento' },
        xaxis: { title: { text: 'Año' } },
        yaxis: { title: { text: 'Tasa de crecimiento (%)' } },
        autosize: true,
      }}
      style={{ width: '100%', height: '400px' }}
      useResizeHandler
    />
  );
}
