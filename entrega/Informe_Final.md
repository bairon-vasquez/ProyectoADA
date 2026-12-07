# Informe final — Proyecto Ruta (Grupo 3)

**Análisis y Diseño de Algoritmos · 2026-B**

**Integrantes:** Bairon Vasquez · Sergio Velasquez

**Repositorio:** https://github.com/bairon-vasquez/ProyectoADA

---

## Resumen

El Proyecto Ruta decide, sobre el flujo que atraviesa una solicitud, **qué etapas acelerar** con un presupuesto y **qué interacciones auditar** para cubrir las categorías de riesgo. Este informe formaliza las dos partes y las tres variantes, prueba la NP-dureza por reducciones polinomiales, deduce la función de eficiencia de cada algoritmo contando operaciones, demuestra las cotas de aproximación, señala con contraejemplos dónde no hay garantía y contrasta el tiempo medido con el T(n) deducido. Cierra con el caso entregado por el docente.

| Problema | Algoritmo principal | Tiempo | Garantía |
|---|---|---|---|
| Parte 1: aceleración en cadena | Programación dinámica | Θ(n·B) | Óptimo (pseudo-polinomial) |
| Parte 2: cobertura mínima | Voraz | O(n·r·min(n, r)) | ≤ H_d · óptimo |
| Variante A1: cobertura por costo | Voraz ponderado | O(n·r·min(n, r)) | ≤ H_d · óptimo |
| Variante B: presupuesto conjunto | Cobertura de costo mínimo + DP | O(2^N·N·r + n·B) | Óptimo con cobertura obligatoria |
| Variante C: flujo con ramas | Heurística sobre la ruta crítica | O(n·(n+m)) | Factible, sin factor |

---

## Mapa por pieza

Dónde está, para cada pieza, lo que se le pide.

| Pieza | Tamaño de la entrada | T(n) deducido | Garantía o contraejemplo | Medición | Casos de control (§7.4) |
|---|---|---|---|---|---|
| Parte 1 | §2.1 | §4.1, §4.2 | Exacto (§4.1) | §6.3: Mochila DP y fuerza bruta | 01–05, 07, docente |
| Parte 2 | §2.2 | §4.3, §5.1 | H_d (§5.2) | §6.3: Voraz, cobertura exacta y máscaras | todos |
| Variante A1 | §2.3 | §4.3, §5.3 | H_d (§5.3) | §6.3: Voraz A1 y cobertura exacta A1 | 04, 06, 07, docente |
| Variante B | §2.4 | §4.5, §5.4, §5.5 | Óptimo (§4.5); pérdida del voraz (§5.4); contraejemplo λ (§5.5) | §6.3 y §6.6 | 07, docente |
| Variante C | §2.5 | §4.4, §5.6 | Contraejemplo (§5.6) | §6.3: Ruta crítica, heurística C y exacto C | 06, 07, docente |

---

## 1. Notación y modelo de costo

- [n] = {1, 2, …, n}.
- Duraciones, costos, reducciones y presupuesto son **enteros no negativos**; la programación dinámica indexa por presupuesto.
- **Operación elemental** (costo 1): comparación, suma, resta, asignación o acceso a una lista, tabla o arreglo.
- El **tamaño de la entrada** es el número de bits necesario para escribirla. Se distingue del valor numérico de los parámetros.
- Cada problema de optimización tiene su **versión de decisión**, usada en las pruebas de NP-dureza.

---

## 2. Formalización

### 2.1 Parte 1: aceleración de la cadena bajo presupuesto

**Tamaño de la entrada:** n (etapas) y B (presupuesto). En bits, Θ(n·log M + log B), con M el mayor de los t_i, c_i, d_i.

**Entrada:** para cada etapa i ∈ [n], duración t_i ≥ 0, costo de aceleración c_i ≥ 1 y reducción d_i con 0 ≤ d_i ≤ t_i; presupuesto B ≥ 0.

**Salida:** x ∈ {0,1}^n, con x_i = 1 si la etapa i se acelera.

**Restricción:** Σ c_i·x_i ≤ B.

**Objetivo:**

    min D(x) = Σ t_i − Σ d_i·x_i      (equivale a max Σ d_i·x_i)

**Decisión (ACELERACIÓN-CADENA):** dado además K, ¿existe x con Σ c_i·x_i ≤ B y D(x) ≤ K?

**Supuestos:** cada etapa se acelera a lo sumo una vez y su reducción es todo o nada.

### 2.2 Parte 2: cobertura mínima de auditoría

**Tamaño de la entrada:** n (interacciones) y r (categorías); Θ(n·r) bits como vectores de bits, o Θ(Σ|S_j|) como listas.

**Entrada:** U = [r] y una familia S_1, …, S_n con S_j ⊆ U.

**Salida:** C ⊆ [n].

**Restricción:** la unión de los S_j con j ∈ C es U. Si la unión de todos los S_j no es U, no hay solución y se informa.

**Objetivo:** min |C|.

**Decisión (COBERTURA-AUDITORÍA):** dado k, ¿existe una cobertura con |C| ≤ k?

### 2.3 Variante A1: cobertura ponderada por costo

Igual que la Parte 2 más un costo a_j ≥ 1 por interacción; **objetivo:** min Σ_{j∈C} a_j cubriendo U. Los pesos por categoría, por sí solos, no cambian el problema cuando hay que cubrirlas todas; por eso la ponderación va en el costo de cada interacción.

### 2.4 Variante B: presupuesto conjunto

**Tamaño:** (n, N, r, B): n etapas, N interacciones, r categorías.

**Entrada:** la cadena de la Parte 1, las interacciones S_j con costo a_j, los pesos w_k de las categorías, el presupuesto conjunto B y una penalización λ > 0.

**Salida:** un par (x, C). **Restricción:** Σ c_i·x_i + Σ_{j∈C} a_j ≤ B.

**Objetivo:**

    min  (Σ t_i − Σ d_i·x_i)  +  λ · Σ w_k   (suma sobre las categorías k no cubiertas por C)

