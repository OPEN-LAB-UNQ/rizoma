"""Invitaciones de un solo uso para el registro."""
import hashlib
import secrets
from datetime import datetime, timedelta

import models


def _huella(codigo: str) -> str:
    return hashlib.sha256(codigo.strip().encode("utf-8")).hexdigest()


def crear(db, dias: int = 14) -> str:
    """Guarda una invitación nueva y devuelve el código, que no se puede volver a leer."""
    codigo = secrets.token_urlsafe(16)
    db.add(models.Invitation(code_hash=_huella(codigo), expires_at=datetime.utcnow() + timedelta(days=dias)))
    db.commit()
    return codigo


def usar(db, codigo: str) -> bool:
    """Marca la invitación como usada, sin confirmar la transacción. False si no sirve."""
    if not (codigo or "").strip():
        return False
    ahora = datetime.utcnow()
    filas = (db.query(models.Invitation)
             .filter(models.Invitation.code_hash == _huella(codigo),
                     models.Invitation.used_at.is_(None),
                     models.Invitation.expires_at > ahora)
             .update({"used_at": ahora}, synchronize_session=False))
    return filas == 1
