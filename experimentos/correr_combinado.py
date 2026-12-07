"""Experimento Variante B: combinado. Escribe resultados/combinado.csv.

- combinado_heuristica, barrido n: B, N, r fijos       (T = O(n·B + N·r·min(N,r)))
- combinado_heuristica, barrido B: n, N, r fijos
- combinado_exacto,     barrido N: n, B, r fijos       (T = O(n·B + 2^N·N·r))

Cobertura obligatoria (la forma del enunciado), ver ``filas_obligatoria``:
- combinado_oblig_exacta,   barrido N: T = O(2^N·N·r + n·B)
- combinado_oblig_mascaras, barrido r: T = O(N·2^r + n·B)
- combinado_oblig_voraz,    barridos n y B: T = O(N·r·min(N,r) + n·(B − a_g))

``parametro``/``valor_parametro`` es el parámetro del barrido (B, N o r). ``valor_solucion`` =
valor del objetivo. ``extra`` en el voraz obligatorio = n·(B − a_g + 1), celdas de la DP.

Uso:  python -m experimentos.correr_combinado [--rapido]
"""

from __future__ import annotations

import argparse
from pathlib import Path

from core.combinado import (
    combinado_cobertura_obligatoria,
    combinado_cobertura_obligatoria_mascaras,
    combinado_exacto,
    combinado_heuristica,
)
from core.generadores import generar_combinada
from core.instancias import InstanciaCombinada
from experimentos.medir import RESULTADOS, escribir_csv, medir_caso

SEMILLA = 2026

COMPLETO = {
    "n": [100, 200, 400, 800, 1600], "B_fijo": 1000, "N": 60, "r": 40,
    "B": [250, 500, 1000, 2000, 4000], "n_fijo": 400,
    "N_exacto": [6, 8, 10, 12, 14], "n_exacto": 20, "B_exacto": 100, "r_exacto": 12,
    "lam": 3, "reps": 7, "reps_exacto": 5,
    "ob_n": [100, 200, 400, 800, 1600], "ob_B_fijo": 1000,
    "ob_B": [500, 1000, 2000, 4000, 8000], "ob_n_fijo": 400,
    "ob_N": [8, 10, 12, 14, 16], "ob_r": [10, 11, 12, 13, 14, 15], "ob_N_masc": 24,
}
RAPIDO = {
    "n": [10, 20, 40, 80, 160], "B_fijo": 50, "N": 10, "r": 8,
    "B": [25, 50, 100, 200, 400], "n_fijo": 20,
    "N_exacto": [4, 6, 8, 10, 12], "n_exacto": 8, "B_exacto": 30, "r_exacto": 6,
    "lam": 3, "reps": 2, "reps_exacto": 2,
    "ob_n": [10, 20, 40, 80, 160], "ob_B_fijo": 200,
    "ob_B": [200, 250, 300, 350, 400], "ob_n_fijo": 20,
    "ob_N": [4, 6, 8, 10, 12], "ob_r": [4, 5, 6, 7, 8], "ob_N_masc": 8,
}


def _con(base: InstanciaCombinada, B: int, lam: int) -> InstanciaCombinada:
    return InstanciaCombinada(cadena=base.cadena, cobertura=base.cobertura, B=B, lam=lam)


def filas_obligatoria(cfg: dict) -> list[dict]:
    """Series de la Variante B con cobertura obligatoria (cobertura + Mochila con el resto).

    En los barridos n y B la cobertura es la MISMA instancia, así su costo es una constante.
    """
    filas: list[dict] = []
    obj = lambda sol: sol.objetivo  # noqa: E731
    cobertura = generar_combinada(1, cfg["N"], cfg["r"], semilla=SEMILLA).cobertura

    for barrido, valores in (("n", cfg["ob_n"]), ("B", cfg["ob_B"])):
        for v in valores:
            n, B = (v, cfg["ob_B_fijo"]) if barrido == "n" else (cfg["ob_n_fijo"], v)
            cadena = generar_combinada(n, 1, 1, semilla=SEMILLA + v).cadena
            inst = InstanciaCombinada(cadena=cadena, cobertura=cobertura, B=B, lam=cfg["lam"])
            filas += medir_caso(
                "combinado_oblig_voraz", barrido, n, "B", B,
                lambda i=inst: combinado_cobertura_obligatoria(i, exacta=False), obj,
                # costo total ≤ B, así que (B − a_g) es el presupuesto que recibe la DP
                extra=lambda s, i=inst: i.cadena.n * (i.B - sum(i.cobertura.a[j] for j in s.interacciones) + 1),
                repeticiones=cfg["reps"])
    for N in cfg["ob_N"]:
        inst = _con(generar_combinada(cfg["n_exacto"], N, cfg["r_exacto"], semilla=SEMILLA + N),
                    cfg["B_exacto"], cfg["lam"])
        filas += medir_caso("combinado_oblig_exacta", "N", inst.cadena.n, "N", N,
                            lambda i=inst: combinado_cobertura_obligatoria(i), obj,
                            repeticiones=cfg["reps_exacto"])
    for r in cfg["ob_r"]:
        inst = _con(generar_combinada(cfg["n_exacto"], cfg["ob_N_masc"], r, semilla=SEMILLA + r),
                    cfg["B_exacto"], cfg["lam"])
        filas += medir_caso("combinado_oblig_mascaras", "r", inst.cadena.n, "r", r,
                            lambda i=inst: combinado_cobertura_obligatoria_mascaras(i), obj,
                            repeticiones=cfg["reps_exacto"])
    return filas


def main(rapido: bool = False, carpeta: Path = RESULTADOS) -> Path:
    cfg = RAPIDO if rapido else COMPLETO
    filas: list[dict] = []
    obj = lambda sol: sol.objetivo  # noqa: E731

    for n in cfg["n"]:
        inst = _con(generar_combinada(n, cfg["N"], cfg["r"], semilla=SEMILLA + n),
                    cfg["B_fijo"], cfg["lam"])
        filas += medir_caso("combinado_heuristica", "n", n, "B", inst.B,
                            lambda i=inst: combinado_heuristica(i), obj, repeticiones=cfg["reps"])
    for B in cfg["B"]:
        inst = _con(generar_combinada(cfg["n_fijo"], cfg["N"], cfg["r"], semilla=SEMILLA + B),
                    B, cfg["lam"])
        filas += medir_caso("combinado_heuristica", "B", inst.cadena.n, "B", B,
                            lambda i=inst: combinado_heuristica(i), obj, repeticiones=cfg["reps"])
    for N in cfg["N_exacto"]:
        inst = _con(generar_combinada(cfg["n_exacto"], N, cfg["r_exacto"], semilla=SEMILLA + N),
                    cfg["B_exacto"], cfg["lam"])
        filas += medir_caso("combinado_exacto", "N", inst.cadena.n, "N", N,
                            lambda i=inst: combinado_exacto(i), obj,
                            repeticiones=cfg["reps_exacto"])

    filas += filas_obligatoria(cfg)

    destino = carpeta / "combinado.csv"
    escribir_csv(destino, filas)
    return destino


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--rapido", action="store_true", help="tamaños pequeños (prueba de humo)")
    print(main(ap.parse_args().rapido))
