"""Ejecutor de casos: resultado, tiempo y traza POR CASO (Parte 1, Parte 2 y variantes A1, B y C).

Para cada caso JSON (formato en ``experimentos/casos.py``) escribe en la carpeta de salida:
  <id>.json        resultado + tiempo + traza (máquina-legible)
  <id>_traza.md    la misma traza en texto legible
  <id>_dp.csv      la tabla DP completa, DP[i][b] (si cabe: ≤ 5000 celdas)
  <id>_tiempos.csv el tiempo de cada repetición, en el formato de medir.COLUMNAS
y al final ``resumen_casos.csv`` con una fila por caso.

La lógica de los algoritmos NO se edita ni se envuelve: se llama a ``core`` tal cual y solo se mide
el tiempo (mediana de R repeticiones tras 1 calentamiento) y se registran las decisiones.

Uso:
    python -m experimentos.correr_casos                       # todos los casos de casos/
    python -m experimentos.correr_casos casos/caso_01_etapa0.json
    python -m experimentos.correr_casos casos/ --repeticiones 11 --salida mi_salida/
Los índices de la salida están en BASE 1 (igual que la entrada).
"""

from __future__ import annotations

import argparse
import csv
import json
import shutil
import statistics
import sys
from pathlib import Path
from typing import Any

from core.combinado import combinado_cobertura_obligatoria_mascaras, evaluar_combinada
from core.dag import dag_exacto, dag_heuristica
from core.instancias import InstanciaCombinada, InstanciaDAG, InstanciaMochila, InstanciaSetCover
from core.mochila import construir_tabla_dp, mochila_dp, mochila_fuerza_bruta, reconstruir_etapas
from core.set_cover import (
    cobertura_exacta,
    cobertura_exacta_mascaras,
    cobertura_exacta_ponderada,
    cobertura_voraz,
    cobertura_voraz_ponderada,
    numero_armonico,
)
from experimentos.casos import Caso, CasoInvalido, cargar_caso, listar_casos
from experimentos.medir import RESULTADOS, escribir_csv, medir

RAIZ = Path(__file__).resolve().parent.parent
CASOS = RAIZ / "casos"
SALIDA = RESULTADOS / "casos"

MAX_CELDAS_TABLA = 5000  # la tabla DP completa se guarda en el JSON solo si cabe
MAX_N_FUERZA_BRUTA = 20  # verificación contra la fuerza bruta (2^n; n = 20 tarda ≈ 1 s)
MAX_N_EXACTO_SC = 16  # verificación contra el exacto de Set Cover (2^N / subconjuntos)
MAX_R_MASCARAS = 20  # el exacto por máscaras cuesta O(N·2^r): con r ≤ 20 son ≤ ~10^6 pasos por opción
MAX_N_DAG_EXACTO = 16  # verificación de la heurística del DAG contra el exacto (2^n · (n + m))


def _tiempos(tiempos: list[float]) -> dict[str, Any]:
    return {"tiempo_s": statistics.median(tiempos), "tiempo_min_s": min(tiempos),
            "tiempo_max_s": max(tiempos), "repeticiones": len(tiempos), "tiempos_s": list(tiempos)}


# ------------------------------------------------------------------------------ Parte 1

def _reconstruccion(inst: InstanciaMochila, tabla: list[list[int]]) -> list[dict[str, Any]]:
    """Decisión de cada etapa al recorrer la tabla desde DP[n][B] (mismo criterio que ``core``)."""
    b = inst.B
    pasos = []
    for i in range(inst.n, 0, -1):
        con, sin = tabla[i][b], tabla[i - 1][b]
        acelerar = con != sin
        # las dos opciones que compara la recurrencia: no acelerar (sin) o acelerar (si c_i ≤ b)
        al_acelerar = tabla[i - 1][b - inst.c[i - 1]] + inst.d[i - 1] if inst.c[i - 1] <= b else None
        pasos.append({"etapa": i, "presupuesto_b": b, "dp_i_b": con, "dp_i_1_b": sin, "dp_acelerando_i": al_acelerar,
                      "decision": "acelerar" if acelerar else "no acelerar",
                      "presupuesto_siguiente": b - inst.c[i - 1] if acelerar else b})
        if acelerar:
            b -= inst.c[i - 1]
    return pasos


