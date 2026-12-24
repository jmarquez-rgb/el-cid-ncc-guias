[← Anterior: Modelo](01-modelo-de-encuestas.md) · [Siguiente: Integración →](03-integracion-workflow-api-sofia.md)

# Ejemplo: encuesta de Reservaciones **[AJUSTAR]**

Propuesta de partida basada en lo conversado con El Cid (propiedades Mazatlán, Riviera Maya y Cozumel; consultas de socio, puntos, disponibilidad y reservación). Adapte campos y opciones a su proceso.

**Crear:** User Surveys → **+** → Name `Reservaciones - Agente`, Survey Type `Full Page`, **Show Tabs** apagado.

## Paneles

### 1. `Identificar`

| Tipo | Fieldname | Report Label | Oblig. | Notas |
|---|---|---|---|---|
| Input | `ec_numeroSocio` | Numero de socio | Sí | REGEX numérico |
| Input | `ec_nombreSocio` | Nombre del socio | Sí | `Read Only` si se llena por API |
| Input | `ec_telefono` | Telefono | Sí | REGEX de teléfono |
| Boolean | `ec_identidadVerificada` | Identidad verificada | Sí | Default `False` |

Botón **Action** `Verificar socio`: Get/Post a su API de verificación, `Result Variable` = `respuestaSocio`, `Set Variables On Success` para poblar `ec_nombreSocio`. Footer con `Next Action = Move to panel → Solicitud`.

### 2. `Solicitud`

| Tipo | Fieldname | Report Label | Oblig. |
|---|---|---|---|
| Radio | `ec_tipoSolicitud` | Tipo de solicitud | Sí |
| Select | `ec_idioma` | Idioma | No |

Valores de `ec_tipoSolicitud`: `nueva`, `cambio`, `cancelacion`, `puntos`, `disponibilidad`, `otro`.

### 3. `Detalle`

| Tipo | Fieldname | Report Label |
|---|---|---|
| Select | `ec_propiedad` (Mazatlán, Riviera Maya, Cozumel) | Propiedad |
| Date (sin hora) | `ec_fechaLlegada` | Fecha de llegada |
| Date (sin hora) | `ec_fechaSalida` | Fecha de salida |
| Input | `ec_numeroPersonas` | Numero de personas |
| Input | `ec_numeroReserva` | Numero de reservacion |

`Condition` de `ec_numeroReserva` (solo en cambio o cancelación):

```js
ec_tipoSolicitud == 'cambio' || ec_tipoSolicitud == 'cancelacion'
```

**[CONFIRMAR]** cómo se referencia un campo dentro de expresiones en su versión (por ejemplo `survey.ec_tipoSolicitud`). Active **Debug information** para comprobarlo.

Botones **Action** de lectura para consulta de puntos, disponibilidad y reservación, cada uno con su propia API y `Result Variable`.

### 4. `Cierre`

| Tipo | Fieldname | Report Label | Oblig. |
|---|---|---|---|
| Textarea | `ec_notas` | Notas | No |
| Radio | `ec_resultado` (`resuelto`, `pendiente`, `escalado`) | Resultado | Sí |

Si pueden escribirse datos sensibles en notas, active **Sensitive Data Do Not Store**.

### 5. `Despedida`

Un componente **Text**, sin Footer. Entry Panel de la encuesta: `Identificar`.

## Pruebas

- Entra por `Identificar`; los obligatorios bloquean el avance.
- REGEX rechaza datos inválidos; Back funciona; la condición oculta/muestra `ec_numeroReserva`.
- Llamada de prueba completa en una campaña de prueba, y los datos aparecen en el reporte ([guía](../02-reportes/03-datos-de-encuestas.md)).

[← Anterior: Modelo](01-modelo-de-encuestas.md) · [Siguiente: Integración →](03-integracion-workflow-api-sofia.md)
