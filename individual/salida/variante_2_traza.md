# Traza del caso `variante_2`

## Parte 1 — Aceleración de la cadena (Mochila 0/1)

- Entrada: n = 50 etapas, presupuesto B = 0.
- **Etapas aceleradas: ∅** · costo 0 / 0
- Duración: 1400 → **1400** (reducción 0).
- Tiempo: **0.000012 s** (mediana de 7 repeticiones; mín 0.000011, máx 0.000020). T(n, B) = O(n·B), pseudo-polinomial; 51 celdas.

- Verificación omitida (n = 50 > 20).

### Etapas y costos

| etapa | t | c | d | ¿acelerada? | t final |
|---|---|---|---|---|---|
| E01 | 26 | 8 | 8 | no | 26 |
| E02 | 22 | 15 | 4 | no | 22 |
| E03 | 35 | 7 | 33 | no | 35 |
| E04 | 35 | 8 | 11 | no | 35 |
| E05 | 18 | 12 | 3 | no | 18 |
| E06 | 28 | 6 | 20 | no | 28 |
| E07 | 40 | 10 | 14 | no | 40 |
| E08 | 28 | 17 | 10 | no | 28 |
| E09 | 34 | 15 | 25 | no | 34 |
| E10 | 21 | 18 | 2 | no | 21 |
| E11 | 43 | 5 | 33 | no | 43 |
| E12 | 34 | 13 | 9 | no | 34 |
| E13 | 25 | 16 | 17 | no | 25 |
| E14 | 45 | 7 | 2 | no | 45 |
| E15 | 38 | 4 | 8 | no | 38 |
| E16 | 26 | 4 | 8 | no | 26 |
| E17 | 34 | 5 | 25 | no | 34 |
| E18 | 36 | 15 | 27 | no | 36 |
| E19 | 42 | 4 | 26 | no | 42 |
| E20 | 43 | 11 | 37 | no | 43 |
| E21 | 19 | 7 | 18 | no | 19 |
| E22 | 13 | 18 | 2 | no | 13 |
| E23 | 29 | 15 | 9 | no | 29 |
| E24 | 27 | 16 | 7 | no | 27 |
| E25 | 23 | 6 | 14 | no | 23 |
| E26 | 31 | 5 | 11 | no | 31 |
| E27 | 23 | 13 | 16 | no | 23 |
| E28 | 15 | 17 | 14 | no | 15 |
| E29 | 44 | 12 | 8 | no | 44 |
| E30 | 39 | 11 | 16 | no | 39 |
| E31 | 25 | 12 | 22 | no | 25 |
| E32 | 24 | 14 | 4 | no | 24 |
| E33 | 29 | 4 | 14 | no | 29 |
| E34 | 22 | 10 | 5 | no | 22 |
| E35 | 17 | 8 | 6 | no | 17 |
| E36 | 39 | 4 | 35 | no | 39 |
| E37 | 17 | 16 | 14 | no | 17 |
| E38 | 38 | 6 | 2 | no | 38 |
| E39 | 24 | 13 | 19 | no | 24 |
| E40 | 28 | 14 | 6 | no | 28 |
| E41 | 15 | 17 | 3 | no | 15 |
| E42 | 25 | 8 | 24 | no | 25 |
| E43 | 12 | 5 | 9 | no | 12 |
| E44 | 39 | 3 | 7 | no | 39 |
| E45 | 22 | 16 | 18 | no | 22 |
| E46 | 15 | 14 | 14 | no | 15 |
| E47 | 31 | 17 | 9 | no | 31 |
| E48 | 21 | 14 | 4 | no | 21 |
| E49 | 23 | 9 | 22 | no | 23 |
| E50 | 18 | 6 | 16 | no | 18 |

### Estados de la DP: DP[i][b] = máxima reducción con las primeras i etapas y presupuesto b

