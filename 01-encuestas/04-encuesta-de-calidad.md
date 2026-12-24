[← Anterior: Integración](03-integracion-workflow-api-sofia.md) · [Siguiente: Reportes estándar →](../02-reportes/01-reportes-estandar-y-programacion.md)

# Encuesta de calidad (Quality Monitoring)

Encuesta **aparte** de la del agente. La ve el supervisor al revisar un workitem y sirve para calificar con su propio marco de calidad (por ejemplo, el de llamadas salientes).

## Requisitos

1. Una User Survey de calidad.
2. Asignada a la **campaña**.
3. Asignada al **perfil de usuario** de los supervisores.
4. El perfil del supervisor con las *Authorities* de revisión de calidad. **[CONFIRMAR]** la lista exacta en su tenant (revise el perfil de un supervisor existente o la documentación de NCC).

## Pasos

1. Diseñe la hoja de calificación (sección, punto, tipo de respuesta, puntos). Ejemplo **[AJUSTAR]**:

| Sección | Punto | Tipo | Puntos |
|---|---|---|---|
| Saludo | Saludo institucional | Boolean | 5 |
| Verificación | Verificó identidad | Boolean | 10 |
| Solución | Resolvió la solicitud | Rate 1–5 | 20 |
| Cierre | Ofreció algo más | Boolean | 5 |
| Comentarios | Notas | Textarea | — |

2. Cree la encuesta (`Calidad - Reservaciones`): un panel por sección, **Boolean**/**Rate**/**Textarea** por punto, y un `Report Label` en cada campo.
3. Asígnela a la campaña y al perfil de los supervisores.
4. Pruebe con un supervisor: historial de workitems → abrir una llamada → llenar y guardar.
5. Verifique el resultado en el reporte de encuestas ([guía](../02-reportes/03-datos-de-encuestas.md)).

## Recomendaciones

- Máximo ~10 puntos; que se llene en menos de 3 minutos.
- Para análisis automatizado, combine estos datos con las transcripciones ([guía](../02-reportes/04-api-historial-grabaciones.md)).

[← Anterior: Integración](03-integracion-workflow-api-sofia.md) · [Siguiente: Reportes estándar →](../02-reportes/01-reportes-estandar-y-programacion.md)