def resolver_parte1(inst: InstanciaMochila, repeticiones: int) -> dict[str, Any]:
    tiempos, sol = medir(lambda: mochila_dp(inst), repeticiones)  # DP completa + reconstrucción
    tabla = construir_tabla_dp(inst)  # solo para la traza (no se mide)
    recon = _reconstruccion(inst, tabla)
    elegidas = [p["etapa"] for p in recon if p["decision"] == "acelerar"][::-1]
    assert tuple(e - 1 for e in elegidas) == sol.etapas == reconstruir_etapas(inst, tabla)
    suma_t = sum(inst.t)
    etapas = [{"etapa": i + 1, "t": inst.t[i], "c": inst.c[i], "d": inst.d[i],
               "acelerada": i in sol.etapas, "t_final": inst.t[i] - (inst.d[i] if i in sol.etapas else 0)}
              for i in range(inst.n)]
    res: dict[str, Any] = {
        "entrada": {"n": inst.n, "B": inst.B},
        "resultado": {"etapas_aceleradas": [i + 1 for i in sol.etapas], "costo_usado": sol.costo,
                      "presupuesto": inst.B, "reduccion": sol.reduccion,
                      "duracion_inicial": suma_t, "duracion_final": sol.duracion},
        "complejidad": "T(n, B) = O(n·B), pseudo-polinomial",
        "celdas_dp": (inst.n + 1) * (inst.B + 1),
        **_tiempos(tiempos),
        "traza": {"etapas": etapas, "reconstruccion": recon},
    }
    if (inst.n + 1) * (inst.B + 1) <= MAX_CELDAS_TABLA:
        res["traza"]["tabla_dp"] = tabla
    else:
        res["traza"]["tabla_dp_omitida"] = (
            f"la tabla tiene {(inst.n + 1) * (inst.B + 1)} celdas (> {MAX_CELDAS_TABLA}); "
            "se conserva la reconstrucción completa")
    if inst.n <= MAX_N_FUERZA_BRUTA:
        fb = mochila_fuerza_bruta(inst)
        res["verificacion"] = {"metodo": "fuerza bruta (2^n)", "reduccion_optima": fb.reduccion,
                               "coincide": fb.reduccion == sol.reduccion}
    else:
        res["verificacion"] = {"metodo": "fuerza bruta", "omitida": f"n = {inst.n} > {MAX_N_FUERZA_BRUTA}"}
    return res


# ------------------------------------------------------------------------------ Parte 2

def resolver_cobertura(inst: InstanciaSetCover, ponderado: bool, repeticiones: int) -> dict[str, Any]:
    """Parte 2 (``ponderado=False``: mínima cantidad) o Variante A1 (``ponderado=True``: mínimo costo).

    En ambas es Set Cover estándar, sin restricciones entre interacciones: así la cota H_d se aplica tal cual.
    """
    voraz_fn = cobertura_voraz_ponderada if ponderado else cobertura_voraz
    exacto_fn = cobertura_exacta_ponderada if ponderado else cobertura_exacta
    tiempos, sol = medir(lambda: voraz_fn(inst), repeticiones)  # incluye la factibilidad previa O(n·r)
    d = max(len(s) for s in inst.conjuntos)
    base: dict[str, Any] = {
        "entrada": {"interacciones": inst.n, "categorias": inst.r,
                    "variante": "A1 (costos)" if ponderado else "Parte 2", "d": d},
        "complejidad": "factibilidad O(n·r); T(n, r) = O(n·r·min(n, r))",
        "cota": "G ≤ H_d · óptimo" + (" (Chvátal, 1979)" if ponderado else " (Johnson 1974; Chvátal 1979)"),
        "H_d": numero_armonico(d), "H_r": numero_armonico(inst.r),
        **_tiempos(tiempos),
    }
    if sol is None:
        return {**base, "factible": False,
                "resultado": {"mensaje": "sin solución: alguna categoría no la cubre ninguna interacción"}}
    pasos, cubiertas = [], set()
    costo_acum = 0
    for k, (j, nuevas) in enumerate(sol.pasos, start=1):
        cubiertas |= set(nuevas)
        costo_acum += inst.a[j]
        paso = {"paso": k, "interaccion": j + 1, "categorias_nuevas": [c + 1 for c in nuevas],
                "n_nuevas": len(nuevas), "costo_a": inst.a[j], "costo_acumulado": costo_acum,
                "categorias_cubiertas": len(cubiertas), "categorias_pendientes": inst.r - len(cubiertas)}
        if ponderado:
            paso["razon_a_sobre_nuevas"] = inst.a[j] / len(nuevas)
        pasos.append(paso)
    res = {**base, "factible": True,
           "resultado": {"interacciones_auditadas": sorted(j + 1 for j in sol.indices),
                         "orden_de_eleccion": [j + 1 for j in sol.indices],
                         "cantidad": sol.tamano, "costo_total": sol.costo,
                         "categorias_cubiertas": len(cubiertas), "categorias_totales": inst.r,
                         "cobertura_completa": len(cubiertas) == inst.r},
           "traza": {"pasos": pasos}}
    if inst.n <= MAX_N_EXACTO_SC:
        ex, metodo = exacto_fn(inst), "exacto por fuerza bruta"
    elif inst.r <= MAX_R_MASCARAS:  # O(n·2^r); con a_j = 1 el costo mínimo es la cantidad mínima
        ex = cobertura_exacta_mascaras(inst)
        metodo = f"exacto por DP sobre máscaras de categorías, O(n·2^r) con r = {inst.r}"
    else:
        ex, metodo = None, ""
    if ex is not None:
        medida = sol.costo if ponderado else sol.tamano
        opt = ex.costo if ponderado else ex.tamano
        res["verificacion"] = {"metodo": metodo, "optimo": opt,
                               "optimo_interacciones": sorted(j + 1 for j in ex.indices),
                               "razon_voraz_sobre_optimo": medida / opt,
                               "cumple_cota_Hd": medida <= numero_armonico(d) * opt + 1e-9}
    else:
        res["verificacion"] = {"metodo": "exacto",
                               "omitida": f"n = {inst.n} > {MAX_N_EXACTO_SC} y r = {inst.r} > {MAX_R_MASCARAS}"}
    return res


