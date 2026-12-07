"""Genera los casos de ejemplo del repositorio en ``casos/`` (JSON, índices base 1).

Son NUESTROS casos de ejemplo, reproducibles (semilla fija). Cuando se reciban los casos de la
profesora basta con copiarlos a ``casos/`` si usan este formato, o adaptar ``experimentos/casos.py``.

Uso:  python -m experimentos.generar_casos
"""

from __future__ import annotations

import json
import random
from pathlib import Path

from core.generadores import generar_mochila, generar_set_cover
from core.instancias import InstanciaMochila, InstanciaSetCover
from experimentos.correr_casos import CASOS


def _p1(inst: InstanciaMochila) -> dict:
    return {"t": list(inst.t), "c": list(inst.c), "d": list(inst.d), "B": inst.B}


def _p2(inst: InstanciaSetCover, con_costos: bool = False) -> dict:
    d = {"r": inst.r, "conjuntos": [sorted(k + 1 for k in s) for s in inst.conjuntos]}
    if con_costos:
        d["costos"] = list(inst.a)
    return d


def _docente(id_caso: str, descripcion: str, niveles: list[int], r: int, semilla: int, presupuesto_extra: int | None) -> dict:
    """Caso en el formato del docente (G3), reproducible con ``semilla``.

    ``niveles`` da cuántas etapas hay en cada nivel del flujo: un solo nivel por etapa es una cadena; con niveles de
    varias etapas hay ramas paralelas (cada etapa apunta a una o dos de la capa siguiente y todas tienen predecesor y
    sucesor), así que la duración es la ruta crítica (Variante C). ``presupuesto_extra`` suma a B para dar el
    presupuesto conjunto de la Variante B (None: no se incluye).
    """
    rnd = random.Random(semilla)
    n = sum(niveles)
    ids = [f"E{i + 1:02d}" for i in range(n)]
    capas, k = [], 0
    for tam in niveles:
        capas.append(ids[k:k + tam])
        k += tam
    flujo: list[dict] = []
    for capa, sig in zip(capas, capas[1:]):
        destinos = {(u, v) for u in capa for v in rnd.sample(sig, min(len(sig), rnd.randint(1, 2)))}
        for v in sig:  # todo nodo de la capa siguiente recibe al menos una arista
            if not any(d == v for _, d in destinos):
                destinos.add((rnd.choice(capa), v))
        flujo += [{"origen": u, "destino": v} for u, v in sorted(destinos)]
    riesgos = [f"R{j + 1:02d}" for j in range(r)]
    categorias = [{"id": rid, "categoria": f"categoria_{j + 1}", "importancia": rnd.randint(1, 5)} for j, rid in enumerate(riesgos)]
    etapas = []
    for eid in ids:
        t = rnd.randint(8, 30)
        completa = sorted(rnd.sample(riesgos, rnd.randint(2, 4)))
        etapas.append({
            "id": eid, "duracion_normal": t, "costo_aceleracion": rnd.randint(3, 12),
            "reduccion_tiempo_si_acelera": rnd.randint(2, t),
            "riesgos_cubiertos_auditoria_completa": completa,
            "variaciones_auditoria": [
                {"id": "parcial", "costo": rnd.randint(1, 4), "riesgos_cubiertos": completa[:max(1, len(completa) // 2)]},
                {"id": "completa", "costo": rnd.randint(4, 8), "riesgos_cubiertos": completa},
            ]})
    huerfanos = [x for x in riesgos if not any(x in e["riesgos_cubiertos_auditoria_completa"] for e in etapas)]
    etapas[-1]["riesgos_cubiertos_auditoria_completa"] = sorted(set(etapas[-1]["riesgos_cubiertos_auditoria_completa"]) | set(huerfanos))
    etapas[-1]["variaciones_auditoria"][1]["riesgos_cubiertos"] = etapas[-1]["riesgos_cubiertos_auditoria_completa"]
    B = sum(e["costo_aceleracion"] for e in etapas) // 3
    parametros = {"numero_etapas": n, "presupuesto_aceleracion_B": B, "numero_categorias_riesgo": r}
    if presupuesto_extra is not None:
        parametros["presupuesto_conjunto_aceleracion_y_auditoria"] = B + presupuesto_extra
    return {"id": id_caso, "descripcion": descripcion, "parametros": parametros, "flujo": flujo,
            "categorias_riesgo": categorias, "etapas": etapas}


def _casos() -> list[dict]:
    etapa0_p1 = InstanciaMochila(t=(5, 8, 6, 4), c=(3, 4, 2, 3), d=(2, 4, 1, 2), B=6)
    etapa0_p2 = {"r": 5, "conjuntos": [[1, 2, 3], [2, 4], [3, 4], [4, 5], [1, 5]]}
    trampa = {"r": 6, "conjuntos": [[1, 2, 4, 5], [1, 2, 3], [4, 5, 6]]}
    return [
        {"id": "caso_01_etapa0",
         "descripcion": "Ejemplo de la Etapa 0: óptimo de la Parte 1 = {2, 3} (duración 23 → 18); "
                        "óptimo de la Parte 2 = {1, 4}.",
         "parte1": _p1(etapa0_p1), "parte2": etapa0_p2},
        {"id": "caso_02_trampa_voraz",
         "descripcion": "Parte 2 con la trampa clásica: el voraz elige primero el conjunto más grande y "
                        "usa 3 interacciones, el óptimo usa 2. Parte 1 de tamaño pequeño.",
         "parte1": _p1(generar_mochila(8, B=20, semilla=11, t_max=12, c_max=8)), "parte2": trampa},
        {"id": "caso_03_mediano",
         "descripcion": "Tamaño mediano generado con semilla 303 (verificable contra la fuerza bruta).",
         "parte1": _p1(generar_mochila(14, B=30, semilla=303, t_max=15, c_max=9)),
         "parte2": _p2(generar_set_cover(14, 12, semilla=303, prob=0.25))},
        {"id": "caso_04_costos_A1",
         "descripcion": "Variante A1: la auditoría tiene costo a_j por interacción (minimizar el costo total).",
         "parte1": _p1(generar_mochila(16, B=60, semilla=404, t_max=15, c_max=9)),
         "parte2": _p2(generar_set_cover(12, 10, semilla=404, prob=0.3, a_max=9), con_costos=True)},
        {"id": "caso_05_grande",
         "descripcion": "Tamaño grande (n = 300, B = 1500; 200 interacciones, 80 categorías): "
                        "muestra tiempos; sin verificación exacta.",
         "parte1": _p1(generar_mochila(300, B=1500, semilla=505, t_max=20, c_max=10)),
         "parte2": _p2(generar_set_cover(200, 80, semilla=505, prob=0.1))},
        _docente("caso_06_variante_c_dag",
                 "Formato del docente con flujo en ramas (niveles 1-3-3-3-2, 12 etapas, semilla 606): la duración es la ruta "
                 "crítica y se resuelve la Variante C; verificable contra el exacto (n ≤ 16).",
                 [1, 3, 3, 3, 2], r=8, semilla=606, presupuesto_extra=None),
        _docente("caso_07_variante_b_conjunto",
                 "Formato del docente con cadena de 14 etapas, 10 categorías y presupuesto conjunto (semilla 707): corre la "
                 "Parte 1, la Parte 2, A1 y la Variante B (cobertura exacta y con el voraz).",
                 [1] * 14, r=10, semilla=707, presupuesto_extra=45),
    ]


def main(destino: Path = CASOS) -> list[Path]:
    destino.mkdir(parents=True, exist_ok=True)
    rutas = []
    for caso in _casos():
        ruta = destino / f"{caso['id']}.json"
        ruta.write_text(json.dumps(caso, ensure_ascii=False) + "\n", encoding="utf-8")
        rutas.append(ruta)
    return rutas


if __name__ == "__main__":
    for r in main():
        print(r)
