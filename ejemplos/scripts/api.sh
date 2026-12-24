#!/usr/bin/env bash
# api.sh - Ejemplos de llamadas a la API de NCC con curl.
#
# ANTES DE USAR, en tu terminal (NO escribas el token en este archivo):
#   export NCC_CLUSTER="https://TU-CLUSTER.thrio.io"
#   export NCC_TOKEN="pega-aqui-tu-token"
#
# Uso:  bash api.sh historial
#       bash api.sh grabacion ID_DE_GRABACION
set -euo pipefail

: "${NCC_CLUSTER:?Falta NCC_CLUSTER}"
: "${NCC_TOKEN:?Falta NCC_TOKEN}"

case "${1:-}" in
  historial)
    # Últimas 24 horas (fechas en milisegundos)
    HASTA=$(( $(date +%s) * 1000 ))
    DESDE=$(( HASTA - 86400000 ))
    curl -s "$NCC_CLUSTER/analytics/api/v1/types/workitems/history?rows=100&start=0&rangeType=dateRange&rangeFrom=$DESDE&rangeTo=$HASTA" \
      -H "authorization: $NCC_TOKEN"
    ;;
  grabacion)
    ID="${2:?Falta el ID de la grabación}"
    # [CONFIRMAR] Agrega el rango de fechas que pide la API (ver 02-reportes/04-api-historial-grabaciones.md)
    curl -s "$NCC_CLUSTER/analytics/api/types/recording/$ID" \
      -H "authorization: $NCC_TOKEN"
    ;;
  *)
    echo "Uso: bash api.sh historial | grabacion ID"
    exit 1
    ;;
esac