# --------------------------------------------------------------------------- Variante B

def resolver_variante_b(caso: Caso, a1: dict[str, Any], repeticiones: int) -> dict[str, Any]:
    """Presupuesto conjunto: la auditoría cubre todo y lo que sobra acelera (cobertura obligatoria).

    Exacta: a* (mínimo costo de cubrir) y luego la DP con B − a*. Con el voraz: costo a_g ≤ H_d·a* y la DP
    con B − a_g; la diferencia de duración es lo que se pierde por el exceso de auditoría.
    """
    cob, ch, presupuesto = caso.cobertura_costos, caso.mochila, caso.presupuesto_conjunto
    inst = InstanciaCombinada(cadena=ch, cobertura=cob, B=presupuesto, lam=1)
    out: dict[str, Any] = {"presupuesto_conjunto": presupuesto,
                           "complejidad": "T = T_cobertura + O(n·B); exacto por máscaras O(N·2^r), voraz O(N·r·min(N, r))"}

    def describir(sol, extra: dict[str, Any]) -> dict[str, Any]:
        audit = sum(cob.a[j] for j in sol.interacciones)
        return {"interacciones_auditadas": [j + 1 for j in sol.interacciones], "costo_auditoria": audit,
                "presupuesto_para_acelerar": presupuesto - audit,
                "etapas_aceleradas": [i + 1 for i in sol.etapas],
                "costo_total": sol.costo, "duracion_final": sol.duracion,
                "reduccion": sum(ch.t) - sol.duracion, **extra}

    exacta = None
    if cob.r <= MAX_R_MASCARAS:
        tiempos, exacta = medir(lambda: combinado_cobertura_obligatoria_mascaras(inst), repeticiones)
        out["exacta"] = describir(exacta, _tiempos(tiempos)) if exacta else {"mensaje": "infactible: sin cobertura o a* > B"}
    else:
        out["exacta"] = {"omitida": f"r = {cob.r} > {MAX_R_MASCARAS}"}
    if not a1.get("factible"):
        return out
    elegidas = tuple(j - 1 for j in a1["resultado"]["orden_de_eleccion"])
    audit_g = sum(cob.a[j] for j in elegidas)
    if audit_g > presupuesto:
        out["voraz"] = {"mensaje": f"la cobertura voraz cuesta {audit_g} > B conjunto {presupuesto}"}
        return out
    cadena = InstanciaMochila(t=ch.t, c=ch.c, d=ch.d, B=presupuesto - audit_g)
    tiempos, mochila = medir(lambda: mochila_dp(cadena), repeticiones)
    voraz = evaluar_combinada(inst, mochila.etapas, elegidas)
    out["voraz"] = describir(voraz, {"tiempo_mochila_s": statistics.median(tiempos),
                                     "nota": "el tiempo del voraz de cobertura está en variante_a1"})
    if exacta is not None:
        out["comparacion"] = {
            "a_estrella": sum(cob.a[j] for j in exacta.interacciones), "a_voraz": audit_g,
            "razon_a_voraz_sobre_a_estrella": audit_g / sum(cob.a[j] for j in exacta.interacciones),
            "duracion_exacta": exacta.duracion, "duracion_voraz": voraz.duracion,
            "tiempo_perdido_por_exceso_de_auditoria": voraz.duracion - exacta.duracion}
    return out


# ----------------------------------------------------------------------------- por caso