| i \ b | 0 |
|---|---|
| 0 | 0 |
| 1 | 0 |
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 0 |
| 14 | 0 |
| 15 | 0 |
| 16 | 0 |
| 17 | 0 |
| 18 | 0 |
| 19 | 0 |
| 20 | 0 |
| 21 | 0 |
| 22 | 0 |
| 23 | 0 |
| 24 | 0 |
| 25 | 0 |
| 26 | 0 |
| 27 | 0 |
| 28 | 0 |
| 29 | 0 |
| 30 | 0 |
| 31 | 0 |
| 32 | 0 |
| 33 | 0 |
| 34 | 0 |
| 35 | 0 |
| 36 | 0 |
| 37 | 0 |
| 38 | 0 |
| 39 | 0 |
| 40 | 0 |
| 41 | 0 |
| 42 | 0 |
| 43 | 0 |
| 44 | 0 |
| 45 | 0 |
| 46 | 0 |
| 47 | 0 |
| 48 | 0 |
| 49 | 0 |
| 50 | 0 |

### Reconstrucción (de DP[n][B] hacia atrás)

Se compara no acelerar la etapa i (DP[i−1][b]) con acelerarla (DP[i−1][b−c_i] + d_i, solo si c_i ≤ b) y se queda el mayor:

| etapa i | b | sin acelerar: DP[i−1][b] | acelerando: DP[i−1][b−c_i]+d_i | DP[i][b] | decisión | b siguiente |
|---|---|---|---|---|---|---|
| E50 | 0 | 0 | — | 0 | no acelerar | 0 |
| E49 | 0 | 0 | — | 0 | no acelerar | 0 |
| E48 | 0 | 0 | — | 0 | no acelerar | 0 |
| E47 | 0 | 0 | — | 0 | no acelerar | 0 |
| E46 | 0 | 0 | — | 0 | no acelerar | 0 |
| E45 | 0 | 0 | — | 0 | no acelerar | 0 |
| E44 | 0 | 0 | — | 0 | no acelerar | 0 |
| E43 | 0 | 0 | — | 0 | no acelerar | 0 |
| E42 | 0 | 0 | — | 0 | no acelerar | 0 |
| E41 | 0 | 0 | — | 0 | no acelerar | 0 |
| E40 | 0 | 0 | — | 0 | no acelerar | 0 |
| E39 | 0 | 0 | — | 0 | no acelerar | 0 |
| E38 | 0 | 0 | — | 0 | no acelerar | 0 |
| E37 | 0 | 0 | — | 0 | no acelerar | 0 |
| E36 | 0 | 0 | — | 0 | no acelerar | 0 |
| E35 | 0 | 0 | — | 0 | no acelerar | 0 |
| E34 | 0 | 0 | — | 0 | no acelerar | 0 |
| E33 | 0 | 0 | — | 0 | no acelerar | 0 |
| E32 | 0 | 0 | — | 0 | no acelerar | 0 |
| E31 | 0 | 0 | — | 0 | no acelerar | 0 |
| E30 | 0 | 0 | — | 0 | no acelerar | 0 |
| E29 | 0 | 0 | — | 0 | no acelerar | 0 |
| E28 | 0 | 0 | — | 0 | no acelerar | 0 |
| E27 | 0 | 0 | — | 0 | no acelerar | 0 |
| E26 | 0 | 0 | — | 0 | no acelerar | 0 |
| E25 | 0 | 0 | — | 0 | no acelerar | 0 |
| E24 | 0 | 0 | — | 0 | no acelerar | 0 |
| E23 | 0 | 0 | — | 0 | no acelerar | 0 |
| E22 | 0 | 0 | — | 0 | no acelerar | 0 |
| E21 | 0 | 0 | — | 0 | no acelerar | 0 |
| E20 | 0 | 0 | — | 0 | no acelerar | 0 |
| E19 | 0 | 0 | — | 0 | no acelerar | 0 |
| E18 | 0 | 0 | — | 0 | no acelerar | 0 |
| E17 | 0 | 0 | — | 0 | no acelerar | 0 |
| E16 | 0 | 0 | — | 0 | no acelerar | 0 |
| E15 | 0 | 0 | — | 0 | no acelerar | 0 |
| E14 | 0 | 0 | — | 0 | no acelerar | 0 |
| E13 | 0 | 0 | — | 0 | no acelerar | 0 |
| E12 | 0 | 0 | — | 0 | no acelerar | 0 |
| E11 | 0 | 0 | — | 0 | no acelerar | 0 |
| E10 | 0 | 0 | — | 0 | no acelerar | 0 |
| E09 | 0 | 0 | — | 0 | no acelerar | 0 |
| E08 | 0 | 0 | — | 0 | no acelerar | 0 |
| E07 | 0 | 0 | — | 0 | no acelerar | 0 |
| E06 | 0 | 0 | — | 0 | no acelerar | 0 |
| E05 | 0 | 0 | — | 0 | no acelerar | 0 |
| E04 | 0 | 0 | — | 0 | no acelerar | 0 |
| E03 | 0 | 0 | — | 0 | no acelerar | 0 |
| E02 | 0 | 0 | — | 0 | no acelerar | 0 |
| E01 | 0 | 0 | — | 0 | no acelerar | 0 |

