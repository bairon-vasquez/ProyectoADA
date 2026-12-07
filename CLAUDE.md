# Proyecto Ruta — ADA 2026-2

Proyecto semestral de Análisis y Diseño de Algoritmos. **La nota NO depende de que el código corra**, sino de demostrar formalmente la eficiencia: definición de n, deducción explícita de T(n), prueba de NP-dureza por reducción, cota de aproximación y validación experimental (tiempo medido vs. T(n) teórico). Se sustenta sin notas: todo debe quedar explicado y ser entendible por el equipo.

## Problemas (formalizados en `docs/Etapa 0 — Formalización del problema.md`)

- **Parte 1 (Mochila 0/1):** n etapas en serie; etapa i dura t_i, acelerarla cuesta c_i y reduce d_i (0 ≤ d_i ≤ t_i). Presupuesto B. Elegir x ∈ {0,1}^n con Σc_i·x_i ≤ B minimizando Σt_i − Σd_i·x_i (≡ maximizar Σd_i·x_i). Exacto: `DP[i][b] = max(DP[i-1][b], DP[i-1][b-c_i] + d_i)`, T(n,B) = O(n·B), pseudo-polinomial.
- **Parte 2 (Set Cover):** n interacciones, r categorías, U = {1..r}, S_j ⊆ U. Mínimo C con ∪S_j = U. Voraz (más categorías nuevas): T(n,r) = O(n·r²); cota H_r ≈ ln r + 1 (Johnson 1974, Chvátal 1979).
- **Variante A1 (ponderada):** costo a_j ≥ 1 por interacción; minimizar Σa_j cubriendo U. Voraz por menor a_j / |nuevas|; cota H_d, d = max|S_j|.
- **Variante B (combinada):** presupuesto conjunto Σc_i·x_i + Σa_j ≤ B. Minimizar (Σt_i − Σd_i·x_i) + λ·Σ(w_k no cubiertas). Con λ grande: cobertura de costo mínimo + Mochila con el presupuesto restante.
- **Variante C (DAG):** G=(V,E), n=|V|, m=|E|, fuente y sumidero ficticios. Duración = ruta más larga con pesos t_i − d_i·x_i (DP en orden topológico, O(n+m)). Minimizar la ruta crítica con Σc_i·x_i ≤ B. Al acelerar, la ruta crítica puede cambiar.

Todos los valores son enteros no negativos. Instancias sintéticas con semilla fija.

## Arquitectura (3 capas)

1. `core/` — algoritmos puros: sin prints, sin gráficas, sin I/O.
2. `experimentos/` — medición (ÚNICO lugar donde se miden tiempos) → CSV en `experimentos/resultados/`.
3. `visualizacion/` — presentación; solo LEE CSV, nunca mide. `graficas.py` (PNG en `figuras/`) y `app.py` (Streamlit).

`docs/` contiene el análisis formal (Markdown + LaTeX). `tests/` usa pytest.

## Convenciones

- Python 3.11+, type hints, docstrings en español.
- En cada algoritmo, comentarios que **cuentan operaciones** (qué línea es O(1), qué ciclo corre cuántas veces); deben coincidir con la deducción de T(n) en `docs/`.
- Algoritmos de `core/` con ciclos explícitos, **sin vectorizar con numpy**, para que el conteo corresponda al código.
- Índices 0-based en código, 1-based en los documentos.
- Tests: cada exacto contra fuerza bruta en instancias pequeñas aleatorias (n ≤ 15); voraz ≤ H_r · óptimo.
- Generadores: cada uno usa su propio `random.Random(semilla)`; Set Cover garantiza factibilidad.

## Decisiones tomadas

- La estructura se creó en la raíz del repo (`ProyectoADA/`), sin carpeta anidada `proyecto-ruta/`.
- Las instancias son dataclasses inmutables (`frozen=True`) con tuplas / frozensets.
- `InstanciaSetCover` sirve para Parte 2 (a_j = 1) y A1 (a_j ≥ 1); lleva también los pesos w_k para la Variante B.
- `InstanciaDAG` guarda solo los nodos reales; fuente/sumidero ficticios los añade el algoritmo. Los algoritmos no deben asumir que los índices ya están en orden topológico.

