[← Anterior: Visualizaciones de BI](../06-control-del-marcador/03-visualizaciones-de-bi.md) · [Siguiente: Lista de verificación →](02-lista-de-verificacion.md)

# Errores comunes

| Síntoma | Causa probable | Acción |
|---|---|---|
| 401 con token recién emitido | Prefijo `Bearer` | Enviar el JWT crudo |
| 401 `T_BAD_CREDENTIALS` | Credenciales/SSO | Security Token; no reintentar en bucle |
| 403 | Token vencido o perfil sin permiso | Renovar / ajustar perfil |
| 403 solo desde Python `urllib` | User-Agent bloqueado | Fijar User-Agent propio |
| 400 en grabación | Falta rango de fechas | `rangeType`, `rangeFrom`, `rangeTo` |
| Historial vacío | Fechas en segundos | Usar milisegundos |
| `recordingURL` caducada | Firma de ~30 min | Solicitar de nuevo |
| Estado del agente atascado en "Working" | `status` enviado como nombre | Enviar el tipo numérico |
| `surveyevent` sin efecto | `type` no coincide con un estado | Nombre exacto del estado |
| Datos de Sofía incompletos | Cada POST sobrescribe | Un POST completo, o guardar entre POST |
| Llamada de Sofía sin rastro en reportes | Falta `hangup` | Enviar siempre `hangup` |
| Campo no aparece en reporte | Sin `Report Label` | Definirlo |
| Generic Report lento | Falta `${partitionTime}` | Agregarlo (no en tablas ETL) |
| Totales distintos al reporte estándar | `JOIN` que multiplica filas o agrupación por nombre | Agrupar por ID; revisar joins |
| Adherencia baja de golpe | Estado sin mapear | Revisar avisos de `adherencia.py` |
| Dashboard da 403 "Pending setup" | Falta autoridad `type/function` `[search, view]` | Agregarla y volver a iniciar sesión (las autoridades van en el JWT) |
| Widget Grid no aparece | No está en una Home Tab asignada | Agregarlo a una Home Tab y asignarla |
| Informe de BI en blanco en el panel URL | El BI bloquea el incrustado (`frame-ancestors`) | Permitir el dominio de NCC o usar Reverse Proxy |
| Tablero con datos viejos | Falló el trabajo programado | Alerta de fallo y hora de actualización visible |

[← Anterior: Visualizaciones de BI](../06-control-del-marcador/03-visualizaciones-de-bi.md) · [Siguiente: Lista de verificación →](02-lista-de-verificacion.md)
