# 04 · ¿Cuándo exige una nueva consulta un identificador en blanco?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

¿Aumentó la proporción de «sí» entre quienes participaron en ambas rondas? En cada ronda las tres filas corresponden a A, B y una persona con el identificador en blanco. Los enlaces de A y B están confirmados. Ninguna fila sin identificar corresponde a A ni a B. Pueden representar a la misma persona o a dos distintas. Suponemos que una fuente externa permite comprobar ese enlace.

**Una sola corrección cambia lo que hay que preguntar.** Si 1 significa «sí» en las dos rondas, consideremos `000 → 010`. Si son personas distintas, los dos pares confirmados dan un aumento de 1/2. Si es la misma persona, hay tres pares y el aumento es de 1/3. Sabemos que hay aumento, pero su magnitud requiere confirmar el enlace. Al corregir solo la última respuesta de la primera ronda obtenemos `001 → 010`. Ahora el cambio es 0 si es la misma persona. Incluso para determinar si hay aumento necesitamos consultar.

## Verificar por separado la respuesta y el código

`?` representa la falta de respuesta. Un 0 registrado puede significar «sí». Si 0 significa «sí» en ambas rondas y coinciden las tres personas, `000 → 00?` admite −1/3 y 0. Restamos la proporción anterior de la posterior. Imputar «no» da −1/3. Rellenar con el código original 0 da 0. Al retirar el supuesto de imputación, se retira la pregunta condicional y se mantienen las dos posibilidades originales.

Cada respuesta ausente puede ser «sí» o «no» de forma independiente. Si todas las diferencias posibles son positivas se confirma el aumento, si todas son menores o iguales a 0 se refuta y en caso contrario queda sin resolver. En `000 → 01?`, con 1 como «sí», el aumento es seguro aun sin conocer el enlace. Los cambios posibles son 1/3, 1/2 y 2/3.

[panel.py](panel.py) · [paired.sql](paired.sql) · [compare.py](compare.py) · [questions.py](questions.py)

## ¿Qué campos se consultaron primero?

Hay 729 formas de asignar 0, 1 o un valor ausente a 6 respuestas. Al combinar cada una con las 8 configuraciones del enlace y los 2 códigos de «sí» se obtienen 5 832 casos. Python enumeró todas las formas de completar los datos. Para cada hipótesis de enlace, SQLite calculó la diferencia entre los recuentos observados de «sí» y contó las respuestas ausentes de cada ronda. A la diferencia se le resta el número de ausencias de la primera ronda para obtener el extremo inferior y se le suma el de la segunda para el superior. Dividir cada entero del intervalo por el número de pares da el mismo conjunto que la enumeración. Entre hipótesis de enlace se toma la unión.

Solo se puede preguntar por el enlace y los códigos. No recuperamos las respuestas ausentes. Damos el mismo peso a cada configuración. El método en bloque elige el menor conjunto suficiente de campos antes de recibir respuestas. El secuencial elige el siguiente campo tras cada respuesta para minimizar el total de consultas. En caso de empate se priorizan el enlace, el código anterior y el posterior, en ese orden. La unidad es un campo consultado. Las dos últimas columnas desglosan el total secuencial.

| Objetivo | Todos los campos | Mínimo en bloque | Secuencial | Completos, 512 | Con falta de respuesta, 5 320 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Aumento | 17 496 | 13 536 | 8 880 | 784 | 8 096 |
| Cambio puntual o sin determinar | 17 496 | 2 784 | 2 192 | 1 232 | 960 |
| Todos los cambios posibles | 17 496 | 16 168 | 13 992 | 1 232 | 12 760 |
| Aumento tras la imputación | 17 496 | 11 072 | 7 424 | 784 | 6 640 |
| Cambio puntual tras la imputación | 17 496 | 16 096 | 13 328 | 1 232 | 12 096 |

