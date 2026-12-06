# Hoja de cambios individuales (simulacro)

Preparación para la etapa individual de la sustentación. Cada cambio se probó en una rama aparte, con las pruebas y el caso del docente; los números de abajo son los medidos, no estimaciones. Los cambios concretos que pida la profesora pueden ser otros: lo que se entrena es el método.

## Método (5 pasos, en este orden)

1. **Repetir la petición con una frase**: "ahora X debe cumplir Y".
2. **Ubicar la función**: voraz y exactos en `core/set_cover.py`, DP en `core/mochila.py`, Variante B en `core/combinado.py`, DAG en `core/dag.py`, formato de entrada en `experimentos/casos.py`, qué se imprime en `experimentos/correr_casos.py`.
3. **Cambio mínimo**, sin reescribir.
4. **Correr** `python -m pytest -q` y el caso: `python -m experimentos.correr_casos casos/entrada_G3_mochila_20_nodos.json`. Para deshacer: `git checkout -- archivo`.
5. **Decir en voz alta tres cosas**: ¿sigue siendo correcto?, ¿cambió T(n)?, ¿sigue valiendo la cota?

## Cambios que son una línea (medidos)

| Cambio | Dónde | Pruebas que fallan | Efecto en el caso del docente | Qué decir |
|---|---|---|---|---|
| A. Desempate del voraz al mayor índice (`>` pasa a `>=`) | `set_cover.py:69` | 2 (las que fijan qué interacciones elige) | mismo tamaño (4), otras interacciones: E17, E18, E19, E20 en vez de E01, E16, E06, E03 | T igual. La cota H_d **se mantiene**: la demostración vale con cualquier desempate. Cambia la solución, no la garantía |
| B. Voraz ponderado que ignora el costo (solo maximiza nuevas) | `set_cover.py:147` | 10, incluida la cota H_d | auditoría voraz de costo **26** (antes 25) | T igual. La cota **deja de estar probada**: la demostración usa que se elige el mínimo de a_j / nuevas |
| C. Criterio inverso (mayor costo por categoría) | `set_cover.py:147` | 48 | auditoría voraz mucho peor | Igual que B, pero la cota se viola en muchas instancias |
| D. Heurística del DAG por mayor d_i (ignora el costo) | `dag.py:181` | 1 (ya no coincide con la Mochila en la cadena) | duración **447** (antes 446) | T = O(n·(n+m)) igual. Sigue siendo factible y sin garantía de óptimo |
| E. Heurística del DAG por menor costo c_i | `dag.py:181` | 1 | duración **450**, costo 71/72 | Igual que D |
| F. En el DP, `<` en lugar de `<=` (no usar el presupuesto exacto) | `mochila.py:78` | 30 (el DP deja de coincidir con la fuerza bruta) | ahorro 54, duración **447** (antes 446) | T igual, pero **ya no es exacto**: se pierde el caso c_i = b |

Lectura: una prueba que "falla" tras un cambio no siempre es un error. Si la prueba fija una solución concreta (como en A), es esperable. Si verifica una propiedad (óptimo, cota H_d, DP = fuerza bruta), el fallo indica que el cambio rompió una garantía.

## Cambios que agregan una funcionalidad (verificados contra fuerza bruta, 25 instancias)

**Tope de K etapas aceleradas** (tercera dimensión en el DP). La tabla pasa a `tabla[i][b][k]` = mejor ahorro con las primeras i etapas, presupuesto b y a lo sumo k aceleradas:

```python
for i in range(1, n + 1):
    ci, di = inst.c[i - 1], inst.d[i - 1]
    for b in range(B + 1):
        for k in range(K + 1):                      # ciclo nuevo: K + 1 valores
            sin_i = tabla[i - 1][b][k]
            if ci <= b and k >= 1:                  # acelerar gasta una "ficha" de las K
                con_i = tabla[i - 1][b - ci][k - 1] + di
                tabla[i][b][k] = max(sin_i, con_i)
            else:
                tabla[i][b][k] = sin_i
# respuesta: tabla[n][B][K]
```

**T pasa de O(n·B) a O(n·B·K)** y el espacio también. Es el cambio donde más se evalúa que sepas decir cómo cambia T.

**Etapas obligatorias** (x_i = 1 fijo): descontar su costo de B, sumar su ahorro y resolver el resto con el DP de siempre. Si el costo de las obligatorias supera B, no hay solución. T sigue siendo O(n·B). Para **prohibir** una etapa basta excluirla de la lista.

```python
costo = sum(inst.c[i] for i in obligatorias)
if costo > inst.B: return None                      # infactible
libres = [i for i in range(inst.n) if i not in obligatorias]
# DP sobre las libres con presupuesto B - costo; ahorro final = ahorro DP + suma de d de las obligatorias
```

**Tope de K interacciones en la cobertura.** Con el voraz, basta comparar su tamaño con K. Pero **el voraz puede no caber aunque exista una solución que cabe**: con U = {1..6}, S₁ = {1,2,4,5}, S₂ = {1,2,3}, S₃ = {4,5,6}, el voraz usa 3 y el óptimo usa 2; con K = 2 el voraz falla y la solución exacta existe. Hay que decirlo: con tope, la garantía H_d ya no asegura factibilidad. El exacto debe limitar el tamaño del subconjunto a K.

## Preguntas de control tras cualquier cambio

- ¿Cambió el número de ciclos anidados? Entonces cambia T(n); cuenta de nuevo.
- ¿Cambió el criterio con el que el voraz elige? Entonces la cota H_d solo se mantiene si la demostración por precios sigue valiendo.
- ¿Cambió la restricción? Revisa si todavía existe solución (factibilidad) y qué devuelve el código cuando no la hay.
- ¿Cambió el formato de entrada? Solo se toca `experimentos/casos.py`; `core/` no se toca.
