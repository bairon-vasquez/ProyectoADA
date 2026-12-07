# Guía de estudio del Proyecto Ruta (G3) — todo desde cero

Análisis y Diseño de Algoritmos 2026-B · Bairon Vasquez y Sergio Velasquez

## 0. Cómo usar esta guía

Esta guía no supone que sepas nada previo. Cada concepto se explica primero con palabras, luego con un ejemplo con números y solo después con la fórmula. Está pensada para que puedas **reconstruir cualquier respuesta por tu cuenta**, que es lo que se necesita para sustentar sin notas y para hacer un cambio en el código que no conoces de antemano.

El orden es este:

1. Capítulo 1: qué es un algoritmo, qué es "n", qué es T(n) y qué significa O(·). Sin esto nada de lo demás se entiende.
2. Capítulo 2: la teoría de la dificultad (P, NP, NP-completo, reducciones). Es la parte "teórica" que más pesa en la nota.
3. Capítulo 3: las cuatro técnicas que usa el proyecto (fuerza bruta, programación dinámica, voraz, aproximación).
4. Capítulo 4: el proyecto completo en una página.
5. Capítulos 5 a 9: cada problema con su ejemplo numérico, su código, su T(n) y su reducción.
6. Capítulo 10: la validación experimental (qué se midió y por qué).
7. Capítulo 11: el código, cómo correrlo y el caso de la profesora.
8. Capítulo 12: preguntas probables de la sustentación y cómo prepararte para el cambio individual.
9. Capítulo 13: glosario, tabla de fórmulas y lista de verificación.
10. Capítulo 14: ejercicios resueltos para practicar (hazlos a mano antes de leer la solución).

**Consejo de estudio.** Después de leer cada capítulo, cierra la guía y explícaselo en voz alta a alguien (o a la pared). Si te trabas, esa es la parte que debes releer. Entender es poder explicar sin mirar.

## 1. Fundamentos: qué estamos midiendo cuando decimos "eficiencia"

### 1.1 Qué es un algoritmo y qué es un problema

Un **problema** es una pregunta general: "dada una lista de etapas con tiempos y costos, ¿cuáles conviene acelerar?". Una **instancia** es un caso concreto del problema, con números reales: "estas 20 etapas, con estos tiempos y este presupuesto". Un **algoritmo** es una receta paso a paso que, para cualquier instancia, produce la respuesta.

Distinguir problema de instancia importa porque la eficiencia se mide sobre el **problema completo**: no nos interesa si el algoritmo es rápido en una instancia, sino cómo se comporta cuando las instancias crecen.

### 1.2 Qué es "n": el tamaño de la entrada

Para comparar algoritmos hay que decir **qué cosa crece** cuando el problema se vuelve más grande. A eso se le llama **tamaño de la entrada**. Es una decisión de modelado: se elige la cantidad que de verdad hace que el algoritmo trabaje más.

En este proyecto, el tamaño no es siempre un solo número:

| Problema | Qué crece | Parámetros del tamaño |
|---|---|---|
| Parte 1 (Mochila) | cuántas etapas hay y qué tan grande es el presupuesto | n = número de etapas, B = presupuesto |
| Parte 2 (Set Cover) | cuántas interacciones y cuántas categorías de riesgo | n = interacciones, r = categorías |
| Variante A1 | igual que la Parte 2 (los costos solo cambian el criterio) | n, r |
| Variante B | etapas, interacciones, categorías y presupuesto | n (etapas), N (interacciones), r, B |
| Variante C (DAG) | cuántas etapas y cuántas dependencias entre ellas | n = número de nodos, m = número de aristas, y B |

Por eso decimos T(n, B), T(n, r), T(n, m): el tiempo es una función de **varios** parámetros, porque todos influyen.

**Ejemplo para entenderlo.** Si tienes 20 etapas, n = 20. Si agregas 20 más, n = 40 y el algoritmo tiene más etapas que revisar. Si dejas n = 20 pero duplicas el presupuesto B, la tabla de programación dinámica tiene el doble de columnas: el tiempo también crece, aunque n no cambió. Por eso B es parte del tamaño.

### 1.3 La operación elemental

Para contar "cuánto trabaja" un algoritmo se define una **operación elemental**: algo que cuesta una unidad de tiempo, sin importar los números involucrados. En el proyecto son: una comparación, una suma, una resta, una asignación o leer una posición de una lista o tabla. Todo lo que **no** es un ciclo se considera O(1), es decir, tiempo constante.

Esto es un modelo: en un computador real cada operación tarda distinto, pero lo que importa es **cuántas veces** se repite según el tamaño de la entrada, no cuántos nanosegundos dura cada una.

### 1.4 T(n): la función de tiempo

**T(n)** (o T(n, B), etc.) es una función que dice **cuántas operaciones elementales** hace el algoritmo en el peor caso para una entrada de tamaño n. "Deducir T(n)" significa contar, línea por línea, cuántas veces se ejecuta cada instrucción y sumar.

Reglas para contar, que son las que usa el código del proyecto en sus comentarios:

1. Una instrucción simple (sumar, comparar, asignar) cuesta O(1).
2. Un ciclo que repite k veces un cuerpo que cuesta C cuesta k · C.
3. Ciclos **anidados** se multiplican: un ciclo de n pasos que contiene uno de B pasos cuesta n · B.
4. Instrucciones **una tras otra** se suman: lo que domina es el término más grande.
5. Un `if` cuesta lo de su condición más el mayor de sus dos caminos (en el peor caso).

**Ejemplo, el ciclo doble de la Mochila.**

```
para i = 1 … n:               # n veces
    para b = 0 … B:           # B+1 veces por cada i
        calcular una celda    # O(1)
```

Número de celdas = n · (B+1). Cada celda cuesta una cantidad constante k de operaciones. Entonces T = k · n · (B+1) y decimos T(n, B) = O(n·B).

### 1.5 Notación asintótica: O, Ω, Θ

La notación asintótica sirve para **ignorar los detalles** (constantes y términos pequeños) y quedarse con la forma del crecimiento.

- **O(f(n))** ("O grande"): cota superior. "El tiempo no crece más rápido que f(n), salvo una constante". Ejemplo: 3n² + 5n + 7 = O(n²).
- **Ω(f(n))**: cota inferior. "Al menos tan lento como f(n)".
- **Θ(f(n))**: cota ajustada. Es O y Ω a la vez: "crece exactamente como f(n)".

Qué se ignora y por qué:

- Las **constantes** (el 3 de 3n²): dependen del computador y del lenguaje.
- Los **términos menores** (el 5n y el 7): cuando n es grande, n² los aplasta.

Ejemplo numérico: con n = 1000, 3n² = 3 000 000 y 5n = 5 000. El segundo término es el 0,17 % del total. Por eso solo importa n².

### 1.6 Peor caso, mejor caso y por qué pedimos "O" y no "Θ" a veces

El **peor caso** es la entrada de tamaño n que más tarda. Es lo que garantiza T(n): "nunca tardará más que esto". En el voraz de Set Cover, por ejemplo, el número de rondas depende de la instancia (puede ser 2 o puede ser min(n, r)); para dar una cota segura usamos el máximo.

Esto explica un hallazgo del proyecto: las cotas de peor caso (n·r², n·(n+m)) son **válidas pero no ajustadas**. Siempre se cumple que el tiempo real ≤ cota, pero en instancias típicas el tiempo real es mucho menor. Lo veremos en el capítulo 10.

### 1.7 Polinomial contra exponencial

Un algoritmo es **polinomial** si T(n) = O(n^k) para algún k fijo (n, n², n³…). Es **exponencial** si T(n) crece como 2^n (o similar). La diferencia no es de grado: es un abismo.

| n | n² | n³ | 2^n |
|---|---|---|---|
| 10 | 100 | 1 000 | 1 024 |
| 20 | 400 | 8 000 | 1 048 576 |
| 30 | 900 | 27 000 | mil millones (≈ 1,07 × 10⁹) |
| 40 | 1 600 | 64 000 | ≈ 1,1 × 10¹² |
| 60 | 3 600 | 216 000 | ≈ 1,2 × 10¹⁸ |

Con n = 60, un algoritmo de 2^n a mil millones de operaciones por segundo tardaría unos 36 años. Uno de n³ tarda una fracción de milisegundo. Por eso "exacto por fuerza bruta" solo sirve para instancias pequeñas, y por eso el proyecto se limita a n ≤ 10–15 en los tests contra fuerza bruta.

**Un truco para estimar**: cada +1 en n **duplica** un algoritmo 2^n. Eso se verifica experimentalmente (el factor por paso ≈ 2).

### 1.8 Pseudo-polinomial: el concepto más fácil de confundir

Un algoritmo es polinomial cuando su tiempo es polinomial en el **tamaño de la representación** de la entrada, es decir, en el número de **bits** necesarios para escribirla. Escribir un número B en binario ocupa unos log₂(B) bits.

El DP de la Mochila tarda O(n·B). Eso es polinomial en el **valor** B, pero B = 2^(log₂ B): en términos del número de bits es **exponencial**. Es decir:

- Pasar de B = 1 000 a B = 2 000 añade **un bit** a la entrada.
- Pero **duplica** el tiempo del algoritmo.

Un algoritmo así se llama **pseudo-polinomial**: parece polinomial pero depende del valor numérico y no del tamaño de la escritura. Cuando B es pequeño (por ejemplo B ≤ n²), sí se comporta como polinomial en la práctica.

Lo que debes poder decir sin dudar: *"O(n·B) es pseudo-polinomial porque B es un valor, no un tamaño; la entrada solo gasta log B bits para escribirlo, así que el tiempo es exponencial en la longitud de la entrada."*

### 1.9 La pendiente log-log (se usa en la validación experimental)

Si el tiempo es t = c · n^k, entonces al tomar logaritmos: log t = log c + k · log n. Es una recta en escala log-log y su **pendiente** es el exponente k. Así, midiendo tiempos para varios n y ajustando una recta a (log n, log t), la pendiente estima el exponente de la complejidad: pendiente ≈ 1 significa lineal, ≈ 2 cuadrático. Lo usamos para comprobar que O(n·B) se ve como una pendiente ≈ 1 en cada variable.

## 2. Teoría de la dificultad: P, NP, reducciones

### 2.1 Problemas de decisión y de optimización

- **Problema de optimización**: pide la mejor solución ("minimizar la duración").
- **Problema de decisión**: pide un sí o un no ("¿existe una solución con duración ≤ K?").

La teoría de NP se define sobre problemas de decisión, pero ambos son equivalentes en dificultad: si sabes resolver la versión de optimización, respondes la de decisión comparando con K; y a la inversa se busca el valor óptimo probando K con búsqueda binaria. Por eso en el proyecto cada problema tiene su **versión de decisión** (la "K" que aparece en las reducciones).

### 2.2 La clase P

**P** es el conjunto de problemas de decisión que un algoritmo puede **resolver** en tiempo polinomial. Ejemplos: ordenar, encontrar la ruta más larga en un DAG (el proyecto lo hace en O(n+m)).

### 2.3 La clase NP

**NP** es el conjunto de problemas de decisión en los que, si alguien te da una **posible solución** (un "certificado"), tú puedes **verificar** en tiempo polinomial que es correcta.