En 5 000 casos conocer el enlace y los códigos no permite determinar un único cambio. Poder responder «sin determinar» reduce las consultas. Sin respuestas ausentes, el cambio puntual requiere más consultas que la dirección.

## Tras una corrección o retirada

En la serie principal se corrigen o completan por separado la respuesta anterior de A y la posterior de la fila sin identificar. Se retira la respuesta posterior de B si se observó y se intercambian las anteriores de A y B solo si difieren. Los demás experimentos utilizan otros cambios.

[updates.py](updates.py) · [library.py](library.py) · [preserve.py](preserve.py)

Aplicamos por separado correcciones, incorporaciones y retiradas de respuestas, intercambio de los valores anteriores de A y B, revisiones o retiradas de la evidencia de enlace y codificación, retirada de la imputación y cambio de nombre. Evaluar 5 objetivos por separado en los mismos 66 096 cambios produce 330 480 pruebas dependientes. Retiramos 11 664 evaluaciones ligadas al supuesto retirado. En las 318 816 restantes, consultar desde cero exigió 458 520 comprobaciones de campos. Conservar las respuestas vigentes exigió 100 220, de las que 56 944 fueron nuevas verificaciones de versiones modificadas y 43 276 primeras consultas.

Ignorar los cambios de versión produjo 40 280 errores. En otras 16 816 evaluaciones se acertó sin evidencia vigente suficiente. Los tres métodos recibieron los datos actuales y los avisos de corrección. Aplicamos la misma regla de selección a los datos en Python y a un registro JSON con la misma información. Coincidieron las respuestas y el orden de consulta. La comparación no demuestra la superioridad de la representación común.

| Información conservada | Evaluaciones con recálculo | Resultados condicionales recalculados |
| --- | ---: | ---: |
| Una respuesta y los campos comprobados | 160 104 | 384 692 |
| También las condiciones que dan esa respuesta | 155 548 | 361 488 |
| Ocho resultados condicionales | 69 200 | 218 148 |

La primera cifra cuenta las evaluaciones que recalcularon al menos un resultado condicional. La segunda cuenta los resultados condicionales recalculados para elegir las consultas. Incluso guardando ocho resultados, en 36 918 evaluaciones la respuesta final coincidió tras el recálculo. No se deduce que todos esos cálculos pudieran omitirse de antemano. No medimos los costes de almacenamiento y validación ni el tiempo de trabajo humano.

De las 56 944 consultas repetidas con la regla secuencial original, 15 428 se referían al enlace, 13 964 al código anterior y 27 552 al posterior.

**Un total menor puede ocultar recorridos individuales más largos.** Supongamos que el código anterior de «sí» es 0, el posterior es 1 y las personas sin identificar son distintas. Tras comprobar solo el código anterior en `000 → 001`, corregimos los datos a `100 → 001`. Empezando de cero basta consultar el código posterior. Si se conserva la primera respuesta y en caso de empate se prioriza el enlace, se pregunta por ambos, el enlace y el código posterior. Esto ocurrió en 114 pruebas. [Dar preferencia en los empates al orden que se seguiría desde cero](priority.py) redujo la cifra a 0 y elevó el total de 100 220 a 100 276. Inicialmente solo había reediciones sin cambio de valor para el código posterior. En otra comparación de 174 960 cambios de versión con igual número de inversiones y reediciones sin cambios para cada uno de los tres campos, ambas reglas requirieron 99 616 consultas.

## Un atajo que falla en el segundo cambio

[chains.py](chains.py) · [notice.py](notice.py) · [complement.py](complement.py)

Supongamos que 1 significa «sí» y que las dos filas sin identificar corresponden a personas distintas. En `000 → 001`, corregir a 0 la última respuesta posterior no altera los dos pares actuales. Si luego se corrige el enlace y se confirma que es la misma persona, hay que incluir el tercer par. La tabla anterior indica un aumento por error. El cambio real es 0. En 8 560 pruebas solo se había comprobado la reutilización para una rama. Considerar vigentes todas las ramas produjo 6 838 errores al corregir el enlace y 4 598 al retirar la evidencia del enlace.

