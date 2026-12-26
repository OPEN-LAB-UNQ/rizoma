"""De donde sale cada relacion que redacta el modelo. Sin base ni modelos."""
from types import SimpleNamespace

from services import trazabilidad as tz


def persona(ofrece=(), aprende=(), intereses=()):
    return SimpleNamespace(can_offer=list(ofrece), wants_to_learn=list(aprende), interests=list(intereses), ai_tags=[])


YO = persona(ofrece=["Cartografía"], aprende=["machine learning"], intereses=["territorio"])
OTRA = persona(ofrece=["machine learning", "modelos predictivos"], intereses=["territorio"])


def marcar(kind, mio, suyo):
    return tz.marcar_respaldo([{"kind": kind, "source_node": mio, "target_node": suyo}], YO, OTRA)[0]["respaldo"]


def test_mismo_tema_en_el_sentido_declarado():
    assert marcar("learn_from", "Machine  Learning", "machine learning") == tz.DECLARADO
    assert marcar("shared_interest", "territorio", "Territorio") == tz.DECLARADO


def test_sentido_invertido_es_relacion_de_la_ia():
    assert marcar("offer_to", "machine learning", "machine learning") == tz.RELACION_IA


def test_temas_distintos_es_relacion_de_la_ia():
    assert marcar("collaboration", "cartografía", "modelos predictivos") == tz.RELACION_IA


def test_tema_que_no_figura_no_tiene_respaldo():
    assert marcar("learn_from", "machine learning", "robótica") == tz.SIN_RESPALDO
    assert marcar("shared_interest", "", "") == tz.SIN_RESPALDO


def test_no_modifica_el_original_e_ignora_basura():
    original = [{"kind": "learn_from"}, "x", None]
    assert len(tz.marcar_respaldo(original, YO, OTRA)) == 1
    assert "respaldo" not in original[0]
