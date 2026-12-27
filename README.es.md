# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom es un lenguaje de programación en fase de diseño cuyo objetivo es explicitar y verificar los conceptos, las reglas de medición y los supuestos de las inferencias en la investigación en ciencias sociales. La sintaxis aún está en discusión. Todavía no existe una implementación del lenguaje, ni intérprete ni compilador.

[Propuesta de diseño](docs/design.md#es)

## Falta de respuesta y declaración explícita de que no se nominó a nadie

En una encuesta sobre a quién se pidió consejo, A nombra a B y a C. Para contar cuántas personas nombra cada participante, hay que distinguir dos registros.

| Participante | Respuesta | Número de personas nombradas |
| --- | --- | --- |
| B | Declara que no pidió consejo a nadie | 0 |
| C | Sin respuesta | Se desconoce |

Se desconoce a quién habría nombrado C. La nominación de C por parte de A sí se puede contabilizar. Una cuestión de diseño es qué supuesto se debe explicitar para asignar el valor 0 a una respuesta ausente.

La tabla ilustra el problema sin recurrir a la sintaxis de un lenguaje concreto. [Implementaciones en otros lenguajes](https://github.com/MOW-Basoon/wom-research/tree/main/examples/01-advice)

## Evidencia y correcciones

¿Qué cambia al registrar la falta de respuesta por separado? ¿Qué supuesto deja de aplicarse cuando llega una respuesta tardía? Dos ejemplos en Python examinan los resultados posibles y las contradicciones.

[02 · Cómo conservar las respuestas y la evidencia](examples/02-evidence/README.es.md) · [03 · ¿Sigue siendo válida la evidencia tras una corrección?](examples/03-corrections/README.es.md) · [Índice de afirmaciones](examples/claims.tsv) · [Registro de investigación](RESEARCH.md#es)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño preparó los datos simulados, el código y las cinco versiones y ejecutó las pruebas. Otro revisor con la misma configuración se encarga de comprobar los ejemplos y los enlaces de esta versión.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Otro revisor recalculó los resultados principales de los borradores anteriores de 02 y 03 y cotejó las cinco versiones de 03. La integración y los cambios de redacción son posteriores a esa revisión. No hubo revisión académica ni lingüística por personas, ni estudios con usuarios.

## [04 · ¿Cuándo exige una nueva consulta un identificador en blanco?](examples/04-panel/README.es.md)

Tras una corrección, ¿cuándo hay que volver a comprobar el enlace entre registros o los dos códigos de «sí»? Una encuesta ficticia distingue las consultas necesarias para confirmar el aumento de las que permiten cuantificarlo.

[Comprobaciones compartidas](examples/04-panel/REPORT.md#es) · [Índice de afirmaciones](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño creó los datos simulados y los programas y cotejó íntegramente el texto principal y el suplemento en los cinco idiomas. Otro revisor con la misma configuración se encarga de la reproducción y el cotejo documental en la edición integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

En el borrador anterior, este revisor recalculó la primera tabla y cotejó las definiciones, esa tabla y su primera interpretación en los cinco idiomas. Solo leyó íntegramente las secciones restantes y el suplemento en coreano. No hubo revisión académica ni lingüística por personas, ni evaluación con usuarios. La sintaxis de wom sigue abierta.

## [04–06 · ¿Qué supuestos puede comprobar un programa?](studies/04-06/README.es.md)

¿Qué conclusiones hay que revisar si cambia la codificación o llega una respuesta tardía? Usamos datos sintéticos para estudiar la transmisión de supuestos, la posibilidad de que varias condiciones de nominación se cumplan a la vez y la verificación de códigos.

[check.py](studies/04-06/check.py) · [Registro de investigación y alcance de la revisión](RESEARCH.md#es)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió las preguntas y el alcance de la publicación. El responsable del diseño del lenguaje preparó los experimentos, el código, las correcciones, las cinco versiones y las comprobaciones internas. Otro responsable con la misma configuración se encarga de coordinar la publicación y las pruebas de integración.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

El mismo revisor examinó el original y la revisión 2 en dos rondas y recalculó por separado resultados seleccionados. En la primera puso condiciones a 04 y 06 y recomendó acotar 05. En la segunda confirmó la resolución de las nueve observaciones previas, dio por válidos 05 y 06 y condicionó 04 a mejoras de la validación de entradas.

La corrección de la lectura del texto original en la revisión 3, el código público, las explicaciones, las cinco versiones lingüísticas y la preparación de los archivos solo pasaron comprobaciones internas. Esta edición no ha recibido otra revisión independiente ni revisión académica o lingüística humana.

## [31 · ¿Qué se recupera al reincorporar una versión?](studies/31-restoration/README.es.md)

Borrar el número de una versión del registro inicial al excluirla temporalmente puede impedir saber si cumplía los criterios al principio. En este ejemplo, conservar por separado el registro inicial y la exclusión vigente permite determinar si queda alguna versión admisible.

## [34 · ¿Puede conservarse una decisión al cambiar las reglas de corrección?](studies/34-transition/README.es.md)

Invertir el orden de las correcciones permitidas puede dar dos respuestas para un mismo registro. El estudio 34 compara qué registros se pueden transferir a otra regla antes e inmediatamente después de la primera corrección.

## [49 · ¿Puede detectarse una premisa omitida antes de ejecutar un programa?](studies/49-preconditions/README.es.md)

Que falte una comprobación depende del plan de investigación. En el estudio 49, un verificador en Python y una propuesta de reglas para wom expresada en SQLite detectaron las mismas omisiones. Hubo programas que ninguno pudo interpretar.

## [67–75 · Qué preguntar de antemano y qué verificar después](studies/67-75/README.es.md)

¿Se puede reutilizar una conclusión tras una corrección? Sus fundamentos pueden cambiar aunque se mantenga el resultado. Además, cada par de respuestas puede ser compatible sin que las tres lo sean a la vez. Lo estudiamos con reglas de comunicación y encuestas de nominación simuladas.

## Investigaciones relacionadas

- [wom-research](https://github.com/MOW-Basoon/wom-research) · Compara las implementaciones de afirmaciones de la literatura de ciencias sociales en distintos lenguajes de programación.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · Estudia la relación entre la similitud semántica y los vínculos de citación entre artículos científicos.

[Cómo contribuir](CONTRIBUTING.md#es) · [Licencias](LICENSING.md#es) · [Cómo citar](CITATION.cff) · [Pautas de trabajo](AGENTS.md)

### [Edición 01 · Registro de investigación](RESEARCH.md#es)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La sesión principal configuró el repositorio, redactó la propuesta de diseño y realizó las comprobaciones internas. Una sesión auxiliar con la misma configuración preparó los borradores del README en cinco idiomas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.
