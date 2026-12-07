"""Tests del exacto por máscaras (núcleo) y del lector/ejecutor del formato del docente (G3)."""

import copy
import json
from pathlib import Path

import pytest

from core.combinado import combinado_cobertura_obligatoria, combinado_cobertura_obligatoria_mascaras
from core.generadores import generar_combinada, generar_set_cover
from core.instancias import InstanciaSetCover
from core.set_cover import cobertura_exacta_mascaras, cobertura_exacta_ponderada
from experimentos.casos import CasoInvalido, cargar_caso, parsear_caso
from experimentos.correr_casos import COLUMNAS_RESUMEN, main, resolver_caso, traza_markdown
from experimentos.medir import COLUMNAS

ARCHIVO = Path(__file__).resolve().parent.parent / "casos" / "entrada_G3_mochila_20_nodos.json"


# ------------------------------------------------- exacto por máscaras vs fuerza bruta (núcleo)

@pytest.mark.parametrize("semilla", range(25))
def test_mascaras_coincide_con_fuerza_bruta_ponderada(semilla):
    inst = generar_set_cover(n=4 + semilla % 9, r=3 + semilla % 6, semilla=semilla, a_max=6)
    mascaras = cobertura_exacta_mascaras(inst)
    bruta = cobertura_exacta_ponderada(inst)
    assert mascaras is not None and bruta is not None
    assert mascaras.costo == bruta.costo
    union = frozenset().union(*(inst.conjuntos[j] for j in mascaras.indices))
    assert union == frozenset(range(inst.r))
    assert sum(inst.a[j] for j in mascaras.indices) == mascaras.costo


def test_mascaras_infactible_devuelve_none():
    inst = InstanciaSetCover(r=3, conjuntos=(frozenset({0}), frozenset({1})), a=(1, 1), w=(1, 1, 1))
    assert cobertura_exacta_mascaras(inst) is None


# --------------------------------------------------------------- lector del formato del docente

@pytest.fixture(scope="module")
def datos():
    return json.loads(ARCHIVO.read_text(encoding="utf-8"))


def test_el_archivo_del_docente_se_convierte_a_las_instancias(datos):
    caso = parsear_caso(datos, "entrada_G3")
    m, base, cost = caso.mochila, caso.cobertura, caso.cobertura_costos
    assert (m.n, m.B) == (20, 72) and m.t[0] == 18 and m.c[0] == 7 and m.d[0] == 5
    assert caso.presupuesto_conjunto == 100
    # Parte 2: una interacción por etapa, con su auditoría completa y a_j = 1
    assert (base.n, base.r) == (20, 12) and base.a == (1,) * 20
    assert base.conjuntos[0] == frozenset({0, 1, 2, 9})  # E01 = {R01, R02, R03, R10}
    assert caso.nombres_etapas[:2] == ("E01", "E02") and caso.nombres_interacciones == caso.nombres_etapas
    # Variante A1: las 35 variaciones con su costo
    assert (cost.n, cost.r) == (35, 12)
    assert cost.w[0] == 4 and cost.w[1] == 5  # importancia de R01 y R02
    assert caso.nombres_variaciones[0] == "E01 parcial"
    assert cost.conjuntos[0] == frozenset({0, 1}) and cost.a[0] == 3  # E01 parcial = {R01, R02}, cuesta 3


def test_cada_variacion_esta_contenida_en_la_auditoria_completa_de_su_etapa(datos):
    """Justifica la instancia de la Parte 2: con a_j = 1, usar las 35 variaciones da el mismo óptimo."""
    for e in datos["etapas"]:
        for v in e["variaciones_auditoria"]:
            assert set(v["riesgos_cubiertos"]) <= set(e["riesgos_cubiertos_auditoria_completa"])
    caso = cargar_caso(ARCHIVO)
    cost = caso.cobertura_costos
    sin_costos = InstanciaSetCover(r=cost.r, conjuntos=cost.conjuntos, a=(1,) * cost.n, w=cost.w)
    assert cobertura_exacta_mascaras(sin_costos).costo == cobertura_exacta_mascaras(caso.cobertura).costo == 4


