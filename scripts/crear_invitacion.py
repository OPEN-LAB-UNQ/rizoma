"""Crea una invitación de un solo uso para registrarse.

Uso (desde la carpeta del proyecto):
  PYTHONPATH=. .venv/bin/python -B scripts/crear_invitacion.py [--dias 14]
"""
import argparse

from database import SessionLocal
from services import invitaciones


def main():
    ap = argparse.ArgumentParser(description="Crea una invitación de un solo uso.")
    ap.add_argument("--dias", type=int, default=14, help="días de validez (14)")
    a = ap.parse_args()
    if a.dias < 1:
        ap.error("--dias tiene que ser 1 o más")
    db = SessionLocal()
    try:
        codigo = invitaciones.crear(db, a.dias)
    finally:
        db.close()
    print(f"Código de invitación (un solo uso, vence en {a.dias} días): {codigo}")


if __name__ == "__main__":
    main()