**Cobertura obligatoria** (la forma que fija el enunciado): se exige cubrir todo y se minimiza la duración. Es lo que se obtiene con λ > Σ t_i y w_k ≥ 1.

### 2.5 Variante C: flujo con etapas en paralelo

**Tamaño:** n = |V|, m = |E| y B.

**Entrada:** un grafo dirigido acíclico G = (V, E), los datos t_i, c_i, d_i de cada nodo y B. Se añaden una fuente y un sumidero ficticios de duración 0.

**Salida:** x ∈ {0,1}^n. **Restricción:** Σ c_i·x_i ≤ B.

**Objetivo:** minimizar la duración del flujo, que es la de la **ruta crítica**:

    min L(x) = máximo, sobre las rutas P de la fuente al sumidero, de Σ_{i∈P} (t_i − d_i·x_i)

---

## 3. NP-dureza

En todas las versiones de decisión, dado un certificado (el subconjunto elegido) se verifican restricciones y umbral en tiempo polinomial: todas están en NP.

### 3.1 Parte 1: reducción desde la Mochila 0/1

**MOCHILA-01** (NP-completo; Karp, 1972): dados pesos w_i, valores v_i, capacidad W y objetivo V, ¿existe S con Σ_S w ≤ W y Σ_S v ≥ V?

**Transformación f** (MOCHILA-01 ≤p ACELERACIÓN-CADENA), en O(n):

    t_i = v_i,  c_i = w_i,  d_i = v_i,  B = W,  K = Σ v_i − V

**(⇒)** Si Σ_S w ≤ W y Σ_S v ≥ V, entonces Σ_S c ≤ B y D(S) = Σ v − Σ_S v ≤ Σ v − V = K.

**(⇐)** Si Σ_S c ≤ B y D(S) ≤ K, entonces Σ_S w ≤ W y Σ_S v = Σ t − D(S) ≥ Σ v − K = V. ∎

**Reducción inversa:** w_i = c_i, v_i = d_i, W = B, V = máx(0, Σ t_i − K); la misma cadena de desigualdades vale en los dos sentidos. Los dos problemas son **equivalentes**.

**Conclusión:** ACELERACIÓN-CADENA es **NP-completo**, en sentido **débil**, porque tiene un algoritmo pseudo-polinomial (§4.1).

### 3.2 Parte 2: reducción desde la Cobertura de Vértices

**VERTEX-COVER** (NP-completo; Karp, 1972): dados G = (V, E) y k, ¿existe V' ⊆ V con |V'| ≤ k que toque todas las aristas?

**Transformación f** (en O(|V| + |E|)): U = E (cada arista es una categoría); una interacción por vértice, S_v = aristas incidentes a v; el mismo k. Toda arista está en los conjuntos de sus dos extremos, así que la instancia es factible.

**(⇒)** Si V' es una cobertura de vértices con |V'| ≤ k, se auditan las interacciones de V'. Toda arista {u, v} tiene un extremo en V', luego queda cubierta.

**(⇐)** Si C cubre U con |C| ≤ k, sea V' el conjunto de vértices de C. Cada arista está en algún S_v con v ∈ V', es decir, v es un extremo suyo. ∎

**Ejemplo:** el camino con aristas e1 = {a,b}, e2 = {b,c}, e3 = {c,d} produce S_a = {e1}, S_b = {e1,e2}, S_c = {e2,e3}, S_d = {e3}; el óptimo {S_b, S_c} es la cobertura de vértices {b, c}.

**Conclusión:** COBERTURA-AUDITORÍA es **NP-completa** y, como la reducción no usa números grandes, **fuertemente** NP-completa: no admite algoritmo pseudo-polinomial salvo P = NP.

### 3.3 Variante A1

COBERTURA-AUDITORÍA es el caso particular a_j = 1 y K = k, porque entonces Σ a_j = |C|. La transformación es O(n) y las dos implicaciones son inmediatas. A1 es **NP-completa**.

### 3.4 Variante B

Contiene a los dos problemas anteriores:

- **Desde ACELERACIÓN-CADENA:** sin interacciones ni categorías (N = 0, r = 0) la penalización es 0 y el problema es exactamente la Parte 1.
- **Desde COBERTURA-AUDITORÍA:** sin etapas (n = 0), con a_j = 1, w_k = 1, λ = 1, B = k y umbral 0. (⇒) Una cobertura de tamaño ≤ k respeta el presupuesto y no deja penalización. (⇐) Si el objetivo es ≤ 0 no queda categoría sin cubrir, y |C| ≤ B = k.

La Variante B es **NP-completa**. Con cobertura obligatoria se separa en una cobertura con costos más una mochila (§4.5), pero la primera sigue siendo difícil.

### 3.5 Variante C

**Desde ACELERACIÓN-CADENA,** en O(n): el grafo con aristas (i, i+1) tiene una sola ruta, así que L(x) = D(x) y las dos instancias tienen las mismas soluciones. Luego la Variante C es **NP-completa** (está en NP porque L(x) se calcula en O(n + m)).

Además, el enunciado se apoya en De, Dunne, Ghosh y Wells (1997): el compromiso tiempo-costo discreto en redes de proyecto es **fuertemente** NP-difícil. Ese resultado se cita; no se reproduce aquí. Nuestra reducción propia solo establece la dureza heredada de la mochila.

**Por qué no basta con la mochila:** con aristas A→B, A→C, B→D, C→D, t = (3, 5, 4, 2), c = (4, 2, 2, 3), d = (1, 3, 2, 1) y B = 4, el flujo dura 10 por A→B→D. Acelerar solo B baja esa ruta a 7, pero A→C→D (9) pasa a ser la crítica: la ganancia real es 1, no 3. El óptimo acelera B y C y dura 7.

---

## 4. Algoritmos exactos y su función de eficiencia

Los algoritmos están en `core/` con ciclos explícitos y comentarios que cuentan operaciones, de modo que el código coincide con las deducciones.

### 4.1 Parte 1: programación dinámica, T(n, B) = Θ(n·B)

