# Estado del proyecto y plan hacia la entrega final (G3 · Ruta)

Base: retroalimentación de la primera entrega, enunciado `docs/Proyecto-2026B.pdf` (Subproyecto 3) y estado del repositorio en el commit `25669a2`.

## 1. Retroalimentación de la primera entrega

De 17 criterios revisados, 13 quedaron conformes y 4 tienen observación. Las 4 observaciones tienen **la misma causa**: en el caso del docente presentamos como Parte 2 la auditoría ponderada (Variante A1, 35 variaciones, costo 25) y no la Parte 2 base de mínima cardinalidad.

| # | Observación | Corrección |
|---|---|---|
| O1 | El adaptador elige la versión con costos y 35 variaciones; la ponderada no sustituye el resultado base | Leer también la instancia base y correr el voraz de cardinalidad |
| O2 | La reparación "una variación por etapa" agrega una restricción ajena al Set Cover estándar cuya cota se cita | Reportar Parte 2 y A1 como Set Cover estándar, sin la restricción |
| O3 | El resultado guardado de la Parte 2 es el de costo (25), no el de cardinalidad | Guardar los dos resultados por separado |
| O4 | Falta una traza separada del voraz base para el mismo caso | Sección propia en la traza |

Conforme: definiciones de ambas partes, las dos reducciones, la DP y su reconstrucción, README, dependencias, manual técnico, resultado de la Parte 1 (ahorro 55, duración 446), tiempos, traza de la DP y etapas aceleradas.

**Corregido** (Paso 1): la Parte 2 y la A1 se reportan por separado, cada una con su traza, y se eliminó la restricción.

## 2. Valores del caso docente (verificados en código y pruebas)

Cada etapa es una interacción y cubre `riesgos_cubiertos_auditoria_completa` (campo que antes el lector ignoraba): n = 20, r = 12, d = 4.

| Problema | Instancia | Voraz | Óptimo | Cota |
|---|---|---|---|---|
| Parte 2 base (cardinalidad) | 20 interacciones | **4**: E01, E16, E06, E03 | **4**: E02, E03, E04, E05 | 4 ≤ H_4 · 4 ≈ 8,33 |
| Variante A1 (costo), sin restricción | 35 variaciones | **25**: E01 parcial, E12, E13, E11 completas, E18 parcial | **24**: E07, E17, E18 completas, E19 parcial | 25 ≤ H_4 · 24 = 50 |

- La interpretación base no pierde nada: cada variación parcial está contenida en la completa de su etapa, así que usar las 35 variaciones con costo 1 da el mismo óptimo (4).
- La restricción "una variación por etapa" no hace falta en este caso: el voraz ponderado no repite etapa y el óptimo con y sin la restricción es 24.

## 3. Tabla de estados

Estados: ✅ listo · ⚠️ incompleto o con observación · ⬜ pendiente.

| Requisito (peso) | Estado | Qué falta | Paso |
|---|---|---|---|
| Formalización (10 %) | ✅ | Nada | — |
| Reducciones de NP-dureza (10 %) | ✅ | Solo saber defenderlas | 5 |
| T(n, B) del exacto y pseudo-polinomialidad (10 %) | ✅ | Solo saber defenderlo | 5 |
| Parte 1 sobre el caso docente | ✅ | Nada | — |
| Parte 2 base sobre el caso docente (15 %, aproximado) | ✅ | Nada (O1 a O4 corregidas) | — |
| Variante A1: voraz ponderado, T y cota H(d) | ✅ | Nada | — |
| Variante B: solución exacta y con voraz | ✅ | Nada en el algoritmo | — |
| Variante B: cuánto tiempo se pierde por el exceso (teórico y experimental) | ✅ | Nada | — |
| Variante C: T(n, m), exacto, heurística, comparación y contraejemplo | ✅ | Nada | — |
| Validación experimental (10 %) | ✅ | Opcional: medir `cobertura_exacta_mascaras`, que produce el óptimo del caso docente | 3 |
| Informe técnico final | ✅ | Falta que el equipo lo revise (`entrega/Informe_Final.docx`) | — |
| Citas bibliográficas | ⚠️ | Feige 1998, Dinur–Steurer 2014 y De et al. 1997 verificadas; Lovász 1975 solo con fuentes secundarias | 6 |
| Sustentación de 15 a 20 min sin notas (45 %) | ⬜ | Diapositivas, reparto y ensayos | 5 |
| Entrega final: versión congelada | ⚠️ | Tests, resultados y `.docx` listos y subidos; falta solo la revisión del equipo | 6 |

