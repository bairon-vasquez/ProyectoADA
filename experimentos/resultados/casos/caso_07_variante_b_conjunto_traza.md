# Traza del caso `caso_07_variante_b_conjunto`

Formato del docente con cadena de 14 etapas, 10 categorías y presupuesto conjunto (semilla 707): corre la Parte 1, la Parte 2, A1 y la Variante B (cobertura exacta y con el voraz).

## Parte 1 — Aceleración de la cadena (Mochila 0/1)

- Entrada: n = 14 etapas, presupuesto B = 31.
- **Etapas aceleradas: {E01, E03, E04, E05, E13}** · costo 30 / 31
- Duración: 279 → **196** (reducción 83).
- Tiempo: **0.000032 s** (mediana de 7 repeticiones; mín 0.000029, máx 0.000038). T(n, B) = O(n·B), pseudo-polinomial; 480 celdas.

- Verificación con fuerza bruta (2^n): reducción óptima 83 ✔ coincide

### Etapas y costos

| etapa | t | c | d | ¿acelerada? | t final |
|---|---|---|---|---|---|
| E01 | 22 | 8 | 18 | sí | 4 |
| E02 | 20 | 5 | 7 | no | 20 |
| E03 | 14 | 4 | 14 | sí | 0 |
| E04 | 23 | 3 | 12 | sí | 11 |
| E05 | 18 | 5 | 13 | sí | 5 |
| E06 | 27 | 7 | 12 | no | 27 |
| E07 | 10 | 12 | 3 | no | 10 |
| E08 | 22 | 9 | 2 | no | 22 |
| E09 | 8 | 7 | 4 | no | 8 |
| E10 | 18 | 7 | 3 | no | 18 |
| E11 | 17 | 9 | 7 | no | 17 |
| E12 | 30 | 3 | 8 | no | 30 |
| E13 | 28 | 10 | 26 | sí | 2 |
| E14 | 22 | 6 | 4 | no | 22 |

### Estados de la DP: DP[i][b] = máxima reducción con las primeras i etapas y presupuesto b

(tabla de 15×32 guardada completa en el JSON, campo `traza.tabla_dp`)

### Reconstrucción (de DP[n][B] hacia atrás)

Se compara no acelerar la etapa i (DP[i−1][b]) con acelerarla (DP[i−1][b−c_i] + d_i, solo si c_i ≤ b) y se queda el mayor:

| etapa i | b | sin acelerar: DP[i−1][b] | acelerando: DP[i−1][b−c_i]+d_i | DP[i][b] | decisión | b siguiente |
|---|---|---|---|---|---|---|
| E14 | 31 | 83 | 77 | 83 | no acelerar | 31 |
| E13 | 31 | 77 | 83 | 83 | acelerar | 21 |
| E12 | 21 | 57 | 54 | 57 | no acelerar | 21 |
| E11 | 21 | 57 | 46 | 57 | no acelerar | 21 |
| E10 | 21 | 57 | 42 | 57 | no acelerar | 21 |
| E09 | 21 | 57 | 43 | 57 | no acelerar | 21 |
| E08 | 21 | 57 | 41 | 57 | no acelerar | 21 |
| E07 | 21 | 57 | 30 | 57 | no acelerar | 21 |
| E06 | 21 | 57 | 51 | 57 | no acelerar | 21 |
| E05 | 21 | 51 | 57 | 57 | acelerar | 16 |
| E04 | 16 | 32 | 44 | 44 | acelerar | 13 |
| E03 | 13 | 25 | 32 | 32 | acelerar | 9 |
| E02 | 9 | 18 | 7 | 18 | no acelerar | 9 |
| E01 | 9 | 0 | 18 | 18 | acelerar | 1 |

## Parte 2 — Cobertura mínima de auditoría (menor cantidad)

- Entrada: n = 14 interacciones, r = 10 categorías (d = 4).
- Tiempo: **0.000014 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E01, E03, E06, E07, E08}** (orden de elección: E01, E03, E06, E07, E08) · cantidad 5.
- Cobertura: 10/10 categorías (completa).
- Cota: G ≤ H_d · óptimo (Johnson 1974; Chvátal 1979) · H_d = 2.083 · H_r = 2.929.
- Verificación con exacto por fuerza bruta: óptimo = 4 ({E06, E08, E09, E14}); razón voraz/óptimo = 1.250; cumple la cota H_d.

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | cubiertas | pendientes |
|---|---|---|---|---|---|
| 1 | E01 | {R01, R05, R06, R09} | 4 | 4 | 6 |
| 2 | E03 | {R04, R07, R10} | 3 | 7 | 3 |
| 3 | E06 | {R08} | 1 | 8 | 2 |
| 4 | E07 | {R02} | 1 | 9 | 1 |
| 5 | E08 | {R03} | 1 | 10 | 0 |