- CSV de tiempos: columnas `algoritmo, barrido, n, parametro, valor_parametro, repeticion, tiempo_s, valor_solucion, extra`. `extra` guarda el trabajo del modelo fino (rondas × Σ|S_j| en el voraz; evaluaciones × (n+m) en la heurística DAG) para validar sin depender solo de la cota de peor caso.
- Los CSV de razones (`razon_*.csv`) miden calidad (heurística / óptimo), no tiempo.
- `generar_set_cover_adversarial(k)`: familia con óptimo 2 y voraz k (r = 2^(k+1) − 2).
- Fase 6: pendiente medida y factor de crecimiento se comparan con los del PROPIO modelo en el mismo rango (no con el exponente asintótico). Ajuste c·f por mínimos cuadrados; c·f + c0 donde hay término constante (Combinado). Hallazgo: las cotas de peor caso n·r² y n·(n+m) son válidas pero no ajustadas; el modelo fino (`extra`) sí ajusta.
- Gráficas: paleta de referencia validada (slots 1-3, todos los pares), trazos finos, rejilla recesiva, leyenda siempre, PNG en `figuras/`.
- App (Fase 7): `visualizacion/app.py` + `dibujos.py`; tema claro en `.streamlit/config.toml`. Usa `core` solo para mostrar resultados y lee los CSV; no mide. Tope de tamaños en la UI para que el exacto sea instantáneo (Mochila n ≤ 10, Set Cover n ≤ 12, DAG n ≤ 11, Combinado N ≤ 10). `tests/test_app.py` usa `streamlit.testing.v1.AppTest`.

- Primera entrega (guía `docs/Guia_Primera_Entrega_ADAG_2026B_Resumen.docx`, grupo G3 · Ruta, 2 integrantes: la variante 1 por costo no es obligatoria, pero ya está hecha como A1). Exige informe único, repositorio, manual técnico y ejecutar con los casos de la profesora, con resultado, tiempo y traza por caso.
- Casos: JSON en `casos/` (índices base 1; `parte1` y `parte2` opcionales; `costos` activa A1). Lector con validación en `experimentos/casos.py`; ejecutor en `experimentos/correr_casos.py` (salida en `experimentos/resultados/casos/`). El I/O vive en `experimentos/`, nunca en `core/`. Los casos de la profesora aún no se han recibido: si su formato difiere, se adapta solo el lector.
- Enunciado oficial: `docs/Proyecto-2026B.pdf` (Subproyecto 3). Fija: Variante B = cobertura obligatoria (a\* + DP con B − a\*), voraz O(n·r·min(n, r)) con factibilidad previa en O(n·r), De et al. (1997) para la NP-dureza fuerte de la Variante C, sustentación 45 %. Esto resuelve las preguntas abiertas (A1, cobertura obligatoria, Vertex Cover).
- Formato del docente (`casos/entrada_G3_mochila_20_nodos.json`, detectado por la clave `etapas`): la Parte 2 (`Caso.cobertura`, a_j = 1) toma una interacción por etapa con `riesgos_cubiertos_auditoria_completa`; la A1 (`Caso.cobertura_costos`) toma cada variación como interacción independiente, sin restricción por etapa (así vale la cota H_d), y se reporta aparte (`parte2` y `variante_a1`); `importancia` = w_k, `presupuesto_conjunto_...` activa la Variante B, `flujo` se lee como DAG (`Caso.aristas`, `Caso.es_cadena`): en cadena corre la Mochila y la Variante C como contraste; con ramas se omiten la Parte 1 y la B y se resuelve la Variante C. El ejecutor escribe además `<id>_dp.csv` y `<id>_tiempos.csv` (formato `medir.COLUMNAS`). Rama `caso-profesora-g3` integrada (merge): se descartaron su `cargar_caso`/`correr_caso`/`cobertura_exacta_dp` por duplicar `casos.py`/`correr_casos.py`/`cobertura_exacta_mascaras`; de ella se tomaron la Variante C sobre el caso, la tabla DP y los tiempos en CSV, y las dos opciones de la recurrencia en la traza. `cobertura_exacta_mascaras` (O(n·2^r)) da el óptimo cuando n es grande y r chico. Los ids originales se conservan en la salida. La conversión vive solo en `experimentos/casos.py`.
- Entregables en `entrega/`: `Informe_Primera_Entrega.md`, `Manual_Tecnico.md` y sus `.docx` (generados con `entrega/md_a_docx.py`, sin pandoc). Si se cambia un `.md`, regenerar el `.docx`.

