[← Anterior: API de historial](../02-reportes/04-api-historial-grabaciones.md) · [Siguiente: Fuentes de datos →](02-fuentes-de-datos.md)

# WFM propio: arquitectura

NCC aporta los **datos** (volumen de colas, estados de agentes, interacciones). El **pronóstico, el horario y la adherencia** los implementa El Cid.

## Componentes

| Componente | Responsabilidad | Entrada de NCC |
|---|---|---|
| Ingesta | Traer datos a su almacén | Reportes programados, Generic Report, API de historial |
| Pronóstico | Volumen y AHT esperados por intervalo de 15 min | Volumen/AHT histórico por cola |
| Dotación | Agentes requeridos por intervalo (Erlang C + merma) | Pronóstico |
| Horario | Turnos y actividades por agente (módulo propio) | — |
| Adherencia | Real vs. programado | Historial de estados de agentes |
| Visualización | Tableros y alertas | Resultados |
| Acciones (opcional) | Cambiar estado de agente / mover workitem | `POST /users/api/workitems/{id}/function/{fn}` |

## Diagrama

```
 NCC ── Reporte programado (CSV por correo/File Server) ─┐
 NCC ── Generic Report (SQL: estados, colas)  ───────────┼─► Ingesta ─► Base de datos
 NCC ── API historial de workitems (pull)  ──────────────┘                │
                                                       Pronóstico ◄───────┤
                                                       Erlang C   ◄───────┤
                                                       Adherencia ◄───────┤
                                                                          ▼
                                                              Tablero / alertas
```

## Decisión clave: latencia

Los datos de NCC para reportes llegan por lotes. Diseñe el WFM como **intradía por intervalos** (por ejemplo, cada 15 min), no como streaming. Para vistas en vivo use la pantalla de supervisor de NCC. Ver [límites](06-limites-y-pendientes.md).

## Pasos sugeridos

1. Defina y programe las [fuentes de datos](02-fuentes-de-datos.md) y acumule ≥4 semanas de cola.
2. Cargue a su base de datos; valide contra reportes estándar.
3. Implemente [pronóstico y dotación](05-pronostico-y-dotacion.md).
4. Defina su modelo de horarios y el mapa de estados; implemente [adherencia](04-adherencia.md).
5. Tablero y alertas.

[← Anterior: API de historial](../02-reportes/04-api-historial-grabaciones.md) · [Siguiente: Fuentes de datos →](02-fuentes-de-datos.md)
