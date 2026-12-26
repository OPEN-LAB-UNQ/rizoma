"""Que parte de cada vinculo que redacta el modelo sale de los perfiles.

No se le pregunta al modelo: se compara cada relacion con lo que declararon las
dos personas. Tres casos:
  declarado     el mismo tema esta en los dos perfiles, en el sentido que dice.
  relacion_ia   los temas estan en los perfiles, pero la relacion la propone la IA.
  sin_respaldo  la IA nombra un tema que no figura en el perfil.
"""
from services.visibilidad import _plano

DECLARADO, RELACION_IA, SIN_RESPALDO = "declarado", "relacion_ia", "sin_respaldo"


def _temas(valores) -> set:
    return {" ".join(_plano(v).split()) for v in (valores or []) if str(v).strip()}


def _perfil(u) -> dict:
    ofrece = _temas(u.can_offer)
    aprende = _temas(u.wants_to_learn)
    interes = _temas(u.interests or u.ai_tags)
    return {"ofrece": ofrece, "aprende": aprende, "todos": ofrece | aprende | interes}


def _respaldo(edge: dict, yo: dict, otra: dict) -> str:
    mio = " ".join(_plano(edge.get("source_node")).split())
    suyo = " ".join(_plano(edge.get("target_node")).split())
    if mio not in yo["todos"] or suyo not in otra["todos"]:
        return SIN_RESPALDO
    if mio != suyo:
        return RELACION_IA
    kind = edge.get("kind")
    if kind == "learn_from":
        ok = mio in yo["aprende"] and mio in otra["ofrece"]
    elif kind == "offer_to":
        ok = mio in yo["ofrece"] and mio in otra["aprende"]
    else:
        ok = True
    return DECLARADO if ok else RELACION_IA


def marcar_respaldo(edges, user, other) -> list:
    """Copia de las relaciones con la clave `respaldo`. `user` es quien mira."""
    yo, otra = _perfil(user), _perfil(other)
    return [dict(e, respaldo=_respaldo(e, yo, otra)) for e in (edges or []) if isinstance(e, dict)]