def resolver_variante_c(caso: Caso, repeticiones: int) -> dict[str, Any]:
    """Flujo como DAG (heurística: acelerar en la ruta crítica la etapa de mejor d_i/c_i y recalcular).

    Si el flujo es una cadena, su duración óptima es la de la Mochila, y se comprueba que la heurística coincida.
    """
    ch = caso.mochila
    inst = InstanciaDAG(t=ch.t, c=ch.c, d=ch.d, aristas=caso.aristas, B=ch.B)
    tiempos, sol = medir(lambda: dag_heuristica(inst), repeticiones)
    out: dict[str, Any] = {
        "entrada": {"n": inst.n, "m": inst.m, "B": inst.B, "es_cadena": caso.es_cadena},
        "complejidad": "T(n, m) = O(n·(n+m)); sin garantía de optimalidad (docs/04)",
        "resultado": {"etapas_aceleradas": [i + 1 for i in sol.aceleradas], "costo_usado": sol.costo,
                      "duracion_inicial": sol.duracion_inicial, "duracion_final": sol.duracion,
                      "ruta_critica_inicial": [i + 1 for i in sol.camino_inicial],
                      "ruta_critica_final": [i + 1 for i in sol.camino_final]},
        "traza": {"pasos": [{"paso": k, "etapa": i + 1, "ruta_critica_tras": L}
                            for k, (i, L) in enumerate(sol.pasos, start=1)]},
        **_tiempos(tiempos),
    }
    out["reglas"] = []
    for regla in (1, 2, 3):  # sustentación individual: misma instancia, otra forma de elegir
        t_regla, s = medir(lambda: dag_heuristica(inst, regla), repeticiones)
        out["reglas"].append({
            "regla": regla, "etapas_aceleradas": [i + 1 for i in s.aceleradas], "costo_usado": s.costo,
            "duracion_final": s.duracion, "cambios": [[a + 1, b + 1, L] for a, b, L in s.cambios],
            "planes": [[[i + 1 for i in ac], c, L] for ac, c, L in s.planes], **_tiempos(t_regla)})
    if caso.es_cadena:
        mochila = mochila_dp(ch)
        out["verificacion"] = {"metodo": "Mochila (óptimo en una cadena)", "duracion_optima": mochila.duracion,
                               "coincide": sol.duracion == mochila.duracion}
    elif inst.n <= MAX_N_DAG_EXACTO:
        ex = dag_exacto(inst)
        out["verificacion"] = {"metodo": "exacto por enumeración (2^n)", "duracion_optima": ex.duracion,
                               "coincide": sol.duracion == ex.duracion}
    else:
        out["verificacion"] = {"metodo": "exacto", "omitida": f"n = {inst.n} > {MAX_N_DAG_EXACTO}"}
    return out


def resolver_caso(caso: Caso, repeticiones: int = 7) -> dict[str, Any]:
    out: dict[str, Any] = {"id": caso.id, "descripcion": caso.descripcion}
    if caso.mochila is not None:
        if caso.es_cadena:
            out["parte1"] = resolver_parte1(caso.mochila, repeticiones)
        else:  # en un DAG la duración no es Σt − Σd: la Mochila no aplica, resuelve la Variante C
            out["parte1"] = {"omitida": "el flujo no es una cadena en serie; la duración es la ruta crítica "
                                        "(ver variante_c)"}
        if caso.aristas:
            out["variante_c"] = resolver_variante_c(caso, repeticiones)
    if caso.cobertura is not None:
        out["parte2"] = resolver_cobertura(caso.cobertura, False, repeticiones)
    if caso.cobertura_costos is not None:
        out["variante_a1"] = resolver_cobertura(caso.cobertura_costos, True, repeticiones)
    if (caso.presupuesto_conjunto is not None and caso.mochila is not None and caso.cobertura_costos is not None
            and caso.es_cadena):
        out["variante_b"] = resolver_variante_b(caso, out["variante_a1"], repeticiones)
    if caso.nombres_etapas or caso.nombres_interacciones:  # ids originales del archivo (E01, "E03 parcial", R01)
        out["nombres"] = {"etapas": list(caso.nombres_etapas), "interacciones": list(caso.nombres_interacciones),
                          "variaciones": list(caso.nombres_variaciones), "categorias": list(caso.nombres_categorias)}
        _anotar_nombres(out)
    return out


def _nom(res: dict[str, Any], clave: str, i: int) -> str:
    """Nombre original del elemento i (base 1) o el propio número si el caso no trae nombres."""
    nombres = res.get("nombres", {}).get(clave) or []
    return nombres[i - 1] if nombres else str(i)


def _anotar_nombres(res: dict[str, Any]) -> None:
    """Agrega listas con los ids originales junto a las de índices (los índices se conservan)."""
    for clave in ("parte1", "variante_c"):
        r = res.get(clave, {}).get("resultado")
        if r:
            r["etapas_aceleradas_nombres"] = [_nom(res, "etapas", i) for i in r["etapas_aceleradas"]]
    r = res.get("variante_c", {}).get("resultado")
    if r:
        r["ruta_critica_inicial_nombres"] = [_nom(res, "etapas", i) for i in r["ruta_critica_inicial"]]
        r["ruta_critica_final_nombres"] = [_nom(res, "etapas", i) for i in r["ruta_critica_final"]]
    for clave, nombres in (("parte2", "interacciones"), ("variante_a1", "variaciones")):
        if res.get(clave, {}).get("factible"):
            r, v = res[clave]["resultado"], res[clave]["verificacion"]
            r["interacciones_auditadas_nombres"] = [_nom(res, nombres, j) for j in r["interacciones_auditadas"]]
            if "optimo_interacciones" in v:
                v["optimo_interacciones_nombres"] = [_nom(res, nombres, j) for j in v["optimo_interacciones"]]
    for clave in ("exacta", "voraz"):
        s = res.get("variante_b", {}).get(clave, {})
        if "etapas_aceleradas" in s:
            s["etapas_aceleradas_nombres"] = [_nom(res, "etapas", i) for i in s["etapas_aceleradas"]]
            s["interacciones_auditadas_nombres"] = [_nom(res, "variaciones", j) for j in s["interacciones_auditadas"]]


def _lista_n(res: dict[str, Any], clave: str, xs) -> str:
    return _lista(_nom(res, clave, x) for x in xs) if xs else "∅"


def _lista(xs) -> str:
    return "{" + ", ".join(str(x) for x in xs) + "}" if xs else "∅"


