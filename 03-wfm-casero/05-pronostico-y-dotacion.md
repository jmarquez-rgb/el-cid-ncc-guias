[← Anterior: Adherencia](04-adherencia.md) · [Siguiente: Límites y pendientes →](06-limites-y-pendientes.md)

# Pronóstico y dotación (Erlang C)

## Pronóstico

Línea base: promedio por intervalo de 15 min del **mismo día de la semana** en las semanas previas (≥4), para volumen y AHT. Después ajuste por temporada, campañas, puentes y estacionalidad de las propiedades **[AJUSTAR]**. Si Sofía contiene parte de las llamadas, pronostique solo lo que llega a la cola de **agentes humanos**.

## Erlang C

Entradas: llamadas por intervalo, AHT (s), nivel objetivo (por ejemplo 80/20), duración del intervalo (900 s) y merma.

- Carga (erlangs) = llamadas × AHT ÷ 900.
- Probabilidad de espera (Erlang C) con N agentes; nivel de servicio = 1 − P(espera) · e^(−(N−carga)·umbral/AHT).
- Menor N que cumple el objetivo = agentes en línea requeridos.
- Agentes a programar = en línea ÷ (1 − merma).

```bash
cd ejemplos
python3 scripts/erlang.py --archivo datos/QueueTotals_ejemplo.csv \
  --fecha 2026-05-14 --cola Reservaciones-Voice \
  --nivel 0.80 --umbral 20 --merma 0.30
```

```
intervalo,semanas_usadas,llamadas_pronostico,aht_seg,agentes_en_linea,agentes_con_merma
09:00-09:15,4,42.2,238,15,22
```

Formato de entrada: esquema de la [fuente B](02-fuentes-de-datos.md). El script usa Erlang C estándar (sin abandono ni reintentos); para mayor fidelidad considere Erlang A o simulación.

## De agentes por intervalo a turnos

1. Agregue la necesidad por intervalo en la curva diaria.
2. Defina turnos válidos (duración, descansos, comida).
3. Resuelva la cobertura (programación lineal o heurística) minimizando sobrante y faltante.
4. Escriba el resultado en su modelo de horarios (insumo de [adherencia](04-adherencia.md)).

## Control

Compare cada semana pronosticado vs. real (volumen, AHT, nivel de servicio) y recalibre merma y AHT.

[← Anterior: Adherencia](04-adherencia.md) · [Siguiente: Límites y pendientes →](06-limites-y-pendientes.md)
