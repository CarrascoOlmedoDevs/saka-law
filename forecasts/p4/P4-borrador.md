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
| **Apoya P4** | Razón ≤ 0,55 (hoy, unos 2,0 meses o menos) **y** límite superior del intervalo del 90 % < 1 |
| **Indicio, no concluyente** | Razón entre 0,55 y 0,75 y límite superior < 1 |
| **No apoya P4** | Cualquier otro caso evaluable |
| **No evaluable** | No se cumplen las condiciones de medición |

**Condiciones de medición**
- La línea base y la ventana se miden con **la misma suite**. Si METR publica otra, se aplica la regla de sustitución de más abajo.
- Al menos 5 modelos frontera en la línea base, repartidos en 12 meses o más, y al menos 5 en la ventana, repartidos en 12 meses o más.
- Se excluyen horizontes superiores al 53 % de la tarea más larga. Es la proporción que usó METR en TH1.1 (16 h de 30 h). En la suite actual equivale a unas 107 h.
- Un modelo es «frontera» si así lo marca METR. Si no lo marca, lo es si supera a todos los anteriores.
- «No evaluable» no cuenta como acierto ni como fallo, y se publica igual.

## Por qué 0,55

La regla se fijó primero en 0,60. Un segundo programa (`p4_crosscheck.py`), sin código en común con el primero, reprodujo los cálculos con 100.000 simulaciones por escenario y añadió el error de medida de METR. Con ese error, 0,60 superaba el 5 % de falsas alarmas y se cambió a 0,55 el mismo 22 de diciembre de 2026, antes de congelar y sin datos de la ventana.

Ventana de 2 años, con error de medida. «Deriva» es cuánto cambia el ritmo por sí solo entre épocas, en escala logarítmica.

| Umbral | Falsas alarmas, deriva 0 | Deriva 0,15 | Deriva 0,30 | Detecta una duplicación el doble de rápida (deriva 0,15) |
|---|---|---|---|---|
| 0,60 | 1–5 % | 3–7 % | 9–12 % | 70–76 % |
| **0,55** | **0–3 %** | **1–4 %** | 5–9 % | **61–64 %** |
| 0,50 | 0–2 % | 1–2 % | 3–6 % | 50 % |

**Requisitos:** falsas alarmas de un 5 % como máximo y potencia de un 50 % como mínimo para una reducción del 50 %, con deriva de hasta 0,15 y error de medida incluido.

**Escenario que no cumple.** Con deriva 0,30, las falsas alarmas llegan al 8,5 %. Ese valor procedía de comparar suites distintas, algo que la regla de la misma suite evita, y en parte cuenta dos veces el error de medida. Se declara como prueba de estrés. Para cumplir el 5 % también ahí haría falta un umbral de 0,49, que ya no alcanza el 50 % de potencia.

**Lo que P4 no ve.** Con deriva de hasta 0,15, una duplicación un 25 % más corta se detecta entre el 8 % y el 19 % de las veces, y una un 33 % más corta, entre el 18 % y el 29 %. **No superar P4 no demostraría que no hay aceleración.**

## Por qué un efecto del 50 %

La elección no se basa en la potencia, sino en tres razones:

