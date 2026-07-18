export const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? 'http://localhost:8000';

// El backend (Fase 3) no expone todavía el rango real de años disponibles;
// se fija acá como constante hasta que exista un endpoint para eso.
export const MIN_YEAR = 2015;
export const MAX_YEAR = 2025;
