[← Anterior: Widgets y dashboards](01-widgets-y-dashboards-de-ncc.md) · [Siguiente: Visualizaciones de BI →](03-visualizaciones-de-bi.md)

# Control de campañas y del marcador (dialer)

Esta guía explica cómo se **supervisa y controla** una campaña saliente en NCC y qué piezas puede construir El Cid alrededor.

> Aviso: lo que está en la interfaz de NCC se documenta aquí con precisión. Los **endpoints para controlar el marcador por API** (iniciar/detener, cambiar ratio) **no están verificados**; se marcan [CONFIRMAR] y se propone cómo validarlos.

## 1. Modos de marcado

| Modo | Cómo funciona | Cuándo usarlo |
|---|---|---|
| **Predictivo** | NCC marca varios números por agente disponible según el *Dial Ratio*; detecta contestadora (AMD) | Volumen alto, listas limpias |
| **Progresivo** | El agente revisa el lead y presiona para marcar | Llamadas que requieren contexto previo |
| **Quarterback** | Un agente (o una aplicación) controla cuándo se marca | Control fino del ritmo |

## 2. Parámetros de la campaña

En la configuración de la campaña, pestaña de **Dialer Configuration**:

- Modo Quarterback (Application o Agent) y mapeo de campos.
- Agrupación de agentes.
- **Abandon Percentage** objetivo y **Max Dial Ratio**.
- Tiempo de timbrado.
- Mezcla de entrantes (inbound blending pool).
- REST API al inicio de cada marcación (para enriquecer o validar el lead).

Las **disposiciones** pueden tener acciones: DNC, callback o llamada REST.

## 3. Monitoreo: Campaign Dashboard

Dashboard de tipo *Campaigns* ([cómo crearlo](01-widgets-y-dashboards-de-ncc.md)). Columnas útiles:

- Dial Ratio, Max Dial Ratio, Abandon Rate.
- Agentes conectados al saliente y disponibles.
- Promedio de abandono 15 y 30 minutos.
- Tiempos de espera, leads marcados, nunca marcados, callbacks.

**Recomendación:** cree una alarma (hacia Slack o Teams) cuando el abandono se acerque al límite regulatorio o interno.

## 4. Control desde la interfaz de NCC

| Acción | Dónde | Permiso (`ui`) |
|---|---|---|
| Iniciar/detener campaña predictiva | Vista de campañas salientes | `outbound-campaign` |
| Marcado progresivo | Pantalla del agente | `progressive` |
| Quarterback | Pantalla de quarterback | `quarterback` |
| Elegir campaña | Selector de campaña | `dial-campaign-select` y "Allow campaign selection" |
| Reasignar el grupo de una campaña | Menú "…" (supervisor) | El grupo inicial lo define un administrador |
| Ver estadísticas salientes | Panel | `outbound-statistic` |

## 5. Lo que El Cid puede construir

### a) Panel de control propio (recomendado empezar así)

Muestre en su [tablero](../05-tablero-propio/01-construir-su-tablero.md) el estado de las campañas (datos del dashboard o reportes) y las alertas. Es **solo lectura**: seguro y sin riesgo de interferir con el marcador.

### b) Botones personalizados dentro de la pantalla del agente

Una [encuesta de usuario](../01-encuestas/01-modelo-de-encuestas.md) puede tener paneles y acciones que llaman a una **REST API** de El Cid ([objetos REST](../00-empezar/03-donde-esta-cada-cosa.md)). Así, un botón "Pausar campaña" o "Reintentar lead" invoca un servicio interno de ustedes, que a su vez llama a NCC. Cada acción debe validar quién la solicita.

### c) Carga y gestión de leads

La API de leads (`/data/api`, por ejemplo `/leadsupsert`) permite alimentar campañas con contactos nuevos o actualizados ([endpoints](../03-wfm-casero/03-referencia-de-endpoints.md)). Es la vía más sólida para **controlar qué se marca**: lo que no está cargado no se llama.

### d) Disponibilidad de agentes

`POST /users/api/workitems/{workitemId}/function/{functionId}` cambia el estado de un agente (códigos en la [referencia de endpoints](../03-wfm-casero/03-referencia-de-endpoints.md)). Úselo con cuidado: afecta directamente a la operación.

## 6. Pendientes por validar [CONFIRMAR]

- Endpoint para iniciar/detener una campaña o modificar *Max Dial Ratio* por API.
- API para leer, en vivo, las columnas del Campaign Dashboard.
- Si el widget Grid o el dashboard aceptan parámetros por campaña.

**Cómo validarlo:** abra en el navegador la pantalla de la acción, con las herramientas de desarrollo (pestaña *Network*), ejecute la acción y observe la llamada que hace la interfaz; luego pruébela en un ambiente de **prueba**, con su token. Confirme con Nextiva que es una API soportada antes de depender de ella en producción.

## 7. Reglas de operación

- Pruebe todo con una **campaña de prueba** y números internos.
- Registre quién ejecutó cada acción de control (auditoría).
- Cumpla las reglas de horarios, consentimiento y lista de no llamar aplicables (revisen con su área legal).
- Monitoree el abandono antes y después de cualquier cambio de ratio.

[← Anterior: Widgets y dashboards](01-widgets-y-dashboards-de-ncc.md) · [Siguiente: Visualizaciones de BI →](03-visualizaciones-de-bi.md)