DP[i][b] es la máxima reducción usando las etapas 1…i con presupuesto b:

    DP[0][b] = 0
    DP[i][b] = DP[i−1][b]                                    si c_i > b
    DP[i][b] = max( DP[i−1][b], DP[i−1][b − c_i] + d_i )     si c_i ≤ b

**Corrección:** una solución óptima para (i, b) o no acelera la etapa i, y entonces es óptima para (i−1, b), o la acelera, y el resto es óptimo para (i−1, b − c_i).

| Paso | Veces | Costo por vez | Total |
|---|---|---|---|
| Crear la tabla de ceros | (n+1)(B+1) | 1 | (n+1)(B+1) |
| Ciclo externo: leer c_i y d_i | n | 2 | 2n |
| Ciclo interno: calcular una celda | n(B+1) | k ≤ 6 | k·n(B+1) |
| Reconstrucción hacia atrás | n | k' constante | k'·n |

    T(n, B) = (n+1)(B+1) + 2n + k·n(B+1) + k'·n = Θ(n·B)          espacio O(n·B)

La **reconstrucción** recorre i = n…1: la etapa i se aceleró si DP[i][b] ≠ DP[i−1][b], y en ese caso b baja en c_i.

**Por qué es pseudo-polinomial.** Escribir B ocupa ⌈log2(B+1)⌉ bits. El tiempo es lineal en el **valor** B, que es exponencial en esa cantidad de bits: pasar de B a 2B agrega un bit a la entrada y duplica el tiempo. Solo es polinomial si B está acotado por un polinomio en n. No contradice la NP-dureza, que aquí es débil.

### 4.2 Parte 1: fuerza bruta, T(n) = Θ(n·2^n)

Se recorren las 2^n máscaras; por cada una, un ciclo de n pasos suma costo y reducción con trabajo constante, y se compara con el mejor: T(n) = 2^n·(k1·n + k2) = Θ(n·2^n). Sirve para verificar la DP.

### 4.3 Parte 2: exactos

**Por tamaño creciente.** Se prueban los subconjuntos de tamaño k = 0, 1, 2, …; el primer k con una cobertura es el óptimo k\*. Hay C(n, k) subconjuntos de tamaño k y verificar uno cuesta O(k·r):

    T(n, r) = O( Σ_{k=0..k*} C(n,k)·k·r )  ⊆  O(2^n·n·r)

**Ponderado (A1).** No se puede parar en el primer tamaño que cubre, porque un conjunto más grande puede costar menos: se recorren las 2^n máscaras, T(n, r) = O(2^n·n·r).

**Por máscaras de categorías,** para r pequeño. dp[M] es el menor costo de una selección cuya unión es la máscara M ⊆ U; dp[0] = 0. Por cada interacción j se relaja dp[M ∪ S_j] con dp[M] + a_j, leyendo la fila anterior a j para no usarla dos veces. Son n interacciones por 2^r máscaras con trabajo constante, más O(n·r) para construir las máscaras de los S_j:

    T(n, r) = O(n·2^r)          espacio O(n·2^r), necesario para reconstruir

Es exponencial en r, no en n. Con r = 12 (4096 máscaras) da el óptimo del caso del docente, con n = 20 y n = 35.

### 4.4 Variante C: ruta crítica y exacto

**Orden topológico (Kahn):** construir sucesores y grados de entrada cuesta O(n + m); cada nodo se extrae de la cola una vez; al extraerlo se recorren sus sucesores, y la suma de todos esos recorridos es m. Total O(n + m), no O(n·m), porque cada arista se visita una sola vez.

**Ruta más larga:** con τ_i = t_i − d_i·x_i, en orden topológico

    fin[v] = τ_v + máx{ fin[u] : (u, v) ∈ E }          (τ_v si v no tiene predecesores)

Al procesar v, el fin de sus predecesores ya es definitivo. Cada nodo y cada arista se tratan una vez y el camino se reconstruye en O(n): T(n, m) = O(n + m).

**Exacto:** el orden se calcula una vez y, para cada una de las 2^n máscaras, el costo (O(n)) y la ruta (O(n + m)): T(n, m) = O(2^n·(n + m)).

### 4.5 Variante B: exacto con cobertura obligatoria

1. Hallar la cobertura de costo mínimo C\*, de costo a\* (§4.3).
2. Si a\* > B, no hay solución.
3. Resolver la mochila con el presupuesto B − a\*.

    T = O(2^N·N·r + n·B)

Con la cobertura por máscaras de categorías (§4.3), que es la que usa el ejecutor de casos, T = O(N·2^r + n·B). Con el voraz de A1 (§5.4), T = O(N·r·min(N, r) + n·(B − a_g)).

**Por qué es óptimo.** Sea f(b) la máxima reducción con presupuesto b; f es no decreciente, porque lo factible con b también lo es con b+1. Toda solución que cubra todo gasta al menos a\* en auditoría, así que acelera con a lo sumo B − a\* y reduce a lo sumo f(B − a\*). La solución construida alcanza ese valor. ∎

**Exacto de referencia para λ general:** una sola tabla O(n·B) y, para cada C ⊆ [N] con costo ≤ B, evaluar Σ t − f(B − a(C)) más la penalización: T = O(n·B + 2^N·N·r).

---

## 5. Algoritmos aproximados y heurísticas

### 5.1 Parte 2: voraz, T(n, r) = O(n·r·min(n, r)) ⊆ O(n·r²)

    paso 0: unión ← ∪ S_j ;  si unión ≠ U → «sin solución»      O(n·r)
    cubierta ← [falso]*r ;  n_cubiertas ← 0                     O(r)
    mientras n_cubiertas < r:                                   ≤ min(n, r) rondas
        mejor_nuevas ← 0
        para j = 1 … n:                                         n iteraciones
            nuevas ← 0
            para cada k en S_j:                                 ≤ r iteraciones
                si no cubierta[k]: nuevas ← nuevas + 1
            si nuevas > mejor_nuevas: guardar j
        marcar como cubiertas las categorías de S_mejor         ≤ r iteraciones

