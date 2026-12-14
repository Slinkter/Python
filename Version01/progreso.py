"""Barra de progreso de la modernización.

Uso:
    python progreso.py ver                      # en una segunda terminal
    python progreso.py marcar sesion1 diagnostico

Cada marca es un archivo propio en .progreso/, así que varios subagentes
pueden marcar a la vez sin pisarse.
"""

import sys
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
MARCAS = RAIZ / ".progreso"
SESIONES = [f"sesion{n}" for n in range(1, 7)]
ETAPAS = ["diagnostico", "reescrito", "verificado"]
PASOS = [
    "general.preparacion",
    *(f"{s}.{e}" for s in SESIONES for e in ETAPAS),
    "general.cierre",
]


def validar(sesion: str) -> None:
    """Impide marcar como reescrita una sesión con notebooks inválidos."""
    import nbformat

    for ruta in (RAIZ / sesion).rglob("*.ipynb"):
        if ".ipynb_checkpoints" not in ruta.parts:
            try:
                nbformat.validate(nbformat.read(ruta, as_version=nbformat.NO_CONVERT))
            except Exception as error:  # noqa: BLE001 - captura amplia intencional para reportar cualquier notebook inválido
                sys.exit(f"Notebook inválido, no se marca: {ruta}\n{error}")


def marcar(sesion: str, etapa: str) -> None:
    paso = f"{sesion}.{etapa}"
    if paso not in PASOS:
        sys.exit(f"Paso desconocido: {paso}\nVálidos: {', '.join(PASOS)}")
    if etapa == "reescrito":
        validar(sesion)
    MARCAS.mkdir(exist_ok=True)
    (MARCAS / paso).touch()


def dibujar() -> int:
    hechos = {p for p in PASOS if (MARCAS / p).exists()}
    total = len(hechos) / len(PASOS)
    lineas = [f"Progreso  [{'█' * int(total * 40):<40}] {total:>4.0%}", ""]
    for s in SESIONES:
        estado = "  ".join(
            f"{'✔' if f'{s}.{e}' in hechos else '·'} {e}" for e in ETAPAS
        )
        lineas.append(f"  {s}  {estado}")
    for p in ("general.preparacion", "general.cierre"):
        lineas.append(f"  {'✔' if p in hechos else '·'} {p.split('.')[1]}")
    if hechos:
        ultimo = max(hechos, key=lambda p: (MARCAS / p).stat().st_mtime)
        minutos = (time.time() - (MARCAS / ultimo).stat().st_mtime) / 60
        lineas.append(f"\nÚltimo avance: {ultimo} (hace {minutos:.0f} min)")
    print("\033[2J\033[H" + "\n".join(lineas), flush=True)
    return len(hechos)


def main() -> None:
    match sys.argv[1:]:
        case ["marcar", sesion, etapa]:
            marcar(sesion, etapa)
        case ["ver"]:
            try:
                while dibujar() < len(PASOS):
                    time.sleep(2)
            except KeyboardInterrupt:
                pass
        case _:
            sys.exit(__doc__)


if __name__ == "__main__":
    main()
