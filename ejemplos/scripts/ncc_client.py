#!/usr/bin/env python3
"""
ncc_client.py - Cliente mínimo de NCC (solo biblioteca estándar).

Variables de entorno:
  NCC_CLUSTER   https://<cluster>.thrio.io        (o se obtiene del login)
  NCC_TOKEN     Security Token (JWT crudo, sin "Bearer")
  -- o --
  NCC_USER / NCC_PASS   cuenta de servicio para login Basic (token ~16 h)

Uso:
  python3 ncc_client.py historial --horas 24 [--tipo InboundCall]
"""
import argparse
import base64
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "elcid-wfm/1.0"  # urllib por defecto puede ser bloqueado (403)
LOGIN = "https://login.thrio.com/provider/token-with-authorities"


def _get(url, headers):
    req = urllib.request.Request(url, headers={"User-Agent": UA, **headers})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"HTTP {e.code} en {url.split('?')[0]}: {e.read()[:200]!r}")


def credenciales():
    """Devuelve (token, cluster)."""
    token = os.environ.get("NCC_TOKEN")
    cluster = os.environ.get("NCC_CLUSTER")
    if token and cluster:
        return token, cluster.rstrip("/")
    user, pwd = os.environ.get("NCC_USER"), os.environ.get("NCC_PASS")
    if not (user and pwd):
        raise SystemExit("Defina NCC_TOKEN y NCC_CLUSTER, o NCC_USER y NCC_PASS.")
    basic = base64.b64encode(f"{user}:{pwd}".encode()).decode()
    j = _get(LOGIN, {"Authorization": f"Basic {basic}"})
    return j["token"], j["location"].rstrip("/")


def historial(token, cluster, desde_ms, hasta_ms, tipo="InboundCall", filas=500):
    """Itera los workitems del rango, paginando con 'start'."""
    inicio = 0
    while True:
        q = urllib.parse.urlencode({
            "rows": filas, "start": inicio, "q": "", "workitemType": tipo,
            "rangeType": "dateRange", "rangeFrom": desde_ms, "rangeTo": hasta_ms,
        })
        datos = _get(f"{cluster}/analytics/api/v1/types/workitems/history?{q}",
                     {"authorization": token, "accept": "application/json"})
        objetos = datos.get("objects", [])
        yield from objetos
        if len(objetos) < filas:
            return
        inicio += filas


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    h = sub.add_parser("historial")
    h.add_argument("--horas", type=int, default=24)
    h.add_argument("--tipo", default="InboundCall")
    args = ap.parse_args()

    token, cluster = credenciales()
    if args.cmd == "historial":
        hasta = int(time.time() * 1000)
        desde = hasta - args.horas * 3600 * 1000
        n = 0
        for w in historial(token, cluster, desde, hasta, args.tipo):
            print(json.dumps({k: w.get(k) for k in
                  ("_id", "callId", "createdAt", "from", "to", "recordingId")}))
            n += 1
        print(f"# {n} workitems", file=sys.stderr)


if __name__ == "__main__":
    main()