Una ronda cuesta a lo sumo n(2r + 1) + 2r = O(n·r). Cada ronda cubre al menos una categoría nueva (el paso 0 lo garantiza), luego hay a lo sumo r rondas; y una interacción ya elegida no aporta nada nuevo, luego hay a lo sumo n. Por tanto:

    T(n, r) ≤ O(n·r) + O(r) + min(n, r)·(2nr + n + 2r) = O(n·r·min(n, r))

### 5.2 Cota de aproximación: G ≤ H_d · OPT

Sea d = máx |S_j| ≤ r, OPT el tamaño de una cobertura mínima, G el del voraz y H_k = 1 + 1/2 + … + 1/k ≤ 1 + ln k (Johnson, 1974; Chvátal, 1979; Lovász, 1975).

1. **Precios.** Cuando el voraz elige un conjunto que cubre q elementos nuevos, cada uno paga 1/q. Cada elección cuesta 1, así que G es la suma de todos los precios.
2. **Reparto sobre el óptimo.** Cada elemento está en algún conjunto de una cobertura óptima O_1, …, O_OPT, así que G ≤ Σ_i Σ_{e∈O_i} precio(e).
3. **Cota por conjunto óptimo.** Sea O uno de ellos, con s elementos e_1, …, e_s en el orden en que el voraz los cubre. Cuando cubre e_j, quedan al menos s − j + 1 elementos de O sin cubrir; elegir O habría dado al menos esa cantidad de nuevas y el voraz elige el máximo, luego precio(e_j) ≤ 1/(s − j + 1). La suma sobre O es a lo sumo H_s ≤ H_d.
4. **Conclusión.** G ≤ H_d·OPT ≤ H_r·OPT ≤ (1 + ln r)·OPT. ∎

**¿Se puede mejorar?** No en lo esencial: Dinur y Steurer (2014) prueban que aproximar la cobertura dentro de (1 − ε)·ln r es NP-difícil para todo ε > 0; Feige (1998) lo había probado bajo una hipótesis más fuerte que P ≠ NP (que NP no admite algoritmos de tiempo apenas superpolinomial). Nuestra familia adversarial (§6.5) muestra además que el voraz alcanza efectivamente razones de orden log r.

**Ejemplo con el voraz subóptimo:** U = {1..6}, S1 = {1,2,4,5}, S2 = {1,2,3}, S3 = {4,5,6}. El voraz toma S1 y luego necesita S2 y S3 (3 auditorías); el óptimo son S2 y S3. Razón 1,5 ≤ H_4 ≈ 2,08.

### 5.3 Variante A1: voraz ponderado

En cada ronda elige el mínimo a_j / (categorías nuevas de S_j). La comparación se hace sin dividir, con productos cruzados enteros, en O(1); el resto es igual, así que T(n, r) = O(n·r·min(n, r)).

**Cota (Chvátal, 1979): costo del voraz ≤ H_d·OPT.** Con el mismo argumento: ahora cada elemento nuevo paga a_j / q, y la suma de los precios es el costo total. Para un conjunto óptimo O de costo a_O, al cubrir e_j elegir O habría costado a lo sumo a_O / (s − j + 1) por elemento, y el voraz elige el mínimo; la suma sobre O es a lo sumo a_O·H_d. Sumando sobre los conjuntos óptimos se obtiene H_d·OPT. ∎

### 5.4 Variante B con cobertura voraz: cuánto tiempo se pierde

Reemplazar la cobertura exacta por la del voraz ponderado, de costo a_g, deja el algoritmo en tiempo O(N·r·min(N, r) + n·B), pero ya no es óptimo. Por §5.3:

    a*  ≤  a_g  ≤  H_d · a*

Si a_g ≤ B, la **pérdida** de reducción respecto de la solución exacta es

    P = f(B − a*) − f(B − a_g)  ≥ 0

donde f(b) = DP[n][b] es la **última fila** de una sola tabla.

**Cota 1.** Como a_g es entero y a_g ≤ B, queda al menos máx(0, B − ⌊H_d·a\*⌋) para acelerar; por monotonía:

    P ≤ f(B − a*) − f( máx(0, B − ⌊H_d·a*⌋) )

**Cota 2, sin conocer a\*.** De a_g ≤ H_d·a\* sale a\* ≥ ⌈a_g / H_d⌉:

    P ≤ f( B − ⌈a_g / H_d⌉ ) − f(B − a_g)

La cota 2 no requiere resolver la cobertura exacta, que es NP-difícil: basta el voraz y leer dos posiciones de la tabla. ∎

**No hay factor constante.** Sea r = 2, S1 = {1} con a = 1, S2 = {1,2} con a = 3, y una etapa con t = M + 1, c = 1, d = M. El voraz toma S1 (razón 1 < 1,5) y luego S2, y paga 4; el óptimo paga 3. Con B = 4 la solución exacta dura 1 y la del voraz dura M + 1: la razón crece sin límite aunque el exceso de auditoría es de **una unidad**. Además P = M iguala las dos cotas, así que no pueden mejorarse en general.

**El voraz puede quedarse sin solución.** Con B = 3 en el mismo ejemplo, la exacta tiene solución y la cobertura voraz no cabe. La solución con voraz solo está garantizada si B ≥ H_d·a\*.

### 5.5 Variante B con penalización λ: heurística

1. Construir una vez la tabla DP de la cadena con presupuesto B: O(n·B).
2. Elegir interacciones de forma voraz por peso nuevo cubierto / costo, entre las que caben: a lo sumo min(N, r) rondas de O(N·r).
3. Evaluar cada prefijo C_p en O(1) como Σ t − f(B − a(C_p)) + λ·(peso sin cubrir).
4. Quedarse con el mejor prefijo, incluido el vacío, y reconstruir las etapas.

    T = O(n·B + N·r·min(N, r))

Garantiza factibilidad y no ser peor que «acelerar sin auditar». **No es óptima.** Contraejemplo: λ = 2, B = 16, t = (13, 14, 2), c = (5, 9, 8), d = (6, 14, 1), w = (1, 3, 1, 1), S1 = {1,3,4} con a = 3, S2 = {4} con a = 2, S3 = {1,2} con a = 5. El exacto audita S2 y S3 y acelera la etapa 2: objetivo **17**. La heurística elige S1 primero y ningún prefijo de su secuencia mejora al vacío: objetivo **21**. El óptimo no es prefijo de la secuencia voraz.

