[← Anterior: Arquitectura](01-arquitectura.md) · [Siguiente: Referencia de endpoints →](03-referencia-de-endpoints.md)

# Fuentes de datos para el WFM

Todas se configuran desde su administración de NCC, sin intervención de Nextiva (salvo lo marcado **[CONFIRMAR]**).

## Fuente A · Generic Report programado: estados de agentes (adherencia)

Cree un Generic Report sobre `DATA_USERS_STATUS` que devuelva, por cambio de estado: agente, nombre de estado, tipo de estado y fecha-hora en su zona horaria. Plantilla: `ejemplos/sql/estados_de_agentes.sql`.

Programación: pestaña **Schedule** → `Time` (regla de Business Event, por ejemplo cada hora o al cierre), `Export Format` CSV, **Exclude CSV Headers** (fije su esquema una sola vez), entrega por correo o File Server.

Contrato de entrada del script `adherencia.py`, CSV sin encabezado:

```
agente,estado,tipo_estado,fecha_hora      # 2026-05-07 09:05:22
```

Notas:

- Cada fila es un **cambio**; un estado dura hasta el siguiente cambio del mismo agente.
- Incluya el estado al inicio del rango (o ejecute con un margen hacia atrás) para conocer el estado vigente al comienzo.
- Use `"${timezone}"` para formatear fechas.

## Fuente B · Generic Report programado: cola por intervalo de 15 min (pronóstico)

Plantilla: `ejemplos/sql/cola_por_intervalo.sql`. Una fila por cola/canal y por intervalo alineado a :00/:15/:30/:45. Esquema esperado por `erlang.py`:

| # | Columna |
|---|---|
| 1 | Fecha (`AAAA-MM-DD`) |
| 2 | Intervalo (`09:00-09:15`) |
| 3 | `Cola-Canal` (por ejemplo `Reservaciones-Voice`) |
| 4 | Total recibidas |
| 5 | Contestadas |
| 6 | AHT (s) |
| 7 | Abandonadas |
| 8 | Backlog |
| 9 | Tiempo promedio en cola (s) |
| 10 | Agentes (staff) |
| 11 | Nivel de servicio % |

Alternativa sin SQL: el reporte estándar **Queue Interval** / **Queue KPI and SLA** programado en CSV ([catálogo](../02-reportes/01-reportes-estandar-y-programacion.md)). Ajuste el lector de `erlang.py` al orden de sus columnas.

Defina un método único de nivel de servicio (por ejemplo, contestadas ≤ N s ÷ ofrecidas) y documente cómo trata los abandonos cortos.

## Fuente C · API de historial de workitems (pull)

Para conciliar, enriquecer por interacción o recuperar huecos:

```
GET {location}/analytics/api/v1/types/workitems/history
    ?rows=500&start=0&workitemType=InboundCall
    &rangeType=dateRange&rangeFrom=<ms>&rangeTo=<ms>
```

Pagine con `start` hasta agotar `objects[]`. Detalles en [la guía de API](../02-reportes/04-api-historial-grabaciones.md) y `ejemplos/scripts/ncc_client.py`.

## Referencia: definiciones de la exportación nativa de WFM de NCC

NCC incluye una exportación nativa de archivos para WFM, configurable por Nextiva. **No es necesaria** para esta arquitectura, pero sus definiciones son una buena referencia para sus propios reportes:

- **RTH (estados):** User Name, Status Name, Status Type, Date. Una fila por cambio; sin encabezado.
- **Queue (cada 15 min):** Date, Time Range, Queue-MediaType, Total, Answered, Avg Handle Time (s), Dropped, Backlog, Avg Queue Time (s), Staff, SLA %.
- **Agent Scorecard (solo voz):** User Name, Date, Start, End, Login, Talk, Wrapup, Hold, Aux, Aux In, Aux Out, Idle, Actual Calls, Answered, Abandoned.
- Sin histórico hacia atrás: solo exporta lo nuevo desde su activación.

## Sobre los estados

Defina su **mapa de estados**: `ejemplos/datos/mapa_estados_ejemplo.csv` traduce nombres de estado de NCC a actividades (`trabajo`, `descanso`, `comida`, `fuera`). Use el **nombre** del estado; los códigos numéricos pueden diferir entre fuentes (los estados personalizados son tipo BUSY). Obtenga la lista de estados de su tenant de una muestra real.

[← Anterior: Arquitectura](01-arquitectura.md) · [Siguiente: Referencia de endpoints →](03-referencia-de-endpoints.md)