def _traza_cobertura(res: dict[str, Any], sec: dict[str, Any], titulo: str, nombres: str,
                     ponderado: bool) -> list[str]:
    """Sección de la traza de un voraz de cobertura (Parte 2 o Variante A1)."""
    e = sec["entrada"]
    L = [f"## {titulo}", "",
         f"- Entrada: n = {e['interacciones']} interacciones, r = {e['categorias']} categorías (d = {e['d']}).",
         f"- Tiempo: **{sec['tiempo_s']:.6f} s** (mediana de {sec['repeticiones']} repeticiones). "
         f"{sec['complejidad']}."]
    if not sec["factible"]:
        return L + ["", "**" + sec["resultado"]["mensaje"] + "**", ""]
    r, v = sec["resultado"], sec["verificacion"]
    L += [f"- **Interacciones auditadas: {_lista_n(res, nombres, r['interacciones_auditadas'])}** "
          f"(orden de elección: {', '.join(_nom(res, nombres, j) for j in r['orden_de_eleccion'])}) · "
          f"cantidad {r['cantidad']}" + (f" · costo total {r['costo_total']}." if ponderado else "."),
          f"- Cobertura: {r['categorias_cubiertas']}/{r['categorias_totales']} categorías "
          f"({'completa' if r['cobertura_completa'] else 'INCOMPLETA'}).",
          f"- Cota: {sec['cota']} · H_d = {sec['H_d']:.3f} · H_r = {sec['H_r']:.3f}."]
    if "optimo" in v:
        L.append(f"- Verificación con {v['metodo']}: óptimo = {v['optimo']} "
                 f"({_lista_n(res, nombres, v['optimo_interacciones'])}); "
                 f"razón voraz/óptimo = {v['razon_voraz_sobre_optimo']:.3f}; "
                 f"{'cumple' if v['cumple_cota_Hd'] else 'NO cumple'} la cota H_d.")
    else:
        L.append(f"- Verificación omitida ({v['omitida']}).")
    extra = ["costo a", "a/nuevas", "costo acumulado"] if ponderado else []
    cabecera = ["paso", "interacción", "categorías nuevas", "#nuevas", *extra, "cubiertas", "pendientes"]
    L += ["", "### Elecciones del voraz", "", "| " + " | ".join(cabecera) + " |", "|" + "---|" * len(cabecera)]
    for q in sec["traza"]["pasos"]:
        costo = [q["costo_a"], f"{q['razon_a_sobre_nuevas']:.3f}", q["costo_acumulado"]] if ponderado else []
        fila = [q["paso"], _nom(res, nombres, q["interaccion"]), _lista_n(res, "categorias", q["categorias_nuevas"]),
                q["n_nuevas"], *costo, q["categorias_cubiertas"], q["categorias_pendientes"]]
        L.append("| " + " | ".join(str(x) for x in fila) + " |")
    return L + [""]