En 116 640 cambios de versión, indicar solo qué campo se revisó llevó a 70 112 consultas adicionales. Incluir siempre el nuevo valor o una regla de transformación fiable redujo las consultas a 13 072 en ambos casos. A cambio se envió información adicional en los 116 640 avisos. Suponer que toda versión nueva invierte el valor binario anterior produjo 13 632 errores.

Invertir simultáneamente ambos códigos de «sí» cambia el signo de cada diferencia posible con los datos originales. Al imputar «no», la nueva diferencia es (número de respondentes posteriores − número de respondentes anteriores) / número de pares − diferencia antes de la inversión. El mero cambio de signo falló en 1 832 de 2 916 comparaciones. Con los recuentos de respondentes de ambas rondas para cada hipótesis de enlace y los resultados numéricos de cuatro condiciones reconstruimos las otras cuatro.

## ¿Qué pasa si no se recibe la tabla actual completa?

Antes se recibía la tabla corregida completa. En el [experimento con cambios parciales](patches.py) se conservan los recuentos y las dos respuestas sin identificar y se notifica la retirada de la primera respuesta de A. Los paneles `010 → 010` y `100 → 010` tenían los mismos resúmenes y ocho resultados idénticos. Si las personas sin identificar son distintas y 1 significa «sí», tras la retirada el aumento se refuta en el primero y queda sin resolver en el segundo.

Sustituir la primera respuesta de A por otro símbolo produjo 1 458 cambios en 8 condiciones cada uno. En 1 232 de los 11 664 casos, la misma información permitía dictámenes distintos sobre el aumento. Son casos ambiguos, no errores observados. Se recuperaron todos los resultados con el valor anterior fiable o con un bit que indica si el valor de A va primero o segundo al ordenar las respuestas anteriores de A y B según `0, 1, ?`. En caso de empate se usa la primera posición. Basta para modificar solo la respuesta de A en esa ronda entre dos personas fijas.

**Criterio de diseño.** Las herramientas existentes permitieron seleccionar consultas y comprobaciones. Tuvimos que definir la población, los cambios fiables y el tratamiento de afirmaciones retiradas. Un resumen de proporciones de grupo no permite saber quién pasó del «no» al «sí». El experimento no demuestra la necesidad de un lenguaje independiente.

## Reproducción

Ejecutar el [programa](check.py) en esta carpeta. Se probó con Python 3.12.10 y SQLite 3.49.1, solo con la biblioteca estándar. La ejecución predeterminada cubre ejemplos y consultas iniciales. La completa añade correcciones y transferencias.

```sh
python -B check.py
python -B check.py --full
python -B crosscheck.py
python -B report.py
```

## Diseño, ejecución y comprobaciones

Imputar «no» asigna ese significado a una respuesta ausente. Contamos campos comprobados sin medir el tiempo de las personas. Se comparan Python y SQLite con los mismos datos simulados. Los datos y el código son originales. Para citar, indica el ejemplo 04 y el commit. [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#es)

[Comprobaciones compartidas](REPORT.md#es) · [Índice de afirmaciones](claims.tsv) · [RESEARCH](../../RESEARCH.md#es)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño creó los datos simulados y los programas y cotejó íntegramente el texto principal y el suplemento en los cinco idiomas. Otro revisor con la misma configuración se encarga de la reproducción y el cotejo documental en la edición integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

En el borrador anterior, este revisor recalculó la primera tabla y cotejó las definiciones, esa tabla y su primera interpretación en los cinco idiomas. Solo leyó íntegramente las secciones restantes y el suplemento en coreano. No hubo revisión académica ni lingüística por personas, ni evaluación con usuarios. La sintaxis de wom sigue abierta.
