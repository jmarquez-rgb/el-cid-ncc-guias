[← Inicio](../README.md) · [Siguiente: Autenticación →](02-autenticacion.md)

# Conceptos de NCC

| Concepto | Descripción |
|---|---|
| **Tenant** | Su cuenta en NCC. Tiene un `tenantId`. |
| **Cluster** | Servidor donde vive el tenant: `https://<cluster>.thrio.io`. En estas guías, `{location}`. |
| **Workitem** | Una interacción (llamada, chat, SMS, correo). Tiene `workitemId` (`_id` en el historial). |
| **Campaña** | Agrupa reglas, workflow, encuesta y colas de una línea de atención. |
| **Cola (queue)** | Fila de espera de workitems para agentes. |
| **Disposición** | Resultado final de un workitem. |
| **Workflow** | Flujo automático (estados y componentes) que recorre un workitem. |
| **User Survey** | Pantalla del agente (paneles, campos, botones) ligada a la campaña. Es un formulario/guion, no una encuesta de satisfacción. |
| **Generic Report** | Reporte definido por SQL sobre BigQuery. |
| **Security Token** | Credencial de API de larga duración emitida por el administrador. |
| **XBert / Sofía** | Agente de IA que atiende llamadas y puede transferir a un agente con datos. |

## Tablas de datos (BigQuery) relevantes para reportes y WFM

| Tabla | Contenido |
|---|---|
| `DATA_WORKITEMS` | Workitems de todos los canales. |
| `DATA_WORKITEMS_QUEUES` | Paso de cada workitem por colas. |
| `DATA_WORKITEMS_USERS` | Agente que atendió cada workitem. |
| `DATA_USERS_STATUS` | Cada cambio de estado de los agentes. |

Los nombres de columna pueden variar por tenant. Consúltelos con `INFORMATION_SCHEMA` (ver [Generic Report](../02-reportes/02-generic-report-sql.md)).

## Estados de agente

Un estado tiene **nombre** (por ejemplo `Lunch`) y **tipo** (numérico). Los estados personalizados se reportan con tipo `BUSY`. Para lógica de WFM, use el **nombre** del estado y verifique contra datos reales de su tenant.

[← Inicio](../README.md) · [Siguiente: Autenticación →](02-autenticacion.md)