Ejemplo de la Mochila: te dan un subconjunto S de etapas; tú sumas los costos (n números), comparas con B, sumas las reducciones y comparas con el objetivo. Eso toma O(n): verificar es fácil, aunque *encontrar* el subconjunto parezca difícil.

**Atención con el nombre**: NP **no** significa "no polinomial". Significa "polinomial no determinista" y se lee como "verificable en tiempo polinomial". P ⊆ NP (si puedes resolver, puedes verificar).

### 2.4 NP-difícil y NP-completo

- **NP-difícil**: al menos tan difícil como cualquier problema de NP. Si alguien resolviera un problema NP-difícil en tiempo polinomial, se resolverían **todos** los problemas de NP en tiempo polinomial.
- **NP-completo**: NP-difícil **y además** está en NP. Son "los más difíciles dentro de NP".

Para demostrar que un problema Π es NP-completo se hacen **dos cosas**:

1. Probar que Π está en NP (mostrar cómo se verifica un certificado en tiempo polinomial).
2. Probar que Π es NP-difícil mediante una **reducción** desde un problema que ya se sabe NP-completo.

### 2.5 Reducciones: la herramienta central

Una **reducción polinomial** de A a B (se escribe A ≤ₚ B) es una transformación f que convierte cualquier instancia x de A en una instancia f(x) de B, con dos propiedades:

1. f se calcula en tiempo polinomial.
2. x es una instancia "sí" de A **si y solo si** f(x) es una instancia "sí" de B.

La dirección importa y es el error más común:

**Para demostrar que B es difícil, se reduce DESDE un problema difícil conocido (A) HACIA B.** Si B se pudiera resolver rápido, entonces A (que es difícil) también, usando f: contradicción. La lógica es: "B es al menos tan difícil como A".

La demostración tiene siempre dos mitades ("en los dos sentidos"):

- (⇒) Si x es "sí" en A, entonces f(x) es "sí" en B: se toma la solución de A y se traduce a una solución de B.
- (⇐) Si f(x) es "sí" en B, entonces x es "sí" en A: se toma la solución de B y se traduce a una de A.

Si solo muestras una mitad, la prueba está incompleta. En la sustentación te pedirán las dos.

### 2.6 NP-dureza débil y fuerte

Hay dos "sabores" de NP-dureza:

- **Débil**: el problema es difícil, pero existe un algoritmo **pseudo-polinomial**. La dificultad viene de que los **números** son enormes. La Mochila 0/1 es débil: el DP O(n·B) la resuelve en tiempo pseudo-polinomial.
- **Fuerte**: sigue siendo NP-difícil incluso cuando todos los números son pequeños (acotados por un polinomio en n). No existe un algoritmo pseudo-polinomial salvo que P = NP. Set Cover y Vertex Cover son así: no tienen números grandes, la dificultad viene de la **estructura combinatoria**.

Por eso la Parte 1 se puede resolver exacto con un DP "razonable", y la Parte 2 no: hay que recurrir a un aproximado (el voraz).

Esto no contradice nada: "NP-difícil" no dice que sea imposible resolver instancias reales, solo que no hay (que se sepa) un algoritmo polinomial en el peor caso para todas.

### 2.7 Los problemas NP-completos que usa el proyecto como "puntos de partida"

Todos fueron demostrados NP-completos por Karp en 1972 (Karp, *Reducibility among combinatorial problems*):

- **MOCHILA-01 (Knapsack)**: dados pesos, valores, capacidad W y objetivo V, ¿hay un subconjunto con peso total ≤ W y valor total ≥ V?
- **VERTEX-COVER (Cobertura de vértices)**: dado un grafo y un entero k, ¿hay un conjunto de a lo sumo k vértices que "toque" todas las aristas (cada arista tiene al menos un extremo en el conjunto)?
- **SET COVER**: dado un universo y una familia de subconjuntos, ¿hay a lo sumo k subconjuntos cuya unión sea todo el universo?

No tienes que memorizar sus pruebas de NP-completitud: son resultados **citados**. Lo que el proyecto demuestra es que **nuestros** problemas son al menos tan difíciles como estos.

## 3. Las cuatro técnicas que usa el proyecto

### 3.1 Fuerza bruta (enumeración completa)

Probar **todas** las posibilidades y quedarse con la mejor. Siempre es correcta, pero en problemas de subconjuntos hay 2^n posibilidades, así que es exponencial. En el proyecto sirve como **referencia de corrección**: se compara contra ella en instancias pequeñas para comprobar que los otros algoritmos son correctos (n ≤ 15).

Cómo se enumeran los subconjuntos: se usa una **máscara de bits**. Un entero entre 0 y 2^n − 1 se escribe en binario con n bits; el bit i encendido significa "tomar el elemento i". Recorrer `range(1 << n)` recorre todos los subconjuntos exactamente una vez.

### 3.2 Programación dinámica (DP)

Sirve cuando el problema tiene dos propiedades:

1. **Subestructura óptima**: la solución óptima se construye con soluciones óptimas de subproblemas más pequeños.
2. **Subproblemas que se repiten**: el mismo subproblema aparece muchas veces; en vez de resolverlo cada vez, se resuelve **una vez** y se guarda en una tabla.

La idea del DP de la Mochila: decidir "¿acelero la etapa i o no?" dejando como subproblema "¿cuál es el mejor resultado con las primeras i−1 etapas y el presupuesto que me queda?". Esa pregunta se contesta una vez y se reutiliza. Resultado: de 2^n posibilidades a n·B celdas.

### 3.3 Algoritmo voraz (greedy)

Construye la solución por **pasos**, y en cada paso toma la decisión que parece mejor **en ese momento**, sin volver atrás. Es rápido y sencillo, pero no siempre da el óptimo. Para saber qué tan lejos queda hay que **probar una garantía**.

En Set Cover: "elegir siempre el conjunto que cubre más categorías aún no cubiertas".

### 3.4 Algoritmos de aproximación y razón de aproximación

Un algoritmo de **aproximación** es uno polinomial con una **garantía demostrada** de qué tan lejos queda del óptimo. Su **razón de aproximación** ρ cumple, para minimización:

```
costo(algoritmo) ≤ ρ · costo(óptimo)
```

Para el voraz de Set Cover, ρ = H_d (número armónico, se explica en el capítulo 6). Una **heurística**, en cambio, es un algoritmo razonable **sin garantía** demostrada. En el proyecto la heurística del DAG y la de la Variante B para λ general son heurísticas, y por eso hay contraejemplos que muestran que pueden fallar.

### 3.5 Resumen: qué técnica se usa dónde

| Problema | Exacto | Aproximado / heurístico |
|---|---|---|
| Parte 1 (Mochila) | Fuerza bruta O(n·2^n) y DP Θ(n·B) | — (el DP ya es exacto) |
| Parte 2 (Set Cover) | Fuerza bruta O(2^n·n·r); DP sobre máscaras O(n·2^r) | Voraz O(n·r·min(n,r)), garantía H_d |
| A1 (con costos) | Fuerza bruta; DP por máscaras | Voraz ponderado, garantía H_d |
| B (combinada) | Cobertura exacta + DP de Mochila | Cobertura voraz + DP; heurística para λ general |
| C (DAG) | Fuerza bruta O(2^n·(n+m)) | Heurística iterativa O(n·(n+m)) |

## 4. El proyecto en una página

### 4.1 La historia que cuenta el problema

Una empresa tiene un **proceso** formado por etapas. Cada etapa i dura t_i unidades de tiempo. Se puede **acelerar** una etapa pagando un costo c_i; si se acelera, su duración baja en d_i (con 0 ≤ d_i ≤ t_i, así nunca queda un tiempo negativo). Hay un **presupuesto** B. Además, el proceso tiene **interacciones** que deben auditarse para cubrir **categorías de riesgo**. El proyecto estudia cuatro preguntas relacionadas.

Todos los valores son enteros no negativos y las instancias de prueba se generan con una **semilla fija** (para que sean reproducibles).

### 4.2 Las piezas

| Pieza | Pregunta | Tipo de problema | Algoritmo principal | Tiempo |
|---|---|---|---|---|
| **Parte 1** | Elegir qué etapas de una cadena acelerar con presupuesto B para minimizar la duración | Mochila 0/1 | DP exacto | Θ(n·B) |
| **Parte 2** | Elegir el menor número de interacciones que cubra todas las categorías | Set Cover | Voraz (aproximado) | O(n·r·min(n,r)) |
| **Variante A1** | Igual, pero cada interacción tiene un costo a_j | Set Cover ponderado | Voraz ponderado | O(n·r·min(n,r)) |
| **Variante B** | Un solo presupuesto para acelerar y para auditar | Mochila + Set Cover | Cobertura de costo mínimo + DP con lo que sobra | O(2^N·N·r + n·B) exacto |
| **Variante C** | Las etapas ya no están en serie sino en un DAG (hay etapas en paralelo) | Aceleración sobre ruta crítica | Heurística iterativa | O(n·(n+m)) |

### 4.3 Qué se pide demostrar (esto es lo que se califica)

La nota **no depende de que el código corra**, sino de la formalidad:

1. Definir con precisión el tamaño de entrada n.
2. Deducir T(n) explícitamente a partir del código.
3. Probar NP-dureza por reducción (en los dos sentidos).
4. Dar la cota de aproximación del voraz y su demostración.
5. Validar experimentalmente: tiempo medido contra el T(n) teórico.

Y la sustentación vale el 45 %.

### 4.4 Arquitectura del repositorio en tres capas

- `core/`: algoritmos puros. Sin prints, sin gráficas, sin leer archivos. Usan ciclos explícitos (sin vectorizar con numpy) para que el conteo de operaciones corresponda al código.
- `experimentos/`: es el **único lugar donde se miden tiempos**. Escribe CSV en `experimentos/resultados/`. Aquí también vive la lectura de los casos JSON y el ejecutor de casos.
- `visualizacion/`: solo lee los CSV; nunca mide. Genera las figuras y la app Streamlit.

`docs/` tiene el análisis formal y `entrega/` los informes. `tests/` usa pytest (429 pruebas).

## 5. Parte 1 — La Mochila 0/1 (aceleración de una cadena)

### 5.1 El problema

n etapas **en serie** (una tras otra). La duración total es la suma de las duraciones. Se elige un vector x ∈ {0,1}^n: x_i = 1 significa "acelerar la etapa i". La restricción es el presupuesto y el objetivo es la duración:

```
restricción:   Σ c_i · x_i  ≤  B
objetivo:      minimizar  Σ t_i − Σ d_i · x_i
```

Como Σ t_i es una constante (no depende de x), minimizar la duración equivale a **maximizar** Σ d_i · x_i: el ahorro total. Eso es exactamente la **Mochila 0/1** (elegir objetos con peso c_i y valor d_i sin pasarse de la capacidad B). El "0/1" es porque cada etapa se acelera entera o no se acelera.

### 5.2 Un ejemplo completo, paso a paso

Tres etapas con t = (5, 6, 8), costos c = (2, 3, 4), reducciones d = (3, 4, 5) y B = 5. Duración sin acelerar: 5 + 6 + 8 = 19.

**Definición de la tabla.** DP[i][b] = el mayor ahorro que se puede lograr usando solo las primeras i etapas con presupuesto b. Fila 0: no hay etapas, ahorro 0.

**La recurrencia.** Para decidir la etapa i con presupuesto b hay dos opciones:

- No acelerarla: queda DP[i−1][b].
- Acelerarla (solo si c_i ≤ b): se gasta c_i, así que queda b − c_i para las i−1 anteriores, y se suma d_i: DP[i−1][b − c_i] + d_i.

```
DP[i][b] = DP[i-1][b]                                si c_i > b
DP[i][b] = max( DP[i-1][b] , DP[i-1][b-c_i] + d_i )  si c_i ≤ b
DP[0][b] = 0
```

**Llenado.** Columnas b = 0 … 5.

| i \ b | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (c=2, d=3) | 0 | 0 | 3 | 3 | 3 | 3 |
| 2 (c=3, d=4) | 0 | 0 | 3 | 4 | 4 | 7 |
| 3 (c=4, d=5) | 0 | 0 | 3 | 4 | 5 | 7 |

Cómo se calcularon algunas celdas:

- DP[1][2]: c_1 = 2 ≤ 2, así que max(DP[0][2], DP[0][0] + 3) = max(0, 3) = 3.
- DP[2][5]: c_2 = 3 ≤ 5, así que max(DP[1][5], DP[1][2] + 4) = max(3, 3 + 4) = 7.
- DP[3][4]: c_3 = 4 ≤ 4, así que max(DP[2][4], DP[2][0] + 5) = max(4, 5) = 5.
- DP[3][5]: max(DP[2][5], DP[2][1] + 5) = max(7, 0 + 5) = 7.

La respuesta es DP[3][5] = 7. La duración mínima es 19 − 7 = **12**.

**Reconstrucción** (qué etapas se aceleraron). Se recorre de abajo hacia arriba, desde (i = n, b = B):

- i = 3: DP[3][5] = 7 y DP[2][5] = 7. Son iguales: la etapa 3 **no** hizo falta.
- i = 2: DP[2][5] = 7 y DP[1][5] = 3. Distintos: la etapa 2 **sí** se aceleró. El presupuesto baja a 5 − 3 = 2.
- i = 1: DP[1][2] = 3 y DP[0][2] = 0. Distintos: la etapa 1 sí. Presupuesto 2 − 2 = 0.

Se aceleran las etapas 1 y 2: costo 5 ≤ 5, ahorro 3 + 4 = 7. ✔

### 5.3 El código y el conteo de operaciones

El archivo es `core/mochila.py`. La función `construir_tabla_dp` es el corazón:

```python
tabla = [[0] * (B + 1) for _ in range(n + 1)]     # (n+1)(B+1) asignaciones
for i in range(1, n + 1):                           # n iteraciones
    ci = inst.c[i - 1]; di = inst.d[i - 1]          # O(1)
    for b in range(B + 1):                          # B+1 iteraciones
        sin_i = tabla[i - 1][b]                     # O(1)
        if ci <= b:                                 # O(1)
            con_i = tabla[i - 1][b - ci] + di       # O(1)
            tabla[i][b] = max(con_i, sin_i)         # O(1)
        else:
            tabla[i][b] = sin_i                     # O(1)
```

Cuenta:

- Crear la tabla: (n+1)(B+1) celdas, O(n·B).
- Ciclos anidados: n · (B+1) celdas; cada una cuesta una constante k (a lo sumo unas 6 operaciones: leer, comparar, leer, sumar, comparar, escribir).
- Reconstrucción: recorre i = n … 1 una sola vez, O(n).

```
T(n, B) = (n+1)(B+1) + 2n + k·n·(B+1) + k'·n  =  Θ(n·B)
```

Espacio: O(n·B) por la tabla completa (hace falta completa para reconstruir).

### 5.4 La fuerza bruta de referencia

`mochila_fuerza_bruta` recorre las 2^n máscaras; por cada una recorre n bits para sumar costo y reducción. T(n) = Θ(n·2^n). Es la que se usa en los tests para verificar que el DP da el mismo valor en instancias pequeñas.

### 5.5 Por qué es pseudo-polinomial (resumen)

El tiempo O(n·B) depende del **valor** de B. La entrada solo ocupa log B bits para B. Duplicar B añade un bit y duplica el tiempo. Por tanto es exponencial en el tamaño de la entrada y polinomial en su valor: **pseudo-polinomial**. Es coherente con que la Mochila sea NP-difícil débil.

### 5.6 La reducción (NP-dureza) en los dos sentidos

Problemas de decisión:

- **MOCHILA-01**: ¿existe S con Σ_{S} w_i ≤ W y Σ_{S} v_i ≥ V?
- **ACELERACIÓN-CADENA**: ¿existe S con Σ_{S} c_i ≤ B y la duración Σ t_i − Σ_{S} d_i ≤ K?

**Pertenencia a NP.** Dado S se suman n números y se comparan: O(n).

**MOCHILA-01 ≤ₚ ACELERACIÓN-CADENA.** Dada la instancia (w, v, W, V), se construye: t_i = v_i, c_i = w_i, d_i = v_i, B = W, K = Σ v_i − V. (Se cumple 0 ≤ d_i ≤ t_i porque d_i = t_i.) Se calcula en O(n).

- (⇒) Si S cumple Σ w ≤ W y Σ v ≥ V, el mismo S cumple Σ c = Σ w ≤ B y la duración = Σ v − Σ_S v ≤ Σ v − V = K.
- (⇐) Si S cumple Σ c ≤ B y duración ≤ K, entonces Σ_S w = Σ_S c ≤ W y Σ_S v = Σ_S d = Σ t − duración ≥ Σ v − K = V.

**Conclusión.** La reducción también funciona en sentido contrario (se mapea w_i = c_i, v_i = d_i), así que ambos problemas son **equivalentes**. Como la Mochila es NP-completa (Karp, 1972), ACELERACIÓN-CADENA es **NP-completa** (débil).

## 6. Parte 2 — Set Cover y el algoritmo voraz

### 6.1 El problema

Hay n **interacciones** y r **categorías de riesgo**. El universo es U = {1, …, r}. Cada interacción j **cubre** un subconjunto S_j ⊆ U. Hay que elegir el **menor** número de interacciones cuya unión sea todo U. Se garantiza que la instancia es **factible**: la unión de todos los S_j es U (si no, no existiría solución).

### 6.2 Ejemplo y por qué el voraz no siempre acierta

U = {1,…,6}; S₁ = {1,2,4,5}, S₂ = {1,2,3}, S₃ = {4,5,6}.

**Voraz** ("tomar la interacción que cubre más categorías aún no cubiertas"):

- Ronda 1: S₁ cubre 4 nuevas (1,2,4,5), S₂ cubre 3, S₃ cubre 3. Gana S₁.
- Ronda 2: faltan {3, 6}. S₂ cubre 1 nueva (la 3), S₃ cubre 1 nueva (la 6). Empate; el desempate es el menor índice: S₂.
- Ronda 3: falta {6}: S₃.
- Resultado: 3 interacciones.

**Óptimo:** S₂ ∪ S₃ = {1,2,3,4,5,6}: solo **2**. El voraz usa 3.

La razón voraz / óptimo = 3/2 = 1,5. La garantía teórica H_6 ≈ 2,45 dice que nunca pasará de ahí. Este ejemplo está en `tests/test_set_cover.py`.

### 6.3 El código del voraz y su conteo (T(n, r) = O(n·r·min(n,r)))

`cobertura_voraz` en `core/set_cover.py`:

```
paso 0: verificar factibilidad (unión de los S_j = U)        O(n·r)
cubierta ← [falso] · r ; n_cubiertas ← 0                      O(r)
mientras n_cubiertas < r:                                     ≤ min(n, r) rondas
    para j = 1 … n:                                           n iteraciones
        nuevas ← cuántas categorías de S_j no están cubiertas O(r)
        quedarse con el j de mayor 'nuevas'                   O(1)
    marcar como cubiertas las categorías del j elegido        O(r)
```

- Contar las nuevas de un S_j: a lo sumo r iteraciones, O(r).
- Una ronda: n conjuntos × O(r) = O(n·r).
- Número de rondas: cada ronda cubre **al menos una** categoría nueva (el paso 0 garantiza que siempre hay alguna) y un conjunto ya elegido no aporta nuevas, así que no se repite. Por lo tanto hay a lo sumo **min(n, r)** rondas.

```
T(n, r) ≤ O(n·r) + min(n, r) · O(n·r) = O(n·r·min(n, r)) ⊆ O(n·r²)
```

Por qué el "paso 0" es importante: sin él, si la instancia no fuera factible el voraz no terminaría de cubrir nunca. El enunciado oficial de la profesora lo pide: factibilidad previa en O(n·r).

### 6.4 El exacto por fuerza bruta (T = O(2^n · n · r))

`cobertura_exacta` prueba los subconjuntos por tamaño creciente k = 0, 1, 2, … El primero que cubre U tiene el tamaño óptimo k\*. Hay C(n, k) subconjuntos de tamaño k y verificar uno cuesta O(k·r). En el peor caso se acerca a 2^n subconjuntos: exponencial.

### 6.5 El exacto por máscaras de categorías (T = O(n·2^r))

Cuando n es grande pero r es pequeño (como en el caso de la profesora: n = 20, r = 12), 2^n es inviable pero 2^r = 4 096 no. Se guarda `dp[M]` = el menor costo de una selección cuya unión es exactamente la máscara M (un entero de r bits que dice qué categorías están cubiertas).

Para cada interacción j y cada máscara M se relaja: `dp[M | S_j] = min(dp[M | S_j], dp[M] + a_j)`. Son n · 2^r operaciones de O(1). Este algoritmo es exponencial en **r** (no en n). No contradice la NP-dureza: sigue siendo exponencial, solo que en otro parámetro. Es el que da los óptimos de verificación en el caso docente.

### 6.6 La cota de aproximación H_d (la demostración, explicada despacio)

**Números armónicos.** H_k = 1 + 1/2 + 1/3 + … + 1/k. Valores: H₁ = 1, H₂ = 1,5, H₃ ≈ 1,83, H₄ ≈ 2,08, H₁₂ ≈ 3,10. Crecen como el logaritmo natural: H_k ≤ ln k + 1.

**Enunciado.** Sea d = max_j |S_j| el tamaño del mayor conjunto, OPT el tamaño de una cobertura óptima y G el del voraz. Entonces

```
G ≤ H_d · OPT ≤ H_r · OPT ≤ (ln r + 1) · OPT
```

**Demostración por "precios"** (se puede explicar en un minuto):

1. **Cada categoría paga un precio.** Cuando el voraz elige un conjunto que cubre por primera vez q categorías, a cada una le asigna el precio 1/q. Una elección cuesta 1 en total (q categorías × 1/q). Por lo tanto **G = suma de los precios de todas las categorías**.
2. **Cada categoría está en algún conjunto óptimo.** Sean O₁, …, O_OPT los conjuntos de una cobertura óptima. Como los O_i cubren todo U, la suma de todos los precios es a lo sumo la suma, sobre cada O_i, de los precios de las categorías que contiene.
3. **Cuánto pagan las categorías de un solo O_i.** Sea O uno de ellos con |O| = s categorías. Ordénalas por el momento en que el voraz las cubre: e₁, e₂, …, e_s. Cuando el voraz cubre e_j, todavía están sin cubrir **al menos** e_j, …, e_s, que son s − j + 1 categorías de O. El voraz podía haber elegido O y cubrir ≥ s − j + 1 nuevas; como escoge el que más cubre, la q de ese paso es ≥ s − j + 1. Entonces precio(e_j) = 1/q ≤ 1/(s − j + 1).
4. **Suma.** Las categorías de O pagan a lo sumo 1/s + 1/(s−1) + … + 1/1 = H_s ≤ H_d.
5. **Conclusión.** G ≤ OPT · H_d. ∎

