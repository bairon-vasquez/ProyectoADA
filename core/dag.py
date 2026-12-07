"""Variante C: flujo con etapas en paralelo (DAG).

Tamaño de la entrada: n = |V|, m = |E| y B. La duración del flujo es la de la
ruta más larga (ruta crítica) con pesos τ_i = t_i − d_i·x_i, entre una fuente y
un sumidero ficticios de duración 0.

Los comentarios "# O(.)" cuentan operaciones y coinciden con la deducción de
T(n, m) en docs/03_eficiencia_exactos.md. Ciclos explícitos, sin numpy.
"""

from __future__ import annotations

from dataclasses import dataclass, replace

from core.instancias import InstanciaDAG


@dataclass(frozen=True)
class PrepDAG:
    """Grafo preprocesado: orden topológico y listas de sucesores (se calcula una vez)."""

    orden: tuple[int, ...]
    sucesores: tuple[tuple[int, ...], ...]


@dataclass(frozen=True)
class RutaCritica:
    """Duración del flujo y una de sus rutas más largas (0-based, en orden de ejecución)."""

    longitud: int
    camino: tuple[int, ...]


@dataclass(frozen=True)
class SolucionDAG:
    """Resultado de una decisión de aceleración sobre el DAG.

    ``pasos[k] = (etapa, L)``: en el paso k de la heurística se aceleró ``etapa``
    y la ruta crítica pasó a durar ``L`` (vacío en el exacto).
    """

    aceleradas: tuple[int, ...]
    costo: int
    duracion: int
    duracion_inicial: int
    camino_inicial: tuple[int, ...]
    camino_final: tuple[int, ...]
    pasos: tuple[tuple[int, int], ...] = ()
    cambios: tuple[tuple[int, int, int], ...] = ()  # regla 1: (sale, entra, L)
    planes: tuple[tuple[tuple[int, ...], int, int], ...] = ()  # reglas 2 y 3: (aceleradas, costo, L)


def preparar_dag(n: int, aristas: tuple[tuple[int, int], ...]) -> PrepDAG:
    """Orden topológico por el algoritmo de Kahn. T(n, m) = O(n + m).

    Lanza ValueError si el grafo tiene un ciclo. No supone que los índices ya
    estén en orden topológico.
    """
    sucesores: list[list[int]] = [[] for _ in range(n)]  # O(n)
    grado_entrada = [0] * n  # O(n)
    for u, v in aristas:  # m iteraciones
        sucesores[u].append(v)  # O(1) amortizado
        grado_entrada[v] += 1  # O(1)
    orden = [i for i in range(n) if grado_entrada[i] == 0]  # O(n)
    cabeza = 0  # O(1)
    while cabeza < len(orden):  # cada nodo entra una sola vez: n iteraciones
        u = orden[cabeza]  # O(1)
        cabeza += 1  # O(1)
        for v in sucesores[u]:  # sumando sobre todos los u: m iteraciones en total
            grado_entrada[v] -= 1  # O(1)
            if grado_entrada[v] == 0:  # O(1)
                orden.append(v)  # O(1) amortizado
    # Total: O(n) + O(m) + O(n) + O(n + m) = O(n + m)
    if len(orden) != n:
        raise ValueError("el grafo tiene un ciclo")
    return PrepDAG(tuple(orden), tuple(tuple(s) for s in sucesores))


def ruta_critica(
    inst: InstanciaDAG, x: tuple[int, ...] | list[int], prep: PrepDAG | None = None
) -> RutaCritica:
    """Ruta más larga con pesos τ_i = t_i − d_i·x_i, por DP en orden topológico.

    ``fin[v]`` = duración de la ruta más larga que termina en v. La fuente
    ficticia conecta con todos los nodos (τ ≥ 0, así que no cambia el máximo) y
    el sumidero ficticio recibe de todos: L = max_v fin[v].
    T(n, m) = O(n + m) (más O(n + m) de ``preparar_dag`` si no se pasa ``prep``).
    """
    n = inst.n  # O(1)
    if prep is None:
        prep = preparar_dag(n, inst.aristas)  # O(n + m)
    if n == 0:
        return RutaCritica(0, ())
    tau = [inst.t[i] - inst.d[i] * x[i] for i in range(n)]  # n iteraciones, O(1) c/u
    fin = list(tau)  # O(n): ruta que empieza en el propio nodo
    padre = [-1] * n  # O(n)
    for u in prep.orden:  # n iteraciones
        for v in prep.sucesores[u]:  # sumando sobre todos los u: m iteraciones en total
            candidato = fin[u] + tau[v]  # O(1)
            if candidato > fin[v]:  # O(1)
                fin[v] = candidato
                padre[v] = u
    # DP: O(n) + O(m)
    fin_nodo = 0  # O(1)
    for v in range(1, n):  # sumidero ficticio: máximo de fin, n − 1 iteraciones
        if fin[v] > fin[fin_nodo]:  # O(1)
            fin_nodo = v
    camino: list[int] = []
    v = fin_nodo
    while v != -1:  # a lo sumo n iteraciones
        camino.append(v)
        v = padre[v]
    camino.reverse()  # O(n)
    # Total: O(n + m)
    return RutaCritica(fin[fin_nodo], tuple(camino))


