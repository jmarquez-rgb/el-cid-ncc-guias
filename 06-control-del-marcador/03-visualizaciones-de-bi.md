[← Anterior: Control de campañas y marcador](02-control-de-campanas-y-marcador.md) · [Siguiente: Errores comunes →](../04-referencia/01-errores-comunes.md)

# Llevar visualizaciones de una herramienta de BI a NCC

Si El Cid ya usa una herramienta de BI (Looker Studio, Power BI, Tableau u otra), hay cuatro caminos para tener esas visualizaciones **cerca del agente o del supervisor**. Elija según qué tanto necesita integrarse con NCC.

| Opción | Esfuerzo | Dentro de NCC | Estado |
|---|---|---|---|
| A. Conector de Looker Studio | Bajo | No (se ve en Looker) | Existe [CONFIRMAR cómo habilitarlo] |
| B. Reporte programado (CSV) hacia el BI | Bajo | No | [VERIFICADO] (Generic Report) |
| C. Incrustar el reporte en la pantalla del agente (panel URL de una encuesta) | Medio | Sí | [VERIFICADO] el panel; depende de que el BI permita incrustar |
| D. Widget Grid o dashboard nativo con los mismos datos | Medio | Sí | [VERIFICADO] |

## A. Conector de Looker Studio

Las notas de versión de NCC mencionan un **conector de Looker Studio** para analítica (basado en BigQuery) y límites de filas, tiempo y concurrencia.

- [CONFIRMAR] con Nextiva: cómo se habilita en su tenant y a qué cuenta de Google se concede.
- Cuando esté habilitado: cree la fuente de datos en Looker Studio con el conector, construya el informe y compártalo con los usuarios de El Cid.
- Respete los límites (filas, concurrencia): use filtros de fecha y evite informes con demasiados usuarios consultando al mismo tiempo.

## B. Reporte programado hacia cualquier BI

Cree un **Generic Report** ([guía](../02-reportes/02-generic-report-sql.md)) y prográmelo para entregar un CSV. De ahí:

1. El CSV llega a un almacenamiento que su BI lea (carpeta, bucket, base de datos).
2. El BI lo carga con su programación habitual.

Es la ruta más simple y funciona con cualquier herramienta. La frescura depende de la programación.

## C. Incrustar un informe en la pantalla del agente

Las [encuestas de usuario](../01-encuestas/01-modelo-de-encuestas.md) pueden incluir un **panel de tipo URL** que muestra una página web dentro de la pantalla del agente.

Pasos:

1. En el BI, publique el informe y obtenga su URL de incrustación.
2. En NCC, abra la encuesta (Options Menu → *User Surveys*), agregue un panel **URL**.
3. Configure:
   - **Condition:** cuándo se muestra (por ejemplo, solo en cierta campaña).
   - **Use Reverse Proxy:** actívelo si el BI no permite incrustar directamente.
   - **Properties:** cabeceras que NCC enviará.
4. Pruebe con un usuario de prueba.

Requisitos y riesgos del lado del BI:

- El BI debe permitir **ser incrustado** (cabecera `frame-ancestors` / `X-Frame-Options`) desde el dominio de NCC. Si no lo permite, la pantalla aparecerá en blanco.
- **Autenticación:** use acceso por SSO o enlaces firmados; evite URL públicas con datos reales.
- **Seguridad de filas:** si el agente solo debe ver sus datos, filtre por usuario en el BI (row-level security), no en la URL.
- Rendimiento: un informe pesado dentro de una pantalla de llamada distrae; use vistas ligeras.

## D. Mostrar los datos con widgets nativos

Si el indicador es sencillo, no necesita BI: use el widget **Grid** en una Home Tab o un dashboard ([guía](01-widgets-y-dashboards-de-ncc.md)). Es la vía más estable y sin dependencias externas.

## ¿Y una pestaña o widget con una URL en la pantalla de inicio?

[CONFIRMAR] No encontramos documentado un widget de URL/iframe para la pestaña Home. Pregunte a Nextiva si existe en su versión. Mientras tanto, use la opción C (panel URL en encuestas) o publique el informe en su propio [tablero](../05-tablero-propio/01-construir-su-tablero.md) y ábralo en una pestaña del navegador.

## Recomendación

1. Empiece por **B** (rápido y seguro).
2. Si los supervisores usan Looker Studio, valide **A**.
3. Use **C** solo para contexto operativo por llamada.
4. Para métricas de cada día en pantalla de inicio, **D**.

[← Anterior: Control de campañas y marcador](02-control-de-campanas-y-marcador.md) · [Siguiente: Errores comunes →](../04-referencia/01-errores-comunes.md)
