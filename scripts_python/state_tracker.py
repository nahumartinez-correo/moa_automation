# utils/state_tracker.py

import os
from datetime import datetime

STATE_DIR = r"C:\MOA_Automation\state"

# Crear carpeta si no existe
os.makedirs(STATE_DIR, exist_ok=True)

def _get_state_file(operation: str) -> str:
    """
    Devuelve la ruta completa del archivo de estado para 'apertura' o 'cierre'
    usando la fecha actual.
    """
    hoy = datetime.now().strftime("%Y-%m-%d")
    return os.path.join(STATE_DIR, f"{operation}_{hoy}.ok")

def was_executed_today(operation: str) -> bool:
    """
    Retorna True si la operación 'apertura' o 'cierre' ya fue ejecutada hoy.
    """
    return os.path.isfile(_get_state_file(operation))

def mark_executed(operation: str) -> None:
    """
    Crea el archivo indicador de que la operación ya fue realizada hoy.
    """
    with open(_get_state_file(operation), "w", encoding="utf-8") as f:
        f.write("executed\n")