**Cuándo es ajustada.** La razón puede acercarse a H_d en instancias construidas a propósito (en el proyecto, `generar_set_cover_adversarial(k)` produce una familia con óptimo 2 y voraz k). Y Feige (1998) y Dinur–Steurer (2014) probaron que **ningún algoritmo polinomial** puede lograr (1 − ε)·ln r salvo P = NP (Feige, bajo supuestos algo más fuertes): el voraz es esencialmente lo mejor que se puede hacer.

### 6.7 La reducción desde Vertex Cover (NP-dureza), en los dos sentidos

**Problemas de decisión.**

- **VERTEX-COVER**: dado un grafo G = (V, E) y un entero k, ¿hay un conjunto V′ de a lo sumo k vértices tal que **toda** arista tenga al menos un extremo en V′?
- **COBERTURA-AUDITORÍA**: dado U, la familia {S_j} y k, ¿hay a lo sumo k conjuntos cuya unión sea U?

**Está en NP:** dado C se verifica |C| ≤ k y se calcula la unión en O(n·r).

**VERTEX-COVER ≤ₚ COBERTURA-AUDITORÍA.** Dada (G, k), se construye:

- Universo U = E (cada **arista** es una "categoría de riesgo"; r = m).
- Una interacción por **vértice**: S_v = las aristas incidentes a v (n = |V|).
- El mismo k.

Se calcula recorriendo las aristas una vez: O(|V| + |E|). La instancia es factible porque cada arista está en los conjuntos de sus dos extremos.

- (⇒) Si V′ cubre las aristas con |V′| ≤ k, se toman las interacciones de esos vértices: toda arista tiene un extremo en V′, así que cae en el S_v de ese vértice. La unión es U con a lo sumo k conjuntos.
- (⇐) Si C cubre U con |C| ≤ k, tomo los vértices correspondientes. Cada arista está en algún S_v elegido, es decir, v es uno de sus extremos y está en V′.

**Ejemplo.** Aristas e₁ = {a,b}, e₂ = {b,c}, e₃ = {c,d}. Entonces S_a = {e₁}, S_b = {e₁,e₂}, S_c = {e₂,e₃}, S_d = {e₃}. El mínimo es {S_b, S_c} (k = 2), que corresponde a la cobertura de vértices {b, c}.

**Conclusión.** COBERTURA-AUDITORÍA es NP-completa. Y aquí la dureza es **fuerte**: no hay números grandes que explotar, y por eso no existe un DP pseudo-polinomial (salvo P = NP). Hay que aproximar.

## 7. Variante A1 — Set Cover con costos

### 7.1 El problema

Cada interacción j tiene un costo a_j ≥ 1. Se busca cubrir U **minimizando el costo total** Σ a_j (no el número de conjuntos). La Parte 2 es el caso particular a_j = 1 para todo j.

### 7.2 El voraz ponderado

En cada ronda se elige el conjunto con **menor costo por categoría nueva**: el mínimo de a_j / (nuevas de S_j). Para no dividir (y evitar decimales) se comparan **productos cruzados enteros**: a_j / q_j < a_m / q_m ⇔ a_j · q_m < a_m · q_j. Es O(1), así que el conteo es idéntico al de la Parte 2:

```
T(n, r) = O(n·r·min(n, r)) ⊆ O(n·r²)
```

### 7.3 La garantía (Chvátal, 1979)

El mismo argumento de precios, pero ahora la categoría nueva paga a_j / q. Se obtiene

```
costo(voraz) ≤ H_d · costo(óptimo)
```

con d = max |S_j|. La única diferencia con la demostración de la Parte 2 es que, en el paso 3, elegir O habría costado a_O / (s − j + 1) por categoría, y el voraz elige el mínimo.

### 7.4 Ejemplo donde se nota el costo

U = {1, 2}, S₁ = {1} con a = 1, S₂ = {1, 2} con a = 3. Razones: S₁ cuesta 1/1 = 1, S₂ cuesta 3/2 = 1,5. El voraz toma S₁ (costo 1) y luego S₂ para la categoría 2 (costo 3): total **4**. El óptimo es S₂ sola: costo **3**. Cumple 4 ≤ H_2 · 3 = 4,5.

### 7.5 NP-dureza de A1

Se reduce COBERTURA-AUDITORÍA a A1 poniendo a_j = 1 y K = k: Σ a_j = |C|, así que (⇒) y (⇐) son inmediatas. Calcular la transformación cuesta O(n). Por lo tanto A1 es NP-completa (la Parte 2 es un caso particular).

### 7.6 Parte 2 base y A1 en el caso de la profesora (importante)

La profesora observó, en la primera entrega, que había que reportar **por separado** la Parte 2 base (mínima cardinalidad) y la A1 (costos). En su caso:

| Problema | Instancia | Voraz | Óptimo | Cota |
|---|---|---|---|---|
| Parte 2 base | 20 interacciones | 4 | 4 | 4 ≤ H₄ · 4 ≈ 8,33 |
| A1 con costos | 35 variaciones | costo 25 | costo 24 | 25 ≤ H₄ · 24 = 50 |

Aquí n = 20, r = 12, d = 4 (H₄ ≈ 2,083, H₁₂ ≈ 3,103). El voraz de la base es óptimo (razón 1,000); el de A1 queda a razón 25/24 ≈ 1,042 del óptimo, muy por debajo de la cota teórica. Eso ilustra que la cota es de **peor caso**.

## 8. Variante B — presupuesto conjunto (acelerar y auditar a la vez)

### 8.1 El problema

Ahora **un solo presupuesto B** paga las dos cosas: acelerar etapas (costo c_i) y auditar interacciones (costo a_j). Se elige un par (x, C): qué etapas acelerar y qué interacciones auditar, con

```
Σ c_i · x_i  +  Σ_{j ∈ C} a_j  ≤  B
```

Además, cada categoría k tiene un peso w_k (su "importancia") y las categorías **sin cubrir** se penalizan con un factor λ. El objetivo es

```
minimizar   ( Σ t_i − Σ d_i · x_i )  +  λ · Σ_{k sin cubrir} w_k
              duración de la cadena        penalización por riesgo
```

### 8.2 Idea clave: cobertura obligatoria

El enunciado oficial fija el caso de **cobertura obligatoria** (equivale a λ muy grande): primero se cubre **todo** U gastando lo mínimo posible, y con **lo que sobra del presupuesto** se aceleran etapas. Se resuelve en tres pasos:

1. Calcular la cobertura de costo mínimo C\* y su costo a\* (es el problema A1).
2. El presupuesto que queda es B − a\*. Si a\* > B no hay solución.
3. Con ese presupuesto, resolver la Mochila de la Parte 1 (DP).

```
T = T_cobertura + O(n·B)
   exacta (a* por fuerza bruta):   O(2^N · N · r) + O(n·B)
   exacta (a* por máscaras):       O(N · 2^r)     + O(n·B)
   con el voraz ponderado:         O(N · r²)      + O(n·B)
```

(N = número de interacciones; n = etapas).

### 8.3 Por qué esta estrategia es óptima (demostración)

Sea f(b) la máxima reducción de tiempo que se logra acelerando con presupuesto b. Dos hechos:

1. **f es no decreciente**: si una solución cabe en b, también cabe en b + 1. Entonces más presupuesto nunca perjudica.
2. **Cualquier solución que cubra todo gasta al menos a\*** en la cobertura (porque a\* es el mínimo posible). Por tanto, le quedan **a lo sumo B − a\*** para acelerar y logra a lo sumo f(B − a\*).

La estrategia propuesta usa exactamente a\* en la cobertura y logra f(B − a\*), el máximo posible. Por lo tanto es óptima. ∎

(Con λ > Σ t_i, cubrir todo siempre conviene más que dejar una categoría sin cubrir, siempre que quepa en B. Por eso "λ grande" implica "cobertura obligatoria".)

### 8.4 ¿Qué pasa si se usa el voraz en la cobertura?

Si la cobertura se hace con el **voraz ponderado**, se paga a_g (el costo del voraz) en lugar de a\*, con a\* ≤ a_g ≤ H_d · a\*. Queda menos presupuesto para acelerar y se **pierde tiempo**:

```
pérdida P = f(B − a*) − f(B − a_g)  ≥ 0
```

(es ≥ 0 porque a_g ≥ a\* y f es no decreciente). Se demuestran dos cotas, usando la fila final de la tabla DP (que da f para todos los presupuestos a la vez):

- **Cota 1 (con a\*)**: P ≤ f(B − a\*) − f( max(0, B − ⌊H_d · a\*⌋) ).
- **Cota 2 (sin a\*)**: P ≤ f(B − ⌈a_g / H_d⌉) − f(B − a_g). Se calcula sin resolver la cobertura exacta (que es NP-difícil): basta el voraz y dos lecturas de la última fila.

**No hay un factor constante.** Ejemplo: r = 2, S₁ = {1} con a = 1, S₂ = {1, 2} con a = 3, y una sola etapa con t = M + 1, c = 1, d = M, y B = 4.

- El voraz elige S₁ (razón 1 < 1,5) y luego S₂: a_g = 4. El óptimo es S₂ sola: a\* = 3.
- Con el óptimo sobra 1 de presupuesto: se acelera y la duración es 1. Con el voraz no sobra nada: la duración es M + 1.
- La razón de duraciones es M + 1, tan grande como se quiera, aunque el exceso de auditoría es **una sola unidad**.

**El voraz puede no caber.** Con B = 3 en el mismo ejemplo: a\* = 3 ≤ B < a_g = 4. La solución exacta existe y la del voraz **no cabe en el presupuesto**. El enunciado de la profesora dice que el voraz da una solución factible; eso solo es cierto si su costo es ≤ B. Esto se avisa en el informe (§5.4).

### 8.5 Heurística para λ general

Cuando λ no es lo bastante grande para forzar la cobertura, conviene dejar algunas categorías sin cubrir si cubrirlas cuesta más presupuesto que lo que ahorra. El algoritmo `combinado_heuristica`:

1. Construye **una vez** la tabla DP de la cadena con presupuesto B. Su última fila da f(b) para todo b.
2. Hace crecer la cobertura con el voraz "mayor peso nuevo / costo" (w nuevo / a_j) mientras quepa.
3. Tras cada elección se evalúa el objetivo en O(1): Σ t − f(B − costo_cobertura) + λ · (peso sin cubrir).
4. Se queda con el mejor prefijo (incluido el vacío) y reconstruye la Mochila.

Su tiempo: O(n·B + N·r·min(N, r)). **Nunca es peor que "no auditar nada"**, porque ese caso (el prefijo vacío) es candidato. Pero no es óptima: hay un contraejemplo verificado (docs/04 §3) donde da 21 y el óptimo es 17.

### 8.6 NP-dureza de la Variante B

B contiene a la Mochila (si N = 0) y a Set Cover (si n = 0, con w_k = 1, B = k, λ = 1, K = 0). Cada una es una reducción por caso particular: B es NP-completa. Y aunque la cobertura obligatoria la "separa" en un Set Cover más una Mochila, la suma de dos problemas difíciles sigue siendo difícil.