def traza_markdown(res: dict[str, Any]) -> str:
    L = [f"# Traza del caso `{res['id']}`", ""]
    if res["descripcion"]:
        L += [res["descripcion"], ""]
    p1 = res.get("parte1")
    if p1 and "omitida" in p1:
        L += ["## Parte 1 — Aceleración de la cadena (Mochila 0/1)", "", f"- Omitida: {p1['omitida']}.", ""]
    elif p1:
        r = p1["resultado"]
        L += ["## Parte 1 — Aceleración de la cadena (Mochila 0/1)", "",
              f"- Entrada: n = {p1['entrada']['n']} etapas, presupuesto B = {p1['entrada']['B']}.",
              f"- **Etapas aceleradas: {_lista_n(res, 'etapas', r['etapas_aceleradas'])}** · costo {r['costo_usado']} / {r['presupuesto']}",
              f"- Duración: {r['duracion_inicial']} → **{r['duracion_final']}** (reducción {r['reduccion']}).",
              f"- Tiempo: **{p1['tiempo_s']:.6f} s** (mediana de {p1['repeticiones']} repeticiones; "
              f"mín {p1['tiempo_min_s']:.6f}, máx {p1['tiempo_max_s']:.6f}). {p1['complejidad']}; "
              f"{p1['celdas_dp']} celdas.", ""]
        v = p1["verificacion"]
        L += [("- Verificación con " + v["metodo"] + ": " +
               ("reducción óptima " + str(v["reduccion_optima"]) + (" ✔ coincide" if v["coincide"] else " ✘ NO coincide"))
               if "coincide" in v else f"- Verificación omitida ({v['omitida']})."), "",
              "### Etapas y costos", "", "| etapa | t | c | d | ¿acelerada? | t final |", "|---|---|---|---|---|---|"]
        L += [f"| {_nom(res, 'etapas', e['etapa'])} | {e['t']} | {e['c']} | {e['d']} | {'sí' if e['acelerada'] else 'no'} | {e['t_final']} |"
              for e in p1["traza"]["etapas"]]
        tabla = p1["traza"].get("tabla_dp")
        L += ["", "### Estados de la DP: DP[i][b] = máxima reducción con las primeras i etapas y presupuesto b", ""]
        if tabla is not None and len(tabla[0]) <= 26:
            cab = "| i \\ b | " + " | ".join(str(b) for b in range(len(tabla[0]))) + " |"
            L += [cab, "|" + "---|" * (len(tabla[0]) + 1)]
            L += [f"| {i} | " + " | ".join(str(v) for v in fila) + " |" for i, fila in enumerate(tabla)]
        elif tabla is not None:
            L.append(f"(tabla de {len(tabla)}×{len(tabla[0])} guardada completa en el JSON, campo `traza.tabla_dp`)")
        else:
            L.append("(tabla omitida por tamaño: " + p1["traza"]["tabla_dp_omitida"] + ")")
        L += ["", "### Reconstrucción (de DP[n][B] hacia atrás)", "",
              "Se compara no acelerar la etapa i (DP[i−1][b]) con acelerarla (DP[i−1][b−c_i] + d_i, solo si c_i ≤ b) "
              "y se queda el mayor:", "",
              "| etapa i | b | sin acelerar: DP[i−1][b] | acelerando: DP[i−1][b−c_i]+d_i | DP[i][b] | decisión | b siguiente |",
              "|---|---|---|---|---|---|---|"]
        pasos = p1["traza"]["reconstruccion"]
        mostrar = pasos if len(pasos) <= 60 else pasos[:30]
        L += [f"| {_nom(res, 'etapas', q['etapa'])} | {q['presupuesto_b']} | {q['dp_i_1_b']} | "
              f"{'—' if q['dp_acelerando_i'] is None else q['dp_acelerando_i']} | {q['dp_i_b']} | {q['decision']} | "
              f"{q['presupuesto_siguiente']} |" for q in mostrar]
        if len(pasos) > len(mostrar):
            L.append(f"\n(se muestran 30 de {len(pasos)} pasos; el resto está en el JSON)")
        L.append("")
    if "parte2" in res:
        L += _traza_cobertura(res, res["parte2"], "Parte 2 — Cobertura mínima de auditoría (menor cantidad)",
                              "interacciones", ponderado=False)
    if "variante_a1" in res:
        L += _traza_cobertura(res, res["variante_a1"], "Variante A1 — cobertura ponderada por costo de auditoría",
                              "variaciones", ponderado=True)
    vc = res.get("variante_c")
    if vc:
        e, r, v = vc["entrada"], vc["resultado"], vc["verificacion"]
        L += ["## Variante C — flujo como DAG (heurística de la ruta crítica)", "",
              f"- Entrada: n = {e['n']} etapas, m = {e['m']} precedencias, B = {e['B']} "
              f"({'cadena en serie' if e['es_cadena'] else 'DAG general'}). {vc['complejidad']}.",
              f"- Tiempo: **{vc['tiempo_s']:.6f} s** (mediana de {vc['repeticiones']} repeticiones).",
              f"- Ruta crítica inicial: {' → '.join(_nom(res, 'etapas', i) for i in r['ruta_critica_inicial'])} "
              f"(duración {r['duracion_inicial']}).",
              f"- **Etapas aceleradas: {_lista_n(res, 'etapas', r['etapas_aceleradas'])}** · costo {r['costo_usado']} / {e['B']} · "
              f"duración final **{r['duracion_final']}**."]
        if vc["traza"]["pasos"]:
            L += ["", "| paso | etapa acelerada | ruta crítica tras acelerarla |", "|---|---|---|"]
            L += [f"| {q['paso']} | {_nom(res, 'etapas', q['etapa'])} | {q['ruta_critica_tras']} |" for q in vc["traza"]["pasos"]]
        if "coincide" in v:
            L += ["", f"- Verificación con {v['metodo']}: duración óptima {v['duracion_optima']} "
                      f"({'✔ la heurística coincide' if v['coincide'] else '✘ la heurística NO es óptima aquí'})."]
        else:
            L += ["", f"- Verificación omitida ({v['omitida']})."]
        L.append("")
        nombres = {1: "intercambio", 2: "dos planes", 3: "dos mitades"}
        for q in vc.get("reglas", []):
            L += [f"### Regla {q['regla']} ({nombres[q['regla']]})", "",
                  f"- **Etapas aceleradas: {_lista_n(res, 'etapas', q['etapas_aceleradas'])}** · costo "
                  f"{q['costo_usado']} / {e['B']} · duración final **{q['duracion_final']}** "
                  f"(original: {r['duracion_final']}) · tiempo {q['tiempo_s']:.6f} s."]
            L += [f"- Cambio aceptado: sale {_nom(res, 'etapas', a)}, entra {_nom(res, 'etapas', b)} → {d}."
                  for a, b, d in q["cambios"]]
            if q["regla"] == 1 and not q["cambios"]:
                L.append("- Ningún intercambio baja la duración.")
            L += [f"- Plan {k}: {_lista_n(res, 'etapas', ac)} · costo {c} · duración {d}."
                  for k, (ac, c, d) in enumerate(q["planes"], start=1)]
            L.append("")
    vb = res.get("variante_b")
    if vb:
        L += ["## Variante B — presupuesto conjunto (la auditoría cubre todo; el resto acelera)", "",
              f"- Presupuesto conjunto: {vb['presupuesto_conjunto']}. {vb['complejidad']}.", ""]
        for clave, titulo in (("exacta", "Exacta (a* por máscaras + DP con B − a*)"),
                              ("voraz", "Con la cobertura voraz (a_g + DP con B − a_g)")):
            s = vb.get(clave, {})
            if "duracion_final" not in s:
                L.append(f"- {titulo}: {s.get('mensaje') or s.get('omitida', 'sin resultado')}.")
                continue
            L += [f"- **{titulo}**: auditoría {_lista_n(res, 'variaciones', s['interacciones_auditadas'])} "
                  f"(costo {s['costo_auditoria']}), quedan {s['presupuesto_para_acelerar']} para acelerar "
                  f"{_lista_n(res, 'etapas', s['etapas_aceleradas'])}; costo total {s['costo_total']}; "
                  f"duración final **{s['duracion_final']}** (reducción {s['reduccion']})."]
        cmp_ = vb.get("comparacion")
        if cmp_:
            L += ["", f"- Costo de auditoría: voraz {cmp_['a_voraz']} vs a* = {cmp_['a_estrella']} "
                      f"(razón {cmp_['razon_a_voraz_sobre_a_estrella']:.3f}). Duración: voraz {cmp_['duracion_voraz']} vs exacta "
                      f"{cmp_['duracion_exacta']} → se pierden **{cmp_['tiempo_perdido_por_exceso_de_auditoria']}** unidades "
                      "de tiempo por el exceso de auditoría.", ""]
    return "\n".join(L)


