# 67–75 · Qué preguntar de antemano y qué verificar después

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

¿Se puede reutilizar una conclusión tras una corrección? Sus fundamentos pueden cambiar aunque se mantenga el resultado. Además, cada par de respuestas puede ser compatible sin que las tres lo sean a la vez. Lo estudiamos con reglas de comunicación y encuestas de nominación simuladas.

## 67·68 · Cuando falta una respuesta

Las comprobaciones S y N valen 1 si se superan. Hay 15 particiones de los estados originales z=2N+S según los registros anteriores. Se numeran los grupos desde 0 por orden de aparición y se leen sus etiquetas en orden de estado como un número de cuatro cifras en base 4. Si el objetivo f es 0, se da por superada S, y si es 1, N, aunque ya se hubiera superado. Si está activo el bit 2z+f de la regla p, se informa de si los valores difieren tras la corrección. En otro caso se comunica que se retiene la respuesta. Hay 256 reglas.

El destinatario conoce la regla. Se rechaza si algún mensaje permite identificar un estado original antes ambiguo. Se fija de antemano si se le informa también del objetivo de la corrección. El analista desconoce la partición fija y solo puede preguntar si se permite una regla concreta. Las respuestas son exactas y las preguntas cuestan lo mismo. Se busca reconstruir todas las decisiones. Los pesos 75·45·45·77 son positivos y no afectan a la existencia de nuevas identificaciones.

| Se comunica el objetivo | Mínimo fijo | Mínimo adaptativo en el peor caso | Mínimo fijo si falta una posición |
|---|---:|---:|---:|
| No | 5 | 4 | 7 |
| Sí | 6 | 6 | 12 |

Se buscan columnas que distingan cada par de las 15 particiones. En la estrategia adaptativa deben funcionar ambas ramas. Solo se agrupan las divisiones que dejan el mismo conjunto tras una respuesta afirmativa. Sin comunicar el objetivo, cada una de 4 preguntas fijas tendría que dividir las particiones en grupos de 7 y 8. Sus combinaciones distinguen como máximo 9 particiones. Si se comunica, los únicos tipos de columna que separan la partición 20 de seis alternativas concretas son todos distintos.

Si se conoce la posición ausente y la ausencia no aporta información, es necesario y suficiente que cada par difiera en al menos dos posiciones. Sin comunicar el objetivo, la búsqueda exhaustiva por ramas descartó la longitud 6. Si se comunica, hacen falta dos posiciones por tipo imprescindible. Perder un tipo entero, como el de las reglas 64·128·192, impide separar las particiones 20 y 1. Se elige el menor par ambiguo en orden lexicográfico. Sin comunicar el objetivo, de 75 cambios de una respuesta en la lista fija mínima elegida, 36 produjeron otro registro admisible. La coherencia no garantiza veracidad ni anonimato.

[67](policies.py) · [68](policies.py)

## 69·70 · Reutilización de conclusiones y explicaciones

A, B, C y D nominan a otra persona o a nadie. Hay 256 configuraciones. A y D nominan a B y B no nomina a nadie. Primero imputamos a C una ausencia de nominación ante su falta de respuesta. Retiramos solo ese supuesto y después observamos que C nomina a B. Preguntamos si B recibe exactamente dos nominaciones (E) y si ocupa en solitario el primer puesto (T). Si todas las configuraciones compatibles coinciden, el resultado queda determinado. Si caben ambos valores de verdad, queda abierto.

Variamos el subconjunto de evidencias y los ejemplos de cada respuesta posible. De 1248 informes, 6 reprodujeron el registro de referencia. Incluidos estos, 73 conservaron el conjunto de respuestas posibles y presentaron ejemplos compatibles con todos los datos. La observación y la imputación de C tienen distinto origen incluso si coinciden.

Cruzar 6 estados de C con la modificación de como máximo otra respuesta produce 78 entradas. De 5694 comparaciones, 1931 mantuvieron el dictamen. Si estaba determinado, basta que los nuevos datos impliquen las restricciones anteriores seleccionadas y admitan alguna configuración. Si estaba abierto, basta que sigan siendo posibles ambos ejemplos. Estas condiciones suficientes certificaron 328 casos. Los otros 1603 mantuvieron el dictamen sin que bastara esta comprobación para confirmarlo.

El suplemento de 70 fija un informe por etapa y pregunta para las 468 celdas. En 96 selecciones con el mismo número de elementos probatorios y de ejemplos, cada aumento de 40 celdas verificadas al máximo de 41 ganó 5 y perdió 4. El máximo sin pérdidas fue 40.