- Retroalimentación de la primera entrega: faltaba la Parte 2 base de mínima cardinalidad con traza propia y sobraba la restricción "una variación por etapa". Corregido (paso 1): en el caso docente la Parte 2 da 4 (óptimo 4) y la A1 costo 25 (óptimo 24). Estado y plan hacia la entrega final en `docs/07_estado_y_plan_final.md`.
- Variante B, pérdida por usar el voraz (paso 2, hecho): `perdida_voraz` en `core/combinado.py` sobre la última fila de la DP; cotas P ≤ f(B−a\*) − f(max(0, B−⌊H_d·a\*⌋)) y, sin a\*, P ≤ f(B−⌈a_g/H_d⌉) − f(B−a_g) (docs/04 §3.1); experimento `razon_variante_b.csv` y `figuras/perdida_variante_b.png` (docs/05 §2.6).
- Informe final (paso 4, hecho): `entrega/Informe_Final.md` + `.docx`; `md_a_docx.py` sin argumentos genera ese y el manual (el informe de la primera entrega queda como se entregó). En series exponenciales con término constante el factor se calcula solo donde el tiempo neto es ≥ 20 % del medido (`factores_exponenciales` en `visualizacion/ajuste.py`). Si se vuelven a medir tiempos, actualizar las cifras de `docs/05` y del informe final.

- Robustez ante los datos de la sustentación (preparación final): el lector tolera enteros como 18.0, archivos con BOM y conteos de `parametros` inconsistentes (aviso, mandan los datos reales); en una carpeta, un caso inválido se omite con AVISO y se corren los demás; `correr_casos --zip` empaqueta la salida para enviarla. Siguen siendo errores (con mensaje claro): costo_aceleracion o importancia = 0, d > t, ciclos, aristas repetidas, riesgos inexistentes. Guía de estudio en `entrega/Guia_de_Estudio.md`.

- Entrega final, requisitos de evidencia: casos de control con semilla fija `caso_06_variante_c_dag` (flujo en ramas, semilla 606) y `caso_07_variante_b_conjunto` (presupuesto conjunto, semilla 707), generados por `generar_casos.py` en formato docente; el README trae un comando por caso. El exacto por máscaras ya tiene serie de tiempos (`filas_mascaras` en `correr_set_cover.py`, series en `ajuste.py`: 19 series, 25 ajustes): el barrido en r ajusta (R² 0,9989, factor 1,92 frente a 2,00) y el barrido en n NO (pendiente 1,33 frente a 1,0, cota válida pero no ajustada mientras pocas máscaras son alcanzables). Se midió solo esa serie y se agregó a `set_cover.csv`; las demás no se re-midieron.

- La Variante B obligatoria (la del enunciado) tiene 4 series propias (`filas_obligatoria` en `correr_combinado.py`: voraz en n y B, exacta en N, máscaras en r); total 23 series y 29 ajustes. Se midieron solo esas y se agregaron a `combinado.csv`. El informe final abre con un mapa por pieza y trae la tabla de todos los casos de control (§7.4).

## Preguntas abiertas para el docente (de la Etapa 0)

- Variante ponderada: ¿A1 (costos por interacción) o A2 (pesos por categoría con límite de auditorías)? Se implementa A1.
- Variante combinada: ¿penalización λ o cobertura obligatoria? Se implementan ambas (cobertura obligatoria + heurística para λ general).
- Reducción de la Parte 2: se propone desde Vertex Cover.

## Fases

1 Esqueleto ✔ · 2 Mochila ✔ · 3 Set Cover ✔ · 4 Variantes A1/B/C ✔ · 5 Experimentos ✔ · 6 Gráficas e informe ✔ · 7 App Streamlit ✔. Una fase a la vez; detenerse al final de cada una para revisión.