### 5.6 Variante C: heurística sobre la ruta crítica

En cada iteración: tomar la ruta crítica actual; elegir en ella la etapa no acelerada de mayor d_i / c_i que quepa en el presupuesto; acelerarla y **recalcular** la ruta. Cada iteración acelera una etapa distinta, luego hay a lo sumo n:

    T(n, m) = O(n·(n + m))

Garantiza factibilidad, terminación y que la duración nunca empeora. **No tiene factor constante:** en una cadena es el voraz por razón de la mochila. Contraejemplo: cadena 1→2→3 con t = (4, 3, 6), c = (3, 2, 4), d = (0, 2, 3) y B = 4. La heurística acelera la etapa 2 (razón 1,0) y la etapa 3 ya no cabe: dura **11**. El óptimo acelera solo la etapa 3 y dura **10**.

---

## 6. Validación experimental

### 6.1 Protocolo

- Instancias sintéticas con **semilla fija**, generadas antes de medir; 5 o 6 tamaños por serie, que se duplican (polinomiales) o suman 2 al exponente (exponenciales).
- Un calentamiento sin registrar, 7 repeticiones (3 a 5 en los exponenciales), `time.perf_counter`, recolector de basura desactivado; se usa la **mediana**.
- Solo se mide en `experimentos/`; las gráficas solo leen los CSV.

### 6.2 Método de contraste

Para cada serie se ajusta por mínimos cuadrados la constante c de t ≈ c·f, con f la fórmula deducida:

    c = Σ t_i·f_i / Σ f_i²

Se reportan R², el rango del cociente t / (c·f), que debe ser cercano a 1, y la **pendiente en escala log-log** (series polinomiales) o el **factor de crecimiento por +1** (exponenciales), comparados con los del **propio modelo en el mismo rango**. No se comparan con el exponente asintótico: n + m con m fijo no es una potencia de n. En las series con un término constante se ajusta c·f + c0.

Las cotas de §4 y §5 son de peor caso. En los algoritmos que repiten rondas el programa registra además el trabajo realmente hecho (**modelo fino**): rondas·Σ|S_j| en el voraz y (pasos + 2)·(n + m) en la heurística de la Variante C.

### 6.3 Resultados

Las 23 series dan 29 ajustes; se añade el ajuste de dos constantes de la ruta crítica.

| Serie | Modelo | R² | Cociente t/(c·f) | Pendiente medida / modelo | Factor por +1 medido / modelo |
|---|---|---|---|---|---|
| Mochila DP, n = 100…3200 | n·B | 0,9999 | 0,84 – 1,00 | 1,05 / 1,00 | |
| Mochila DP, B = 250…8000 | n·B | 0,9997 | 0,90 – 1,00 | 1,04 / 1,00 | |
| Mochila fuerza bruta, n = 8…18 | n·2^n | 1,0000 | 1,00 – 1,17 | | 2,14 / 2,17 |
| Voraz, n = 100…3200 | n·r² | 0,9991 | 0,97 – 1,20 | 0,94 / 1,00 | |
| Voraz, n = 100…3200 | fino | 0,9994 | 0,97 – 1,01 | 0,94 / 0,94 | |
| Voraz, r = 50…1600 | n·r² | 0,9343 | 0,95 – 13,6 | 1,24 / 2,00 | |
| Voraz, r = 50…1600 | fino | 0,9996 | 0,99 – 1,34 | 1,24 / 1,32 | |
| Voraz A1, n = 100…3200 | n·r² | 0,9909 | 0,96 – 1,34 | 0,95 / 1,00 | |
| Voraz A1, n = 100…3200 | fino | 0,9991 | 0,95 – 1,01 | 0,95 / 0,94 | |
| Voraz A1, r = 50…1600 | n·r² | 0,9137 | 0,95 – 18,7 | 1,17 / 2,00 | |
| Voraz A1, r = 50…1600 | fino | 0,9993 | 0,99 – 1,43 | 1,17 / 1,27 | |
| Cobertura exacta, n = 12…22 | Σ C(n,k)·k·r | 0,9974 | 0,99 – 1,41 | | 2,03 / 2,09 |
| Cobertura exacta A1, n = 8…16 | 2^n·n·r | 1,0000 | 1,00 – 1,21 | | 2,14 / 2,18 |
| Exacto por máscaras, n = 25…800 | n·2^r | 0,9816 | 0,35 – 1,19 | 1,33 / 1,00 | |
| Exacto por máscaras, r = 10…15 | n·2^r | 0,9989 | 0,99 – 1,22 | | 1,92 / 2,00 |
| Ruta crítica, n = 250…8000 | n+m | 0,8431 | 0,51 – 1,20 | 0,55 / 0,29 | |
| Ruta crítica, m = 1000…32000 | n+m | 0,9708 | 0,95 – 1,54 | 0,58 / 0,71 | |
| Ruta crítica, ambos barridos | a·n + b·m | 0,9933 | error medio 10,4 % | | |
| Heurística C, n = 100…1600 | n·(n+m) | −1,26 | 0,59 – 8,8 | 0,34 / 1,22 | |
| Heurística C, n = 100…1600 | fino | 0,9401 | 0,82 – 1,25 | 0,34 / 0,19 | |
| Heurística C, m = 400…6400 | n·(n+m) | 0,9468 | 0,35 – 1,09 | 1,03 / 0,82 | |
| Heurística C, m = 400…6400 | fino | 0,9987 | 0,99 – 1,40 | 1,03 / 1,17 | |
| Exacto C, n = 8…16 | 2^n·(n+m) | 0,9991 | 0,99 – 1,53 | | 2,06 / 2,18 |
| Heurística B, n = 100…1600 | n·B + c0 | 0,9998 | 0,98 – 1,15 | 1,05 / 1,00 | |
| Heurística B, B = 250…4000 | n·B + c0 | 0,9999 | 0,99 – 1,08 | 1,05 / 1,00 | |
| Exacto B (λ), N = 6…14 | 2^N·N·r + c0 | 1,0000 | 0,87 – 1,02 | | 2,20 / 2,20 |
| B obligatoria con voraz, n = 100…1600 | n·(B−a_g) + c0 | 0,9996 | 0,95 – 1,02 | 1,05 / 1,00 | |
| B obligatoria con voraz, B = 500…8000 | n·(B−a_g) + c0 | 1,0000 | 1,00 – 1,02 | 1,04 / 1,00 | |
| B obligatoria exacta, N = 8…16 | 2^N·N·r + c0 | 0,9998 | 0,49 – 1,05 | | 2,31 / 2,16 |
| B obligatoria por máscaras, r = 10…15 | N·2^r + c0 | 0,9946 | 0,73 – 1,19 | | 2,30 / 2,00 |