### 8.7 Resultados en el caso de la profesora

Presupuesto conjunto B = 100:

| Estrategia | Auditoría | Costo auditoría | Aceleradas | Duración |
|---|---|---|---|---|
| Exacta (a\* por máscaras + DP) | E07, E17, E18 completas y E19 parcial | 24 | E03, E04, E06, E08, E12, E16 | **443** |
| Con el voraz (a_g + DP) | E01 parcial, E11, E12, E13 completas, E18 parcial | 25 | E02, E03, E04, E06, E08, E10 | **444** |

Se pierde **1** unidad de tiempo por el exceso de 1 unidad de auditoría (razón 25/24 ≈ 1,042).

## 9. Variante C — el flujo es un DAG

### 9.1 Qué cambia

Antes las etapas estaban **en serie**, así que la duración era la suma. Ahora hay etapas que se hacen **en paralelo**, modeladas con un **grafo dirigido acíclico (DAG)**: los nodos son etapas y una arista (u, v) significa "v no puede empezar hasta que termine u". La duración de todo el proyecto es la de la **ruta más larga** del grafo, llamada **ruta crítica**. Se agregan una **fuente** y un **sumidero** ficticios (duración 0) que conectan con todos.

Tamaño: n = |V| nodos, m = |E| aristas y B.

Qué es un **DAG**: dirigido (las aristas tienen sentido), acíclico (no hay ciclos). Esto último permite ordenar los nodos de forma que toda arista vaya de un nodo anterior a uno posterior: un **orden topológico**.

### 9.2 Calcular la ruta crítica: DP en orden topológico, O(n + m)

Con duraciones τ_i = t_i − d_i · x_i, sea fin[v] la duración de la ruta más larga que **termina** en v:

```
fin[v] = τ_v + max_{(u,v) ∈ E} fin[u]        (o τ_v si v no tiene predecesores)
```

Se procesan los nodos en orden topológico: cuando se procesa u, todos sus predecesores ya están calculados, así que fin[u] es definitivo. La duración total es el máximo de fin[v].

**Ejemplo.** Etapas A, B, C, D con t_A = 2, t_B = 5, t_C = 4, t_D = 3 y aristas A→B, A→C, B→D, C→D. (Los números son de ejemplo, con la misma forma que el de la Etapa 0.)

- fin[A] = 2.
- fin[B] = 2 + 5 = 7; fin[C] = 2 + 4 = 6.
- fin[D] = max(7, 6) + 3 = 10. Ruta crítica A → B → D, duración 10.

**Conteo.** Calcular τ: n. Recorrer los nodos en orden y, para cada uno, sus aristas salientes: en total n + m (cada arista se mira una sola vez). Total: **O(n + m)**. La clave del argumento es que la suma de los grados de salida de todos los nodos es m, **no n·m**.

### 9.3 El orden topológico (algoritmo de Kahn), O(n + m)

1. Contar el grado de entrada de cada nodo (cuántas aristas llegan): recorre m aristas.
2. Poner en una cola los nodos de grado 0.
3. Sacar un nodo u de la cola y "quitarlo": para cada sucesor v, restar 1 a su grado de entrada; si llega a 0, entra a la cola.
4. Si al final no se sacaron los n nodos, hay un ciclo (y el código lanza un error).

Cada nodo sale una vez (n) y cada arista se mira una vez (m): O(n + m). Al ejecutar la heurística o el exacto, el orden se calcula **una sola vez** y se reutiliza.

### 9.4 Por qué acelerar una etapa no basta: la ruta crítica cambia

En el ejemplo anterior, con d_B = 3 y d_C = 2. Si aceleras solo B: τ_B baja a 2, la ruta A→B→D pasa a durar 7, pero A→C→D sigue en 9. La duración nueva es **9**, no 7: la ganancia real es 1, no 3. Para llegar a 7 hay que acelerar **B y C**.

Esto muestra que **ya no es una Mochila**: en una cadena el ahorro de acelerar un conjunto de etapas es la **suma** de sus d_i (aditivo). Con rutas paralelas el ahorro **depende de qué conjunto** acelero (no es aditivo), porque acelerar una etapa que no está en la ruta crítica no sirve de nada. Por eso hay que **recalcular** la ruta crítica tras cada decisión.

### 9.5 Algoritmos

**Exacto (fuerza bruta).** Para cada una de las 2^n máscaras: calcular el costo O(n) y, si cabe en B, la ruta crítica O(n + m). El orden topológico se calcula una sola vez.

```
T(n, m) = O(2^n · (n + m))
```

**Heurística iterativa.** Mientras se pueda:

1. Calcular la ruta crítica actual: O(n + m).
2. Entre las etapas de esa ruta, aún no aceleradas, con d_i > 0 y c_i ≤ presupuesto restante, elegir la de mayor razón d_i / c_i (por productos cruzados): O(n).
3. Acelerarla y recalcular.

Cada iteración acelera una etapa distinta, así que hay a lo sumo n iteraciones de O(n + m):

```
T(n, m) = O(n · (n + m))
```

**Garantías demostrables** de la heurística: es **factible** (solo acelera si cabe), **termina** (≤ n iteraciones) y **nunca empeora** la duración. **No es óptima y no tiene factor constante**: en una cadena es el voraz por razón d/c de la Mochila.

**Contraejemplo mínimo** (verificado por ejecución): cadena 1→2→3 con t = (4, 3, 6), c = (3, 2, 4), d = (0, 2, 3), B = 4. Razones d/c: etapa 2 = 1,0 y etapa 3 = 0,75. La heurística acelera la etapa 2 (costo 2) y la 3 ya no cabe: duración 13 − 2 = **11**. El óptimo acelera solo la 3 (costo 4): duración 13 − 3 = **10**.

### 9.6 NP-dureza de la Variante C

**En NP:** dado x se verifica el costo en O(n) y la ruta más larga en O(n + m).

**Reducción ACELERACIÓN-CADENA ≤ₚ DAG-DEC.** Dada una cadena de n etapas, se construye el DAG con aristas (i, i+1), un único camino, y los mismos t, c, d, B, K. Como la única ruta pasa por todas las etapas, L(x) = Σ (t_i − d_i x_i) = duración de la cadena. Entonces (⇒) y (⇐) son idénticas a las de la cadena. Por tanto DAG-DEC es NP-completo (al menos tan difícil como la Mochila).

**Una precisión para defender:** esta reducción prueba NP-dureza (en sentido débil, por venir de la Mochila). La NP-dureza **fuerte** de la Variante C la fija el enunciado con la referencia De et al. (1997) sobre compromisos tiempo-costo en redes de proyecto; en el informe está **citada**, no demostrada por nosotros.

## 10. Validación experimental: tiempo medido contra T(n) teórico

### 10.1 Qué se pide y por qué

No basta con deducir T(n): hay que comprobar con mediciones que el tiempo real **se comporta como el modelo**. Si dicen que el DP es O(n·B), al duplicar n el tiempo debe duplicarse; si dicen que la fuerza bruta es 2^n, cada +1 en n debe duplicar el tiempo.

### 10.2 El protocolo de medición

- **Solo `experimentos/` mide tiempos.** `core/` no tiene relojes y `visualizacion/` solo lee los CSV.
- **Barridos**: se varía **un** parámetro a la vez (p. ej. n con B fijo, o B con n fijo) para ver su efecto aislado.
- **Repeticiones y mediana**: cada punto se mide varias veces y se toma la **mediana**, que resiste a picos de ruido del sistema.
- **Semilla fija**: cada generador usa su propio `random.Random(semilla)`, así que los resultados se pueden repetir.
- **Formato del CSV**: `algoritmo, barrido, n, parametro, valor_parametro, repeticion, tiempo_s, valor_solucion, extra`. La columna `extra` guarda el **trabajo del modelo fino** (p. ej. rondas × Σ|S_j| en el voraz) para validar sin depender solo de la cota de peor caso.

### 10.3 Cómo se compara medido contra teórico

Se hace un **ajuste por mínimos cuadrados** t ≈ c · f(x), donde f es el modelo teórico (n·B, n·2^n, n+m…) y c una constante a estimar (cuánto tarda cada "operación" en ese computador). Para algunos casos con un término constante, c · f + c₀. Se reportan tres cosas:

1. **R²** (coeficiente de determinación): qué fracción de la variación de los tiempos explica el modelo. Un R² cercano a 1 significa que el modelo ajusta muy bien.
2. **Cociente medido / (c · f)**: si el modelo es bueno, queda cerca de 1 en todo el rango.
3. **Pendiente log-log** (explicada en §1.9) y **factor de crecimiento por paso** (para exponenciales): se comparan con los del **propio modelo en el mismo rango**, no con el exponente asintótico. Eso es lo justo: en un rango acotado, la pendiente del modelo no es exactamente el exponente.

### 10.4 Resultados clave (los números que debes recordar)

| Qué se midió | Resultado |
|---|---|
| Mochila DP, variando n | pendiente ≈ 1,05 (modelo 1,00), R² ≈ 0,9999 |
| Mochila DP, variando B | pendiente ≈ 1,04 (modelo 1,00), R² ≈ 0,9997 |
| Exactos exponenciales (Mochila, Set Cover, DAG, Variante B) | cada +1 en n multiplica el tiempo por ≈ 2,03–2,20 (el modelo da 2,09–2,20) |
| Ruta crítica en el DAG | t ≈ 374 ns · n + 155 ns · m, R² ≈ 0,993 |
| Voraz de Set Cover, variando r | pendiente medida 1,24, no 2; con el modelo fino R² = 0,9996 |
| Variante B (heurística) | pendiente ≈ 1,05 y R² ≈ 0,9998 |

### 10.5 El hallazgo importante: la cota de peor caso no es ajustada

La cota del voraz n·r² es **válida** pero **no ajustada**. Para r = 50 hasta 1 600 (un factor 32), el modelo n·r² predice que el tiempo se multiplica por 1 024, pero el tiempo real se multiplica por ≈ 72 (pendiente 1,24). Eso **no contradice** la teoría: la cota es un máximo; las instancias reales no son las peores.

¿Por qué? El voraz hace tantas rondas como conjuntos elige (k), no min(n, r), y cada conjunto tiene tamaño medio menor que r. Si se mide el trabajo **real** (rondas × Σ|S_j|, guardado en `extra`) el modelo fino ajusta con R² = 0,9996 y el cociente queda entre 0,99 y 1,34. Lo mismo pasa con la heurística del DAG (cota n·(n+m) contra el modelo fino (pasos+2)·(n+m)).

**Qué decir en la sustentación:** "La cota de peor caso es una garantía; el modelo fino, que cuenta el trabajo realmente hecho, reproduce las mediciones. Ambos son consistentes".

### 10.6 Calidad de las soluciones (razón heurística / óptimo)

Los CSV `razon_*.csv` **no miden tiempo** sino calidad: heurística dividida por óptimo, en instancias pequeñas donde se puede calcular el óptimo. Se comprueba que la razón del voraz es siempre ≤ H_d, y en la práctica es mucho menor. También hay un experimento para la pérdida de la Variante B (`razon_variante_b.csv`) que compara la pérdida medida con las dos cotas.

### 10.7 Limitaciones que debes conocer (para no ser sorprendido)