## 4. Paso a paso

### Paso 1 · Corregir la Parte 2 (✅ hecho)

1. `experimentos/casos.py`: agregar a `Caso` el campo `cobertura_base` (a_j = 1) leído de `riesgos_cubiertos_auditoria_completa`, con validación. En el formato propio con `costos`, la base son los mismos conjuntos con a_j = 1.
2. `experimentos/correr_casos.py`: reportar `parte2` (base, `cobertura_voraz`) y `variante_a1` (ponderado). Óptimo de la base con `cobertura_exacta_mascaras` sin grupos (n = 20 supera el límite de fuerza bruta). La Variante B sigue usando los costos.
3. Quitar la reparación y la restricción por etapa (`_reparar_un_por_grupo`, `grupo_interaccion`); dejar el supuesto escrito en el manual.
4. Escribir la complejidad como en el enunciado: O(n·r·min(n, r)), con factibilidad previa O(n·r).
5. Traza, resumen y tiempos: sección y filas propias para base y A1.
6. Pruebas en `tests/test_formato_docente.py` con los valores de la sección 2.
7. Actualizar informe (§7.5), manual (§5.1b), README y `CLAUDE.md`; regenerar los `.docx`.

**Terminado cuando:** la traza muestra por separado 4 interacciones (base) y costo 25 (A1), pasan los tests y la Variante B sigue dando 443 y 444.

### Paso 2 · Variante B: pérdida de tiempo por el exceso de auditoría (✅ hecho: `docs/04` §3.1 y `docs/05` §2.6)

1. Teoría (`docs/04`): sea f(b) = DP[n][b], no decreciente. Pérdida = f(B − a*) − f(B − a_g) ≥ 0, con a* ≤ a_g ≤ H(d)·a*; por tanto pérdida ≤ f(B − a*) − f(B − H(d)·a*), tomando f al mayor entre 0 y su argumento. Mostrar con un ejemplo que no hay factor constante.
2. Aclarar el caso a* ≤ B < a_g: la exacta tiene solución y la del voraz no cabe.
3. Experimento (`experimentos/correr_razones.py`): al menos 5 tamaños con semilla fija; guardar a*, a_g, H(d), duración exacta, duración con voraz y pérdida.
4. Gráfica en `visualizacion/graficas.py` y análisis en `docs/05`.

**Terminado cuando:** hay CSV, figura, párrafo que compara la pérdida medida con la cota y un test de que 0 ≤ pérdida ≤ cota.

### Paso 3 · (Opcional) Medir el exacto por máscaras

Barrido en n y en r en `experimentos/correr_set_cover.py`, ajuste contra n·2^r y figura.

### Paso 4 · Informe final (✅ hecho: `entrega/Informe_Final.md` y `.docx`)

Orden: formalización, reducciones, exactos y T, aproximados y cotas, variantes A1, B y C, validación experimental, caso docente, limitaciones, referencias. Se escribe en `entrega/` y se genera el `.docx` con `entrega/md_a_docx.py`. Revisarlo en Word.

### Paso 5 · Sustentación (45 %)

Ambos integrantes deben poder exponer todo sin notas:

1. Definir n, r, B, m y qué crece.
2. Reducción Mochila → Aceleración, en los dos sentidos.
3. Reducción Cobertura de Vértices → Auditoría, en los dos sentidos.
4. Deducir O(n·B) desde el código y explicar por qué es pseudo-polinomial.
5. Deducir O(n·r·min(n, r)) y explicar la cota H(d).
6. Base frente a A1 en el caso docente (4 interacciones frente a costo 25).
7. Variante B: por qué a* + DP es óptima, las dos cotas de la pérdida, el ejemplo sin factor constante y por qué el voraz puede no caber en B.
8. Variante C: O(n + m), por qué ya no es mochila y el contraejemplo.
9. Validación: qué se midió, contra qué modelo y por qué la cota de peor caso no es ajustada.

### Paso 6 · Cierre

`python -m pytest`, regenerar resultados y figuras una sola vez, verificar que informe y repositorio coincidan, commit y push.

## 5. Orden

Sigue: Paso 6 (el Paso 3 es opcional). El Paso 5 ya puede empezar y corre en paralelo.