«B (λ)» es la versión con penalización; «B obligatoria» es la que fija el enunciado. En los exactos de la Variante B el factor se calcula sobre t − c0 usando los tamaños en que ese tiempo neto es al menos el 20 % del medido; en el menor tamaño la constante domina y la resta es ruido.

![Resumen: pendientes y factores medidos frente a los del modelo](../figuras/resumen_pendientes.png)

### 6.4 Lectura

**Mochila DP es Θ(n·B).** Las pendientes en n y en B son 1,05 y 1,04. Con n = 500, pasar de B = 250 a 8000 lleva el tiempo de 9,1 ms a 324 ms, unas 2 veces por cada duplicación: el tiempo crece con el **valor** de B, que es la firma de la pseudo-polinomialidad.

![Mochila DP variando n](../figuras/mochila__mochila_dp__n.png)

![Mochila DP variando B](../figuras/mochila__mochila_dp__B.png)

**Los exactos son exponenciales.** En las ocho series exponenciales el tiempo se multiplica por 1,92 a 2,31 con cada unidad más (el modelo da 2,00 a 2,20). La fuerza bruta pasa de 0,1 ms (n = 8) a 208 ms (n = 18).

![Mochila fuerza bruta en escala semilogarítmica](../figuras/mochila__mochila_fuerza_bruta__n.png)

**El exacto por máscaras, O(n·2^r), es exponencial en r y no más que lineal en n.** En el barrido en **n** (r = 12) el cociente va de 0,35 a 1,19 y la pendiente es 1,33, no 1,0: el tiempo crece algo más que lineal mientras n es chico y se aplana al final (de n = 400 a 800 solo sube ×1,6). Es la misma situación del voraz: O(n·2^r) es cota de peor caso. En cada interacción el ciclo recorre las 2^r máscaras, pero solo relaja (el trabajo caro) las máscaras ya alcanzables (dp[M] finito), y esa fracción crece con n: en una comprobación aparte, contando las máscaras alcanzables de las mismas instancias, va de 4 % del total (n = 25) a 91 % (n = 800). La cota se cumple; no es ajustada hasta que la fracción satura. En el barrido en **r** (n = 24) el ajuste es muy bueno: R² = 0,9989, cociente 0,99–1,22 y factor 1,92 por cada categoría más (el modelo da 2,00).

**La Variante B obligatoria sigue sus dos términos.** Con el voraz, la cobertura se deja fija y domina la DP: las pendientes en n y en B son 1,05 y 1,04. Los dos exactos son exponenciales, en N (enumeración) y en r (máscaras). El ajuste por máscaras es el menos fino (cociente 0,73–1,19 y factor 2,30 frente a 2,00): son tiempos de pocos milisegundos y no se aisló la causa de la diferencia.

![Variante B obligatoria con voraz variando B](../figuras/combinado__combinado_oblig_voraz__B.png)

![Variante B obligatoria exacta variando N](../figuras/combinado__combinado_oblig_exacta__N.png)

**Ruta crítica es lineal en n y en m.** Una sola constante c·(n+m) ajusta mal, porque procesar un nodo cuesta más que relajar una arista. Con dos constantes sobre los 12 puntos de ambos barridos, t ≈ 374 ns·n + 155 ns·m con R² = 0,9933.

![Ruta crítica: ajuste a·n + b·m](../figuras/dag__ruta_critica__conjunto.png)

**Las cotas de peor caso de los algoritmos por rondas son válidas, pero no ajustadas.** En el voraz con n fijo, multiplicar r por 32 multiplica el tiempo por 72 y no por 1024. La cota supone r rondas con conjuntos de tamaño r; en estas instancias el voraz termina en 4 a 12 rondas. Con el modelo fino, R² = 0,9996. El cociente respecto de la cota **decrece**, es decir, el tiempo crece más despacio que ella: la cota no se viola.

![Voraz de cobertura variando r: cota n·r² y modelo fino](../figuras/set_cover__cobertura_voraz__r.png)

En la heurística de la Variante C ocurre lo mismo y más marcado: el tiempo ni siquiera crece siempre con n (hay un máximo en n = 800), porque el número de pasos depende de cuántas etapas críticas caben en el presupuesto. El modelo fino lo explica.

![Heurística de la Variante C variando n](../figuras/dag__dag_heuristica__n.png)

### 6.5 Calidad de las soluciones

| Experimento | Instancias | Razón media | Razón máxima | Óptimas |
|---|---|---|---|---|
| Voraz, aleatorias | 280 | 1,019 | 1,333 | 91,8 % |
| Voraz ponderado A1, aleatorias | 280 | 1,064 | 1,467 | 54,6 % |
| Voraz, familia adversarial | 10 | 2,800 | 5,000 | 20 % |
| Heurística C frente al exacto | 320 | 1,013 | 1,282 | 80,9 % |
| Heurística B (λ) frente al exacto | 160 | 1,006 | 1,113 | 89,4 % |

La cota H_d no se violó en ninguna de las 570 comparaciones de cobertura. En la familia adversarial, con r = 2^(k+1) − 2, el óptimo es 2 y el voraz usa k conjuntos: la razón k/2 crece con log r hasta 5,0 con r = 2046 (H_r ≈ 8,2).

