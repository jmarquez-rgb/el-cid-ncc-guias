[← Anterior: Autenticación](02-autenticacion.md) · [Siguiente: Modelo de encuestas →](../01-encuestas/01-modelo-de-encuestas.md)

# Dónde está cada cosa en NCC

Guía de orientación para quien llega a NCC por primera vez. Primero, la navegación de la aplicación; después, dónde están la documentación y los SDK.

## 1. Entrar y moverse

1. Inicie sesión en su tenant de NCC (la URL de acceso se la proporciona Nextiva). Necesita un usuario **administrador** para casi todo lo de estas guías.
2. Arriba, en la barra de navegación, hay un ícono llamado **Options Menu**. Haga clic.
3. Se abre un panel con íconos y una **caja de búsqueda**. **Casi toda la configuración se abre escribiendo su nombre ahí** (por ejemplo `Tenant`, `User Surveys`, `Reports`) y haciendo clic en el ícono que aparece.

## 2. Mapa de pantallas

| Qué busca | Escriba en la búsqueda del Options Menu | Qué encuentra | Guía |
|---|---|---|---|
| Credenciales de API | `Tenant` → pestaña **Security Tokens** | Alta de **Security Tokens** (`+`; Name, Type = Thrio, User profile) | [Autenticación](02-autenticacion.md) |
| Pantallas del agente | `User Surveys` | Lista de encuestas, botón `+`, 7 pestañas (Information, Dimensions, Icons, Layout, Navigator, Tabs, **User Survey**) | [Encuestas](../01-encuestas/01-modelo-de-encuestas.md) |
| Ligar encuesta a una línea de atención | `Campaign` | Configuración de la campaña (workflow, encuesta, colas) | [Encuestas](../01-encuestas/01-modelo-de-encuestas.md) |
| Reportes | `Reports` | Lista de reportes, `+` para crear, **Play** para correr, pestañas **Schedule** y **Restrict Users** | [Reportes](../02-reportes/01-reportes-estandar-y-programacion.md) |
| Llamadas a sus APIs reutilizables | `REST API` | Objetos de API reutilizables (ver sección 3) | abajo |
| Colas | `Queues` | Colas del tenant | [Conceptos](01-conceptos.md) |
| Historial de workitems (con grabaciones) | Historial de workitems del supervisor | Búsqueda de interacciones; abrir una llamada para ver grabación, transcripción y encuesta de calidad | [API de historial](../02-reportes/04-api-historial-grabaciones.md) |
| Flujos automáticos | Workflows | Editor de workflows (estados y componentes como *Wait for message*, *Notification To Survey*, *Save Variable*) | [Integración](../01-encuestas/03-integracion-workflow-api-sofia.md) |

**[CONFIRMAR]** el texto exacto de búsqueda de `Queues`, workflows, perfiles de usuario y reglas de **Business Event** (usadas para programar reportes) en su versión; si el nombre no aparece, pruebe con una parte de la palabra.

Para encontrar el **cluster** (la dirección de API de su tenant): es el valor `location` del login por API, o todo lo anterior a `/data/api` en la pestaña Network de las herramientas de desarrollo del navegador. Ver [Autenticación](02-autenticacion.md).

## 3. Objetos REST API (Options Menu → `REST API`)

Si quiere definir una API una vez y reutilizarla desde workflows y después de una disposición, NCC tiene el objeto **REST API**. Cuatro pestañas:

| Pestaña | Contenido |
|---|---|
| Information | Name, Description (traducibles con el ícono de globo) |
| URL | `Method` (DELETE, GET, PATCH, POST, PUT) y `URL` |
| Authentication | `BASIC_AUTH`, `NO_AUTH`, `Microsoft` o `Salesforce` (estos dos son OAuth tipo *password*: URL de autenticación, usuario/contraseña, Client ID, Client Secret, Scope) |
| Headers y Body | Encabezados clave-valor y cuerpo. Se pueden usar variables del workitem. Para ver **Body** debe definir el header `Content-Type`; el tipo de cuerpo debe coincidir. Con JSON se permiten expresiones JavaScript |

Todo lo que ponga en estas secciones pasa primero por el *script service*, por eso admite variables del workflow. Desde una encuesta se invoca con `/rest-calls/api/restcallwithresponse/{id}` ([guía](../01-encuestas/01-modelo-de-encuestas.md)). Si necesita un token de NCC dentro de un REST Call, el **nombre** del Security Token se usa en la expresión (por ejemplo `$recordingURL{SYSTEM}`); un Security Token vence a los ~6 meses.

