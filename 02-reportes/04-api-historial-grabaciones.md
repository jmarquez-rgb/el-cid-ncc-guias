[← Anterior: Datos de encuestas](03-datos-de-encuestas.md) · [Siguiente: WFM · Arquitectura →](../03-wfm-casero/01-arquitectura.md)

# API: historial, grabaciones y transcripciones

Requisitos: token ([guía](../00-empezar/02-autenticacion.md)) y, para grabaciones, el permiso `[type]:[recording]:[read]`.

## 1. Historial de workitems

`GET {location}/analytics/api/v1/types/workitems/history`

| Parámetro | Descripción |
|---|---|
| `rows`, `start` | Paginación |
| `q` | Búsqueda (por ejemplo un `workitemId`) |
| `workitemType` | `InboundCall`, `OutboundCall`, … |
| `rangeType=dateRange`, `rangeFrom`, `rangeTo` | Rango en epoch ms |

`objects[]` incluye `_id` (workitemId), `callId`, `createdAt`, `from`, `to`, y `recordingId` si se grabó.

```bash
FROM=$(( ($(date +%s) - 86400) * 1000 )); TO=$(( $(date +%s) * 1000 ))
curl -s -H "authorization: $NCC_TOKEN" -H "accept: application/json" \
  "$NCC_CLUSTER/analytics/api/v1/types/workitems/history?rows=500&start=0&q=&workitemType=InboundCall&rangeType=dateRange&rangeFrom=$FROM&rangeTo=$TO"
```

## 2. Grabación

`GET {location}/analytics/api/types/recording/{recordingId}?rangeType=dateRange&rangeFrom=..&rangeTo=..`

El rango debe **rodear** el `createdAt` de la llamada (por ejemplo ±1 día); sin él, `400`. Respuesta: `recordingURL` (firmada, ~**30 min**), `filename`, `duration`, `transcripts[]`. Descargue el audio de inmediato; si vence, vuelva a pedir la grabación.

## 3. Transcripción

| Modo | Dónde |
|---|---|
| Posterior a la llamada | `transcripts[]` en la grabación |
| Tiempo real | En el workitem (`history?q=<workitemId>` → `transcriptionMessages`); resumen con IA en `summary` |

Cada segmento: `content`, `speakerType` (`USER` = agente, `CLIENT` = quien llamó), `startedAt`/`endedAt` (segundos), `speakerId`. Para reconstruir el diálogo: ordene por `startedAt`, etiquete por `speakerType` y una segmentos consecutivos del mismo hablante. No todas las llamadas se transcriben.

## Errores

| Síntoma | Causa |
|---|---|
| 403 | Token vencido o sin permiso de grabaciones |
| 400 | Falta `rangeType`/`rangeFrom`/`rangeTo` en grabación |
| `recordingURL` vacío / 404 | No se grabó o aún no termina |
| 403 desde Python `urllib` | User-Agent bloqueado: fije uno propio |

Cliente de ejemplo: `ejemplos/scripts/ncc_client.py`.

[← Anterior: Datos de encuestas](03-datos-de-encuestas.md) · [Siguiente: WFM · Arquitectura →](../03-wfm-casero/01-arquitectura.md)