- Entre dos corridas completas cambian las **constantes** (p. ej. el costo por nodo de la ruta crítica varió cerca de un 25 %), pero las pendientes y los factores se mantienen.
- El exacto por máscaras (`cobertura_exacta_mascaras`) sí tiene serie de tiempos, pero su barrido en n da pendiente 1,33 y no 1,0: O(n·2^r) es cota de peor caso y solo se relajan las máscaras ya alcanzables. En el barrido en r, en cambio, el factor es 1,92 por categoría más (modelo 2,00).
- Los tiempos absolutos dependen del computador y de que no haya otros procesos corriendo.
- En series exponenciales con término constante, el factor de crecimiento se calcula solo donde el tiempo neto (restando la constante) es ≥ 20 % del medido, para que la constante no distorsione.

## 11. El código: dónde está cada cosa y cómo correrlo

### 11.1 Mapa de archivos

| Archivo | Qué contiene | Cuándo lo tocarías |
|---|---|---|
| `core/instancias.py` | Las instancias como dataclasses inmutables: `InstanciaMochila`, `InstanciaSetCover`, `InstanciaDAG`, `InstanciaCombinada`. Validan sus datos al crearse. | Si cambia qué datos tiene un problema |
| `core/mochila.py` | Fuerza bruta, tabla DP (`construir_tabla_dp`), reconstrucción y `mochila_dp` | Cambios en la Parte 1 |
| `core/set_cover.py` | Voraz, exacto, voraz ponderado (A1), exacto ponderado, exacto por máscaras, números armónicos | Cambios en la Parte 2 / A1 |
| `core/combinado.py` | Variante B: cobertura obligatoria, heurística λ, exacto de referencia, pérdida del voraz | Cambios en la Variante B |
| `core/dag.py` | Orden topológico (Kahn), ruta crítica, exacto y heurística de la Variante C | Cambios en la Variante C |
| `core/generadores.py` | Generan instancias sintéticas con semilla; incluye `generar_set_cover_adversarial(k)` | Para crear datos de prueba |
| `experimentos/casos.py` | Lector de los JSON de casos, con validación y conversión (índices base 1 a base 0) | Si cambia el **formato de entrada** |
| `experimentos/correr_casos.py` | Ejecutor: corre las variantes sobre un caso y escribe resultado, traza y tiempos | Si cambia **qué se muestra** o se ejecuta |
| `experimentos/correr_*.py` y `medir.py` | Experimentos de tiempo y de calidad, escriben CSV | Solo para re-medir |
| `visualizacion/` | Figuras y app Streamlit; solo leen CSV | Casi nunca para la sustentación |
| `tests/` | 429 pruebas (pytest) | Después de cualquier cambio |

### 11.2 Reglas de estilo del código (porque se evalúan)

- Python 3.11+, con anotaciones de tipo y docstrings en español.
- **Ciclos explícitos, sin numpy**, para que lo que cuentan los comentarios coincida con el código.
- En cada algoritmo, comentarios `# O(...)` que cuentan operaciones. Deben coincidir con la deducción de T(n) en los documentos.
- Índices base 0 en el código y base 1 en los documentos y en los JSON (E01 es el índice 0).
- Las instancias son `frozen=True` (inmutables): un algoritmo no puede modificar sus datos de entrada.

### 11.3 Comandos

```bash
pip install -r requirements.txt                # instalar dependencias
python -m pytest -q                             # 429 pruebas (≈ 1 minuto)
python -m experimentos.correr_casos             # todos los casos de casos/
python -m experimentos.correr_casos casos/entrada_G3_mochila_20_nodos.json   # uno solo
python -m experimentos.correr_todo              # re-medir tiempos (≈ 40 s)
python -m visualizacion.graficas                # regenerar las figuras
streamlit run visualizacion/app.py              # app interactiva
```

La salida de los casos queda en `experimentos/resultados/casos/`:

- `<id>.json`: el resultado en formato máquina.
- `<id>_traza.md`: la **traza** legible (qué eligió cada algoritmo, paso a paso). Es el "historial de ejecución" que pide la profesora.
- `<id>_dp.csv`: la tabla DP.
- `<id>_tiempos.csv`: los tiempos medidos.
- `resumen_casos.csv`: una fila por caso.

### 11.4 El caso de la profesora (`entrada_G3_mochila_20_nodos.json`)

20 etapas E01…E20 en cadena, 12 categorías de riesgo, presupuesto 72 para la Parte 1 y presupuesto conjunto 100 para la Variante B. El lector lo reconoce por la clave `etapas`. Resultados verificados:

| Qué | Resultado |
|---|---|
| Parte 1 (Mochila) | duración 501 → **446** (ahorro 55); etapas aceleradas E02, E03, E04, E06, E08, E12 (costo 72/72); coincide con la fuerza bruta |
| Parte 2 base (cardinalidad) | voraz **4** (E01, E16, E06, E03); óptimo **4** (E02, E03, E04, E05) |
| Variante A1 (costos) | voraz **25**; óptimo **24** (razón 1,042) |
| Variante B | exacta **443**, con el voraz **444** (se pierde 1) |
| Variante C | el flujo es una cadena: se resuelve con la Mochila y la Variante C como contraste (ruta crítica = la cadena completa) |

Lo importante para la sustentación grupal: la profesora enviará **sus** datos. Ejecutas `python -m experimentos.correr_casos <su_archivo.json>` y envías la traza y los CSV. Si su formato difiere del que ya conocemos, se adapta **solo** `experimentos/casos.py` (el lector); `core/` no cambia.

### 11.5 Cómo está organizada la traza (para saber qué mostrar)

Cada sección de la traza tiene: el resultado, el **tamaño de entrada** (n, r, B…), la **complejidad** del algoritmo, los **pasos** (en el voraz, qué conjunto se eligió y qué categorías nuevas cubrió; en el DP, las dos opciones de la recurrencia), y la **verificación** contra un exacto. Si te piden "muéstrame cómo eligió el voraz", la respuesta está en la traza.

## 12. Preparar la sustentación

### 12.1 El formato anunciado

- **Entrega**: antes de las 8 a. m. del día de la sustentación: solución de las 3 variantes, código documentado, historial de ejecución y README.
- **Etapa grupal**: se ejecuta el código con datos de la profesora, se envían los logs y resultados.
- **Etapa individual**: cada integrante debe hacer **un cambio específico** en su solución. El cambio se revela en la sustentación.

### 12.2 Estrategia para el cambio individual

No sabes cuál será, pero los cambios típicos caen en pocas categorías. Entrenar el **método** es mejor que adivinar:

1. **Entender la petición con una frase.** "Me piden que X ahora cumpla la restricción Y". Si no queda claro, pregunta.
2. **Ubicar la función exacta** (usa la tabla del §11.1).
3. **Hacer el cambio mínimo** que cumple la petición. No reescribir.
4. **Correr un caso y `pytest`.** Los tests te dicen qué se rompió; si fallan por el cambio esperado (porque la respuesta cambió), puedes explicarlo.
5. **Decir en voz alta tres cosas**: ¿sigue siendo correcto?, ¿cambió T(n)?, ¿se mantiene la cota (H_d)?

Cambios posibles (**son suposiciones mías**, no información de la profesora) y cómo abordarlos:

| Cambio posible | Dónde | Qué implica |
|---|---|---|
| Cambiar el desempate del voraz (p. ej. mayor índice o menor costo) | `cobertura_voraz`, la comparación `nuevas > mejor_nuevas` | T igual. La cota H_d se mantiene: la demostración vale con **cualquier** desempate |
| Cambiar el criterio del voraz (p. ej. maximizar nuevas / costo, o ignorar costos) | `cobertura_voraz_ponderada`, la línea con `inst.a[j] * mejor_nuevas < …` | T igual. La cota **ya no está probada** si el criterio es otro; hay que decirlo |
| Limitar el número de interacciones a K como máximo | voraz: cortar el `while` al llegar a K; exacto: limitar el tamaño del subconjunto | Puede quedar sin cubrir todo: ahora hay que reportar infactibilidad |
| Obligar a acelerar ciertas etapas (o prohibir otras) | Antes del DP: restar su costo a B y su d al ahorro; o excluirlas | T igual, O(n·B); se descuenta del presupuesto |
| Limitar a K el número de etapas aceleradas | `construir_tabla_dp`: agregar una **tercera dimensión** (cuántas llevo) | T pasa de O(n·B) a O(n·B·K): hay que decirlo |
| Cada etapa se puede acelerar varias veces (mochila acotada) | DP con un ciclo extra por etapa | T crece por el máximo de repeticiones |
| Cambiar la regla de la heurística del DAG (p. ej. mayor d_i, o menor c_i) | `dag_heuristica`, la comparación `inst.d[i] * inst.c[mejor] > …` | T igual: sigue siendo O(n·(n+m)); sigue sin garantía |
| Que el DAG tenga varias fuentes o ponderar las aristas | `preparar_dag` y `ruta_critica` | Cuidado con el recálculo de la ruta; T sigue O(n+m) |
| Cambiar cómo se lee la entrada (otro nombre de campo, otra base de índices) | `experimentos/casos.py` | No toca `core/` |
| Cambiar qué se imprime en la traza | `experimentos/correr_casos.py` | No toca `core/` |

**Práctica sugerida (30–45 minutos):** para cada fila de esa tabla, haz el cambio en una rama de práctica, corre `python -m pytest -q`, anota qué falló y por qué, y revierte con `git checkout .`. Así llegas sabiendo qué es normal que falle.

### 12.3 Preguntas probables y respuestas modelo

**1. ¿Qué es n en tu problema?**
Depende del problema: en la Mochila, n = etapas y B = presupuesto; en Set Cover, n = interacciones y r = categorías; en el DAG, n = nodos y m = aristas. Es lo que crece y determina cuánto trabaja el algoritmo.

**2. ¿Cómo dedujiste T(n, B) = O(n·B)?**
Del código: la tabla tiene (n+1) × (B+1) celdas; cada una se calcula en un número constante de operaciones (leer, comparar, sumar, escribir). Reconstruir cuesta O(n). El término dominante es n·B.

**3. ¿Por qué es pseudo-polinomial?**
Porque el tiempo es lineal en el valor numérico de B, pero la entrada solo necesita log B bits para escribirlo: el tiempo es exponencial en el tamaño de la entrada. Duplicar B añade un bit y duplica el tiempo.

**4. Si es pseudo-polinomial, ¿no contradice que la Mochila sea NP-difícil?**
No: la Mochila es NP-difícil en sentido **débil**. Eso significa justamente que existe un algoritmo pseudo-polinomial. Solo sería una contradicción si fuera polinomial en el tamaño de la entrada.

**5. Demuestra que ACELERACIÓN es NP-difícil.**
Por reducción desde Mochila: t_i = d_i = v_i, c_i = w_i, B = W, K = Σ v_i − V. En ambos sentidos: un S factible para la Mochila lo es para la aceleración con la duración ≤ K y viceversa. Además está en NP porque verificar es O(n).

**6. ¿Por qué reducimos DESDE un problema difícil conocido?**
Porque si nuestro problema se resolviera rápido, usando la transformación se resolvería rápido el problema difícil. Eso es una contradicción (salvo P = NP): nuestro problema es al menos tan difícil.

