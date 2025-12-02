# moa_control.py

import os
import subprocess
from datetime import datetime, time

from utils.logger import log_info, log_error
from utils.state_tracker import was_executed_today, mark_executed

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

APERTURA_SCRIPT = os.path.join(SCRIPT_DIR, "apertura_mosaic.py")
CIERRE_SCRIPT   = os.path.join(SCRIPT_DIR, "cierre_mosaic.py")

# Rango horario de 5 minutos para tolerancia
APERTURA_START = time(0, 30)
APERTURA_END   = time(0, 35)

CIERRE_START = time(23, 30)
CIERRE_END   = time(23, 35)

def in_range(now_time, start, end):
    """Devuelve True si la hora actual está dentro del rango [start - end]."""
    return start <= now_time <= end

def es_dia_habil():
    # Monday=0 ... Sunday=6
    return datetime.today().weekday() < 5


def main():
    ahora = datetime.now().time()
    hoy = datetime.now().strftime("%Y-%m-%d")

    log_info("Ejecutando moa_control…")

    if not es_dia_habil():
        log_info("Hoy no es día hábil. No se realiza ninguna tarea.")
        return

    # 📌 Apertura
    if in_range(ahora, APERTURA_START, APERTURA_END):
        log_info("Estamos dentro del rango de APERTURA.")

        if was_executed_today("apertura"):
            log_info("Apertura ya ejecutada hoy. Cancelando.")
            return

        log_info("Ejecutando script de apertura…")
        try:
            subprocess.run(["python", APERTURA_SCRIPT], check=True)
            mark_executed("apertura")
            log_info("Apertura marcada como ejecutada.")
        except Exception as e:
            log_error(f"Error ejecutando apertura: {e}")

        return

    # 📌 Cierre
    if in_range(ahora, CIERRE_START, CIERRE_END):
        log_info("Estamos dentro del rango de CIERRE.")

        if was_executed_today("cierre"):
            log_info("Cierre ya ejecutado hoy. Cancelando.")
            return

        log_info("Ejecutando script de cierre…")
        try:
            subprocess.run(["python", CIERRE_SCRIPT], check=True)
            mark_executed("cierre")
            log_info("Cierre marcado como ejecutado.")
        except Exception as e:
            log_error(f"Error ejecutando cierre: {e}")

        return

    # 📌 Si no está en ningún rango horario
    log_info("No estamos en rango de apertura ni cierre. No se hace nada.")


if __name__ == "__main__":
    main()