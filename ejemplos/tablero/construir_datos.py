#!/usr/bin/env python3
"""
construir_datos.py - Convierte los CSV de NCC en un data.json para el tablero.

Entradas (ver 03-wfm-casero/02-fuentes-de-datos.md):
  --cola         CSV de cola por intervalo de 15 min, sin encabezado:
                 fecha, intervalo, cola-canal, total, contestadas, aht_seg,
                 abandonadas, backlog, tiempo_cola_prom_seg, agentes, nivel_servicio_pct
  --adherencia   (opcional) salida CSV de adherencia.py

Salida: data.json con KPIs por fecha, filas por intervalo y adherencia por agente.
Solo usa la biblioteca estándar. El tablero (index.html) lee solo este archivo:
el token de NCC nunca llega al navegador.

Uso:
  python3 construir_datos.py --cola ../datos/QueueTotals_ejemplo.csv \
      --adherencia adherencia.csv --salida data.json
"""
import argparse
import csv
import json
from collections import defaultdict
from datetime import datetime, timezone


def leer_cola(ruta):
    filas = []
    with open(ruta, newline="", encoding="utf-8") as f:
        for r in csv.reader(f):
            if len(r) < 11:
                continue
            filas.append({
                "fecha": r[0].strip(),
                "intervalo": r[1].strip(),
                "cola": r[2].strip(),
                "total": float(r[3]),
                "contestadas": float(r[4]),
                "aht": float(r[5]),
                "abandonadas": float(r[6]),
                "backlog": float(r[7]),
                "tiempo_cola": float(r[8]),
                "agentes": float(r[9]),
                "sla": float(r[10]),
            })
    return filas


def leer_adherencia(ruta):
    if not ruta:
        return []
    with open(ruta, newline="", encoding="utf-8") as f:
        return [{
            "agente": r["agente"],
            "programados": int(r["minutos_programados"]),
            "en_adherencia": int(r["minutos_en_adherencia"]),
            "pct": float(r["adherencia_pct"]),
            "detalle": r["detalle_fuera_de_adherencia"],
        } for r in csv.DictReader(f)]


def kpis(filas):
    total = sum(x["total"] for x in filas)
    cont = sum(x["contestadas"] for x in filas)
    aband = sum(x["abandonadas"] for x in filas)
    aht = sum(x["aht"] * x["contestadas"] for x in filas) / cont if cont else 0
    sla = sum(x["sla"] * x["total"] for x in filas) / total if total else 0
    return {
        "total": int(total),
        "contestadas": int(cont),
        "abandonadas": int(aband),
        "abandono_pct": round(100 * aband / total, 1) if total else 0,
        "aht_seg": round(aht),
        "sla_pct": round(sla, 1),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cola", required=True)
    ap.add_argument("--adherencia")
    ap.add_argument("--salida", default="data.json")
    args = ap.parse_args()

    filas = leer_cola(args.cola)
    por_fecha = defaultdict(list)
    for x in filas:
        por_fecha[x["fecha"]].append(x)

    salida = {
        "generado": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "fechas": {
            f: {"kpis": kpis(v), "intervalos": sorted(v, key=lambda z: (z["cola"], z["intervalo"]))}
            for f, v in sorted(por_fecha.items())
        },
        "adherencia": leer_adherencia(args.adherencia),
    }
    with open(args.salida, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=2)
    print(f"{args.salida}: {len(filas)} filas, {len(por_fecha)} fechas")


if __name__ == "__main__":
    main()