**7. Demuestra que la Parte 2 es NP-difícil.**
Desde Vertex Cover: las aristas son las categorías (U = E), cada vértice es una interacción con las aristas incidentes, mismo k. Un cubrimiento de vértices de tamaño ≤ k es exactamente una cobertura de U con ≤ k interacciones, y al revés.

**8. ¿Cuál es la complejidad del voraz y por qué?**
O(n·r·min(n, r)) ⊆ O(n·r²): contar las categorías nuevas de un conjunto cuesta O(r); una ronda mira n conjuntos, O(n·r); hay a lo sumo min(n, r) rondas, porque cada una cubre una categoría nueva y no repite conjuntos; más O(n·r) de factibilidad previa.

**9. ¿Qué garantiza el voraz?**
Que su resultado es ≤ H_d veces el óptimo, con d el tamaño del mayor conjunto, y H_d ≤ ln d + 1. Se demuestra con el argumento de precios: cada categoría nueva paga 1/q; para cada conjunto óptimo con s elementos, los precios suman a lo sumo H_s.

**10. ¿Se puede hacer mejor que el voraz?**
En tiempo polinomial, esencialmente no: Feige (1998) y Dinur–Steurer (2014) muestran que no existe un algoritmo polinomial con razón (1 − ε)·ln r, salvo P = NP.

**11. ¿Cuál es la diferencia entre la Parte 2 y A1?**
La Parte 2 minimiza el **número** de interacciones (todas cuestan 1). A1 minimiza el **costo total** con costos a_j ≥ 1. El voraz ponderado elige el menor a_j / nuevas, y la cota también es H_d. En la entrega anterior las mezclamos; ahora se reportan por separado (4 contra costo 25).

**12. ¿Por qué en la Variante B la cobertura exacta + DP es óptima?**
Porque f(b), la máxima reducción con presupuesto b, no decrece con b; cualquier solución que cubra todo gasta al menos a\*, así que le queda a lo sumo B − a\* y logra a lo sumo f(B − a\*), que es lo que consigue esta estrategia.

**13. ¿Y si se cubre con el voraz?**
Se pierde P = f(B − a\*) − f(B − a_g) ≥ 0, con las cotas del §8.4. No hay factor constante (ejemplo con una etapa y una unidad de exceso), y el voraz puede ni siquiera caber en B.

**14. ¿Por qué la Variante C ya no es una Mochila?**
Porque la duración es la ruta más larga, no la suma. Acelerar una etapa que no está en la ruta crítica no ayuda, y al acelerar la crítica la ruta crítica puede cambiar. El ahorro no es aditivo, así que hay que recalcularlo.

**15. ¿Cuánto cuesta calcular la ruta crítica?**
O(n + m): un orden topológico (Kahn) y una pasada en ese orden relajando cada arista una sola vez.

**16. ¿La heurística del DAG es óptima?**
No. Es factible, termina y nunca empeora, pero hay un contraejemplo en una cadena: t = (4, 3, 6), c = (3, 2, 4), d = (0, 2, 3), B = 4; da 11 y el óptimo es 10.

**17. ¿Cómo validaron que T(n) es correcto?**
Midiendo tiempos en barridos controlados, tomando la mediana, ajustando t ≈ c·f(x) por mínimos cuadrados y comparando R², cociente y pendiente con las del propio modelo. Por ejemplo, en la Mochila las pendientes son ≈ 1,05 y ≈ 1,04 con R² ≥ 0,9997.

**18. ¿Por qué el voraz crece más lento que n·r²?**
Porque n·r² es una cota de peor caso: hay menos rondas que min(n, r) y los conjuntos son más chicos que r. El modelo fino (rondas × Σ|S_j|) ajusta con R² = 0,9996.

**19. ¿Qué haces si la profesora te pasa datos en otro formato?**
Se adapta únicamente el lector (`experimentos/casos.py`). `core/` no cambia porque los algoritmos reciben instancias ya validadas.

**20. ¿Qué limitaciones tiene el proyecto?**
La NP-dureza fuerte de la Variante C está citada (De et al., 1997) y no demostrada por nosotros; el barrido en n del exacto por máscaras no ajusta bien a n·2^r; las constantes cambian entre corridas; el enunciado dice que el voraz de la Variante B da una solución factible, pero solo si su costo cabe en B.

### 12.4 Errores comunes que debes evitar

- Decir que "NP significa no polinomial". Significa verificable en tiempo polinomial.
- Reducir en el sentido equivocado (desde nuestro problema hacia el difícil). Se reduce **desde** el difícil.
- Probar solo una mitad de la reducción.
- Decir que O(n·B) es polinomial sin matizar.
- Confundir la cota de peor caso con el tiempo medido.
- Olvidar la factibilidad previa del voraz (paso 0) y que es parte de T.
- Decir que la heurística del DAG o la de la Variante B "es óptima".
- Afirmar que la NP-dureza fuerte de la Variante C la demostramos nosotros.

## 13. Glosario y fórmulas

### 13.1 Glosario

| Término | Significado |
|---|---|
| Instancia | Un caso concreto de un problema, con datos reales |
| Tamaño de la entrada | Cantidad que crece cuando el problema crece (n, r, B, m…) |
| Operación elemental | Operación que cuesta una unidad: comparar, sumar, asignar, leer |
| T(n) | Número de operaciones elementales en función del tamaño |
| O, Ω, Θ | Cota superior, inferior y ajustada del crecimiento |
| Peor caso | La entrada del tamaño dado que más tarda |
| Polinomial | T(n) = O(n^k) con k fijo |
| Exponencial | T(n) crece como 2^n o similar |
| Pseudo-polinomial | Polinomial en el valor de los números, no en su longitud |
| Problema de decisión | Pregunta de sí o no |
| P | Decidible en tiempo polinomial |
| NP | Una solución se puede verificar en tiempo polinomial |
| NP-difícil | Al menos tan difícil como todo NP |
| NP-completo | NP-difícil y en NP |
| Reducción A ≤ₚ B | Transformación polinomial que convierte instancias de A en de B preservando el sí/no |
| Dureza débil / fuerte | Con / sin algoritmo pseudo-polinomial |
| Fuerza bruta | Probar todas las posibilidades |
| Máscara de bits | Entero cuyos bits indican qué elementos se toman |
| Programación dinámica | Guardar soluciones de subproblemas en una tabla |
| Subestructura óptima | El óptimo se arma con óptimos de subproblemas |
| Voraz (greedy) | Decisión localmente mejor en cada paso, sin retroceder |
| Heurística | Algoritmo razonable sin garantía probada |
| Razón de aproximación | Cuántas veces el óptimo, como máximo, puede costar la solución |
| H_k | Número armónico: 1 + 1/2 + … + 1/k ≤ ln k + 1 |
| Set Cover | Cubrir un universo con la menor cantidad de conjuntos |
| Vertex Cover | Cubrir todas las aristas de un grafo con pocos vértices |
| Mochila 0/1 | Elegir objetos con peso y valor sin pasarse de una capacidad |
| DAG | Grafo dirigido sin ciclos |
| Orden topológico | Orden de los nodos donde toda arista va hacia adelante |
| Ruta crítica | Ruta más larga del DAG: determina la duración total |
| Factibilidad | Que existe al menos una solución válida |
| Contraejemplo | Caso concreto que muestra que una afirmación es falsa |
| Mediana | Valor central de varias mediciones; resiste valores atípicos |
| R² | Qué tanto de la variación explica el ajuste (1 = perfecto) |
| Pendiente log-log | Exponente estimado del crecimiento polinomial |

### 13.2 Tabla de fórmulas para repasar

| Problema | Algoritmo | T | Garantía |
|---|---|---|---|
| Mochila | Fuerza bruta | Θ(n·2^n) | óptimo |
| Mochila | DP | Θ(n·B) tiempo, O(n·B) espacio | óptimo; pseudo-polinomial |
| Set Cover | Voraz | O(n·r·min(n,r)) ⊆ O(n·r²) | ≤ H_d · OPT ≤ (ln r + 1) · OPT |
| Set Cover | Exacto (fuerza bruta) | O(2^n·n·r) | óptimo |
| Set Cover | Exacto por máscaras | O(n·2^r) | óptimo |
| A1 | Voraz ponderado | O(n·r·min(n,r)) | ≤ H_d · OPT |
| A1 | Exacto | O(2^n·n·r) | óptimo |
| B | Cobertura exacta + DP | O(2^N·N·r + n·B) | óptimo (cobertura obligatoria) |
| B | Cobertura por máscaras + DP | O(N·2^r + n·B) | óptimo |
| B | Voraz + DP | O(N·r² + n·B) | pérdida ≤ cotas del §8.4 |
| B | Heurística λ general | O(n·B + N·r·min(N,r)) | factible, ≤ "no auditar" |
| C | Orden topológico y ruta crítica | O(n + m) | exacto |
| C | Exacto | O(2^n·(n+m)) | óptimo |
| C | Heurística | O(n·(n+m)) | factible, nunca empeora; sin factor |

Recurrencia de la Mochila:

```
DP[i][b] = DP[i-1][b]                                si c_i > b
DP[i][b] = max( DP[i-1][b] , DP[i-1][b-c_i] + d_i )  si c_i ≤ b
```

Cota del voraz: G ≤ H_d · OPT. Pérdida de la Variante B: P = f(B − a\*) − f(B − a_g).

### 13.3 Referencias para citar

1. R. M. Karp, *Reducibility among combinatorial problems*, 1972 (NP-completitud de Mochila, Vertex Cover y Set Cover).
2. D. S. Johnson, *Approximation algorithms for combinatorial problems*, J. Computer and System Sciences 9(3), 1974 (cota H_r del voraz).
3. V. Chvátal, *A greedy heuristic for the set-covering problem*, Mathematics of Operations Research 4(3), 1979 (versión ponderada, H_d).
4. U. Feige, *A threshold of ln n for approximating set cover*, J. ACM 45(4), 1998.
5. I. Dinur y D. Steurer, *Analytical approach to parallel repetition*, STOC 2014 (no existe una razón (1 − ε)·ln n salvo P = NP).
6. P. De, E. J. Dunne, J. B. Ghosh y C. E. Wells, *Complexity of the discrete time-cost tradeoff problem for project networks*, Operations Research 45(2), 1997 (dureza de la Variante C).
7. L. Lovász (1975), resultado análogo al de Johnson. Lo conocemos solo por fuentes secundarias: si te preguntan, preséntalo así.

### 13.4 Una última lista de verificación antes de entrar

- ¿Puedo definir n, r, B y m sin mirar?
- ¿Puedo dibujar la tabla DP de un ejemplo pequeño y reconstruir la solución?
- ¿Puedo explicar la reducción de Mochila y la de Vertex Cover, en los dos sentidos?
- ¿Puedo dar el ejemplo donde el voraz usa 3 y el óptimo 2?
- ¿Puedo explicar la prueba de la cota H_d con la idea de los precios?
- ¿Puedo decir por qué la Variante B con cobertura exacta es óptima y qué se pierde con el voraz?
- ¿Puedo explicar por qué el DAG no es una Mochila y calcular una ruta crítica a mano?
- ¿Sé correr el ejecutor de casos y dónde queda la salida?
- ¿Sé qué archivo tocar para cambiar el voraz, el DP, la heurística del DAG o el formato de entrada?


## 14. Ejercicios resueltos para practicar

Intenta resolver cada ejercicio **antes** de leer la solución. Están pensados para que repitas a mano lo que hace el código, que es la mejor forma de entenderlo.

