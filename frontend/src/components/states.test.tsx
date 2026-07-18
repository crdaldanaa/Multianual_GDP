import { render, screen } from '@testing-library/react';
import { describe, expect, it } from 'vitest';
import { EmptyState } from './EmptyState';
import { ErrorState } from './ErrorState';

describe('EmptyState', () => {
  it('muestra el mensaje de "sin datos" para un país o año', () => {
    render(<EmptyState message="No hay datos disponibles para el año 1800." />);
    expect(screen.getByRole('status')).toHaveTextContent('No hay datos disponibles para el año 1800.');
  });
});

describe('ErrorState', () => {
  it('muestra el mensaje de error como alerta', () => {
    render(<ErrorState message="Error 500 al consultar la API" />);
    expect(screen.getByRole('alert')).toHaveTextContent('Error 500 al consultar la API');
  });
});
