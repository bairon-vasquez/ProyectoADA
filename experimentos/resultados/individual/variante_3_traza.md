# Traza del caso `variante_3`

## Parte 1 — Aceleración de la cadena (Mochila 0/1)

- Omitida: el flujo no es una cadena en serie; la duración es la ruta crítica (ver variante_c).

## Parte 2 — Cobertura mínima de auditoría (menor cantidad)

- Entrada: n = 50 interacciones, r = 1 categorías (d = 1).
- Tiempo: **0.000010 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E01}** (orden de elección: E01) · cantidad 1.
- Cobertura: 1/1 categorías (completa).
- Cota: G ≤ H_d · óptimo (Johnson 1974; Chvátal 1979) · H_d = 1.000 · H_r = 1.000.
- Verificación con exacto por DP sobre máscaras de categorías, O(n·2^r) con r = 1: óptimo = 1 ({E01}); razón voraz/óptimo = 1.000; cumple la cota H_d.

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | cubiertas | pendientes |
|---|---|---|---|---|---|
| 1 | E01 | {R1} | 1 | 1 | 0 |

## Variante A1 — cobertura ponderada por costo de auditoría

- Entrada: n = 50 interacciones, r = 1 categorías (d = 1).
- Tiempo: **0.000022 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E01 completa}** (orden de elección: E01 completa) · cantidad 1 · costo total 1.
- Cobertura: 1/1 categorías (completa).
- Cota: G ≤ H_d · óptimo (Chvátal, 1979) · H_d = 1.000 · H_r = 1.000.
- Verificación con exacto por DP sobre máscaras de categorías, O(n·2^r) con r = 1: óptimo = 1 ({E01 completa}); razón voraz/óptimo = 1.000; cumple la cota H_d.

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | costo a | a/nuevas | costo acumulado | cubiertas | pendientes |
|---|---|---|---|---|---|---|---|---|
| 1 | E01 completa | {R1} | 1 | 1 | 1.000 | 1 | 1 | 0 |

## Variante C — flujo como DAG (heurística de la ruta crítica)

- Entrada: n = 50 etapas, m = 51 precedencias, B = 110 (DAG general). T(n, m) = O(n·(n+m)); sin garantía de optimalidad (docs/04).
- Tiempo: **0.000924 s** (mediana de 7 repeticiones).
- Ruta crítica inicial: E01 → E02 → E03 → E04 → E05 → E06 → E07 → E08 → E09 → E10 → E11 → E12 → E13 → E14 → E15 → E16 → E50 (duración 442).
- **Etapas aceleradas: {E02, E04, E08, E11, E14, E22, E23, E24, E29, E37, E42, E44, E46, E50}** · costo 106 / 110 · duración final **369**.

| paso | etapa acelerada | ruta crítica tras acelerarla |
|---|---|---|
| 1 | E02 | 442 |
| 2 | E24 | 442 |
| 3 | E37 | 431 |
| 4 | E14 | 426 |
| 5 | E46 | 420 |
| 6 | E50 | 411 |
| 7 | E11 | 411 |
| 8 | E23 | 396 |
| 9 | E44 | 391 |
| 10 | E08 | 382 |
| 11 | E29 | 377 |
| 12 | E42 | 374 |
| 13 | E22 | 373 |
| 14 | E04 | 369 |

- Verificación omitida (n = 50 > 16).

### Regla 1 (intercambio)

- **Etapas aceleradas: {E04, E08, E11, E14, E15, E22, E23, E24, E29, E37, E42, E44, E46, E50}** · costo 110 / 110 · duración final **365** (original: 369) · tiempo 0.001340 s.
- Cambio aceptado: sale E02, entra E15 → 365.

### Regla 2 (dos planes)

- **Etapas aceleradas: {E02, E04, E11, E12, E14, E15, E23, E24, E29, E30, E37, E42, E44, E46, E50}** · costo 109 / 110 · duración final **364** (original: 369) · tiempo 0.001454 s.
- Plan 1: {E02, E04, E11, E12, E14, E15, E23, E24, E29, E30, E37, E42, E44, E46, E50} · costo 109 · duración 364.
- Plan 2: {E02, E04, E06, E11, E14, E15, E23, E24, E29, E30, E37, E42, E44, E46, E50} · costo 110 · duración 364.

### Regla 3 (dos mitades)

- **Etapas aceleradas: {E50}** · costo 6 / 110 · duración final **433** (original: 369) · tiempo 0.000178 s.
- Plan 1: {E01, E02, E24} · costo 32 · duración 434.
- Plan 2: {E50} · costo 6 · duración 433.
