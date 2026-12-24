-- Plantilla de Generic Report: cambios de estado de agentes (insumo de adherencia).
-- [CONFIRMAR] Los nombres de columna y de la tabla de usuarios son ILUSTRATIVOS.
-- Verifique los reales con INFORMATION_SCHEMA.COLUMNS (ver 02-reportes/02-generic-report-sql.md).
-- Esquema de salida (sin encabezado al programar con "Exclude CSV Headers"):
--   agente, estado, tipo_estado, fecha_hora

WITH estados AS (
  SELECT
    userId,
    statusName,
    statusType,
    createdAt
  FROM `DATA_USERS_STATUS`
  WHERE ${partitionTime}
    AND createdAt BETWEEN ${startTime} AND ${endTime}
    AND userId IN ${users}
),
usuarios AS (
  SELECT
    userId,
    CONCAT(firstName, ' ', lastName) AS agentName
  FROM `TABLA_USUARIOS`
)
SELECT
  u.agentName AS agente,
  e.statusName AS estado,
  e.statusType AS tipo_estado,
  FORMAT_TIMESTAMP('%Y-%m-%d %H:%M:%S', TIMESTAMP_MILLIS(e.createdAt), "${timezone}") AS fecha_hora
FROM estados e
JOIN usuarios u ON u.userId = e.userId
ORDER BY u.agentName, e.createdAt
