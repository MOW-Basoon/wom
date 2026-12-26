# 04–06 · ¿Qué supuestos puede comprobar un programa?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Las herramientas existentes permitieron implementar las comprobaciones de los tres experimentos.** Si se especifica si 0 o 1 significa «sí», un programa puede identificar qué conclusiones revisar al cambiar el código. Si el cambio no deja constancia, las mismas observaciones admiten respuestas distintas. No encontramos en estos casos un problema que exigiera un lenguaje independiente.

## Reproducción

Ejecutar desde la raíz del repositorio. Se probó con Python 3.12.10, SQLite 3.49.1 y Node.js 24.14.0. No requiere paquetes adicionales ni datos externos. La última línea del [programa](check.py) es `04-06 OK`.

```sh
python -B studies/04-06/check.py
```

Las cifras proceden de la enumeración exhaustiva de casos sintéticos propios. No medimos la tasa de error ni el tiempo de trabajo de personas que investigan. Los supuestos se fijaron en el diseño experimental. La sintaxis y la implementación de wom siguen abiertas.

## 04 · ¿Qué se pierde al transferir una encuesta?

[handoff.py](handoff.py) · [receiver.mjs](receiver.mjs) · [receiver.sql](receiver.sql)

Distinguimos cuatro resultados de una misma encuesta. El cambio entre quienes respondieron en ambas rondas, la diferencia entre las proporciones de «sí» entre quienes respondieron en cada ronda, el intervalo de cambios posibles para toda la lista y el resultado de imputar cero a las respuestas ausentes tras codificar «sí» como 1 y «no» como 0. Este último supuesto equivale a no contar un «sí» por una respuesta ausente, independientemente del significado del código original 0. Se resta siempre el valor anterior del posterior.

Dos listas × 8 combinaciones de códigos × 4 preguntas dieron 64 registros de referencia. Por registro generamos 5 variantes válidas, 11 omisiones de un campo, 11 cambios de un valor y 1 sustitución por las condiciones de otra pregunta. La correspondencia de nombres es biunívoca, por lo que cabe esperar coincidencia con reglas idénticas. Ambos receptores recibieron los mismos 1792 pares de textos originales para cada nomenclatura (común, JavaScript y SQL). La tabla corresponde a un receptor y una nomenclatura.

| Prueba | Válidos admitidos | Errores rechazados | Errores admitidos | Válidos rechazados |
| --- | ---: | ---: | ---: | ---: |
| Presencia | 320 | 704 | 768 | 0 |
| Significado | 320 | 1472 | 0 | 0 |
| Coincidencia literal | 128 | 1472 | 0 | 192 |

La prueba de significado reconoce `30d` y `P30D` como equivalentes por acuerdo previo y permite cambiar u omitir la etiqueta de presentación. Al copiar el valor erróneo también en la referencia, se aceptaron los 704 errores.

**Primero se comprueban los nombres en el texto original.** Se rechaza `"window":"90d","window":"30d"` en ambos órdenes. Antes, el último valor sobrescribía el primero y los receptores discrepaban ante nombres no registrados. Ahora JavaScript descodifica los nombres individualmente y SQLite cuenta las filas de `json_each`. Ambos exigen objetos JSON planos con valores de texto para la entrada y la referencia. Las pruebas incluyen `\u0077indow` y `window`, así como `lookback` y `period` en sus nomenclaturas respectivas. Se rechazaron los 18 432 casos de duplicación y los 1152 de claves no registradas por nomenclatura. Incluso una nota inocua añadida solo a la referencia o a ambos lados se rechaza. Tres ceros pueden llevar distintos motivos, como `unknown-key`, `missing-field` o `duplicate-key`.

**Entrada repetida.** En ambas representaciones, el número de valores mantenidos y de lugares donde corregir un código común fue de 88/8 con copias por resultado, 40/2 con una fuente por herramienta y 20/1 con una sola fuente compartida. Cada herramienta recibe 8 campos comunes y 3 específicos por cada una de las cuatro preguntas. El experimento inicial generó las cuatro condiciones extremas y se calcularon aparte las dos intermedias. Aquí se ejecutan las seis. En todas se transfieren 88 valores y cambian 8.

### Efectos de una corrección

[corrections.py](corrections.py)

Para dos personas variamos de uno en uno las respuestas, la inclusión, el formulario, los códigos, la imputación y la etiqueta. Fijamos el código inicial de «sí» de la primera ronda primero en 1 y después en 0. En cada serie de 176 256 comparaciones cambió la evidencia 65 680 veces, el resultado numérico o el estado 52 984 veces y el dictamen 34 024 veces. Seguir solo las filas que habían contribuido al cálculo dejó sin detectar 6552 cambios de dictamen. Una respuesta tardía puede incorporar a otra persona.

En las mismas 16 secuencias sin la última corrección, un índice de versiones desactualizado produjo 35 respuestas, 24 con evidencia incorrecta y 8 con dictamen incorrecto. Exigir las versiones del índice actualizado produjo solo 11 respuestas y ningún error de ambos tipos. El índice debe ser exacto y completo. Al intercambiar códigos opuestos se conservó el total de «sí» en 0/24, 8/32, 6/18 y 6/30 casos para tamaños de grupo (2,3), (3,3), (2,2) y (2,4), respectivamente.

## 05 · ¿Pueden darse a la vez dos posibilidades?

[nominations.py](nominations.py)

