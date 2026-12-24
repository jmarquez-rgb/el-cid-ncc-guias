[← Anterior: Reportes estándar](01-reportes-estandar-y-programacion.md) · [Siguiente: Datos de encuestas →](03-datos-de-encuestas.md)

# Reportes personalizados con SQL (Generic Report)

Un **Generic Report** ejecuta SQL (BigQuery) sobre las tablas de datos de NCC y se puede correr, filtrar y programar como cualquier otro reporte.

## Crear

**Options Menu → Reports → + →** `Name`, `Type = Generic Report` → **Save**. En el editor de consulta, reemplace el contenido de ejemplo (`{ }`) con su SQL.

## Estructura

```sql
WITH vista1 AS (
  SELECT userId, status, createdAt
  FROM `DATA_USERS_STATUS`
  WHERE ${partitionTime}
    AND createdAt BETWEEN ${startTime} AND ${endTime}
    AND userId IN ${users}
),
vista2 AS (
  SELECT userId, CONCAT(U.firstName, ' ', U.lastName) AS agentName
  FROM `TABLA_USUARIOS` U
)
SELECT agentName AS AgentName, status AS Status
FROM vista1
JOIN vista2 USING (userId)
```

Los alias de la consulta final son los **títulos de columna**. **[CONFIRMAR]** nombres reales de tablas y columnas con la consulta de abajo; los del ejemplo son ilustrativos.

## Parámetros de NCC

| Parámetro | Valor |
|---|---|
| `${startTime}`, `${endTime}` | Rango elegido (epoch ms) |
| `${partitionTime}` | **Obligatorio** en tablas particionadas de BigQuery; sin él se escanea todo. No usar en tablas de ETL |
| `${users}`, `${queue}`, `${campaigns}` | Filtros elegidos |
| `${timezone}` | Zona horaria del filtro. En funciones, entre comillas dobles: `"${timezone}"` |

Buenas prácticas: SQL en varias líneas, `SAFE_DIVIDE` para porcentajes, agrupar por ID y no por nombre (colas homónimas se mezclan) y vigilar `JOIN` que multipliquen filas (un workitem con varias colas).

## Descubrir columnas

```sql
SELECT column_name, data_type
FROM `<PROYECTO>.<DATASET>.INFORMATION_SCHEMA.COLUMNS`
WHERE table_name = 'DATA_WORKITEMS'
ORDER BY ordinal_position
```

El patrón de proyecto observado es `thrio-prod-<tenantId>` con dataset `<tenantId>`. **[CONFIRMAR]** con su contacto de Nextiva el proyecto/dataset de su tenant y si tienen acceso directo a BigQuery o solo a través de Generic Report. Algunas tablas requieren un ETL para ser consultables; si le falta una, solicítelo.

## Fila de totales

```sql
SELECT 'Total' AS label, COUNT(id) AS Total FROM (...)
UNION ALL ...
```

Tablas útiles para WFM: `DATA_WORKITEMS`, `DATA_WORKITEMS_QUEUES`, `DATA_WORKITEMS_USERS`, `DATA_USERS_STATUS`. Plantillas en `ejemplos/sql/`.

## Validación

Corra con un rango corto, compare totales contra un reporte estándar (Queue Interval, Agent Status) y luego [prográmelo](01-reportes-estandar-y-programacion.md).

[← Anterior: Reportes estándar](01-reportes-estandar-y-programacion.md) · [Siguiente: Datos de encuestas →](03-datos-de-encuestas.md)
