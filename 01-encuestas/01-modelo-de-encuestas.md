[← Anterior: Dónde está cada cosa](../00-empezar/03-donde-esta-cada-cosa.md) · [Siguiente: Ejemplo de Reservaciones →](02-ejemplo-reservaciones.md)

# Modelo de encuestas (User Surveys)

Una **User Survey** es la pantalla que ve el agente durante un workitem: paneles con campos y botones. Puede mostrar datos que llegan por API, llamar a sus APIs y mandar datos al workflow.

Se administra en **Options Menu → User Surveys → +**. Tiene siete pestañas: Information, Dimensions, Icons, Layout, Navigator, Tabs y **User Survey** (el árbol donde se construye).

## Preparación

Defina antes, por campo: panel, `Fieldname`, etiqueta, tipo, obligatorio, y si debe salir en reportes. Plantilla: [`plantilla-plan-de-encuesta.csv`](../ejemplos/plantilla-plan-de-encuesta.csv).

## Pestaña Information

| Campo | Notas |
|---|---|
| Name / Description | Traducibles (ícono de globo) |
| Survey Type | `Full Page` (guion de agente) o `Icon` |
| Themes / Fonts | Estilo |
| **Entry Panel** | Primer panel. Se elige después de crear al menos uno |
| Debug information | Solo en pruebas |

Otras pestañas: **Layout** (Show Header/Footer), **Navigator** (controles de página), **Tabs** (Show Tabs; apáguelo para navegar solo con botones).

## Asignación a campaña

La encuesta se activa al ligarla a una **campaña** (**Options Menu → Campaign**, campo de encuesta del agente). **[CONFIRMAR]** el nombre exacto del campo en su pantalla. Los cambios a una encuesta en uso se reflejan casi de inmediato: pruebe en una copia con una campaña de prueba.

## Paneles

Toda encuesta requiere al menos un panel. Cada panel de "página" lleva un **Footer** con navegación (excepto el de despedida).

| Tipo | Uso |
|---|---|
| Panel | Contenedor de campos y botones (comportamiento tipo `div`) |
| Header / Footer | Barras con navegación (Back, Move to panel, Previous/Next Page, Close) |
| Overlay | Panel sobre otro |
| URL | Página web embebida (`Condition`, `Use Reverse Proxy`, `Properties` = headers) |
| Waiting for Agent | Espera del cliente en chat (`Timer`, `On Agent Available`) |
| Waiting on Event | Espera del agente mientras el workflow procesa (`On Success`, `On Error`, `Set Variables`) |

Propiedades de layout del Panel: `Direction` (Row/Column), `Width`, `Height`, `Margin`, `Scroll`, `Collapsible Menu`. Un Row con dos Columns da un diseño a dos columnas.

## Campos de entrada

Propiedades comunes:

| Propiedad | Descripción |
|---|---|
| `Fieldname` | Identificador único, alfanumérico, sin espacios. Use un prefijo (`ec_`) |
| `Report Label` | Nombre de la columna en reportes. Sin él, el campo **no** sale en reportes |
| `Condition` | Expresión JavaScript; el campo se muestra si da `true` |
| `Mandatory Field` | Bloquea cerrar el workitem hasta llenarlo |
| `Default value`, `Assistance`, `Width`, `Margin` | Presentación |

Tipos: Input (`REGEX`, `Validation Message`, `Read Only`, `Sensitive Data Do Not Store`), Textarea, Boolean, Radio, Stylized Radio, Multi Select, Select, Date (se guarda en epoch ms), Rate (hasta 10 ítems), Rate Agent, **List** (datos desde API; solo un nivel de profundidad, aplane la respuesta), **Search** y Knowledge Base (llaman a una API con el texto de búsqueda), Text, HTML, Separator, Chat Panel, Captcha.

Radio, Select y Multi Select: opciones con etiqueta y valor. Para `Expression`, la expresión devuelve la lista (por ejemplo, desde una API). Use valores sin acentos ni espacios (`cancelacion`).

## Botones de acción

Propiedades comunes: `Label`, `Condition`, `Set Variables On Success/Error`, `On Success`, `On Error`, `Style`.

| Botón | Función |
|---|---|
| **Action** | Llama a una API. `Type` (Get/Post/Patch/Delete/Form/New Tab/New Window), `URL`, `On Event` (Click/Load), `Use Proxy`, `Result Variable`, `Properties` (body), `Headers` |
| Availability | Agentes conectados y workitems en cola de las colas/canales elegidos |
| Dial | Abre un workitem saliente (`Phone Field`/`Phone expression`, `Use Consent on Dial`, `Campaign`, `Conference on dial`) |
| Transfer | `warm`, `cold` o `external`; `Disposition` de la llamada original |
| Conference | Une llamadas activas |
| Digital Outbound | SMS o correo desde una campaña digital. Valide consentimiento |
| Chat / Inbound Email | Para encuestas de cliente (requieren campaña) |
| Move To Panel / Move to Survey | Navegación; esta última cambia de encuesta (idioma o departamento) |
| Take Back | Recupera al cliente de un flujo automático |

### Llamar a sus APIs

El botón **Action** (o un campo **Search**/**List**) es el punto de integración con los sistemas de El Cid: verificación de socio, puntos, disponibilidad y reservaciones.

- `Properties` define el body; `Headers`, los encabezados (autenticación hacia su API).
- `Result Variable` guarda la respuesta; `Set Variables On Success` mapea campos a variables de la encuesta.
- Si la API es privada, `Use Proxy` enruta por el reverse proxy de NCC. **[CONFIRMAR]** requisitos de red (listas de IP permitidas) de su lado.
- Para usar una **REST Call** guardada en NCC: URL `/rest-calls/api/restcallwithresponse/{restCallId}` y en `Properties` el valor `data.json` para enviar datos del workitem (`workitem.data.x`).

[← Anterior: Dónde está cada cosa](../00-empezar/03-donde-esta-cada-cosa.md) · [Siguiente: Ejemplo de Reservaciones →](02-ejemplo-reservaciones.md)
