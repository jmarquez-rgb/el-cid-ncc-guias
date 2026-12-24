[← Anterior: Encuesta de calidad](../01-encuestas/04-encuesta-de-calidad.md) · [Siguiente: Generic Report →](02-generic-report-sql.md)

# Reportes estándar y programación

Los reportes de NCC trabajan sobre datos históricos y comparten filtros (campañas, colas, usuarios, fechas, hora, intervalo, zona horaria).

## Catálogo

| Familia | Reportes |
|---|---|
| Agentes | Agent Call Detail, Disposition, Login, KPI, Media Volume, Occupancy, RPC, Scorecards, **Status**, Survey / Script Data |
| Campañas | Campaign Disposition, **Queue Interval**, Queue Summary, Scorecards, Volume Summary, Workitem Details |
| Colas | **Queue KPI and SLA**, Queue Abandon Detail, **Queue Interval** |
| Salida / dialer | Failed Outbound Leads, Outbound Detail Disposition, Outbound Detailed, Dialer Summary, List Disposition Summary, Scrub Summary, Summary, Summary Attempts |
| Encuestas | Survey Statistics, Detail Survey Workitems |

En negritas, los más útiles para WFM. Existen también en formato Microsoft Power BI. **[CONFIRMAR]** cómo habilitarlo.

## Crear y correr

**Options Menu → Reports → +**: `Name`, `Type`, filtros, `Export Filename`, **Save**. Para correr: botón **Play**.

**Restrict Users:** por defecto un usuario ve todos los reportes; al agregarlo en la pestaña *Restrict Users* de uno o más reportes, solo ve esos. Mantenga un administrador sin restricciones.

## Programación

Pestaña **Schedule** del reporte. El reporte se ejecuta con los filtros y el rango **guardados** en él (si el rango es relativo, como "ayer", cada ejecución usa el período actual).

| Campo | Descripción |
|---|---|
| Run Report As | Usuario con cuyos permisos se ejecuta |
| Time | Regla de **Business Event** que define cuándo corre |
| Email Attachment Name | Nombre del archivo |
| Export Format | Solo **CSV** |
| CSV Separator | Separador alternativo (`;`) |
| Exclude CSV Headers | Omite la fila de títulos |
| Raw data | **[CONFIRMAR]** qué cambia exactamente |

**Delivery Options:** `Email Account`, `Email Recipients`, `Email Subject`, `File Server` (entrega por SFTP/almacenamiento). **[CONFIRMAR]** si pueden dar de alta un File Server desde su administración o si ya hay uno disponible en el tenant.

## Reportes programados como fuente de datos

Un reporte programado con entrega por correo o File Server es la forma más sencilla de alimentar un proceso propio (por ejemplo, el WFM) sin llamar a la API: defina el reporte, programe su entrega y haga que su sistema ingiera el CSV. Para ingesta estable, fije `CSV Separator` y `Exclude CSV Headers` una sola vez. Más en [WFM: fuentes de datos](../03-wfm-casero/02-fuentes-de-datos.md).

[← Anterior: Encuesta de calidad](../01-encuestas/04-encuesta-de-calidad.md) · [Siguiente: Generic Report →](02-generic-report-sql.md)
