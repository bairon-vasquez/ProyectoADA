# Proyecto Ruta — Análisis y Diseño de Algoritmos 2026-2

Algoritmos exactos y aproximados para acelerar un flujo de etapas bajo presupuesto (Mochila 0/1), cobertura de auditoría (Set Cover) y sus variantes, con validación experimental de la eficiencia teórica. Contexto y decisiones en [CLAUDE.md](CLAUDE.md); guía de estudio para la sustentación en [GUIA_DEL_PROYECTO.md](GUIA_DEL_PROYECTO.md); bitácora en [HISTORIAL.md](HISTORIAL.md); guía de estudio desde cero (30 páginas) en [entrega/Guia_de_Estudio.md](entrega/Guia_de_Estudio.md).

## Instalación

Requiere Python 3.11+.

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows (en Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
```

## Tests

```bash
pytest
```

## Ejecutar casos (primera entrega)

Cada caso es un JSON (formato y salidas en [entrega/Manual_Tecnico.md](entrega/Manual_Tecnico.md)); por caso se obtienen resultado, tiempo y traza:

```bash
python -m experimentos.correr_casos          # los 8 casos de casos/ (resultado, tiempo y traza de cada uno)
python -m experimentos.generar_casos         # regenera los casos propios (semilla fija; los bytes salen idénticos)
```

**Un comando por caso de control** (salida en `experimentos/resultados/casos/<id>_*`):

| Caso | Comando | Qué ejercita |
|---|---|---|
| `caso_01_etapa0` | `python -m experimentos.correr_casos casos/caso_01_etapa0.json` | Ejemplo de la Etapa 0: Parte 1 (23 → 18) y Parte 2 (óptimo 2) |
| `caso_02_trampa_voraz` | `python -m experimentos.correr_casos casos/caso_02_trampa_voraz.json` | El voraz usa 3 y el óptimo 2 (razón 1,5) |
| `caso_03_mediano` | `python -m experimentos.correr_casos casos/caso_03_mediano.json` | Tamaño mediano, semilla 303, verificado contra fuerza bruta |
| `caso_04_costos_A1` | `python -m experimentos.correr_casos casos/caso_04_costos_A1.json` | Variante A1 (auditoría con costos), semilla 404 |
| `caso_05_grande` | `python -m experimentos.correr_casos casos/caso_05_grande.json` | n = 300, B = 1500: tiempos, sin verificación exacta, semilla 505 |
| `caso_06_variante_c_dag` | `python -m experimentos.correr_casos casos/caso_06_variante_c_dag.json` | **Variante C**: flujo en ramas (12 etapas), heurística 56 frente a exacto 50, semilla 606 |
| `caso_07_variante_b_conjunto` | `python -m experimentos.correr_casos casos/caso_07_variante_b_conjunto.json` | **Variante B**: presupuesto conjunto, exacta 161 frente a voraz 162, semilla 707 |
| `entrada_G3_mochila_20_nodos` | `python -m experimentos.correr_casos casos/entrada_G3_mochila_20_nodos.json` | Caso del docente: Parte 1 (501 → 446), Parte 2 (4), A1 (25 frente a 24), Variante B (443 y 444) y Variante C |

**Con datos nuevos (por ejemplo, los de la profesora).** Copiar los `.json` a una carpeta y correr; la salida va a una carpeta propia y `--zip` la empaqueta lista para enviar (logs, trazas, CSV y resumen):

```bash
python -m experimentos.correr_casos datos_profesora/ --salida resultados_profesora --zip
```

Si un archivo de la carpeta es inválido, se avisa (`AVISO: se omite …`) y se corren los demás. El lector tolera enteros escritos como `18.0`, archivos con BOM y conteos de `parametros` que no coinciden con los datos (avisa y usa los datos reales). Los demás incumplimientos paran con un mensaje que dice qué campo falla. Para tamaños grandes el ejecutor omite solo las verificaciones exactas (límites en `correr_casos.py`) y sigue con los algoritmos aproximados.

El lector acepta el formato propio y el del docente (detectado por la clave `etapas`): ids como E01 o R01, auditoría completa por etapa (Parte 2: menor cantidad) y variaciones con costo (Variante A1, resultado aparte), flujo (ejecuta la Variante C) y presupuesto conjunto (ejecuta la Variante B). Salida en `experimentos/resultados/casos/`: `<id>.json`, `<id>_traza.md`, `<id>_dp.csv`, `<id>_tiempos.csv` y `resumen_casos.csv`. Informe final y manual: carpeta [entrega/](entrega/) (Markdown y Word; se regeneran con `python entrega/md_a_docx.py`, con Word cerrado).

## Experimentos (Fase 5)

Cada `experimentos/correr_*.py` escribe sus CSV en `experimentos/resultados/` (mochila, set_cover, dag, combinado y razones heurística/óptimo):

```bash
python -m experimentos.correr_todo            # todo (~40 s)
python -m experimentos.correr_todo --rapido   # tamaños pequeños, prueba de humo
python -m experimentos.correr_mochila         # uno solo
```

Diseño, columnas y tamaños: [docs/05_validacion_experimental.md](docs/05_validacion_experimental.md).

## Gráficas (Fase 6)

```bash
python -m visualizacion.graficas     # lee los CSV y genera PNG + tablas en figuras/
```

## App de sustentación (Fase 7)

```bash
streamlit run visualizacion/app.py
```

Cinco pestañas: **Mochila** (tabla DP coloreada y reconstrucción), **Set Cover** (voraz paso a paso vs. óptimo, incluida la variante con costos y una familia donde el voraz falla), **DAG** (ruta crítica antes y después de acelerar, heurística paso a paso), **Combinado** (cobertura obligatoria, heurística y exacto) y **Experimentos** (gráficas dibujadas en vivo desde los CSV). La app no mide tiempos. Si faltan los CSV, ejecuta antes `python -m experimentos.correr_todo`.

## Estructura

```
core/            algoritmos puros (instancias, generadores, mochila, set_cover, dag, combinado)
experimentos/    medición de tiempos -> CSV
visualizacion/   gráficas (PNG) y app Streamlit; solo lee CSV
docs/            análisis formal (Markdown + LaTeX)
tests/           pytest
```