## Variante A1 — cobertura ponderada por costo de auditoría

- Entrada: n = 28 interacciones, r = 10 categorías (d = 4).
- Tiempo: **0.000046 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E03 parcial, E03 completa, E04 parcial, E06 completa, E08 parcial, E09 parcial, E11 parcial, E12 parcial}** (orden de elección: E03 parcial, E04 parcial, E11 parcial, E12 parcial, E03 completa, E09 parcial, E08 parcial, E06 completa) · cantidad 8 · costo total 21.
- Cobertura: 10/10 categorías (completa).
- Cota: G ≤ H_d · óptimo (Chvátal, 1979) · H_d = 2.083 · H_r = 2.929.
- Verificación con exacto por DP sobre máscaras de categorías, O(n·2^r) con r = 10: óptimo = 17 ({E03 parcial, E06 completa, E08 parcial, E09 completa, E11 parcial}); razón voraz/óptimo = 1.235; cumple la cota H_d.

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | costo a | a/nuevas | costo acumulado | cubiertas | pendientes |
|---|---|---|---|---|---|---|---|---|
| 1 | E03 parcial | {R04, R07} | 2 | 1 | 0.500 | 1 | 2 | 8 |
| 2 | E04 parcial | {R01} | 1 | 1 | 1.000 | 2 | 3 | 7 |
| 3 | E11 parcial | {R06} | 1 | 1 | 1.000 | 3 | 4 | 6 |
| 4 | E12 parcial | {R05} | 1 | 1 | 1.000 | 4 | 5 | 5 |
| 5 | E03 completa | {R09, R10} | 2 | 4 | 2.000 | 8 | 7 | 3 |
| 6 | E09 parcial | {R02} | 1 | 2 | 2.000 | 10 | 8 | 2 |
| 7 | E08 parcial | {R03} | 1 | 3 | 3.000 | 13 | 9 | 1 |
| 8 | E06 completa | {R08} | 1 | 8 | 8.000 | 21 | 10 | 0 |

## Variante C — flujo como DAG (heurística de la ruta crítica)

- Entrada: n = 14 etapas, m = 13 precedencias, B = 31 (cadena en serie). T(n, m) = O(n·(n+m)); sin garantía de optimalidad (docs/04).
- Tiempo: **0.000051 s** (mediana de 7 repeticiones).
- Ruta crítica inicial: E01 → E02 → E03 → E04 → E05 → E06 → E07 → E08 → E09 → E10 → E11 → E12 → E13 → E14 (duración 279).
- **Etapas aceleradas: {E02, E03, E04, E05, E12, E13}** · costo 30 / 31 · duración final **199**.

| paso | etapa acelerada | ruta crítica tras acelerarla |
|---|---|---|
| 1 | E04 | 267 |
| 2 | E03 | 253 |
| 3 | E12 | 245 |
| 4 | E05 | 232 |
| 5 | E13 | 206 |
| 6 | E02 | 199 |

- Verificación con Mochila (óptimo en una cadena): duración óptima 196 (✘ la heurística NO es óptima aquí).

## Variante B — presupuesto conjunto (la auditoría cubre todo; el resto acelera)

- Presupuesto conjunto: 76. T = T_cobertura + O(n·B); exacto por máscaras O(N·2^r), voraz O(N·r·min(N, r)).

- **Exacta (a* por máscaras + DP con B − a*)**: auditoría {E03 parcial, E06 completa, E08 parcial, E09 completa, E11 parcial} (costo 17), quedan 59 para acelerar {E01, E02, E03, E04, E05, E06, E09, E12, E13, E14}; costo total 75; duración final **161** (reducción 118).
- **Con la cobertura voraz (a_g + DP con B − a_g)**: auditoría {E03 parcial, E03 completa, E04 parcial, E06 completa, E08 parcial, E09 parcial, E11 parcial, E12 parcial} (costo 21), quedan 55 para acelerar {E01, E02, E03, E04, E05, E06, E11, E12, E13}; costo total 75; duración final **162** (reducción 117).

- Costo de auditoría: voraz 21 vs a* = 17 (razón 1.235). Duración: voraz 162 vs exacta 161 → se pierden **1** unidades de tiempo por el exceso de auditoría.
