# Prerregistro de P4: regla aceptada, pendiente de congelar

**Ley de Saka · predicción P4, «la autonomía de la IA se acelera»**
Regla aceptada por Saka el 22 de diciembre de 2026. **Aún no está congelada ni publicada.**

## Lo esencial

P4 no se puede congelar tal como está en la versión 0.3.4, por tres motivos:

1. **La fuente citada se cerró.** METR indica desde el 8 de septiembre de 2026 que su página de horizontes temporales ya no se actualiza. En noviembre publicó una medición nueva con tareas más largas (TH1.1 + TH2), pero no se ha comprometido a mantenerla.
2. **Una ventana hasta 2031 no se puede medir.** Al ritmo actual, la suite nueva deja de ser fiable hacia **abril de 2027**. En 2031 harían falta tareas de unos 2.900 años de trabajo humano.
3. **La regla actual da demasiadas falsas alarmas.** Exigir solo que el intervalo del 90 % quede por debajo de 1 daría un «sí» sin aceleración real entre el 5 % y el 44 % de las veces, según el supuesto.

**Regla adoptada:** ventana de 2 años, umbral más exigente, comparación siempre dentro de una misma suite y un resultado explícito de «no evaluable».

## Línea base

| Dato | Valor |
|---|---|
| Serie | METR, horizonte del 50 %, TH1.1 + TH2 (20 nov. 2026) |
| Modelos | 12 modelos frontera, de GPT-4o (13 may. 2024) a GPT-6 Astra (3 sep. 2026) |
| Tiempo de duplicación | **3,61 meses** (IC 95 % de METR: 2,08–4,94) |
| Dispersión alrededor de la tendencia | 0,30 duplicaciones |

El valor de 3,61 sale de nuestro propio ajuste y coincide con el publicado por METR.

**¿Se estaba acelerando ya?** No está claro. METR no ve una aceleración fuerte en el conjunto de modelos públicos con su índice MCI. En un subconjunto de tareas (TH2 verificable) sí ve un ritmo más rápido, de 1,65 meses, pero avisa de que puede deberse al tipo de tarea.

## Regla adoptada

**Estadístico.** Razón = tiempo de duplicación en la ventana ÷ tiempo de duplicación en la línea base. Menos de 1 significa más rápido.

**Ventana.** Modelos publicados del 1 de enero de 2027 al 31 de diciembre de 2028. Se evalúa una sola vez, con los datos disponibles el 30 de junio de 2029.

| Resultado | Condición |
|---|---|
| **Apoya P4** | Razón ≤ 0,60 (hoy, unos 2,2 meses o menos) **y** límite superior del intervalo del 90 % < 1 |
| **Indicio, no concluyente** | Razón entre 0,60 y 0,75 y límite superior < 1 |
| **No apoya P4** | Cualquier otro caso evaluable |
| **No evaluable** | No se cumplen las condiciones de medición |

**Condiciones de medición**
- La línea base y la ventana se miden con **la misma suite**. Si METR publica otra, la línea base se recalcula en ella con esta misma regla.
- Al menos 5 modelos frontera en la línea base, repartidos en 12 meses o más, y al menos 5 en la ventana, repartidos en 12 meses o más.
- Se excluyen horizontes superiores al 53 % de la tarea más larga. Es la proporción que usó METR en TH1.1 (16 h de 30 h). En la suite actual equivale a unas 107 h.
- Un modelo es «frontera» si así lo marca METR. Si no lo marca, lo es si supera a todos los anteriores.
- «No evaluable» no cuenta como acierto ni como fallo, y se publica igual.

## Por qué 0,60

Probabilidad de declarar «apoya P4» con una ventana de 2 años. El rango cubre 12 combinaciones de ruido, número de modelos y variación entre épocas o suites.

| Realidad | Umbral 0,75 | **Umbral 0,60** |
|---|---|---|
| Sin aceleración (falsa alarma) | 0–18 % | **0–5 %** |
| Duplicación un 25 % más corta | 49–51 % | 0–24 % |
| Duplicación un 33 % más corta | 64–100 % | 1–37 % |
| Duplicación el doble de rápida | 90–100 % | **72–100 %** |

Con 0,60, P4 solo detecta bien una aceleración **grande**, cercana al doble de velocidad. Una mejora del 25 % pasaría casi siempre inadvertida, así que **no superar P4 no demostraría que no hay aceleración**.

Alargar la ventana apenas ayuda: con 3 años las cifras son casi iguales. Lo que limita es la variación entre suites, no la falta de tiempo.

## La segunda condición de P4

La versión 0.3.4 exige además que «los componentes no informáticos del índice A sigan subiendo». **Queda fuera de la decisión** y se informa aparte:
- No dice qué series cuentan ni cuánto deben subir.
- Casi cualquier mejora la cumpliría.
- Algún candidato ya está casi agotado: METR cita un 98 % de GPT-6 Astra en FrontierMath Tier 4.

## Serie secundaria

El índice ECI de Epoch AI sigue actualizándose. Su frontera sube **17,3 ± 0,5 puntos al año** desde septiembre de 2024 (23 récords). Se informaría como contraste, **sin decidir P4**: su escala es arbitraria y el cambio pendiente 17 del proyecto excluye ese tipo de series.

## Límites

- Con solo 12 modelos, el ruido se conoce mal. Que dure unos 6 meses es un supuesto.
- La variación entre suites (0, 0,15 y 0,30 en escala logarítmica) también es un supuesto. El valor alto se apoya en que TH1.1, TH2 verificable y MirrorCode dan 3,07, 1,65 y 1,79 meses.
- La simulación no incluye el error de medida de cada modelo, que es muy grande en los más recientes: el IC 95 % de GPT-6 Astra va de 13 a 2.645 horas.
- P4 mide tareas de software. Aunque se cumpla, **no demuestra recursión**: puede deberse a más inversión.
- **Conflicto de interés:** este borrador lo ha preparado Claude, de Anthropic, y varios modelos de la serie son de Anthropic. Conviene que lo revise alguien independiente.

## Decisiones tomadas (22 de diciembre de 2026)

1. **Umbral:** 0,60.
2. **Ventana:** 2027–2028.
3. **Segunda condición:** fuera de la decisión; se informa aparte.

Son cambios de método. Según tu política de versiones, deben entrar en la revisión que acompaña al prerregistro.

## Fuentes y reproducción

- METR, [informe de capacidades del 4.º trimestre de 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
- METR, [horizontes temporales (página cerrada)](https://metr.org/time-horizons/), CC BY 4.0
- Epoch AI, [Epoch Capabilities Index](https://epoch.ai/eci), descargado el 22 de diciembre de 2026

`python p4_analysis.py` regenera `p4_results.json` en medio minuto; solo necesita numpy.
