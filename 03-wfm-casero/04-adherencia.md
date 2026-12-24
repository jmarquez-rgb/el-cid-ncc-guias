[← Anterior: Endpoints](03-referencia-de-endpoints.md) · [Siguiente: Pronóstico y dotación →](05-pronostico-y-dotacion.md)

# Cálculo de adherencia

```
Adherencia % = minutos con actividad real = programada ÷ minutos programados × 100
```

## Entradas

| Archivo | Formato |
|---|---|
| Estados (fuente A) | CSV sin encabezado: `agente,estado,tipo_estado,fecha_hora` |
| Horario | CSV con encabezado: `agente,inicio,fin,actividad` |
| Mapa de estados | CSV con encabezado: `estado_ncc,actividad` |

Fechas `AAAA-MM-DD HH:MM:SS`; el nombre del agente debe coincidir en los tres. Muestras en `ejemplos/datos/`.

## Ejecución

```bash
cd ejemplos
python3 scripts/adherencia.py \
  --rth datos/RealTime_Adherence_ejemplo.csv \
  --horario datos/horario_ejemplo.csv \
  --mapa datos/mapa_estados_ejemplo.csv
```

Solo biblioteca estándar. Salida CSV: `agente, minutos_programados, minutos_en_adherencia, adherencia_pct, detalle_fuera_de_adherencia` (por ejemplo `trabajo->descanso: 20 min`). Avisa por stderr de estados sin mapear.

## Algoritmo

1. Cada fila es un cambio de estado; un estado dura hasta el siguiente cambio del agente.
2. Para cada minuto programado se obtiene la actividad real (último cambio ≤ ese minuto; sin cambios = `fuera`) y se compara con la esperada.

## Mejoras para producción

- Tolerancia (±1–2 min) al inicio/fin de turnos y descansos.
- Resolución por segundo y manejo de turnos que cruzan medianoche.
- Excepciones aprobadas (capacitación, permisos) y cuenta de *conformance* separada de *adherence*.
- Persistencia por agente, equipo y semana; alertas bajo su umbral (por ejemplo 90%).
- Tiempo de espera de datos: al depender de reportes por lotes, la adherencia es **intradía diferida**, no en vivo.

[← Anterior: Endpoints](03-referencia-de-endpoints.md) · [Siguiente: Pronóstico y dotación →](05-pronostico-y-dotacion.md)