def test_sin_campo_de_auditoria_completa_se_usa_la_union_de_las_variaciones(datos):
    d = copy.deepcopy(datos)
    for e in d["etapas"]:
        del e["riesgos_cubiertos_auditoria_completa"]
    assert parsear_caso(d, "x").cobertura == cargar_caso(ARCHIVO).cobertura


def test_resultado_del_caso_del_docente():
    res = resolver_caso(cargar_caso(ARCHIVO), repeticiones=2)
    p1, p2, a1, vb = res["parte1"], res["parte2"], res["variante_a1"], res["variante_b"]
    assert p1["resultado"]["etapas_aceleradas_nombres"] == ["E02", "E03", "E04", "E06", "E08", "E12"]
    assert (p1["resultado"]["reduccion"], p1["resultado"]["duracion_final"]) == (55, 446)
    assert p1["verificacion"]["coincide"]  # n = 20 <= 20: contrastada con la fuerza bruta
    # Parte 2: mínima cantidad de interacciones
    assert p2["resultado"]["cobertura_completa"] and p2["resultado"]["cantidad"] == 4
    orden = [res["nombres"]["interacciones"][j - 1] for j in p2["resultado"]["orden_de_eleccion"]]
    assert orden == ["E01", "E16", "E06", "E03"]
    assert p2["verificacion"]["optimo"] == 4 and p2["verificacion"]["cumple_cota_Hd"]
    # Variante A1: mínimo costo, resultado aparte
    assert a1["resultado"]["cobertura_completa"] and a1["resultado"]["costo_total"] == 25
    assert a1["verificacion"]["optimo"] == 24 and a1["verificacion"]["cumple_cota_Hd"]
    assert vb["exacta"]["costo_auditoria"] == 24 and vb["voraz"]["costo_auditoria"] == 25
    assert (vb["exacta"]["duracion_final"], vb["voraz"]["duracion_final"]) == (443, 444)
    assert vb["comparacion"]["tiempo_perdido_por_exceso_de_auditoria"] == 1
    assert vb["exacta"]["costo_total"] <= 100 and vb["voraz"]["costo_total"] <= 100


def test_salida_con_ids_originales(tmp_path):
    res = main(ARCHIVO, tmp_path, repeticiones=2)[0]
    md = (tmp_path / f"{res['id']}_traza.md").read_text(encoding="utf-8")
    assert "E02" in md and "R01" in md and "E01 parcial" in md and "Variante B" in md
    base = md[md.index("## Parte 2"):md.index("## Variante A1")]  # traza propia de la Parte 2
    assert "{E01, E03, E06, E16}" in base and "Elecciones del voraz" in base
    assert "parcial" not in base and "costo" not in base
    assert md == traza_markdown(res)
    fila = (tmp_path / "resumen_casos.csv").read_text(encoding="utf-8").splitlines()
    assert fila[0].split(",") == COLUMNAS_RESUMEN
    assert "E02 E03 E04 E06 E08 E12" in fila[1]


@pytest.mark.parametrize("mutar, texto", [
    (lambda d: d["etapas"][0].update(id="E02"), "etapa repetida"),
    (lambda d: d["etapas"][0].update(reduccion_tiempo_si_acelera=99), "no puede superar"),
    (lambda d: d["etapas"][0].update(costo_aceleracion=0), "costo_aceleracion"),
    (lambda d: d["etapas"][0]["variaciones_auditoria"][0].update(riesgos_cubiertos=["R99"]), "riesgo inexistente"),
    (lambda d: d["etapas"][0].update(riesgos_cubiertos_auditoria_completa=["R99"]), "riesgo inexistente"),
    (lambda d: d["etapas"][0]["variaciones_auditoria"][0].update(costo=0), "costo"),
    (lambda d: d["etapas"][0]["variaciones_auditoria"][0].update(id="completa"), "variación repetida"),
    (lambda d: d["flujo"].append({"origen": "E20", "destino": "E01"}), "ciclo"),
    (lambda d: d["flujo"].append({"origen": "E01", "destino": "E02"}), "arista repetida"),
    (lambda d: d["flujo"].append({"origen": "E03", "destino": "E03"}), "sí misma"),
    (lambda d: d["flujo"].__setitem__(0, {"origen": "E01", "destino": "E99"}), "etapa inexistente"),
    (lambda d: d["parametros"].pop("presupuesto_aceleracion_B"), "presupuesto_aceleracion_B"),
])
def test_validacion_del_formato_del_docente(datos, mutar, texto):
    d = copy.deepcopy(datos)
    mutar(d)
    with pytest.raises(CasoInvalido, match=texto):
        parsear_caso(d, "x")


