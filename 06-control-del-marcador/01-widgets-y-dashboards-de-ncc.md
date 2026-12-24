[← Anterior: Hospedaje y seguridad](../05-tablero-propio/02-hospedaje-y-seguridad.md) · [Siguiente: Control de campañas y marcador →](02-control-de-campanas-y-marcador.md)

# Widgets, pestañas de inicio y dashboards dentro de NCC

Antes de construir algo propio, conozca lo que NCC ya ofrece **dentro de la aplicación**. Son tres objetos distintos:

| Objeto | Para qué sirve | Quién lo ve |
|---|---|---|
| **Widget** | Un indicador o tabla en la pantalla de inicio | Agentes y supervisores |
| **Home Tab** (pestaña de inicio) | Agrupa widgets en una pestaña | Los usuarios o perfiles a los que se asigna |
| **Dashboard** | Estadísticas en vivo de campañas, colas, usuarios, workitems o listas, con alarmas | Supervisores (y agentes con permiso) |

> Marcadores: [VERIFICADO] = confirmado en documentación de NCC; [CONFIRMAR] = valide en su tenant. Los nombres de menú pueden variar un poco según la versión.

## 1. Widgets

**Dónde:** Options Menu → escriba *Widget* en el buscador → botón `+`.

Pestañas:

- **Information:** Name, Description, Widget Type, Time Interval (Daily/Weekly) y Refresh Rate (manual; se refresca al abrir la pestaña Home).
- **Filters:** Media Type, Queues, Dispositions, Campaigns.

Tipos de widget disponibles:

| Tipo | Muestra |
|---|---|
| Agent Goal / Agent KPI | Metas y AHT, tiempo de conversación y de wrap-up (promedio/total) |
| Gamification Agent Total / Disposition Total | Totales para dinámicas de motivación |
| Missed Calls, Voicemail, Fax | Pendientes del agente |
| Occupancy | Ocupación |
| Personal Callbacks | Callbacks del agente (requiere autoridad `type` / `callback` con `delete`, `update`) |
| Queue KPI, Queue SLA (SLA1/2/3), Queue Time (AQT/CMQT/MQT) | Widgets para supervisores |
| **Grid** | **Tabla con consulta personalizada** |

Nota importante: los widgets se actualizan **después de que el workitem recibe disposición**; no son en tiempo real por llamada.

### El widget Grid: su "widget personalizado"

Grid ejecuta una **consulta propia** y muestra el resultado en tabla. Es la vía nativa para mostrar a un supervisor o agente datos que NCC no trae de fábrica (por ejemplo, un KPI propio por cola o campaña).

Pasos:

1. Cree el widget (tipo **Grid**) y defina su consulta (misma lógica que el [Generic Report](../02-reportes/02-generic-report-sql.md)).
2. Asígnelo a una **Home Tab** (un Grid solo se muestra si está en una pestaña de inicio).
3. Asigne la pestaña a los usuarios.

[CONFIRMAR] límites de filas/tiempo de la consulta y si acepta los mismos parámetros que el Generic Report.

## 2. Home Tabs

**Dónde:** Options Menu → *Home Tab* → `+`. Campos: Name, Description, Position; pestaña **Widgets** para elegir cuáles incluir.

**Asignación** (dos niveles):

- En el **User Profile**: pestaña *Home Tabs* (aplica a todos con ese perfil).
- En el **usuario** individual (sobrescribe lo del perfil).

Detalles: el icono Home debe quedar a la izquierda; la pestaña aparece tras volver a iniciar sesión.

## 3. Dashboards

**Dónde:** Options Menu → *Dashboard* → `+`.

- **Information:** Name, Description, **Statistics type** (Campaigns, Outbound Lists, Queues, Users, Workitems) y Custom Fields.
- **Notifications:** alertas a Teams o Slack (mensajes de "alarma activa" y "alarma resuelta").
- **Alarms:** reglas por fila o columna (por ejemplo, abandono mayor a un umbral).

### Alarmas a Slack o Teams

1. En el objeto **Tenant** configure la integración (pestañas de alarmas de Slack/Teams).
2. En el dashboard, pestaña *Notifications*, defina los mensajes.
3. En *Alarms*, defina la condición.

[CONFIRMAR] los permisos de Azure/Slack que exige cada integración (NCC los lista en el Tenant).

## 4. Permisos para ver dashboards (error 403 frecuente)

- El usuario necesita la autoridad con dominio `type`, entidad `dashboard`, valores `view` y `search`, **y** el dashboard asignado a su perfil.
- Si aparece **403 "Pending setup"**: agregue autoridad `type` / `function` con `search` y `view`.
- Las autoridades viajan dentro del JWT: **el usuario debe cerrar sesión y volver a entrar** para que apliquen.

### Permisos de interfaz (dominio `ui`)

Controlan qué botones y vistas ve cada perfil. Por defecto todo es visible, salvo que exista una entrada para esa entidad sin el valor `show`.

| Entidad `ui` | Controla |
|---|---|
| `outbound-campaign` | Iniciar/detener campañas predictivas |
| `progressive` | Marcador progresivo |
| `quarterback` | Modo quarterback |
| `outbound-statistic` | Estadísticas de marcador saliente |
| `dashboards-icon` | Icono de dashboards |
| `wallboard` | Wallboard |
| `dial-pad`, `dial-campaign-select` | Teclado y selección de campaña |
| `callcontrol-*` | Botones de control de llamada |
| `download-recording` | Descarga de grabaciones |

## 5. Qué usar según la necesidad

| Necesidad | Use |
|---|---|
| Indicadores personales del agente | Widgets nativos |
| Tabla con datos propios en la pantalla de inicio | Widget **Grid** |
| Estado en vivo de campañas/colas con alarmas | **Dashboard** |
| Análisis histórico, WFM, vistas ejecutivas | [Tablero propio](../05-tablero-propio/01-construir-su-tablero.md) |
| Gráficas de una herramienta BI | [Visualizaciones de BI](03-visualizaciones-de-bi.md) |

[← Anterior: Hospedaje y seguridad](../05-tablero-propio/02-hospedaje-y-seguridad.md) · [Siguiente: Control de campañas y marcador →](02-control-de-campanas-y-marcador.md)
