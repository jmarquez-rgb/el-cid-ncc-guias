[← Anterior: Límites y pendientes](../03-wfm-casero/06-limites-y-pendientes.md) · [Siguiente: Hospedaje y seguridad →](02-hospedaje-y-seguridad.md)

# Construir su propio tablero de reportes

Esta guía describe el patrón con el que se construye un tablero propio sobre NCC: un tablero web que muestra volumen, nivel de servicio, abandono, AHT, adherencia y llamadas por canal, **sin mover el token de NCC al navegador**.

> Ejemplo funcional incluido: `ejemplos/tablero/` (`construir_datos.py`, `index.html`, `data.json` de muestra).

## 1. Idea general

```
 NCC ──► Fuente de datos ──► Trabajo programado ──► data.json ──► Tablero web
        (reporte CSV,        (corre con el token     (solo datos      (HTML estático
         Generic Report,      en un lugar seguro)     agregados)       tras inicio de sesión)
         API de historial)
```

Principio: **el navegador nunca habla con NCC**. Un trabajo programado, en un servidor o servicio de ustedes, consulta NCC con el token, calcula agregados y publica un archivo `data.json`. La página solo lee ese archivo. Así el token no se expone, el tablero es rápido y las caídas de NCC no lo rompen (muestra el último dato).

## 2. Capas

| Capa | Opciones | Notas |
|---|---|---|
| **Datos** | Reportes programados en CSV ([guía](../02-reportes/01-reportes-estandar-y-programacion.md)); Generic Report con SQL ([guía](../02-reportes/02-generic-report-sql.md)); API de historial ([guía](../02-reportes/04-api-historial-grabaciones.md)); BigQuery directo si tienen acceso | Elija una fuente principal por métrica; use las otras para conciliar |
| **Transformación** | Script programado (Python, Node, el lenguaje de su equipo) | Calcula KPIs, une adherencia, deja datos agregados |
| **Publicación** | `data.json` o una pequeña API interna | Datos agregados, no registros con datos personales |
| **Presentación** | HTML estático con gráficas (SVG/Canvas o la biblioteca de su preferencia) | Detrás de inicio de sesión corporativo (ver [hospedaje](02-hospedaje-y-seguridad.md)) |

## 3. Qué mostrar (y de dónde sale)

| Página | Métricas | Fuente sugerida |
|---|---|---|
| Resumen | Recibidas, contestadas, abandono %, AHT, nivel de servicio | Cola por intervalo ([fuente B](../03-wfm-casero/02-fuentes-de-datos.md)) |
| Intervalos | Volumen y abandono cada 15 min | Cola por intervalo |
| Canales | Voz, SMS, chat, correo por separado | Generic Report con `GROUP BY` por tipo de workitem |
| Agentes | Estados, ocupación, adherencia | Estados de agentes ([fuente A](../03-wfm-casero/02-fuentes-de-datos.md)) + [adherencia](../03-wfm-casero/04-adherencia.md) |
| Calidad | Calificaciones, llamadas marcadas | Datos de encuestas de calidad ([guía](../02-reportes/03-datos-de-encuestas.md)) |
| Sofía (XBert) | Llamadas resueltas sola vs. transferidas | Campos que Sofía envía con `surveyevent` ([guía](../01-encuestas/03-integracion-workflow-api-sofia.md)) |
| WFM | Pronóstico vs. real, agentes requeridos | [Pronóstico y dotación](../03-wfm-casero/05-pronostico-y-dotacion.md) |

Recomendación: trate el centro de contacto como **omnicanal** desde el diseño. Lo que aplica a voz aplica también a SMS, chat y correo; voz es solo el canal más ocupado. Agregue el canal como dimensión desde el primer día.

## 4. Pasos

1. **Defina las métricas** (nombre, fórmula, fuente). Escríbalo: dos personas deben poder reproducir el número.
2. **Programe las fuentes** de datos en NCC (cola por intervalo y estados de agentes).
3. **Ingeste**: descargue o reciba los CSV en el entorno donde corre su trabajo.
4. **Transforme**: genere `data.json`.

   ```bash
   cd ejemplos/tablero
   python3 construir_datos.py --cola ../datos/QueueTotals_ejemplo.csv \
       --adherencia adherencia.csv --salida data.json
   ```

5. **Pruebe localmente** la presentación (`fetch` no funciona con `file://`):

   ```bash
   python3 -m http.server 8000     # abra http://localhost:8000/
   ```

6. **Programe la actualización** (por ejemplo cada 15 minutos, alineada con los intervalos de la fuente).
7. **Publique detrás de autenticación** ([hospedaje y seguridad](02-hospedaje-y-seguridad.md)).
8. **Concilie** durante una semana contra los reportes estándar de NCC y ajuste definiciones.

## 5. Calidad de datos

- La latencia viene de la fuente: reportes por lotes, no tiempo real. Muestre siempre **la hora de generación** (el ejemplo lo hace).
- Fije zona horaria (`"${timezone}"` en SQL) y úsela en todo el tablero.
- Agrupe por **ID** de cola/campaña, no por nombre.
- Los widgets nativos de NCC solo se actualizan con workitems **con disposición**; el tablero propio puede diferir de ellos por ese motivo.
- Defina una sola fórmula de nivel de servicio. NCC documenta tres (SLA1, SLA2, SLA3) en sus widgets de cola; elija la que corresponde a su política.

## 6. Evolución

Una vez estable, el mismo patrón alimenta: alertas (por ejemplo, abandono > umbral a Teams o Slack), páginas de WFM (adherencia en curso, curva de dotación) y vistas de calidad. Para vistas **en vivo** dentro de NCC use los widgets y dashboards nativos ([guía](../06-control-del-marcador/01-widgets-y-dashboards-de-ncc.md)).

[← Anterior: Límites y pendientes](../03-wfm-casero/06-limites-y-pendientes.md) · [Siguiente: Hospedaje y seguridad →](02-hospedaje-y-seguridad.md)
