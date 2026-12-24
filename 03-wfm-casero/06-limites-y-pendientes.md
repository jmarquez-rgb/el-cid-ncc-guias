[← Anterior: Pronóstico y dotación](05-pronostico-y-dotacion.md) · [Siguiente: Construir su tablero →](../05-tablero-propio/01-construir-su-tablero.md)

# Límites y puntos por confirmar

## Límites conocidos

| Tema | Detalle |
|---|---|
| Latencia | Datos de reportes por lotes; no hay push de eventos de agente |
| Posición en cola | Retraso de ~10–15 s |
| Histórico | La exportación nativa de WFM no rellena hacia atrás; los reportes sí dependen de la retención del tenant **[CONFIRMAR]** |
| Estados | Los personalizados son tipo BUSY; use el nombre |
| Tokens | Security Token ~180 días; login Basic ~16 h |
| Grabaciones | URL firmada de ~30 min |
| Surveyevent | Cada POST sobrescribe el evento anterior |

## Por confirmar en su tenant

- [ ] Perfil mínimo para el Security Token.
- [ ] Proyecto y dataset de BigQuery; columnas reales de `DATA_*` (`INFORMATION_SCHEMA`); acceso directo o solo vía Generic Report.
- [ ] Alta de un **File Server** para entrega de reportes (¿autoservicio?).
- [ ] Frecuencia mínima de las reglas de **Business Event** para programar reportes.
- [ ] Ejecución de reportes/descarga de su salida por API (no documentada en lo revisado).
- [ ] API de estado de agentes y de disponibilidad de cola en vivo (no documentadas en lo revisado).
- [ ] Rutas de la API de prioridad/canal de colas (`/data/api/types/queue/{queueId}/...`).
- [ ] Sintaxis de variables en expresiones de encuestas.
- [ ] *Authorities* de Quality Monitoring.
- [ ] Método de integración de Sofía con la pantalla del agente (nativo vs. `surveyevent`).
- [ ] Parámetros del marcador predictivo (`maxDialRatio`) si usarán salida predictiva.
- [ ] Opciones de reportes en Power BI.
- [ ] Cómo habilitar el conector de Looker Studio en su tenant.
- [ ] Si existe un widget de URL/iframe para la pestaña Home.
- [ ] Límites y parámetros de la consulta del widget Grid.
- [ ] API soportada para iniciar/detener campañas o cambiar Max Dial Ratio.
- [ ] Paquete y versión de los SDK frontend (Nextiva confirmará).

Resuelva estos puntos con su contacto de Nextiva y documente la respuesta en este repositorio.

[← Anterior: Pronóstico y dotación](05-pronostico-y-dotacion.md) · [Siguiente: Construir su tablero →](../05-tablero-propio/01-construir-su-tablero.md)