![Razón del voraz frente a la cota H_r](../figuras/razon_set_cover.png)

![Razón de las heurísticas de las variantes B y C](../figuras/razon_heuristicas.png)

### 6.6 Variante B: pérdida medida por cubrir con el voraz

Diseño: n = N ∈ {10, 20, 40, 80, 160}, r = 12, a_j ∈ [1, 9], 40 semillas por tamaño y B = a\* + ⌊holgura·Σc⌋ con holgura 0; 0,1; 0,25; 0,5 (800 ejecuciones).

| Holgura | El voraz no cabe en B | Cabe pero pierde tiempo | Pérdida media / máxima | Pérdida media sobre la reducción exacta |
|---|---|---|---|---|
| 0 | 41 % | 0 % | 0 / 0 | 0 % |
| 0,1 | 0 % | 36 % | 1,72 / 33 | 5,9 % |
| 0,25 | 0 % | 36 % | 0,94 / 9 | 1,8 % |
| 0,5 | 0 % | 24 % | 0,44 / 6 | 0,6 % |

| n (holgura > 0) | a\* medio | Exceso medio a_g − a\* | Pérdida media / máxima | Cota 1 media | Cota 2 media |
|---|---|---|---|---|---|
| 10 | 20,4 | 1,30 | 2,21 / 33 | 27,8 | 13,9 |
| 20 | 12,3 | 0,95 | 1,25 / 11 | 26,9 | 9,0 |
| 40 | 7,7 | 0,55 | 0,80 / 9 | 17,8 | 5,6 |
| 80 | 5,4 | 0,40 | 0,52 / 5 | 10,7 | 3,9 |
| 160 | 3,9 | 0,28 | 0,40 / 5 | 7,8 | 2,7 |

![Variante B: pérdida medida y cotas](../figuras/perdida_variante_b.png)

- Las dos cotas se cumplen en las 718 ejecuciones en que el voraz cabe.
- Lo típico es perder poco: el voraz paga en promedio 1,07·a\* (máximo 1,50) y no hay pérdida en el 74 % de las ejecuciones factibles.
- El peor caso existe: en una instancia con n = 10 se pierde toda la reducción de la solución exacta (33 unidades).
- Con presupuesto justo (holgura 0) el voraz no tiene solución en el 41 % de los casos.
- Que la pérdida baje al crecer n se debe al diseño (r fijo y N = n abaratan la cobertura); no es una propiedad general.
- Las cotas son holgadas en promedio porque son de peor caso; la cota 2 resultó más ajustada que la 1.

---

## 7. Casos de control (§7.1 a §7.3: el del docente, `entrada_G3_mochila_20_nodos`)

### 7.1 Lectura del archivo

Describe 20 etapas en serie (E01…E20), 12 categorías de riesgo (R01…R12) y, por etapa, los riesgos que cubre su auditoría completa y una o dos variaciones con costo. El lector (`experimentos/casos.py`) lo convierte a las instancias del núcleo sin tocar los algoritmos.

| Dato del archivo | Instancia |
|---|---|
| Duración, costo y reducción de cada etapa; presupuesto 72 | Parte 1 |
| Riesgos de la auditoría completa de cada etapa | Parte 2: n = 20, r = 12, sin costos |
| Cada variación de auditoría con su costo | Variante A1: 35 interacciones |
| Importancia de cada categoría; presupuesto conjunto 100 | Pesos w_k y B de la Variante B |
| Flujo (20 etapas, 19 precedencias, una cadena) | Variante C como contraste |

La Parte 2 y la A1 se reportan **por separado** y como Cobertura de Conjuntos estándar, sin restricciones entre interacciones, por lo que las cotas H_d se aplican directamente (d = 4, H_4 ≈ 2,08). Cada variación parcial está contenida en la auditoría completa de su etapa, así que usar las 35 variaciones sin costo daría el mismo óptimo de la Parte 2.

### 7.2 Resultados

| Problema | Solución | Valor | Óptimo | Tiempo |
|---|---|---|---|---|
| Parte 1 (DP) | Acelerar E02, E03, E04, E06, E08, E12; costo 72 de 72 | Duración 501 → 446 | 446 (DP exacta; coincide la fuerza bruta) | ≈ 99 µs |
| Parte 2 (voraz) | Auditar E01, E16, E06, E03 | 4 auditorías | 4 | ≈ 12 µs |
| Variante A1 (voraz ponderado) | E01 parcial; E12, E13, E11 completas; E18 parcial | Costo 25 | 24 | ≈ 26 µs |
| Variante B exacta (B = 100) | a\* = 24; acelerar E03, E04, E06, E08, E12, E16 con 76 | Duración 443 | Óptima | |
| Variante B con voraz | a_g = 25; acelerar E02, E03, E04, E06, E08, E10 con 75 | Duración 444 | | |
| Variante C (heurística) | Las mismas etapas de la Parte 1 | Duración 446 | | |

Los tiempos son la mediana de 7 repeticiones en el equipo de prueba.

### 7.3 Trazas

**Parte 2, voraz de cardinalidad:**

| Paso | Interacción | Categorías nuevas | Cubiertas | Pendientes |
|---|---|---|---|---|
| 1 | E01 | R01, R02, R03, R10 | 4 | 8 |
| 2 | E16 | R04, R05, R09, R12 | 8 | 4 |
| 3 | E06 | R07, R08, R11 | 11 | 1 |
| 4 | E03 | R06 | 12 | 0 |

El óptimo también es 4 (por ejemplo E02, E03, E04, E05): razón 1,00 ≤ H_4.

**Variante A1:** el óptimo de costo 24 es E07, E17 y E18 completas con E19 parcial; razón 25/24 = 1,04 ≤ H_4.

**Variante B:** el exceso de una unidad de auditoría del voraz cuesta una unidad de tiempo: es la diferencia entre las posiciones 76 y 75 de la última fila de la tabla.