## Parte 2 — Cobertura mínima de auditoría (menor cantidad)

- Entrada: n = 50 interacciones, r = 40 categorías (d = 9).
- Tiempo: **0.000077 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E03, E04, E05, E10, E30, E41, E42, E44}** (orden de elección: E03, E30, E44, E41, E42, E04, E05, E10) · cantidad 8.
- Cobertura: 40/40 categorías (completa).
- Cota: G ≤ H_d · óptimo (Johnson 1974; Chvátal 1979) · H_d = 2.829 · H_r = 4.279.
- Verificación omitida (n = 50 > 16 y r = 40 > 20).

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | cubiertas | pendientes |
|---|---|---|---|---|---|
| 1 | E03 | {R3, R9, R18, R20, R21, R22, R23, R24, R32} | 9 | 9 | 31 |
| 2 | E30 | {R11, R12, R30, R33, R34, R35, R36, R37, R38} | 9 | 18 | 22 |
| 3 | E44 | {R2, R4, R16, R25, R28, R29, R31} | 7 | 25 | 15 |
| 4 | E41 | {R1, R5, R6, R7, R8} | 5 | 30 | 10 |
| 5 | E42 | {R10, R13, R14, R15, R19} | 5 | 35 | 5 |
| 6 | E04 | {R26, R27} | 2 | 37 | 3 |
| 7 | E05 | {R17, R40} | 2 | 39 | 1 |
| 8 | E10 | {R39} | 1 | 40 | 0 |

## Variante A1 — cobertura ponderada por costo de auditoría

- Entrada: n = 50 interacciones, r = 40 categorías (d = 9).
- Tiempo: **0.000116 s** (mediana de 7 repeticiones). factibilidad O(n·r); T(n, r) = O(n·r·min(n, r)).
- **Interacciones auditadas: {E06 completa, E07 completa, E09 completa, E15 completa, E28 completa, E29 completa, E37 completa, E39 completa, E42 completa, E43 completa, E45 completa}** (orden de elección: E37 completa, E06 completa, E28 completa, E09 completa, E07 completa, E43 completa, E45 completa, E29 completa, E39 completa, E42 completa, E15 completa) · cantidad 11 · costo total 74.
- Cobertura: 40/40 categorías (completa).
- Cota: G ≤ H_d · óptimo (Chvátal, 1979) · H_d = 2.829 · H_r = 4.279.
- Verificación omitida (n = 50 > 16 y r = 40 > 20).

### Elecciones del voraz

