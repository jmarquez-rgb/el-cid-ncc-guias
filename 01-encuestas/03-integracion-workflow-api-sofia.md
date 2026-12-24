[← Anterior: Ejemplo](02-ejemplo-reservaciones.md) · [Siguiente: Encuesta de calidad →](04-encuesta-de-calidad.md)

# Integración: workflow, APIs y Sofía

## 1. Encuesta ⇄ workflow

**Encuesta → workflow.** Un botón envía un evento. En el workflow, el estado en espera usa **Wait for message**; el mensaje llega como `currentSurveyEvent`:

| Parte | Descripción |
|---|---|
| `type` | **Nombre del estado** del workflow al que se salta (`transitionbyname`) |
| `data` | Datos enviados por la encuesta |

**Workflow → encuesta.** Componente **Notification To Survey**; en la encuesta, el panel **Waiting on Event** lo recibe.

**Variables al dashboard del supervisor.** En el workflow, **Save Variable** con **Send to Dashboard**; en el dashboard del workitem, cree un **Custom Field** con el mismo nombre de variable.

**Panel desde el dashboard del supervisor.** Active **Allow Panel in Dashboard** en el panel; el workflow usa el estado `SupervisorState`.

Cuidado con los formatos de valores en **Save Variable** y **Conditions**: un formato incorrecto puede hacer que el workflow no se comporte como se espera sin generar error. Revise antes de publicar.

## 2. Mover un workitem a una cola o cambiar el estado del agente

```
POST {location}/users/api/workitems/{workitemId}/function/{functionId}
```

```json
{
  "giveControlWorkflow": "true",
  "data": { "queueId": "<ID_COLA>", "priority": "Standard" },
  "statusId": "<ID_ESTADO>",
  "status": "3"
}
```

`status` es el **tipo numérico**, no el nombre. Un nombre (`"After Call Work"`) deja al agente atascado en "Working".

| Tipo | Valor |
|---|---|
| AVAILABLE | 0 |
| LOGGED_IN | 1 |
| LOGGED_OUT | 2 |
| BUSY (incluye todos los estados personalizados) | 3 |
| NO_ANSWER | 4 |
| AVAILABLE_WORKING | -1 |
| AVAILABLE_WRAPUP | -2 |

**Transferencias entre departamentos:** una transferencia directa agente→agente no pasa por el workflow, así que la encuesta del origen viaja con la llamada. Para que el destino vea su propia encuesta, transfiera hacia una **campaña** distinta con su workflow y encuesta. **[CONFIRMAR]** este diseño en su ambiente.

## 3. Sofía (XBert) → agente humano

> Este es el método de API documentado para un IVR/bot externo. **[CONFIRMAR]** si su integración con Sofía usa este método o uno nativo de la plataforma.

Flujo:

1. El workflow transfiere (estado **External Transfer**) a Sofía con headers SIP.
2. Sofía obtiene token ([guía](../00-empezar/02-autenticacion.md)).
3. Durante la llamada envía datos con `surveyevent`.
4. Al final envía `agentTransfer` (pasa a un agente) o `hangup` (resolvió sola).

**Headers SIP** (sin caracteres especiales ni espacios): `X-workitemId` (`workitem.workitemId`, **imprescindible**), `X-OriginatingANI`, `X-OriginatingDNIS`, `X-Language`.

**External Transfer:** `No Answer Timeout` 30, `Record Call` True, `State to Route Call on Connect Failure` = `agentTransfer` (plan B a humano), `On Success State` = `waitForMessage`.

### Endpoint

```
POST {location}/workflows/api/surveyevent/{workitemId}
Content-Type: application/json
authorization: <token>
```

```json
{ "fromId": "", "type": "updateCallInfo",
  "data": { "NombreSocio": "Juan Pérez", "Intencion": "cambio_reservacion", "Verificado": "true" } }
```

| `type` | Efecto |
|---|---|
| `updateCallInfo` | Guarda datos en `workitem.currentSurveyEvent.data`; persisten solo si el workflow los guarda (Save Variable o script) |
| `agentTransfer` | El workflow retoma la llamada, guarda los datos y la envía a un agente |
| `hangup` | Guarda los datos y termina la llamada |

Reglas:

- Siempre envíe `hangup` cuando Sofía resuelva sola; de lo contrario la llamada no deja rastro en reportes ni historial.
- `type` debe coincidir **exactamente** con el nombre de un estado (`updateCallInfo`, `agentTransfer`, `hangup`); si no, no ocurre nada ni hay error.
- **Cada POST sobrescribe** `currentSurveyEvent`. O bien un único POST con todos los campos, o varios POST con el workflow guardando cada uno antes del siguiente.
- El script agrega solo los campos de primer nivel de `data`; un objeto anidado se reemplaza completo. Envíe campos planos.
- Respuestas: `200` aceptado, `403` sin permiso o workitem de otro cluster, `500` error del servidor.

### Mostrar los datos al agente

Un script del workflow reúne los datos en `workitem.data.callInfo`. En la encuesta del agente, un campo **Text**/**HTML** o un **Input** `Read Only` en el primer panel los muestra, por ejemplo `${workitemInformation.data.callInfo.ResumenLlamada}`. **[CONFIRMAR]** la sintaxis exacta de variables en su versión.

[← Anterior: Ejemplo](02-ejemplo-reservaciones.md) · [Siguiente: Encuesta de calidad →](04-encuesta-de-calidad.md)