**Variante C:** en una cadena todas las etapas están siempre en la ruta crítica, así que cada aceleración reduce la duración en su d_i completo y el problema es la mochila. La heurística coincide aquí con el óptimo, aunque no tiene esa garantía en general.

La traza completa, la tabla DP de 21 × 73 celdas y el tiempo de cada repetición están en `experimentos/resultados/casos/`.

### 7.4 Todos los casos de control

Cada caso se ejecuta con `python -m experimentos.correr_casos casos/<caso>.json`. Los tiempos son la mediana de 7 repeticiones.

| Caso | Semilla | Parte 1: duración (tiempo) | Parte 2: voraz / óptimo (tiempo) | A1: voraz / óptimo (tiempo) | Variantes B y C |
|---|---|---|---|---|---|
| `caso_01_etapa0` | a mano | 23 → 18 (5 µs) | 2 / 2 (4 µs) | | |
| `caso_02_trampa_voraz` | a mano | 59 → 36 (13 µs) | 3 / 2 (3 µs) | | |
| `caso_03_mediano` | 303 | 92 → 62 (29 µs) | 5 / 5 (9 µs) | | |
| `caso_04_costos_A1` | 404 | 108 → 67 (98 µs) | 3 / 3 (7 µs) | 10 / 9 (9 µs) | |
| `caso_05_grande` | 505 | 3170 → 1590 (39 ms) | 11 / sin exacto (750 µs) | | |
| `caso_06_variante_c_dag` | 606 | no aplica (ramas) | 3 / 3 (5 µs) | 16 / 12 (16 µs) | C: 56, exacto 50 |
| `caso_07_variante_b_conjunto` | 707 | 279 → 196 (32 µs) | 5 / 4 (14 µs) | 21 / 17 (46 µs) | B: 161 exacta, 162 voraz; C: 199 |
| `entrada_G3_mochila_20_nodos` | del docente | 501 → 446 (92 µs) | 4 / 4 (12 µs) | 25 / 24 (31 µs) | B: 443 exacta, 444 voraz; C: 446 |

El resultado completo y la traza de cada caso están en `experimentos/resultados/casos/<caso>.json` y `<caso>_traza.md`.

---

## 8. Implementación y reproducibilidad

El repositorio separa tres capas: `core/` (algoritmos puros, sin entrada ni salida), `experimentos/` (lectura de casos y única capa que mide) y `visualizacion/` (gráficas y aplicación; solo lee CSV). Las pruebas contrastan cada exacto contra la fuerza bruta en instancias pequeñas y el voraz contra su cota.

    pip install -r requirements.txt
    python -m pytest                        # pruebas automáticas
    python -m experimentos.correr_casos     # casos, con resultado, tiempo y traza
    python -m experimentos.correr_todo      # mediciones (CSV)
    python -m visualizacion.graficas        # figuras y tablas
    streamlit run visualizacion/app.py      # aplicación

El detalle de uso y del formato de entrada está en el Manual técnico.

---

## 9. Limitaciones

- Las series tienen 5 o 6 tamaños: identifican el orden de crecimiento, no estiman constantes con precisión. Entre corridas las constantes varían.
- Los tiempos absolutos dependen del equipo y de que el código es Python con ciclos explícitos; se valida la forma del crecimiento.
- El barrido en n del exacto por máscaras no ajusta bien a n·2^r (pendiente 1,33 frente a 1,0): la cota es válida pero no ajustada mientras pocas máscaras son alcanzables. Esa explicación se comprobó con un conteo aparte, que no está en los CSV.
- Para exhibir el peor caso n·r² del voraz haría falta una familia con unas r rondas y conjuntos de tamaño proporcional a r; las instancias medidas no la forman.
- Las heurísticas de la Variante B (λ) y de la Variante C no tienen factor de aproximación; hay contraejemplos (§5.5 y §5.6).
- La programación dinámica solo es práctica con B moderado.
- La NP-dureza fuerte de la Variante C se cita de la literatura y no se demuestra aquí.
- En la Variante A1 cada variación es independiente; otra instancia podría elegir dos variaciones de una etapa. Prohibirlo sería otro problema, sin la cota citada.
- Las instancias de los experimentos son sintéticas, con densidades fijas.

---

## 10. Conclusiones

- Las dos partes base son NP-difíciles de naturaleza distinta: la mochila en sentido débil, con un exacto pseudo-polinomial práctico; la cobertura en sentido fuerte, donde se recurre a un voraz con cota logarítmica esencialmente inmejorable.
- Las variantes no son extensiones gratuitas: con presupuesto conjunto, la separación en dos problemas es exacta solo si la cobertura se resuelve de forma exacta; con ramas, las ganancias dejan de ser aditivas y la mochila deja de aplicar.
- La medición confirma las deducciones ajustadas (n·B, exponenciales, n + m) y muestra con claridad dónde la cota de peor caso no describe el comportamiento observado.

---

## Referencias

1. R. M. Karp. *Reducibility among combinatorial problems.* En: Complexity of Computer Computations, Plenum Press, 1972, pp. 85–103.
2. D. S. Johnson. *Approximation algorithms for combinatorial problems.* Journal of Computer and System Sciences 9(3):256–278, 1974.
3. V. Chvátal. *A greedy heuristic for the set-covering problem.* Mathematics of Operations Research 4(3):233–235, 1979.
4. L. Lovász. *On the ratio of optimal integral and fractional covers.* Discrete Mathematics 13(4):383–390, 1975.
5. U. Feige. *A threshold of ln n for approximating set cover.* Journal of the ACM 45(4):634–652, 1998.
6. I. Dinur y D. Steurer. *Analytical approach to parallel repetition.* STOC 2014.
7. P. De, E. J. Dunne, J. B. Ghosh y C. E. Wells. *Complexity of the discrete time-cost tradeoff problem for project networks.* Operations Research 45(2):302–306, 1997.
8. M. R. Garey y D. S. Johnson. *Computers and Intractability: A Guide to the Theory of NP-Completeness.* W. H. Freeman, 1979.
9. T. H. Cormen, C. E. Leiserson, R. L. Rivest y C. Stein. *Introduction to Algorithms.* MIT Press.