def test_flujo_en_cadena_corre_la_variante_c_y_coincide_con_la_mochila():
    res = resolver_caso(cargar_caso(ARCHIVO), repeticiones=2)
    vc = res["variante_c"]
    assert vc["entrada"]["es_cadena"]
    assert vc["entrada"]["m"] == 19
    assert vc["resultado"]["duracion_inicial"] == 501
    assert vc["resultado"]["duracion_final"] == res["parte1"]["resultado"]["duracion_final"] == 446
    assert vc["verificacion"]["coincide"]


DIAMANTE = {  # E1 → {E2, E3} → E4: dos rutas paralelas, el flujo NO es una cadena
    "parametros": {"presupuesto_aceleracion_B": 6},
    "flujo": [{"origen": "E1", "destino": "E2"}, {"origen": "E1", "destino": "E3"},
              {"origen": "E2", "destino": "E4"}, {"origen": "E3", "destino": "E4"}],
    "categorias_riesgo": [{"id": "R1", "importancia": 1}],
    "etapas": [
        {"id": "E1", "duracion_normal": 2, "costo_aceleracion": 1, "reduccion_tiempo_si_acelera": 1,
         "variaciones_auditoria": [{"id": "completa", "costo": 2, "riesgos_cubiertos": ["R1"]}]},
        {"id": "E2", "duracion_normal": 5, "costo_aceleracion": 3, "reduccion_tiempo_si_acelera": 3},
        {"id": "E3", "duracion_normal": 4, "costo_aceleracion": 3, "reduccion_tiempo_si_acelera": 3},
        {"id": "E4", "duracion_normal": 2, "costo_aceleracion": 1, "reduccion_tiempo_si_acelera": 1},
    ],
}


def test_flujo_con_ramas_omite_la_mochila_y_resuelve_la_variante_c(tmp_path):
    caso = parsear_caso(DIAMANTE, "diamante")
    assert not caso.es_cadena
    res = resolver_caso(caso, repeticiones=2)
    assert "omitida" in res["parte1"]
    assert "variante_b" not in res  # la Variante B parte de la Mochila (cadena)
    vc = res["variante_c"]
    assert vc["resultado"]["duracion_inicial"] == 9  # E1(2) + E2(5) + E4(2)
    assert vc["verificacion"]["metodo"].startswith("exacto")
    assert vc["resultado"]["duracion_final"] >= vc["verificacion"]["duracion_optima"]
    assert "Omitida" in traza_markdown(res)
    caso_json = tmp_path / "diamante.json"
    caso_json.write_text(json.dumps(DIAMANTE), encoding="utf-8")
    main(caso_json, tmp_path / "salida", repeticiones=2)  # no debe fallar con la Parte 1 omitida
    assert (tmp_path / "salida" / "diamante_tiempos.csv").exists()


def test_salida_incluye_tabla_dp_y_tiempos_por_repeticion(tmp_path):
    main(ARCHIVO, tmp_path, repeticiones=3)
    dp = (tmp_path / "entrada_G3_mochila_20_nodos_dp.csv").read_text(encoding="utf-8").splitlines()
    assert len(dp) == 1 + 21  # encabezado + una fila por i = 0..20
    assert len(dp[1].split(",")) == 73 + 1  # i y las columnas b = 0..72
    tiempos = (tmp_path / "entrada_G3_mochila_20_nodos_tiempos.csv").read_text(encoding="utf-8").splitlines()
    assert tiempos[0].split(",") == COLUMNAS
    assert len(tiempos) == 1 + 3 * 5  # 3 repeticiones × (Mochila, voraz, voraz A1, DAG, Variante B exacta)


def test_reconstruccion_muestra_las_dos_opciones_de_la_recurrencia():
    p1 = resolver_caso(cargar_caso(ARCHIVO), repeticiones=2)["parte1"]
    for q in p1["traza"]["reconstruccion"]:
        mejor = max(q["dp_i_1_b"], q["dp_acelerando_i"] if q["dp_acelerando_i"] is not None else -1)
        assert q["dp_i_b"] == mejor
        assert (q["decision"] == "acelerar") == (q["dp_i_b"] != q["dp_i_1_b"])


