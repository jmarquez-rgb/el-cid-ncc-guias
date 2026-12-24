[← Anterior: Generic Report](02-generic-report-sql.md) · [Siguiente: API de historial y grabaciones →](04-api-historial-grabaciones.md)

# Datos de encuestas en reportes

Lo que el agente captura en la encuesta se consulta con dos reportes:

| Reporte | Salida |
|---|---|
| **Survey Statistics** | Gráfica de respuestas por elemento |
| **Detail Survey Workitems** | Una fila por workitem con sus respuestas |

Solo aparecen los campos con **Report Label**. Defínalo en la encuesta (pestaña User Survey → campo → Report Label); si piensa enviar el CSV a otro sistema, evite acentos.

## Columnas de Detail Survey Workitems

Name, Created At, Terminated At, From, To, Campaign, Type (Inbound, Outbound, SMS, Chat, Email, Predictive, Progressive), Disposition, Category, In Review Time, Ring Time, IVR Time, Total Queue Time, Talk Time, Wrapup Time, Duration, Termination (Agent, Customer, Unknown), List Name, Lead id; después, **una columna por cada Report Label**.

`Termination = Unknown` solo ocurre al desconectarse el WebRTC del agente. Los campos **Date** se guardan en epoch ms: en Excel, `=(A2/86400000)+DATE(1970,1,1)`.

## Uso

Programe el reporte en CSV ([guía](01-reportes-estandar-y-programacion.md)) e ingéstelo en su BI o base de datos. Preguntas típicas para El Cid **[AJUSTAR]**: solicitudes por tipo (`ec_tipoSolicitud`), llamadas por propiedad (`ec_propiedad`), tasa de resolución (`ec_resultado`), escalados por agente, duración por tipo de solicitud.

[← Anterior: Generic Report](02-generic-report-sql.md) · [Siguiente: API de historial y grabaciones →](04-api-historial-grabaciones.md)