Se excluye la autonominación. `-` indica que se declaró no haber nominado a nadie y `?` indica falta de respuesta. Distinguimos un total libre, un total exacto fijado y la imputación de ninguna nominación en caso de falta de respuesta. Si una afirmación se cumple en todas las redes viables se confirma, si no se cumple en ninguna se refuta y si hay ambos resultados queda sin resolver. Si no hay redes viables, los supuestos son incompatibles.

X significa que B recibe exactamente dos nominaciones, Y que B ocupa en solitario el primer puesto y Z que B y C se nominan mutuamente. Si ninguna de cuatro personas responde, con un máximo de una nominación por persona y dos en total, hay 54 redes viables. Y se cumple en 3 y Z en 1, pero ambas en 0. La reciprocidad consume las dos nominaciones y produce un empate. Las dos últimas columnas cuentan los errores al inferir la posibilidad conjunta a partir de las posibilidades por separado.

| Personas | Límite | Entradas | Viables | X e Y | Y y Z |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4 | 1 | 4375 | 2375 | 0 | 32 |
| 4 | 2 | 45056 | 16384 | 643 | 161 |
| 5 | 1 | 62208 | 29808 | 168 | 274 |

En orden de A a E, `?A??A` y `?-??-` dan los mismos tres dictámenes sin total fijado. En el primero, A ya tiene dos nominaciones y B no puede ganar en solitario con dos. En el segundo sí puede. Conservar solo los tres dictámenes, las identidades de quienes no respondieron y la condición adicional deja 2100, 633 y 24 281 entradas indistinguibles para X junto con Y, Y junto con Z y la reciprocidad entre A y D, respectivamente. Al añadir los intervalos de recuento individuales quedan 0, 0 y 6622. Las 2100 incluyen todas las entradas de grupos con un mismo resumen y respuestas distintas. Los 168 anteriores son errores de inferencia.

Al subir el límite de 1 a 2 en los mismos registros de cuatro personas se conservaron los seis dictámenes en los 2375 casos viables. Otros 200 pasaron a ser viables y 1800 siguieron siendo incompatibles. En los 40 050 cambios viables antes y después se volvieron a comprobar Y y las dos conjunciones que incluyen Y. No hay indicios de ahorro para esas tres preguntas.

## 06 · ¿Qué código se debe verificar primero?

[questions.py](questions.py)

Observamos cuántas de 5 personas respondieron «sí» en la primera ronda y cuántas eligieron 1 en los formularios posteriores A (2 personas) y B (3). La pregunta 0 es si aumentó la proporción de «sí», la 1 si ahora supera la mitad, la 2 si la proporción posterior de A supera la de B y la 3 cuál es el cambio exacto de proporción. Como el denominador es siempre 5, el cuarto valor de `answers()` guarda el numerador, la diferencia entera entre los recuentos de «sí». Al dividirlo por 5 se obtiene la diferencia de proporciones. Con los tres recuentos observados en cero, los códigos de «sí» (0,1) dan dos «sí» en A y ninguno en B. Con (1,1) no hay ninguno. Se invierten las respuestas 0 y 2.

Cada combinación de códigos tiene el mismo peso. Se deja de preguntar cuando solo queda una combinación de respuestas. Hay 72 ternas de recuentos × 9 estados de conocimiento de los códigos × 15 conjuntos de preguntas, es decir, 9720 estados. **El coste mínimo es idéntico por definición porque la prioridad solo deshace empates de coste.** La primera comprobación cambió en 444 estados. El orden de las preguntas influyó en 4 conjuntos al priorizar A y en 3 al priorizar B. La tabla compara la planificación conjunta con los intervalos al procesar las preguntas sucesivamente en distintos órdenes. Se cuentan las verificaciones de códigos en 288 casos que empiezan con ambos códigos desconocidos.

| Preguntas | Plan conjunto | Primero A | Primero B |
| --- | ---: | ---: | ---: |
| 0 + 1 | 336 | 336–368 | 336–352 |
| 0 + 2 | 352 | 368–376 | 368–384 |
| 1 + 2 | 336 | 336–384 | 336–336 |
| 0 + 1 + 2 | 368 | 368–400 | 368–384 |

Con el mismo procedimiento, CSV y JSON dieron respuestas y secuencias de comprobación idénticas. Procesar dos veces las cuatro preguntas exigió 2624 verificaciones al empezar de cero en cada pregunta, 960 al reutilizar solo dentro de cada herramienta y 480 al transferir información del mismo formulario y versión. Al señalar con una nueva versión la inversión del código de A, la reutilización por versión produjo 0 errores. Sin esa señal se equivocó en 496 de las 1152 respuestas posteriores a la transferencia. Ambas representaciones necesitan constancia del cambio.

## Diseño y revisión

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió las preguntas y el alcance de la publicación. El responsable del diseño del lenguaje preparó los experimentos, el código, las correcciones, las cinco versiones y las comprobaciones internas. Otro responsable con la misma configuración se encarga de coordinar la publicación y las pruebas de integración.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

El mismo revisor examinó el original y la revisión 2 en dos rondas y recalculó por separado resultados seleccionados. En la primera puso condiciones a 04 y 06 y recomendó acotar 05. En la segunda confirmó la resolución de las nueve observaciones previas, dio por válidos 05 y 06 y condicionó 04 a mejoras de la validación de entradas.

La corrección de la lectura del texto original en la revisión 3, el código público, las explicaciones, las cinco versiones lingüísticas y la preparación de los archivos solo pasaron comprobaciones internas. Esta edición no ha recibido otra revisión independiente ni revisión académica o lingüística humana.

[← wom](../../README.es.md) · [Registro de investigación y alcance de la revisión](../../RESEARCH.md#es) · [Licencias](../../LICENSING.md#es)
