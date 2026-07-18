import Plot from 'react-plotly.js';
import type { components } from '../api/schema';

type CountryYearGrowth = components['schemas']['CountryYearGrowth'];

interface GDPMapProps {
  year: number;
  countries: CountryYearGrowth[];
}

export function GDPMap({ year, countries }: GDPMapProps) {
  return (
    <Plot
      data={[
        {
          type: 'choropleth',
          locationmode: 'ISO-3',
          locations: countries.map((c) => c.country_code),
          z: countries.map((c) => c.growth_rate),
          text: countries.map((c) => c.country_name),
          colorscale: 'Viridis',
          colorbar: { title: { text: 'Tasa de crecimiento (%)' } },
        },
      ]}
      layout={{
        title: { text: `Tasa de crecimiento del PIB — ${year}` },
        geo: { showframe: false, showcoastlines: true, projection: { type: 'natural earth' } },
        autosize: true,
      }}
      style={{ width: '100%', height: '500px' }}
      useResizeHandler
    />
  );
}
