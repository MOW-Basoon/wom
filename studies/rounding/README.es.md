# ¿Mantiene el modelo su ventaja sin el supuesto de redondeo?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

El modelo puede conservar la ventaja aunque haya que cambiar las pruebas citadas. En este ejemplo, R y Julia efectúan las mismas operaciones en coma flotante binaria y en el mismo orden. La coincidencia muestra que se reproduce el cálculo en ambos entornos. No aporta una demostración independiente de su validez aritmética.

## ¿Qué etiquetas se corrigen?

La tabla 4 del artículo citado abajo presenta los porcentajes de aciertos de 2004, 2005 y 2006. Son 56% y 69%, 60% y 70%, y 50% y 72%, respectivamente. Simulamos 200 artículos por año. El primer porcentaje corresponde a predecir siempre la clase mayoritaria del conjunto de entrenamiento y el segundo al modelo. Elegimos este ejemplo porque varios recuentos enteros pueden producir los mismos porcentajes publicados.

Suponemos que en el primer año predominaban los artículos citados en el conjunto de entrenamiento. Solo cuentan las citas recibidas durante los 3 años posteriores a la publicación. En 12 artículos inicialmente clasificados de forma correcta como no citados se descubren más tarde citas de ese período. Corregimos las etiquetas de referencia y mantenemos las predicciones. Al principio el modelo acertaba en los P artículos citados y en T artículos en total, y superaba a ambas predicciones constantes. Tras la corrección, los recuentos son los siguientes.

- Modelo  `T − 12`
- Siempre citado  `P + 12`
- Siempre sin citar  `188 − P`

El modelo sigue superando estrictamente a ambas referencias si y solo si T − P > 24. No se ha comprobado que faltaran citas reales ni cómo calcularon los autores las puntuaciones.

## ¿Qué pruebas siguen respaldando la conclusión?

Suponemos que al aumentar los aciertos la misma función de presentación nunca devuelve un porcentaje menor. Si 113 da un 57%, P para el 56% publicado es como máximo 112. Con redondeo al entero más próximo, T para el 69% es como mínimo 137. La diferencia mínima de 25 garantiza la ventaja.

Al retirar el supuesto de redondeo, esa respuesta ya no basta. Si se había obtenido un 68% para 136, citar ambas respuestas recupera la cota inferior. En caso contrario se suspende el juicio. Si llega la respuesta adicional, se citan ambas. Si se restablece el supuesto sin una respuesta nueva, se citan la primera respuesta y el supuesto restablecido.

En cambio, si se comprueba directamente que 113 da un 56% y 137 un 69%, cabe un empate con 125 aciertos tras la corrección. El contraejemplo invalida la garantía sin determinar los recuentos originales.

Solo se informa de una ventaja si se mantiene en todos los casos compatibles con las respuestas y los supuestos vigentes. Para citar un empate se necesitan ambas respuestas directas. En los demás casos se suspende el juicio. La mera posibilidad de empate impide garantizar la ventaja aunque falten pruebas para citarlo.

## ¿Qué se cuenta como registro?

Usamos 5 generadores. Tres redondean los valores intermedios exactos hacia arriba, hacia abajo o hacia el entero par. Dos dividen primero. El receptor también admite otras funciones no decrecientes. Los 16 subconjuntos corresponden a las respuestas para 113, 114, 136 y 137. Con el supuesto vigente, el error máximo es de 0,5 puntos porcentuales.

| Antes y después de retirar el supuesto | Casos | Observaciones distintas |
|---|---:|---:|
| Registros iniciales | 80 | 32 |
| Con decisión inicial | 36 | 20 |
| Conservan el mismo contraejemplo de empate | 4 | 4 |
| Mantienen la ventaja con otras pruebas | 16 | 8 |
| Se suspende el juicio sobre la ventaja | 16 | 8 |

Se agrupó por posiciones y valores de las respuestas y por vigencia del supuesto, sin distinguir los nombres de los generadores. Las columnas describen los mismos datos. De las 160 ramas que añaden una respuesta, 20 ya tenían decisión. De las 140 pendientes se resolvieron 40 y quedaron pendientes 100. Las 240 trayectorias, incluidas las que no añaden respuestas, no estiman frecuencias reales.

Se prefiere citar menos respuestas y, en caso de empate, las primeras posiciones. Se omite el supuesto si no hace falta. Las 10 240 propuestas combinan generadores, subconjuntos recibidos y citados, vigencia y uso del supuesto, y la garantía de ventaja o el empate especificado. Bastaron las pruebas de 207 propuestas. Entre las rechazadas, 1 585 acertaban en la respuesta pero citaban datos no recibidos o carecían de pruebas suficientes.

## ¿Qué se puede reproducir?

Para la secuencia completa, los pares de recuentos compatibles con los porcentajes de cada año y la ventaja del modelo en el primer año, contrastamos las respuestas obtenidas en (1, 3, 115), (1, 3, 29) y (1, 29), respectivamente, con el cálculo completo. En ambos lenguajes, dos fórmulas que parten de la tasa de error difirieron del redondeo al par en 85 y 91. Los 4 errores al identificar la secuencia completa corresponden al mismo patrón. Se identificaron bien los pares y la ventaja del primer año. Las pruebas requieren otra validación para nuevas implementaciones.

Desde la raíz del repositorio, el primer comando contrasta las decisiones y sus pruebas con Python 3.12 y SQLite y reconstruye las columnas de referencia. El segundo requiere Rscript 4.6.2 y Julia 1.13.6 en PATH. Comprueba directamente 201 filas y 7 columnas de salida por entorno. La verificación automática predeterminada no ejecuta el segundo comando.

```sh
python -X utf8 -B studies/rounding/check.py
python -X utf8 -B studies/rounding/check.py --native
```

La ausencia de resultados guardados o una discrepancia hacen fallar la comprobación. El índice cubre los cambios de pruebas, las propuestas de cita y la comparación aritmética, en ese orden. No se evaluaron la autenticidad de los datos, el tiempo ni los errores de usuarios reales, ni la necesidad de una sintaxis independiente. Las herramientas existentes permitieron especificar el alcance y verificar las pruebas citadas.

[claims.json](claims.json) · [results.json](results.json) · [Python](check.py) · [SQLite](bounds.sql) · [SQL](support.sql) · [ports.py](ports.py) · [R](counts.R) · [Julia](counts.jl)

## Fuente y contribuciones

Dani Yogatama, Michael Heilman, Brendan O’Connor, Chris Dyer, Bryan R. Routledge & Noah A. Smith (2011). [Predicting a Scientific Community’s Response to an Article](https://aclanthology.org/D11-1055/). *EMNLP*, 594–604, §2.2, §5.3.

wom contributors (2026) · [CITATION.cff](../../CITATION.cff) · [LICENSE](../../LICENSE) · [LICENSING](../../LICENSING.md#es)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

El investigador solicitó la comparación con herramientas existentes. Las correcciones simuladas y las pruebas se diseñaron para este estudio. Una sesión de OpenAI Codex Desktop realizó el diseño, la implementación, la traducción y la verificación propia. Otra sesión del mismo modelo revisó los cálculos y las correcciones anteriores. Anthropic Claude Code señaló la necesidad de contar las observaciones distintas y los límites de compartir la misma aritmética. Su revisión no incluyó el programa integrado ni los textos completos en cinco idiomas. No hubo revisión humana. La revisión separada de esta edición abarca la reproducción de las pruebas integradas y la comparación del significado en los cinco textos.

[wom](../../README.es.md) · [RESEARCH](../../RESEARCH.md#es)