COLUMNAS_RESUMEN = [
    "caso", "n_etapas", "B", "duracion_inicial", "duracion_final", "reduccion", "costo_usado",
    "etapas_aceleradas", "tiempo_parte1_s", "verif_parte1", "interacciones", "categorias",
    "tamano_cobertura", "optimo", "razon_voraz_optimo", "tiempo_parte2_s",
    "a1_interacciones", "a1_costo_voraz", "a1_optimo", "a1_razon", "tiempo_a1_s",
    "B_conjunto", "duracion_b_exacta", "duracion_b_voraz", "duracion_variante_c",
]


def fila_resumen(res: dict[str, Any]) -> dict[str, Any]:
    f: dict[str, Any] = {c: "" for c in COLUMNAS_RESUMEN}
    f["caso"] = res["id"]
    if "variante_c" in res:
        f["duracion_variante_c"] = res["variante_c"]["resultado"]["duracion_final"]
    if "resultado" in res.get("parte1", {}):
        p = res["parte1"]
        r = p["resultado"]
        f.update(n_etapas=p["entrada"]["n"], B=p["entrada"]["B"], duracion_inicial=r["duracion_inicial"],
                 duracion_final=r["duracion_final"], reduccion=r["reduccion"], costo_usado=r["costo_usado"],
                 etapas_aceleradas=(" ".join(_nom(res, "etapas", i) for i in r["etapas_aceleradas"])
                                    if len(r["etapas_aceleradas"]) <= 30
                                    else f"{len(r['etapas_aceleradas'])} etapas (ver JSON)"),
                 tiempo_parte1_s=f"{p['tiempo_s']:.9f}",
                 verif_parte1="ok" if p["verificacion"].get("coincide") else ("omitida" if "omitida" in p["verificacion"] else "FALLA"))
    if "parte2" in res:
        p = res["parte2"]
        f.update(interacciones=p["entrada"]["interacciones"], categorias=p["entrada"]["categorias"],
                 tiempo_parte2_s=f"{p['tiempo_s']:.9f}")
        if p["factible"]:
            v = p["verificacion"]
            f.update(tamano_cobertura=p["resultado"]["cantidad"], optimo=v.get("optimo", ""),
                     razon_voraz_optimo=f"{v['razon_voraz_sobre_optimo']:.4f}" if "optimo" in v else "")
        else:
            f["tamano_cobertura"] = "sin solución"
    if "variante_a1" in res:
        p = res["variante_a1"]
        f.update(a1_interacciones=p["entrada"]["interacciones"], tiempo_a1_s=f"{p['tiempo_s']:.9f}")
        if p["factible"]:
            v = p["verificacion"]
            f.update(a1_costo_voraz=p["resultado"]["costo_total"], a1_optimo=v.get("optimo", ""),
                     a1_razon=f"{v['razon_voraz_sobre_optimo']:.4f}" if "optimo" in v else "")
        else:
            f["a1_costo_voraz"] = "sin solución"
    if "variante_b" in res:
        vb = res["variante_b"]
        f.update(B_conjunto=vb["presupuesto_conjunto"], duracion_b_exacta=vb.get("exacta", {}).get("duracion_final", ""),
                 duracion_b_voraz=vb.get("voraz", {}).get("duracion_final", ""))
    return f


