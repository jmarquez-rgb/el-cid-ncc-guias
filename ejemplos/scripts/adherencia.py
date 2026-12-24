#!/usr/bin/env python3
"""
adherencia.py - Calcula la adherencia al horario de cada agente.

Usa tres archivos CSV:
  1. El archivo RTH de NCC (RealTime_Adherence.csv). No trae títulos de columna.
     Columnas: agente, estado, tipo_estado, fecha_hora
  2. Tu horario (con títulos): agente,inicio,fin,actividad
  3. El mapa de estados (con títulos): estado_ncc,actividad

Cómo se calcula:
  - Cada fila del RTH es un CAMBIO de estado.
  - Un estado vale desde su hora hasta la hora del siguiente cambio.
  - Se compara, minuto por minuto, la actividad real con la actividad del horario.
  - Adherencia % = minutos en los que coincidió / minutos programados.

Uso:
  python3 adherencia.py --rth RTH.csv --horario horario.csv --mapa mapa.csv

Solo usa la librería estándar de Python (no hay que instalar nada).
"""
import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime, timedelta

FORMATO_FECHA = "%Y-%m-%d %H:%M:%S"


def leer_fecha(texto):
    return datetime.strptime(texto.strip(), FORMATO_FECHA)


def leer_mapa(ruta):
    """estado_ncc -> actividad (trabajo, descanso, comida, fuera)."""
    mapa = {}
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            mapa[fila["estado_ncc"].strip().lower()] = fila["actividad"].strip().lower()
    return mapa


def leer_rth(ruta):
    """Devuelve {agente: [(fecha, estado), ...]} ordenado por fecha."""
    cambios = defaultdict(list)
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.reader(f):
            if not fila or len(fila) < 4:
                continue
            agente, estado, _tipo, fecha = (c.strip() for c in fila[:4])
            cambios[agente].append((leer_fecha(fecha), estado))
    for agente in cambios:
        cambios[agente].sort(key=lambda x: x[0])
    return cambios


def leer_horario(ruta):
    """Devuelve {agente: [(inicio, fin, actividad), ...]}."""
    horario = defaultdict(list)
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            horario[fila["agente"].strip()].append(
                (leer_fecha(fila["inicio"]), leer_fecha(fila["fin"]),
                 fila["actividad"].strip().lower())
            )
    return horario


def actividad_real(cambios, momento, mapa):
    """Qué actividad tenía el agente en 'momento' (según el último cambio)."""
    estado = None
    for fecha, nombre in cambios:
        if fecha <= momento:
            estado = nombre
        else:
            break
    if estado is None:
        return "fuera"  # todavía no había iniciado sesión
    return mapa.get(estado.strip().lower(), "desconocido")


def calcular(rth, horario, mapa):
    resultados = []
    for agente, bloques in sorted(horario.items()):
        cambios = rth.get(agente, [])
        programados = 0
        coinciden = 0
        fuera_de_adherencia = defaultdict(int)
        for inicio, fin, esperado in bloques:
            momento = inicio
            while momento < fin:
                programados += 1
                real = actividad_real(cambios, momento, mapa)
                if real == esperado:
                    coinciden += 1
                else:
                    fuera_de_adherencia[f"{esperado}->{real}"] += 1
                momento += timedelta(minutes=1)
        porcentaje = (coinciden / programados * 100) if programados else 0.0
        resultados.append((agente, programados, coinciden, porcentaje,
                           dict(fuera_de_adherencia)))
    return resultados


def main():
    ap = argparse.ArgumentParser(description="Calcula adherencia al horario.")
    ap.add_argument("--rth", required=True, help="Archivo RTH de NCC (sin títulos)")
    ap.add_argument("--horario", required=True, help="CSV de horario")
    ap.add_argument("--mapa", required=True, help="CSV del mapa de estados")
    args = ap.parse_args()

    mapa = leer_mapa(args.mapa)
    rth = leer_rth(args.rth)
    horario = leer_horario(args.horario)

    # Avisar de estados que no están en el mapa
    desconocidos = set()
    for cambios in rth.values():
        for _f, estado in cambios:
            if estado.strip().lower() not in mapa:
                desconocidos.add(estado)
    if desconocidos:
        print("AVISO: estados sin mapa (cuentan como 'desconocido'): "
              + ", ".join(sorted(desconocidos)), file=sys.stderr)

    escritor = csv.writer(sys.stdout)
    escritor.writerow(["agente", "minutos_programados", "minutos_en_adherencia",
                       "adherencia_pct", "detalle_fuera_de_adherencia"])
    for agente, prog, coin, pct, detalle in calcular(rth, horario, mapa):
        texto = "; ".join(f"{k}: {v} min" for k, v in sorted(detalle.items()))
        escritor.writerow([agente, prog, coin, f"{pct:.1f}", texto])


if __name__ == "__main__":
    main()
