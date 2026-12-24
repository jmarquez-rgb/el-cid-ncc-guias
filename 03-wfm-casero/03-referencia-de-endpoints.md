[← Anterior: Fuentes de datos](02-fuentes-de-datos.md) · [Siguiente: Adherencia →](04-adherencia.md)

# Referencia de endpoints

Convenciones: `authorization: <token>` sin `Bearer`; fechas en epoch ms; base `{location}`. Ver [autenticación](../00-empezar/02-autenticacion.md).

| Uso | Método y ruta | Estado |
|---|---|---|
| Token | `GET https://login.thrio.com/provider/token-with-authorities` (Basic) → `{token, location}` | VERIFICADO |
| Historial de workitems | `GET /analytics/api/v1/types/workitems/history` | VERIFICADO |
| Grabación + transcripción | `GET /analytics/api/types/recording/{recordingId}` | VERIFICADO |
| Estado del agente / mover a cola | `POST /users/api/workitems/{workitemId}/function/{functionId}` | VERIFICADO |
| Datos de bot a workflow | `POST /workflows/api/surveyevent/{workitemId}` | VERIFICADO |
| REST Call guardada | `/rest-calls/api/restcallwithresponse/{id}` | VERIFICADO |
| Leads / listas de marcado | Base `/data/api`: `/types/outboundlist/{id}/lead`, `/leads`, `/leadsupsert`, `GET /types/leads/{listId}`, `/types/commconsent/batch` | VERIFICADO |
| Prioridad y canal de una cola | Bajo `/data/api/types/queue/{queueId}/...` | **[CONFIRMAR]** rutas exactas |
| Ejecutar un reporte / bajar su salida por API | — | **[CONFIRMAR]** no documentado en lo revisado |
| Estado de agentes en vivo por API | — | **[CONFIRMAR]** no documentado |
| Disponibilidad de cola en vivo por API | — | **[CONFIRMAR]** no documentado (el botón *Availability* de la encuesta sí la muestra al agente) |

## Historial de workitems

Parámetros: `rows`, `start`, `q`, `workitemType` (`InboundCall`, `OutboundCall`…), `rangeType=dateRange`, `rangeFrom`, `rangeTo`. Paginación con `start`.

## Grabación

Requiere el rango (`rangeType`, `rangeFrom`, `rangeTo`) alrededor del `createdAt`, y el permiso `[type]:[recording]:[read]`. `recordingURL` firmada de ~30 min.

## Cambiar estado de agente

```json
{ "giveControlWorkflow": "true",
  "data": { "queueId": "<id>", "priority": "Standard" },
  "statusId": "<id estado>", "status": "3" }
```

`status` numérico: AVAILABLE 0, LOGGED_IN 1, LOGGED_OUT 2, BUSY 3 (todos los personalizados), NO_ANSWER 4, AVAILABLE_WORKING −1, AVAILABLE_WRAPUP −2. Con nombre en vez de número el agente queda atascado en "Working".

Uso posible en un WFM: mover agentes a un estado de capacitación según el horario. Pruébelo primero con un usuario de pruebas.

## Sin API: use Generic Report

Para lo marcado como no documentado, el camino soportado es [Generic Report](../02-reportes/02-generic-report-sql.md) programado ([fuentes A y B](02-fuentes-de-datos.md)).

[← Anterior: Fuentes de datos](02-fuentes-de-datos.md) · [Siguiente: Adherencia →](04-adherencia.md)