def _armar_solucion(
    inst: InstanciaDAG,
    x: list[int],
    prep: PrepDAG,
    inicial: RutaCritica,
    pasos: tuple[tuple[int, int], ...] = (),
) -> SolucionDAG:
    final = ruta_critica(inst, x, prep)  # O(n + m)
    aceleradas = tuple(i for i in range(inst.n) if x[i] == 1)
    return SolucionDAG(
        aceleradas=aceleradas,
        costo=sum(inst.c[i] for i in aceleradas),
        duracion=final.longitud,
        duracion_inicial=inicial.longitud,
        camino_inicial=inicial.camino,
        camino_final=final.camino,
        pasos=pasos,
    )


def dag_exacto(inst: InstanciaDAG) -> SolucionDAG:
    """Exacto por fuerza bruta: 2^n vectores x, se queda con el de menor L(x) y costo ≤ B.

    T(n, m) = O(2^n · (n + m)): por máscara, O(n) para el costo y O(n + m) para L(x)
    (el orden topológico se calcula una sola vez fuera del ciclo).
    """
    n = inst.n  # O(1)
    prep = preparar_dag(n, inst.aristas)  # O(n + m), una sola vez
    inicial = ruta_critica(inst, [0] * n, prep)  # O(n + m)
    mejor_x = [0] * n
    mejor_l = inicial.longitud  # la máscara 0 siempre es factible
    for mascara in range(1 << n):  # 2^n iteraciones
        x = [(mascara >> i) & 1 for i in range(n)]  # O(n)
        costo = 0
        for i in range(n):  # O(n)
            costo += inst.c[i] * x[i]
        if costo <= inst.B:  # O(1)
            longitud = ruta_critica(inst, x, prep).longitud  # O(n + m)
            if longitud < mejor_l:  # O(1)
                mejor_l = longitud
                mejor_x = x
    return _armar_solucion(inst, mejor_x, prep, inicial)


def _candidatas(inst: InstanciaDAG, x: list[int], camino: tuple[int, ...],
                restante: int, permitidas: range) -> list[int]:
    """Las DOS etapas de la ruta crítica con mejor d_i/c_i que caben. T = O(n).

    Comparación por productos cruzados; en empate gana la que va antes en la ruta.
    """
    mejores: list[int] = []
    for i in camino:  # ≤ n iteraciones
        if x[i] == 0 and inst.d[i] > 0 and inst.c[i] <= restante and i in permitidas:  # O(1)
            k = 0
            while k < len(mejores) and inst.d[i] * inst.c[mejores[k]] <= inst.d[mejores[k]] * inst.c[i]:  # ≤ 2
                k += 1
            mejores.insert(k, i)  # O(1): la lista tiene a lo sumo 3
            del mejores[2:]
    return mejores


def _voraz(inst: InstanciaDAG, prep: PrepDAG, permitidas: range):
    """Heurística entregada, restringida a ``permitidas``. T(n, m) = O(n·(n+m))."""
    x = [0] * inst.n  # O(n)
    restante = inst.B  # O(1)
    ruta = ruta_critica(inst, x, prep)  # O(n + m)
    pasos: list[tuple[int, int]] = []
    while True:  # ≤ n iteraciones: cada una acelera una etapa nueva
        mejores = _candidatas(inst, x, ruta.camino, restante, permitidas)  # O(n)
        if not mejores:
            break
        x[mejores[0]] = 1  # O(1)
        restante -= inst.c[mejores[0]]  # O(1)
        ruta = ruta_critica(inst, x, prep)  # O(n + m): la ruta crítica puede cambiar
        pasos.append((mejores[0], ruta.longitud))
    return x, restante, tuple(pasos)  # n · O(n + m)


def _resumen(inst: InstanciaDAG, x: list[int], L: int) -> tuple[tuple[int, ...], int, int]:
    aceleradas = tuple(i for i in range(inst.n) if x[i] == 1)
    return aceleradas, sum(inst.c[i] for i in aceleradas), L