[69](study-69/check.py) · [70](study-70/check.py) · [70-cost](study-70-cost/compare.py)

## 71·72 · Qué registros citó cada pregunta

Se combinaron selecciones de citas con cambios especificados, entre ellos conservación, reemisión, retirada y sustitución, en 1728 casos con dos preguntas por separado. De 3456 celdas, 1089 mantuvieron el dictamen pero perdieron alguna cita. En cambio, 84 cambiaron de dictamen sin perder citas. Todas tenían una lista de citas vacía al inicio.

El permiso de cálculo y el de cita son distintos. En la última etapa G pregunta si B recibe al menos dos nominaciones. Citar ABC para G y BCD para T o intercambiar las listas da las mismas frecuencias por elemento. Prohibir citar A solo en G afecta a informes distintos. Con tres citas por pregunta y hasta dos permisos modificados, de 2064 casos las frecuencias no permitieron localizar las citas invalidadas en 1152. Con E y T la lista de E era fija y se resolvieron los 516 casos.

[71](study-71/check.py) · [72](study-72/check.py)

## 73·74 · Respuestas ocultas y coherencia conjunta

Se admiten de nuevo todas las respuestas válidas. V es visible. Solo quien investiga conoce H y lo usa en el cálculo. D se excluye del cálculo y deja abiertos todos los valores permitidos. Como máximo dos posiciones son H o D. Para cada configuración de H, el destinatario varía D y determina el dictamen de quien investiga. De 3456 registros con una pregunta, 762 no permitieron identificar un dictamen único. A veces no se puede verificar que el resultado comunicado quedara abierto.

Se comprueban E, G y T con una misma configuración de H. B nomina a A y D a B. Las respuestas de A y C son H. Cada par de «no, sí, no» es posible. Pero las dos primeras respuestas exigen que B reciba tres nominaciones, por lo que T debe ser afirmativa. Al cruzar 1152 registros con 27 combinaciones de dictámenes se obtuvieron 31104 casos, entre ellos 9 que superaron cada comprobación por pares sin ser conjuntamente posibles.

[73](study-73/check.py) · [74](study-74/check.py)

## 75 · Antes de cambiar las reglas de la encuesta

Variamos el tamaño de la lista de 4 a 6 personas, quiénes podían nominar y el límite individual de 1 o 2 nominaciones. ¿Debe B ocupar el primer puesto en solitario si recibe al menos tres? De 224 condiciones, 136 hacían imposible la premisa. Entre las restantes, 44 cumplían la implicación y 44 admitían contraejemplos. Si A y D nominan cada uno a B y C, B a C y C a B, hay empate a tres. La comprobación conjunta del recuento de B y el de cada rival detectó este caso. No permite verificar la veracidad del límite declarado.

[75](study-75/check.py)

## Reproducción y alcance

Ejecutar desde la raíz del repositorio con Python 3.12 y SQLite incluido. SQL contrasta dictámenes y combinaciones. Python busca los mínimos de preguntas. También se recalculan los resultados intermedios almacenados que se usan como entradas. Si coinciden las huellas del código y los resultados completos, se emite JSON con código de salida 0. Si falta el archivo de resultados o hay discrepancias más allá de los saltos de línea, se termina con código 1 sin emitir resultados.

```sh
python -X utf8 -B studies/67-75/check.py
```

[check.py](check.py) · [claims.json](claims.json) · [results.json](results.json)

wom contributors (2026). Estudios 67–75, revisión 1. Datos simulados y código propios del repositorio. No hay muestra de encuesta ni período de observación. No se evaluaron la veracidad de lo declarado, las frecuencias reales, el tiempo humano ni la necesidad de un lenguaje independiente. La sintaxis y el compilador siguen sin definirse.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Una sesión se encargó del diseño, la implementación, los borradores en cinco idiomas y la autoverificación. Otra sesión del mismo modelo revisó los cálculos originales y la corrección de 67. El programa de entrada integrado y la guía también se someten a una revisión separada con la misma configuración.

Anthropic Claude Code · `claude-opus-5-6` · `high`

Revisó los experimentos y resúmenes originales y recalculó por separado los resultados principales. Esa revisión no abarcó el nuevo programa de ejecución conjunta ni los cinco textos íntegros. No hubo revisión humana.

[Inicio](../../README.es.md) · [RESEARCH](../../RESEARCH.md#es) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#es)
