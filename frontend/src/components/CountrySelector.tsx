import type { components } from '../api/schema';

type CountryYearGrowth = components['schemas']['CountryYearGrowth'];

interface CountrySelectorProps {
  options: CountryYearGrowth[];
  selected: string[];
  onChange: (codes: string[]) => void;
}

export function CountrySelector({ options, selected, onChange }: CountrySelectorProps) {
  return (
    <select
      multiple
      aria-label="Seleccionar países para comparar"
      value={selected}
      onChange={(event) => onChange(Array.from(event.target.selectedOptions, (option) => option.value))}
    >
      {[...options]
        .sort((a, b) => a.country_name.localeCompare(b.country_name))
        .map((country) => (
          <option key={country.country_code} value={country.country_code}>
            {country.country_name}
          </option>
        ))}
    </select>
  );
}
