import { render, screen } from '@testing-library/react';
import { describe, expect, it, vi } from 'vitest';
import { GDPMap } from './GDPMap';

vi.mock('react-plotly.js', () => ({
  default: (props: { data: unknown[] }) => (
    <div data-testid="plot" data-trace-count={props.data.length} />
  ),
}));

describe('GDPMap', () => {
  it('renderiza el choropleth sin crashear con datos de ejemplo', () => {
    render(
      <GDPMap
        year={2020}
        countries={[
          { country_code: 'ARG', country_name: 'Argentina', growth_rate: -9.9 },
          { country_code: 'USA', country_name: 'Estados Unidos', growth_rate: -2.2 },
        ]}
      />,
    );

    expect(screen.getByTestId('plot')).toHaveAttribute('data-trace-count', '1');
  });
});