def filas_tiempos(res: dict[str, Any]) -> list[dict[str, Any]]:
    """Una fila por repetición de cada algoritmo medido, en el formato ``COLUMNAS`` de ``medir.py``.

    ``barrido`` lleva el id del caso; ``valor_solucion`` es la duración (Mochila, DAG, Variante B) o el costo
    de la cobertura (en la Parte 2, con a_j = 1, es la cantidad de interacciones).
    """
    filas: list[dict[str, Any]] = []

    def agregar(algoritmo: str, n: int, parametro: str, valor_parametro: int, seccion: dict[str, Any], valor: Any) -> None:
        for k, t in enumerate(seccion["tiempos_s"], start=1):
            filas.append({"algoritmo": algoritmo, "barrido": res["id"], "n": n, "parametro": parametro,
                          "valor_parametro": valor_parametro, "repeticion": k, "tiempo_s": f"{t:.9f}",
                          "valor_solucion": valor, "extra": 0})

    p1, vc, vb = res.get("parte1", {}), res.get("variante_c"), res.get("variante_b", {})
    n_etapas = p1.get("entrada", {}).get("n", 0)
    if "resultado" in p1:
        agregar("mochila_dp", n_etapas, "B", p1["entrada"]["B"], p1, p1["resultado"]["duracion_final"])
    for clave, nombre in (("parte2", "cobertura_voraz"), ("variante_a1", "cobertura_voraz_ponderada")):
        p = res.get(clave)
        if p:
            e = p["entrada"]
            agregar(nombre, e["interacciones"], "r", e["categorias"], p,
                    p["resultado"].get("costo_total", 0) if p["factible"] else 0)
    if vc:
        agregar("dag_heuristica", vc["entrada"]["n"], "m", vc["entrada"]["m"], vc, vc["resultado"]["duracion_final"])
    if "tiempos_s" in vb.get("exacta", {}):
        agregar("combinado_cobertura_obligatoria_mascaras", n_etapas, "B", vb["presupuesto_conjunto"],
                vb["exacta"], vb["exacta"]["duracion_final"])
    return filas


def escribir_tabla_dp(ruta: Path, tabla: list[list[int]]) -> None:
    """DP[i][b] completa en CSV (filas i = 0..n, columnas b = 0..B)."""
    with open(ruta, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["i\\b", *range(len(tabla[0]))])
        for i, fila in enumerate(tabla):
            w.writerow([i, *fila])


def main(casos: Path = CASOS, salida: Path = SALIDA, repeticiones: int = 7) -> list[dict[str, Any]]:
    salida.mkdir(parents=True, exist_ok=True)
    resultados = []
    archivos = listar_casos(casos)
    for archivo in archivos:
        try:
            caso = cargar_caso(archivo)
        except CasoInvalido as e:
            if len(archivos) == 1:
                raise
            # Con varios archivos, uno inválido no debe impedir correr los demás: se avisa y se sigue.
            print(f"AVISO: se omite {archivo.name}: {e}", file=sys.stderr)
            continue
        res = resolver_caso(caso, repeticiones)
        (salida / f"{caso.id}.json").write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
        (salida / f"{caso.id}_traza.md").write_text(traza_markdown(res), encoding="utf-8")
        escribir_csv(salida / f"{caso.id}_tiempos.csv", filas_tiempos(res))
        tabla = res.get("parte1", {}).get("traza", {}).get("tabla_dp")
        if tabla is not None:
            escribir_tabla_dp(salida / f"{caso.id}_dp.csv", tabla)
        resultados.append(res)
    if not resultados:
        raise CasoInvalido("ningún archivo de la carpeta es un caso válido")
    with open(salida / "resumen_casos.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNAS_RESUMEN)
        w.writeheader()
        w.writerows(fila_resumen(r) for r in resultados)
    return resultados


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Ejecuta casos y escribe resultado, tiempo y traza por caso.")
    ap.add_argument("casos", nargs="?", default=str(CASOS), help="archivo .json o carpeta (por defecto casos/)")
    ap.add_argument("--salida", default=str(SALIDA), help="carpeta de salida")
    ap.add_argument("--repeticiones", type=int, default=7, help="repeticiones por medición (mediana)")
    ap.add_argument("--zip", action="store_true", help="empaqueta la carpeta de salida en <salida>.zip para enviarla")
    a = ap.parse_args()
    try:
        out = main(Path(a.casos), Path(a.salida), a.repeticiones)
    except CasoInvalido as e:
        raise SystemExit(f"Caso inválido: {e}")
    for r in out:
        t1 = f"{r['parte1']['tiempo_s']:.6f} s" if "tiempo_s" in r.get("parte1", {}) else "-"
        t2 = f"{r['parte2']['tiempo_s']:.6f} s" if "parte2" in r else "-"
        ta = f"{r['variante_a1']['tiempo_s']:.6f} s" if "variante_a1" in r else "-"
        print(f"{r['id']:<28} parte1: {t1:>12}   parte2: {t2:>12}   A1: {ta:>12}")
    print(f"\nSalida en {a.salida}")
    if a.zip:
        print(f"Paquete listo: {shutil.make_archive(str(Path(a.salida)), 'zip', a.salida)}")
