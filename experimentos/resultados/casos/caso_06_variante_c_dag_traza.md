# Traza del caso `caso_06_variante_c_dag`

Formato del docente con flujo en ramas (niveles 1-3-3-3-2, 12 etapas, semilla 606): la duración es la ruta crítica y se resuelve la Variante C; verificable contra el exacto (n ≤ 16).

## Parte 1 — Aceleración de la cadena (Mochila 0/1)

- Omitida: el flujo no es una cadena en serie; la duración es la ruta crítica (ver variante_c).

## Parte 2 — Cobertura mínima de auditoría (menor cantidad)

- Entrada: n = 12 interacciones, r = 8 categorías (d = 4).
- Tiempo: **0.000005 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E06, E07, E12}** (orden de elección: E07, E12, E06) · cantidad 3.
- Cobertura: 8/8 categorías (completa).
- Cota: G ≤ H_d · óptimo (Johnson 1974; Chvátal 1979) · H_d = 2.083 · H_r = 2.718.
- Verificación con exacto por fuerza bruta: óptimo = 3 ({E03, E09, E12}); razón voraz/óptimo = 1.000; cumple la cota H_d.

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | cubiertas | pendientes |
|---|---|---|---|---|---|
| 1 | E07 | {R04, R05, R06, R07} | 4 | 4 | 4 |
| 2 | E12 | {R01, R03, R08} | 3 | 7 | 1 |
| 3 | E06 | {R02} | 1 | 8 | 0 |

## Variante A1 — cobertura ponderada por costo de auditoría

- Entrada: n = 24 interacciones, r = 8 categorías (d = 4).
- Tiempo: **0.000016 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E01 parcial, E07 parcial, E08 parcial, E09 parcial, E09 completa, E12 completa}** (orden de elección: E08 parcial, E01 parcial, E09 parcial, E07 parcial, E09 completa, E12 completa) · cantidad 6 · costo total 16.
- Cobertura: 8/8 categorías (completa).
- Cota: G ≤ H_d · óptimo (Chvátal, 1979) · H_d = 2.083 · H_r = 2.718.
- Verificación con exacto por DP sobre máscaras de categorías, O(n·2^r) con r = 8: óptimo = 12 ({E08 parcial, E09 completa, E12 completa}); razón voraz/óptimo = 1.333; cumple la cota H_d.

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | costo a | a/nuevas | costo acumulado | cubiertas | pendientes |
|---|---|---|---|---|---|---|---|---|
| 1 | E08 parcial | {R03, R04} | 2 | 1 | 0.500 | 1 | 2 | 6 |
| 2 | E01 parcial | {R01} | 1 | 1 | 1.000 | 2 | 3 | 5 |
| 3 | E09 parcial | {R02} | 1 | 1 | 1.000 | 3 | 4 | 4 |
| 4 | E07 parcial | {R05} | 1 | 2 | 2.000 | 5 | 5 | 3 |
| 5 | E09 completa | {R06, R07} | 2 | 4 | 2.000 | 9 | 7 | 1 |
| 6 | E12 completa | {R08} | 1 | 7 | 7.000 | 16 | 8 | 0 |

## Variante C — flujo como DAG (heurística de la ruta crítica)

- Entrada: n = 12 etapas, m = 17 precedencias, B = 28 (DAG general). T(n, m) = O(n·(n+m)); sin garantía de optimalidad (docs/04).
- Tiempo: **0.000032 s** (mediana de 7 repeticiones).
- Ruta crítica inicial: E01 → E03 → E05 → E09 → E11 (duración 93).
- **Etapas aceleradas: {E03, E05, E11, E12}** · costo 25 / 28 · duración final **56**.

| paso | etapa acelerada | ruta crítica tras acelerarla |
|---|---|---|
| 1 | E11 | 73 |
| 2 | E05 | 69 |
| 3 | E12 | 68 |
| 4 | E03 | 56 |

- Verificación con exacto por enumeración (2^n): duración óptima 50 (✘ la heurística NO es óptima aquí).