1. **Tiene significado directo.** Reducir a la mitad el tiempo de duplicación equivale a duplicar la tasa de crecimiento, que es la magnitud de la que trata la ley.
2. **Hay una diferencia conocida de tamaño similar.** Según [Epoch AI](https://epoch.ai/data-insights/eci-frontier-trend), los modelos de razonamiento avanzan unos 14 puntos al año en su índice y los que no razonan, unos 6. Es una razón de 0,43. Compara dos tipos de modelo, no un antes y un después, así que solo sirve como orden de magnitud.
3. **Supera las diferencias debidas a cómo se mide.** Variaciones del 25–33 % están dentro de lo que producen el error de medida y la elección de tareas.

**Límites:** sigue siendo un juicio, y la comparación de Epoch usa otra escala. Además, esa diferencia viene de una técnica nueva, no necesariamente de recursión. Una aceleración del 25 % podría ser importante y P4 no la vería.

## Sustitución de suite, fijada de antemano

1. Se usa la suite de METR que cumpla las condiciones de medición y tenga más modelos frontera en la ventana. En caso de empate, la más reciente.
2. La línea base se recalcula en esa misma suite, con modelos publicados antes del 1 de enero de 2027.
3. No se encadenan suites distintas ni se sustituye METR por otro índice.
4. Si ninguna suite cumple las condiciones, el resultado es **no evaluable**.

## La segunda condición de P4

La versión 0.3.4 exige además que «los componentes no informáticos del índice A sigan subiendo». **Queda fuera de la decisión** y se informa aparte:
- No dice qué series cuentan ni cuánto deben subir.
- Casi cualquier mejora la cumpliría.
- Algún candidato ya está casi agotado: METR cita un 98 % de GPT-6 Astra en FrontierMath Tier 4.

## Serie secundaria

El índice ECI de Epoch AI sigue actualizándose. Su frontera sube **17,3 ± 0,5 puntos al año** desde septiembre de 2024 (23 récords). Se informaría como contraste, **sin decidir P4**: su escala es arbitraria y el cambio pendiente 17 del proyecto excluye ese tipo de series.

## Indicador secundario: tiempo hasta la saturación del instrumento

**Definición:** días desde que se publica una suite hasta la fecha de lanzamiento del primer modelo frontera cuyo horizonte del 50 % supera el 53 % de la tarea más larga.

| Suite | Publicación | Saturación | Días |
|---|---|---|---|
| TH1.1 | 29 ene. 2026 | 7 abr. 2026 (Claude Mythos Preview, 17,4 h frente a un límite de 16 h) | 68 |
| TH1.1 + TH2 | 20 nov. 2026 | Aún no; la tendencia la sitúa hacia el 6 abr. 2027 | ≈137 |

Es **descriptivo y no puede declarar P4 favorable**: depende de lo difícil que METR haga cada suite, no solo de la velocidad de la IA. Se publica aunque P4 resulte no evaluable.

## Límites

- Con solo 12 modelos, el ruido se conoce mal. Que dure unos 6 meses es un supuesto.
- La variación entre suites (0, 0,15 y 0,30 en escala logarítmica) también es un supuesto. El valor alto procede de que TH1.1, TH2 verificable y MirrorCode dan 3,07, 1,65 y 1,79 meses.
- El error de medida se toma del intervalo de METR para la línea base y se supone igual en la ventana futura, con correlaciones de 0 y 0,5 entre ambas. Los modelos más recientes se miden mal: el IC 95 % de GPT-6 Astra va de 13 a 2.645 horas.
- P4 mide tareas de software. Aunque se cumpla, **no demuestra recursión**: puede deberse a más inversión.
- **Conflicto de interés:** este borrador lo ha preparado Claude, de Anthropic, y varios modelos de la serie son de Anthropic. Los dos programas de simulación también son de Claude, así que **no sustituyen a una revisión independiente**.

## Decisiones tomadas (22 de diciembre de 2026)

1. **Umbral:** 0,55 (antes, 0,60).
2. **Efecto para evaluar la potencia:** reducción del 50 %.
3. **Ventana:** 2027–2028.
4. **Segunda condición:** fuera de la decisión; se informa aparte.

Son cambios de método. Según tu política de versiones, deben entrar en la revisión que acompaña al prerregistro.

## Fuentes y reproducción

- METR, [informe de capacidades del 4.º trimestre de 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)
- METR, [horizontes temporales (página cerrada)](https://metr.org/time-horizons/), CC BY 4.0
- Epoch AI, [Epoch Capabilities Index](https://epoch.ai/eci), descargado el 22 de diciembre de 2026

- `python p4_analysis.py` regenera `p4_results.json` en medio minuto.
- `python p4_crosscheck.py` regenera `p4_crosscheck.json` en unos dos minutos.

Los dos solo necesitan numpy.