## 4. Documentación y SDK

Hay dos sitios distintos. **Para la API REST de NCC, el principal es `https://api.thrio.com/`.**

### Portal de desarrolladores de Nextiva (SDK frontend)

`https://developer.nextiva.com/nextiva` (versión v1.0). Tiene tres entradas arriba: **Home**, **Guides** y **API Reference**. Contenido que lista la página principal:

| Sección | Qué incluye |
|---|---|
| Getting Started with SDKs | Nextiva Frontend SDKs, SDK Installation, SDK Architecture |
| Walkthroughs | React SDK, Web SDK, React Native SDK |
| Tutorials | Call Control, Retrieve Customer Contextual Information, Real-Time Transcription Stream |
| SDK Services | User Service, WorkItem Service, State Service (y más) |
| Schema Types | Workitems, Campaigns (y más) |

Los SDK son de **frontend** (Core, Web, React y React Native) y sirven para construir interfaces propias de agente: control de llamadas, contexto del cliente y transcripción en tiempo real. En el catálogo público de APIs, el portal documenta la autenticación en `…/reference/generatetokenwithauthorities` y servicios como Work Items, Campaigns y Conversations bajo la base `https://api.nextiva.com`.

### Referencia de API de NCC (Thrio): `https://api.thrio.com/`

Es la **referencia oficial de la API de NCC**, publicada con Postman Documenter. Cómo usarla:

1. Abra `https://api.thrio.com/`. El panel derecho muestra, para cada endpoint, ejemplos de código en varios lenguajes (cURL, JavaScript, Node.js, Java, Go, C#, PHP, entre otros).
2. Empiece por **Authentication**. Esa llamada devuelve dos valores: el **token** y el **dominio** (el cluster de su tenant).
3. Todas las demás llamadas se envían **a ese dominio** con el token en el header `Authorization`. Es el mismo esquema que usan estas guías (`{location}` = el dominio devuelto; token sin `Bearer`).
4. El sitio ofrece un botón de **Run in Postman** para llevar la colección a Postman. **[CONFIRMAR]** si desde ahí pueden descargar el archivo de colección; si el "archivo SDK" que buscan es ese, se obtiene por ese botón.
5. La página está generada dinámicamente; si la barra lateral no carga, desactive bloqueadores de scripts.

Códigos de respuesta documentados: `200` OK, `201` Created, `204` No Content, `400` parámetros inválidos o faltantes, `403` token inválido o sin permiso (*authority*), `409` el objeto ya existe, `500` error del servidor.

Las rutas de estas guías (historial, grabaciones, función, `surveyevent`, leads) deben contrastarse con esta referencia: ahí verán el detalle de cada parámetro.

### SDK frontend del portal (`developer.nextiva.com`)

Para construir una **interfaz propia de agente** (control de llamadas, contexto del cliente, transcripción en tiempo real). Es un producto distinto de la API REST de arriba. En su catálogo público el portal usa la base `https://api.nextiva.com`; para NCC use el dominio que devuelve la autenticación. **[CONFIRMAR]** con su contacto de Nextiva qué SDK corresponde a su tenant, antes de adoptarlo. Páginas de referencia del portal:

- Visión general de los SDK: `https://developer.nextiva.com/nextiva/docs/overview-of-sdks`
- Instalación: `https://developer.nextiva.com/nextiva/docs/sdk-installation`
- Arquitectura: `https://developer.nextiva.com/nextiva/docs/sdk-architecture`

Lea primero la visión general: ahí se indica cómo obtener e instalar cada SDK (Core, Web, React, React Native). *[Pendiente: Nextiva confirmará aquí el paquete o archivo exacto y la versión para El Cid.]*

### Qué usar para cada objetivo

| Objetivo | Use |
|---|---|
| Reportes, historial, grabaciones, WFM | Endpoints de estas guías (contrastados con `api.thrio.com`) + Generic Report |
| Construir su propia pantalla de agente o control de llamadas | SDK frontend del portal |
| Pantalla estándar del agente con datos suyos | User Surveys ([guía](../01-encuestas/01-modelo-de-encuestas.md)) |

[← Anterior: Autenticación](02-autenticacion.md) · [Siguiente: Modelo de encuestas →](../01-encuestas/01-modelo-de-encuestas.md)
