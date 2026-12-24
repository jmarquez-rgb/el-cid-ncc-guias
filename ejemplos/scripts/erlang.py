#!/usr/bin/env python3
"""
erlang.py - Pronóstico simple y agentes necesarios (Erlang C).

Lee el archivo QueueTotals.csv que NCC exporta cada 15 minutos (sin títulos):
  fecha, intervalo, cola-canal, total, contestadas, tiempo_manejo_prom_seg,
  abandonadas, backlog, tiempo_en_cola_prom_seg, agentes, nivel_servicio_pct

Qué hace:
  1. PRONÓSTICO: para una fecha objetivo, promedia el volumen de los mismos
     intervalos en las semanas anteriores (mismo día de la semana).
  2. DOTACIÓN: con Erlang C calcula cuántos agentes hacen falta para cumplir
     tu nivel de servicio (por ejemplo 80/20) y le suma la merma (shrinkage).

Uso:
  python3 erlang.py --archivo QueueTotals.csv --fecha 2026-05-14 \
      --cola Reservaciones-Voice --nivel 0.80 --umbral 20 --merma 0.30

Solo usa la librería estándar de Python.
"""
import argparse
import csv
import math
from collections import defaultdict
from datetime import datetime


def erlang_c(agentes, carga):
    """Probabilidad de que una llamada tenga que esperar (Erlang C).
    carga = llamadas por segundo * duración media (en 'erlangs')."""
    if agentes <= carga:
        return 1.0
    # Suma de la serie, calculada con términos que no se desbordan
    termino = 1.0
    suma = 1.0
    for k in range(1, agentes):
        termino *= carga / k
        suma += termino
    termino *= carga / agentes          # carga^agentes / agentes!
    parte = termino * agentes / (agentes - carga)
    return parte / (suma + parte)


def nivel_de_servicio(agentes, carga, aht, umbral):
    """Fracción de llamadas contestadas dentro de 'umbral' segundos."""
    if agentes <= carga:
        return 0.0
    pw = erlang_c(agentes, carga)
    return 1.0 - pw * math.exp(-(agentes - carga) * umbral / aht)


def agentes_necesarios(llamadas, aht, intervalo_seg=900, nivel=0.80, umbral=20):
    """Cuántos agentes en línea necesitas para cumplir el nivel de servicio."""
    if llamadas <= 0 or aht <= 0:
        return 0
    carga = llamadas * aht / intervalo_seg   # erlangs
    agentes = max(1, math.ceil(carga))
    while nivel_de_servicio(agentes, carga, aht, umbral) < nivel:
        agentes += 1
        if agentes > 10000:
            raise ValueError("No converge: revisa los datos")
    return agentes


def leer_cola(ruta, cola):
    """Devuelve filas de la cola pedida como diccionarios."""
    filas = []
    with open(ruta, newline="", encoding="utf-8") as f:
        for r in csv.reader(f):
            if len(r) < 11 or r[2].strip() != cola:
                continue
            filas.append({
                "fecha": datetime.strptime(r[0].strip(), "%Y-%m-%d").date(),
                "intervalo": r[1].strip(),
                "total": float(r[3]),
                "aht": float(r[5]),
                "agentes": float(r[9]),
            })
    return filas


def pronostico(filas, fecha_objetivo):
    """Promedia volumen y AHT de la misma hora en el mismo día de la semana."""
    dia = fecha_objetivo.weekday()
    por_intervalo = defaultdict(list)
    for f in filas:
        if f["fecha"].weekday() == dia and f["fecha"] < fecha_objetivo:
            por_intervalo[f["intervalo"]].append(f)
    resultado = {}
    for intervalo, lista in sorted(por_intervalo.items()):
        n = len(lista)
        resultado[intervalo] = {
            "llamadas": sum(x["total"] for x in lista) / n,
            "aht": sum(x["aht"] for x in lista) / n,
            "semanas": n,
        }
    return resultado


def main():
    ap = argparse.ArgumentParser(description="Pronóstico y dotación (Erlang C)")
    ap.add_argument("--archivo", required=True, help="QueueTotals.csv de NCC")
    ap.add_argument("--fecha", required=True, help="Fecha objetivo AAAA-MM-DD")
    ap.add_argument("--cola", required=True, help="Ej.: Reservaciones-Voice")
    ap.add_argument("--nivel", type=float, default=0.80, help="Nivel de servicio (0.80 = 80%%)")
    ap.add_argument("--umbral", type=int, default=20, help="Segundos para contestar")
    ap.add_argument("--merma", type=float, default=0.30,
                    help="Merma: vacaciones, descansos, capacitación (0.30 = 30%%)")
    args = ap.parse_args()

    objetivo = datetime.strptime(args.fecha, "%Y-%m-%d").date()
    filas = leer_cola(args.archivo, args.cola)
    if not filas:
        raise SystemExit(f"No encontré datos para la cola '{args.cola}'.")
    pron = pronostico(filas, objetivo)
    if not pron:
        raise SystemExit("No hay semanas anteriores del mismo día para pronosticar.")

    print("intervalo,semanas_usadas,llamadas_pronostico,aht_seg,"
          "agentes_en_linea,agentes_con_merma")
    for intervalo, d in pron.items():
        en_linea = agentes_necesarios(d["llamadas"], d["aht"],
                                      nivel=args.nivel, umbral=args.umbral)
        con_merma = math.ceil(en_linea / (1 - args.merma))
        print(f"{intervalo},{d['semanas']},{d['llamadas']:.1f},{d['aht']:.0f},"
              f"{en_linea},{con_merma}")


if __name__ == "__main__":
    main()
