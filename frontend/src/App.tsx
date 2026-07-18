import { useState } from 'react';
import { ComparisonPanel } from './components/ComparisonPanel';
import { CountrySelector } from './components/CountrySelector';
import { EmptyState } from './components/EmptyState';
import { ErrorState } from './components/ErrorState';
import { GDPMap } from './components/GDPMap';
import { LoadingState } from './components/LoadingState';
import { YearSlider } from './components/YearSlider';
import { MAX_YEAR, MIN_YEAR } from './config';
import { useLastUpdate } from './hooks/useLastUpdate';
import { useYearSeries } from './hooks/useYearSeries';

function App() {
  const [year, setYear] = useState(MAX_YEAR);
  const [selectedCodes, setSelectedCodes] = useState<string[]>([]);
  const yearSeries = useYearSeries(year);
  const lastUpdate = useLastUpdate();

  return (
    <main>
      <header>
        <h1>PIB Multianual</h1>
        {lastUpdate.status === 'success' && (
          <p>
            Fuente: {lastUpdate.data.source} — última carga: {new Date(lastUpdate.data.loaded_at).toLocaleString()} (
            {lastUpdate.data.country_count} países)
          </p>
        )}
      </header>

      <YearSlider year={year} minYear={MIN_YEAR} maxYear={MAX_YEAR} onChange={setYear} />

      {yearSeries.status === 'loading' && <LoadingState label={`el mapa de ${year}`} />}
      {yearSeries.status === 'empty' && <EmptyState message={`No hay datos disponibles para el año ${year}.`} />}
      {yearSeries.status === 'error' && <ErrorState message={yearSeries.message} />}
      {yearSeries.status === 'success' && (
        <>
          <GDPMap year={year} countries={yearSeries.data.countries} />
          <section>
            <h2>Comparar países</h2>
            <CountrySelector options={yearSeries.data.countries} selected={selectedCodes} onChange={setSelectedCodes} />
            <ComparisonPanel countryCodes={selectedCodes} />
          </section>
        </>
      )}
    </main>
  );
}

export default App;