### Ejercicio 1: contar operaciones

Calcula T(n) de cada fragmento.

```
(a) para i = 1 … n:
        para j = 1 … i:
            x ← x + 1

(b) para i = 1 … n:
        x ← x + 1
    para j = 1 … n:
        x ← x + 1

(c) j ← 1
    mientras j < n:
        j ← 2 · j
```

**Solución.**

- (a) El ciclo interno corre i veces para cada i: 1 + 2 + … + n = n(n+1)/2 = **O(n²)**. Los ciclos anidados se multiplican, pero aquí el interno depende de i, así que hay que sumar.
- (b) Dos ciclos **seguidos** se suman: n + n = 2n = **O(n)**. No se multiplican porque no están anidados.
- (c) j se duplica en cada vuelta (1, 2, 4, 8, …): llega a n después de log₂ n pasos. **O(log n)**.

### Ejercicio 2: la tabla DP de la Mochila

Cuatro etapas con t = (4, 7, 3, 6), c = (3, 4, 2, 5), d = (2, 5, 3, 4) y B = 7. Llena la tabla, da la duración mínima y las etapas aceleradas.

**Solución.** Filas i = 0…4, columnas b = 0…7:

| i \ b | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (c=3, d=2) | 0 | 0 | 0 | 2 | 2 | 2 | 2 | 2 |
| 2 (c=4, d=5) | 0 | 0 | 0 | 2 | 5 | 5 | 5 | 7 |
| 3 (c=2, d=3) | 0 | 0 | 3 | 3 | 5 | 5 | 8 | 8 |
| 4 (c=5, d=4) | 0 | 0 | 3 | 3 | 5 | 5 | 8 | 8 |

Dos celdas comentadas: DP[2][7] = max(DP[1][7], DP[1][3] + 5) = max(2, 2 + 5) = 7. DP[3][6] = max(DP[2][6], DP[2][4] + 3) = max(5, 5 + 3) = 8.

El ahorro máximo es DP[4][7] = **8**. La duración sin acelerar es 4 + 7 + 3 + 6 = 20, luego la mínima es 20 − 8 = **12**.

Reconstrucción desde (4, 7): DP[4][7] = DP[3][7] (8 = 8), así que la etapa 4 no se acelera. DP[3][7] = 8 ≠ DP[2][7] = 7: se acelera la etapa 3 y el presupuesto baja a 7 − 2 = 5. DP[2][5] = 5 ≠ DP[1][5] = 2: se acelera la etapa 2 y baja a 5 − 4 = 1. DP[1][1] = DP[0][1] = 0: la etapa 1 no. Se aceleran las etapas **2 y 3**: costo 4 + 2 = 6 ≤ 7, ahorro 5 + 3 = 8 ✔.

### Ejercicio 3: el voraz ponderado (A1)

U = {1, 2, 3, 4}. S₁ = {1,2,3,4} con a = 10; S₂ = {1,2} con a = 3; S₃ = {3,4} con a = 3; S₄ = {2,3} con a = 1. Ejecuta el voraz ponderado, calcula el óptimo, la razón y comprueba la cota H_d.

**Solución.**

- Ronda 1 (todo sin cubrir). Costo por categoría nueva: S₁ = 10/4 = 2,5; S₂ = 3/2 = 1,5; S₃ = 3/2 = 1,5; S₄ = 1/2 = 0,5. Gana **S₄** (cubre 2 y 3). Costo acumulado 1.
- Ronda 2 (faltan 1 y 4). S₁ = 10/2 = 5; S₂ = 3/1 = 3 (solo aporta la 1); S₃ = 3/1 = 3 (solo la 4); S₄ no aporta nada. Empate entre S₂ y S₃; el criterio con comparación estricta conserva el primero que se vio: **S₂**. Costo acumulado 4.
- Ronda 3 (falta 4). S₁ = 10; S₃ = 3. Gana **S₃**. Costo acumulado 7.

Voraz: {S₄, S₂, S₃}, costo **7**. El óptimo es {S₂, S₃} con costo **6** (cubren 1,2,3,4 y no hay nada más barato: S₁ cuesta 10). Razón 7/6 ≈ 1,17. Como d = max|S_j| = 4, H₄ ≈ 2,083 y la cota es 2,083 · 6 ≈ 12,5: 7 ≤ 12,5 ✔.

**Qué enseña:** el voraz tomó S₄ porque era "barato por categoría" y luego tuvo que pagar los demás por separado. Se equivocó por poco.

### Ejercicio 4: la reducción desde Vertex Cover

El grafo es un triángulo: vértices a, b, c y aristas ab, bc, ca. Construye la instancia de Set Cover y di el tamaño mínimo de ambos.

**Solución.** Universo U = {ab, bc, ca}. Una interacción por vértice: S_a = {ab, ca}, S_b = {ab, bc}, S_c = {bc, ca}. Con una sola interacción nunca se cubren las tres aristas, pero con dos sí: S_a ∪ S_b = {ab, ca, bc} ✔. Mínimo = 2. En el grafo, la cobertura de vértices mínima del triángulo también es 2 ({a, b} toca ab, bc y ca). Coinciden, como dice la reducción: k = 2 es "sí" en ambos; k = 1 es "no" en ambos.

### Ejercicio 5: la ruta crítica a mano

Seis etapas con duraciones A = 3, B = 2, C = 4, D = 6, E = 1, F = 2 y aristas A→B, A→C, B→D, C→D, C→E, D→F, E→F. Calcula la ruta crítica. Luego acelera D en 3 y C en 2 y recalcula.

**Solución.** Un orden topológico válido: A, B, C, D, E, F.

- fin[A] = 3.
- fin[B] = 3 + 2 = 5. fin[C] = 3 + 4 = 7.
- fin[D] = max(fin[B], fin[C]) + 6 = max(5, 7) + 6 = 13. fin[E] = 7 + 1 = 8.
- fin[F] = max(fin[D], fin[E]) + 2 = max(13, 8) + 2 = **15**.

Ruta crítica: **A → C → D → F** (3 + 4 + 6 + 2 = 15). Se reconstruye siguiendo el "padre" que dio el máximo en cada nodo (F ← D ← C ← A).

Acelerando D en 3 (τ_D = 3) solamente: fin[D] = 7 + 3 = 10 y fin[F] = max(10, 8) + 2 = 12. Acelerando además C en 2 (τ_C = 2): fin[C] = 3 + 2 = 5, fin[D] = max(5, 5) + 3 = 8, fin[E] = 6 y fin[F] = max(8, 6) + 2 = **10**. Observa que acelerar C ayudó porque estaba en la ruta crítica, y que ahora hay **dos rutas críticas** empatadas hacia D (por B y por C).

### Ejercicio 6: pseudo-polinomial con números reales

Una instancia tiene n = 20 etapas y B = 10⁹. ¿Qué pasa con el DP? ¿Qué tan grande es la entrada en bits?

**Solución.** La tabla tiene (n + 1)(B + 1) ≈ 21 × 10⁹ = 2,1 × 10¹⁰ celdas. Si Python procesa unas 10⁷ celdas por segundo, eso son ≈ 2 100 s, o sea, **más de 30 minutos**; y solo almacenarlas ocuparía cientos de gigabytes. Pero escribir B = 10⁹ solo necesita unos 30 bits, y la instancia completa (20 etapas × 3 números + B) cabe en unos cientos de bits: **una entrada diminuta** produce un cálculo enorme. Esa es la esencia de pseudo-polinomial: el tiempo depende del valor, no de la longitud de la entrada.

### Ejercicio 7: estimar tiempos con el modelo

(a) Si el DP de la Mochila tarda 10 ms con n = 100 y B = 1 000, ¿cuánto tardará con n = 200 y B = 3 000? (b) Si una fuerza bruta de 2^n tarda 1 s con n = 20, ¿cuánto con n = 30?

**Solución.** (a) T ∝ n·B. El factor es 2 · 3 = 6, así que ≈ **60 ms**. (b) Cada +1 duplica: de 20 a 30 son 10 duplicaciones, 2¹⁰ = 1 024, así que ≈ **1 024 s ≈ 17 minutos**. Este tipo de razonamiento es el que se valida con los experimentos del capítulo 10.

### Ejercicio 8: la pérdida en la Variante B

Con el ejemplo del §8.4 (una etapa con t = 11, c = 1, d = 10; S₁ = {1} con a = 1, S₂ = {1, 2} con a = 3; B = 4), calcula la pérdida y las dos cotas.

**Solución.** La función f(b) es la máxima reducción con presupuesto b: f(0) = 0 y f(b) = 10 para b ≥ 1 (se puede pagar la única etapa). Aquí a\* = 3 (S₂ sola), a_g = 4 (S₁ y luego S₂), d = 2, H₂ = 1,5.

- Pérdida: P = f(B − a\*) − f(B − a_g) = f(1) − f(0) = 10 − 0 = **10**.
- Cota 1: f(B − a\*) − f(máx(0, B − ⌊H_d · a\*⌋)) = f(1) − f(máx(0, 4 − ⌊4,5⌋)) = 10 − f(0) = **10**.
- Cota 2: f(B − ⌈a_g / H_d⌉) − f(B − a_g) = f(4 − ⌈2,67⌉) − f(0) = f(1) − f(0) = **10**.

Las dos cotas **coinciden con la pérdida**: no se pueden mejorar en general. Con M = 10 la duración exacta es 1 y con el voraz es 11, es decir, ×11. Cambiando M se hace tan grande como se quiera.

### Ejercicio 9: interpretar un resultado experimental

Un experimento del voraz de Set Cover da, para r = 50, 100, 200, 400, 800, 1600, una pendiente log-log de 1,24 mientras el modelo n·r² predice 2. ¿Se refuta la complejidad O(n·r²)?

**Solución.** **No.** O(n·r²) es una **cota superior** de peor caso: afirma que el tiempo nunca la supera, no que el tiempo la iguale. Una pendiente menor que 2 es compatible con ser una cota correcta pero holgada. La explicación es que las instancias típicas tienen menos rondas que min(n, r) y conjuntos más chicos que r. La prueba es que, al medir el trabajo real (rondas × Σ|S_j|, guardado en la columna `extra`), el ajuste da R² = 0,9996: el **modelo fino** sí reproduce la medición. Lo que sí se refutaría es que la pendiente fuera **mayor** que 2.

### Ejercicio 10: ¿qué cambió?

Si modificas el desempate del voraz de "menor índice" a "mayor índice", ¿cambia T(n, r)? ¿Cambia la cota H_d? ¿Pueden cambiar los resultados de los tests?

**Solución.** T **no cambia**: se sigue haciendo una comparación O(1) por conjunto. La cota H_d **tampoco**: en la demostración por precios solo se usa que el conjunto elegido cubre el **máximo** de categorías nuevas, y cualquier desempate lo respeta. Pero **los resultados pueden cambiar** (otra solución con el mismo tamaño o distinta composición), por lo que los tests que comparan con una solución exacta en una instancia concreta (por ejemplo, un `assert` sobre qué interacciones se eligieron) pueden fallar, aunque los que verifican `óptimo ≤ voraz ≤ H_d · óptimo` seguirán pasando. Saber distinguir entre "cambia el resultado" y "cambia la garantía" es justo lo que se evalúa en un cambio individual.

