-- Plantilla de Generic Report: cola por intervalo de 15 minutos (insumo de pronóstico).
-- [CONFIRMAR] Los nombres de tabla y columna son ILUSTRATIVOS; verifique con INFORMATION_SCHEMA.
-- Esquema de salida (ver 03-wfm-casero/02-fuentes-de-datos.md, fuente B):
--   fecha, intervalo, cola_canal, total, contestadas, aht_seg, abandonadas,
--   backlog, tiempo_cola_prom_seg, agentes, nivel_servicio_pct
-- Notas:
--   * Agrupe por ID de cola, no por nombre.
--   * Defina un único criterio de nivel de servicio (p. ej. contestadas en <= 20 s / ofrecidas).
--   * "agentes" y "backlog" requieren otra fuente (estados / posición en cola): complételos o déjelos en 0.

WITH w AS (
  SELECT
    queueId,
    queueName,
    mediaType,
    TIMESTAMP_MILLIS(enteredQueueAt) AS entrada,
    answeredAt,
    abandoned,
    handleTimeSec,
    queueTimeSec
  FROM `DATA_WORKITEMS_QUEUES`
  WHERE ${partitionTime}
    AND enteredQueueAt BETWEEN ${startTime} AND ${endTime}
    AND queueId IN ${queue}
)
SELECT
  FORMAT_TIMESTAMP('%Y-%m-%d', entrada, "${timezone}") AS fecha,
  CONCAT(
    FORMAT_TIMESTAMP('%H:%M', TIMESTAMP_TRUNC(entrada, MINUTE), "${timezone}"), '-',
    FORMAT_TIMESTAMP('%H:%M', TIMESTAMP_ADD(TIMESTAMP_SECONDS(900 * DIV(UNIX_SECONDS(entrada), 900)), INTERVAL 15 MINUTE), "${timezone}")
  ) AS intervalo,
  CONCAT(queueName, '-', mediaType) AS cola_canal,
  COUNT(*) AS total,
  COUNTIF(answeredAt IS NOT NULL) AS contestadas,
  ROUND(AVG(handleTimeSec), 0) AS aht_seg,
  COUNTIF(abandoned) AS abandonadas,
  0 AS backlog,
  ROUND(AVG(queueTimeSec), 0) AS tiempo_cola_prom_seg,
  0 AS agentes,
  ROUND(100 * SAFE_DIVIDE(COUNTIF(answeredAt IS NOT NULL AND queueTimeSec <= 20), COUNT(*)), 1) AS nivel_servicio_pct
FROM w
GROUP BY fecha, intervalo, queueId, cola_canal
ORDER BY fecha, intervalo