@pytest.mark.parametrize("semilla", range(15))
def test_variante_b_por_mascaras_coincide_con_la_enumeracion(semilla):
    inst = generar_combinada(n=6, N=7, r=5, semilla=semilla)
    por_mascaras = combinado_cobertura_obligatoria_mascaras(inst)
    por_enumeracion = combinado_cobertura_obligatoria(inst)
    assert (por_mascaras is None) == (por_enumeracion is None)
    if por_mascaras is not None and por_enumeracion is not None:
        assert por_mascaras.objetivo == por_enumeracion.objetivo


def test_sin_variante_b_si_no_hay_presupuesto_conjunto(datos):
    d = copy.deepcopy(datos)
    del d["parametros"]["presupuesto_conjunto_aceleracion_y_auditoria"]
    res = resolver_caso(parsear_caso(d, "x"), repeticiones=2)
    assert "variante_b" not in res and "parte1" in res and "parte2" in res and "variante_a1" in res


def test_conteos_de_parametros_inconsistentes_solo_avisan(datos):
    d = copy.deepcopy(datos)
    d["parametros"].update(numero_etapas=25, numero_categorias_riesgo=99)
    with pytest.warns(UserWarning) as avisos:
        caso = parsear_caso(d, "x")
    assert len(avisos) == 2
    assert caso.mochila.n == 20 and caso.cobertura.r == 12  # mandan los datos reales


def test_enteros_como_float_y_archivo_con_bom(datos, tmp_path):
    d = copy.deepcopy(datos)
    d["etapas"][0]["duracion_normal"] = float(d["etapas"][0]["duracion_normal"])
    assert parsear_caso(d, "x").mochila.t[0] == datos["etapas"][0]["duracion_normal"]
    ruta = tmp_path / "con_bom.json"
    ruta.write_bytes("﻿".encode("utf-8") + json.dumps(datos).encode("utf-8"))  # BOM de Windows
    assert cargar_caso(ruta).mochila.n == 20


def test_una_carpeta_con_un_caso_invalido_corre_los_demas(datos, tmp_path):
    casos = tmp_path / "casos"
    casos.mkdir()
    (casos / "bueno.json").write_text(json.dumps(datos), encoding="utf-8")
    (casos / "roto.json").write_text("{no es json", encoding="utf-8")
    res = main(casos, tmp_path / "salida", repeticiones=1)
    assert [r["id"] for r in res] == ["bueno"]


CASOS_DIR = Path(__file__).resolve().parent.parent / "casos"


def test_caso_de_control_variante_c_con_ramas():
    """caso_06: flujo en ramas (no es cadena) -> se omite la Mochila y se resuelve la Variante C; la heurística no gana al exacto."""
    res = resolver_caso(cargar_caso(CASOS_DIR / "caso_06_variante_c_dag.json"), repeticiones=1)
    vc = res["variante_c"]
    assert not vc["entrada"]["es_cadena"] and vc["entrada"]["n"] == 12 and "omitida" in res["parte1"]
    assert vc["verificacion"]["duracion_optima"] <= vc["resultado"]["duracion_final"] <= vc["resultado"]["duracion_inicial"]
    assert vc["resultado"]["costo_usado"] <= vc["entrada"]["B"]


def test_caso_de_control_variante_b_con_presupuesto_conjunto():
    """caso_07: cadena con presupuesto conjunto -> Variante B: la cobertura exacta no es peor que la voraz y se respeta B."""
    res = resolver_caso(cargar_caso(CASOS_DIR / "caso_07_variante_b_conjunto.json"), repeticiones=1)
    vb = res["variante_b"]
    cmp = vb["comparacion"]
    assert cmp["a_estrella"] <= cmp["a_voraz"] and cmp["duracion_exacta"] <= cmp["duracion_voraz"]
    assert cmp["tiempo_perdido_por_exceso_de_auditoria"] == cmp["duracion_voraz"] - cmp["duracion_exacta"] >= 0
    assert vb["exacta"]["costo_total"] <= vb["presupuesto_conjunto"] and vb["voraz"]["costo_total"] <= vb["presupuesto_conjunto"]