def dag_heuristica(inst: InstanciaDAG, regla: int = 0) -> SolucionDAG:
    """Heurística iterativa: acelerar en la ruta crítica la etapa con mejor d_i/c_i y recalcular.

    ``regla`` cambia cómo se elige la etapa (sustentación individual):

    - 0: la heurística entregada. T = O(n·(n+m)).
    - 1: sobre el plan voraz, quitar una etapa acelerada y poner otra de la ruta crítica
      que quepa en B; se acepta si la duración baja, hasta que ningún cambio la baje.
      Cada pasada prueba ≤ n² cambios de O(n+m) y hay k mejoras, k ≤ Σd_i (L es entera
      y baja en cada una): T = O((k+1)·n²·(n+m)).
    - 2: se siguen DOS planes. En cada paso cada plan se extiende con sus dos etapas de
      mejor d_i/c_i y sobreviven los dos de menor (duración, costo). ≤ n pasos, ≤ 4
      extensiones de O(n+m): T = O(n·(n+m)).
    - 3: las etapas se parten en dos mitades por índice; la heurística corre en cada una
      con todo B y se devuelve la de menor duración. T = O(n·(n+m)).

    Ninguna tiene garantía de optimalidad.
    """
    if regla not in (0, 1, 2, 3):
        raise ValueError("regla debe ser 0, 1, 2 o 3")
    n = inst.n  # O(1)
    prep = preparar_dag(n, inst.aristas)  # O(n + m)
    inicial = ruta_critica(inst, [0] * n, prep)  # O(n + m)
    todas = range(n)
    cambios: list[tuple[int, int, int]] = []
    planes: list[tuple[tuple[int, ...], int, int]] = []

    if regla in (0, 1):
        x, restante, pasos = _voraz(inst, prep, todas)  # O(n·(n+m))

    if regla == 1:
        mejoro = True
        while mejoro:  # k + 1 pasadas
            mejoro = False
            ruta = ruta_critica(inst, x, prep)  # O(n + m)
            for sale in [i for i in todas if x[i] == 1]:  # ≤ n
                for entra in ruta.camino:  # ≤ n
                    if x[entra] == 1 or inst.c[entra] > restante + inst.c[sale]:  # O(1)
                        continue
                    x[sale], x[entra] = 0, 1  # O(1): probar el cambio
                    L = ruta_critica(inst, x, prep).longitud  # O(n + m)
                    if L < ruta.longitud:  # se acepta
                        restante += inst.c[sale] - inst.c[entra]
                        cambios.append((sale, entra, L))
                        mejoro = True
                        break
                    x[sale], x[entra] = 1, 0  # O(1): deshacer
                if mejoro:
                    break

    elif regla == 2:
        # Un plan es (L, costo, x, pasos).
        haz = [(inicial.longitud, 0, [0] * n, ())]
        while True:  # ≤ n pasos
            nuevos = []
            extendido = False
            for L, costo, xp, pp in haz:  # ≤ 2 planes
                ruta = ruta_critica(inst, xp, prep)  # O(n + m)
                mejores = _candidatas(inst, xp, ruta.camino, inst.B - costo, todas)  # O(n)
                if not mejores:  # plan terminado: sigue compitiendo
                    nuevos.append((L, costo, xp, pp))
                    continue
                for i in mejores:  # ≤ 2
                    y = list(xp)  # O(n)
                    y[i] = 1
                    Ly = ruta_critica(inst, y, prep).longitud  # O(n + m)
                    nuevos.append((Ly, costo + inst.c[i], y, pp + ((i, Ly),)))
                    extendido = True
            nuevos.sort(key=lambda q: (q[0], q[1]))  # ≤ 4 elementos: O(1) comparaciones
            haz = []
            for q in nuevos:  # los dos mejores planes DISTINTOS
                if len(haz) < 2 and all(q[2] != h[2] for h in haz):  # O(n)
                    haz.append(q)
            if not extendido:
                break
        planes = [_resumen(inst, q[2], q[0]) for q in haz]
        x, pasos = haz[0][2], haz[0][3]

    elif regla == 3:
        resultados = []
        for mitad in (range(n // 2), range(n // 2, n)):  # 2 corridas de O(n·(n+m))
            xm, _, pm = _voraz(inst, prep, mitad)
            L = ruta_critica(inst, xm, prep).longitud
            planes.append(_resumen(inst, xm, L))
            resultados.append((L, planes[-1][1], len(resultados), xm, pm))
        _, _, _, x, pasos = min(resultados)

    sol = _armar_solucion(inst, x, prep, inicial, pasos)
    return replace(sol, cambios=tuple(cambios), planes=tuple(planes))
