# Guías técnicas de NCC para el equipo de desarrollo de El Cid

Esta documentación es para el **equipo de desarrollo de El Cid Vacations Club**. Explica cómo, desde NCC (Nextiva Contact Center), ustedes mismos pueden:

1. **Crear encuestas** (pantallas del agente) e integrarlas con sus APIs y con Sofía (XBert).
2. **Sacar reportes y datos** por interfaz, por SQL (Generic Report) y por API.
3. **Construir su propia plataforma de WFM** (pronóstico, dotación y adherencia) con los datos de NCC.
4. **Construir su propio tablero de reportes**, hospedarlo de forma segura y usar widgets, dashboards y control de campañas dentro de NCC.

Todo lo descrito aquí se puede hacer con acceso de administrador a su tenant. No requiere desarrollo de Nextiva.

> **Cómo leer los marcadores**
>
> - **[VERIFICADO]**: viene de la documentación de NCC.
> - **[CONFIRMAR]**: dato que depende de su tenant o que la documentación no cubre. Pruébenlo en su ambiente antes de apoyarse en él. Su contacto de Nextiva puede ayudar a resolverlo.
> - **[AJUSTAR]**: ejemplo basado en lo conversado con El Cid. Cámbienlo a su proceso real.

## Índice

### 00 · Empezar
- [Conceptos de NCC](00-empezar/01-conceptos.md)
- [Autenticación y convenciones de la API](00-empezar/02-autenticacion.md)
- [Dónde está cada cosa en NCC (navegación, REST API, api.thrio.com y SDK)](00-empezar/03-donde-esta-cada-cosa.md)

### 01 · Encuestas (User Surveys)
- [Modelo de encuestas: paneles, campos y botones](01-encuestas/01-modelo-de-encuestas.md)
- [Ejemplo: encuesta de Reservaciones](01-encuestas/02-ejemplo-reservaciones.md)
- [Integración: workflow, APIs y Sofía](01-encuestas/03-integracion-workflow-api-sofia.md)
- [Encuesta de calidad (Quality Monitoring)](01-encuestas/04-encuesta-de-calidad.md)

### 02 · Reportes y datos
- [Reportes estándar y programación](02-reportes/01-reportes-estandar-y-programacion.md)
- [Reportes personalizados con SQL (Generic Report)](02-reportes/02-generic-report-sql.md)
- [Datos de encuestas en reportes](02-reportes/03-datos-de-encuestas.md)
- [API: historial, grabaciones y transcripciones](02-reportes/04-api-historial-grabaciones.md)

### 03 · WFM propio
- [Arquitectura](03-wfm-casero/01-arquitectura.md)
- [Fuentes de datos](03-wfm-casero/02-fuentes-de-datos.md)
- [Referencia de endpoints](03-wfm-casero/03-referencia-de-endpoints.md)
- [Cálculo de adherencia](03-wfm-casero/04-adherencia.md)
- [Pronóstico y dotación (Erlang C)](03-wfm-casero/05-pronostico-y-dotacion.md)
- [Límites y puntos por confirmar](03-wfm-casero/06-limites-y-pendientes.md)

### 05 · Tablero propio
- [Construir su tablero de reportes](05-tablero-propio/01-construir-su-tablero.md)
- [Hospedaje y seguridad](05-tablero-propio/02-hospedaje-y-seguridad.md)

### 06 · Control del marcador y widgets
- [Widgets, Home Tabs y dashboards de NCC](06-control-del-marcador/01-widgets-y-dashboards-de-ncc.md)
- [Control de campañas y marcador](06-control-del-marcador/02-control-de-campanas-y-marcador.md)
- [Visualizaciones de BI](06-control-del-marcador/03-visualizaciones-de-bi.md)

### 04 · Referencia
- [Errores comunes](04-referencia/01-errores-comunes.md)
- [Lista de verificación](04-referencia/02-lista-de-verificacion.md)

### Ejemplos
- `ejemplos/scripts/ncc_client.py` · cliente mínimo (token, historial paginado)
- `ejemplos/scripts/adherencia.py` · adherencia contra horario
- `ejemplos/scripts/erlang.py` · pronóstico y agentes requeridos
- `ejemplos/scripts/api.sh` · llamadas `curl`
- `ejemplos/sql/` · plantillas de Generic Report
- `ejemplos/datos/` · CSV de muestra
- `ejemplos/tablero/` · tablero de ejemplo (`construir_datos.py`, `index.html`, `data.json` de muestra, plantilla de GitHub Actions)
- `ejemplos/plantilla-plan-de-encuesta.csv`

## Orden recomendado

1. Autenticación → pruebe una llamada al historial. Si NCC es nuevo para ustedes, empiecen por [Dónde está cada cosa](00-empezar/03-donde-esta-cada-cosa.md).
2. Reportes: explore los estándar y cree un Generic Report.
3. Encuestas: construya la de Reservaciones.
4. WFM: arranque con la fuente de datos (guía 2), luego adherencia y dotación.
5. Tablero propio y hospedaje seguro (05); luego widgets y control de campañas dentro de NCC (06).

## Referencia oficial de la API

`https://api.thrio.com/` es la referencia oficial de la API de NCC. Cada guía de este repositorio indica qué endpoint usar; consulte ahí los parámetros y ejemplos completos.

## Seguridad

- Un token equivale a una contraseña: no va en repositorios, correos ni chats.
- Use un usuario o perfil de servicio con permisos mínimos.
- No capturen datos de tarjeta en campos de encuesta; si es inevitable, active **Sensitive Data Do Not Store** y consulten a cumplimiento.

## Publicar este repositorio (GitHub Pages)

1. Cree un repositorio y suba el contenido de esta carpeta.
2. En **Settings → Pages**, elija la rama `main` y la carpeta `/ (root)`.
3. El sitio queda en `https://<usuario>.github.io/<repositorio>/`. El tema está en `_config.yml`.

> Estas guías se basan en la documentación de NCC disponible a la fecha. Si una pantalla o un campo difiere en su tenant, vale la pena notificarlo a Nextiva para mantener la guía al día.