| paso | interacción | categorías nuevas | #nuevas | costo a | a/nuevas | costo acumulado | cubiertas | pendientes |
|---|---|---|---|---|---|---|---|---|
| 1 | E37 completa | {R4, R9, R10, R13, R14, R16, R24, R32, R37} | 9 | 5 | 0.556 | 5 | 9 | 31 |
| 2 | E06 completa | {R1, R2, R5, R6, R7, R21, R34} | 7 | 5 | 0.714 | 10 | 16 | 24 |
| 3 | E28 completa | {R8, R17, R18, R19, R22, R28} | 6 | 5 | 0.833 | 15 | 22 | 18 |
| 4 | E09 completa | {R20, R25, R26, R29} | 4 | 5 | 1.250 | 20 | 26 | 14 |
| 5 | E07 completa | {R11, R12, R15, R30} | 4 | 8 | 2.000 | 28 | 30 | 10 |
| 6 | E43 completa | {R3, R23} | 2 | 4 | 2.000 | 32 | 32 | 8 |
| 7 | E45 completa | {R35, R36, R38} | 3 | 10 | 3.333 | 42 | 35 | 5 |
| 8 | E29 completa | {R27, R31} | 2 | 7 | 3.500 | 49 | 37 | 3 |
| 9 | E39 completa | {R39} | 1 | 5 | 5.000 | 54 | 38 | 2 |
| 10 | E42 completa | {R33} | 1 | 7 | 7.000 | 61 | 39 | 1 |
| 11 | E15 completa | {R40} | 1 | 13 | 13.000 | 74 | 40 | 0 |

## Variante C — flujo como DAG (heurística de la ruta crítica)

- Entrada: n = 50 etapas, m = 49 precedencias, B = 0 (cadena en serie). T(n, m) = O(n·(n+m)); sin garantía de optimalidad (docs/04).
- Tiempo: **0.000034 s** (mediana de 7 repeticiones).
- Ruta crítica inicial: E01 → E02 → E03 → E04 → E05 → E06 → E07 → E08 → E09 → E10 → E11 → E12 → E13 → E14 → E15 → E16 → E17 → E18 → E19 → E20 → E21 → E22 → E23 → E24 → E25 → E26 → E27 → E28 → E29 → E30 → E31 → E32 → E33 → E34 → E35 → E36 → E37 → E38 → E39 → E40 → E41 → E42 → E43 → E44 → E45 → E46 → E47 → E48 → E49 → E50 (duración 1400).
- **Etapas aceleradas: ∅** · costo 0 / 0 · duración final **1400**.

- Verificación con Mochila (óptimo en una cadena): duración óptima 1400 (✔ la heurística coincide).

## Variante B — presupuesto conjunto (la auditoría cubre todo; el resto acelera)

- Presupuesto conjunto: 109. T = T_cobertura + O(n·B); exacto por máscaras O(N·2^r), voraz O(N·r·min(N, r)).

- Exacta (a* por máscaras + DP con B − a*): r = 40 > 20.
- **Con la cobertura voraz (a_g + DP con B − a_g)**: auditoría {E06 completa, E07 completa, E09 completa, E15 completa, E28 completa, E29 completa, E37 completa, E39 completa, E42 completa, E43 completa, E45 completa} (costo 74), quedan 35 para acelerar {E03, E06, E11, E17, E19, E33, E36}; costo total 109; duración final **1214** (reducción 186).
- **Regla 1**: auditoría {E06 completa, E08 completa, E09 completa, E15 completa, E22 completa, E29 completa, E37 completa, E39 completa, E42 completa, E43 completa, E45 completa} (costo 70), quedan 39 para acelerar {E03, E06, E11, E17, E19, E36, E42}; costo total 109; duración final **1204** (reducción 196).
- **Regla 2**: auditoría {E06 completa, E07 completa, E09 completa, E15 completa, E28 completa, E29 completa, E37 completa, E39 completa, E42 completa, E43 completa, E45 completa} (costo 74), quedan 35 para acelerar {E03, E06, E11, E17, E19, E33, E36}; costo total 109; duración final **1214** (reducción 186).
- **Regla 3**: auditoría {E06 completa, E07 completa, E09 completa, E15 completa, E28 completa, E29 completa, E37 completa, E39 completa, E42 completa, E43 completa, E45 completa} (costo 74), quedan 35 para acelerar {E03, E06, E11, E17, E19, E21}; costo total 108; duración final **1245** (reducción 155).