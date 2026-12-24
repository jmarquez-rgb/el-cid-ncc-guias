[← Anterior: Errores comunes](01-errores-comunes.md) · [Inicio](../README.md)

# Lista de verificación

## Acceso
- [ ] Security Token con perfil de mínimo privilegio, guardado en un gestor de secretos.
- [ ] Rotación programada antes de ~180 días.
- [ ] Llamada de prueba al historial de workitems.

## Encuestas
- [ ] Plan de campos (`plantilla-plan-de-encuesta.csv`) con `Fieldname` y `Report Label`.
- [ ] Encuesta de Reservaciones construida y asignada a una campaña de prueba.
- [ ] APIs de El Cid (verificación, puntos, disponibilidad, reservación) conectadas a botones Action.
- [ ] Integración de Sofía probada (`updateCallInfo`, `agentTransfer`, `hangup`).
- [ ] Encuesta de calidad asignada a campaña y a supervisores.

## Reportes
- [ ] Generic Report creado y validado contra un reporte estándar.
- [ ] Reportes programados con esquema CSV fijo.

## WFM
- [ ] Fuentes A y B programadas y recibidas por su ingesta.
- [ ] Mapa de estados completo (lista de estados reales del tenant).
- [ ] ≥4 semanas de datos de cola.
- [ ] Pronóstico + Erlang C validados contra la realidad.
- [ ] Adherencia calculada con un día real.
- [ ] Puntos de [pendientes](../03-wfm-casero/06-limites-y-pendientes.md) resueltos y documentados.

[← Anterior: Errores comunes](01-errores-comunes.md) · [Inicio](../README.md)
