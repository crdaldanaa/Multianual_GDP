interface YearSliderProps {
  year: number;
  minYear: number;
  maxYear: number;
  onChange: (year: number) => void;
}

export function YearSlider({ year, minYear, maxYear, onChange }: YearSliderProps) {
  return (
    <label>
      Año: {year}
      <input
        type="range"
        min={minYear}
        max={maxYear}
        value={year}
        onChange={(event) => onChange(Number(event.target.value))}
      />
    </label>
  );
}
