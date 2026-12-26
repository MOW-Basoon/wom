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

## Investigaciones relacionadas

- [wom-research](https://github.com/MOW-Basoon/wom-research) · Compara las implementaciones de afirmaciones de la literatura de ciencias sociales en distintos lenguajes de programación.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · Estudia la relación entre la similitud semántica y los vínculos de citación entre artículos científicos.

[Cómo contribuir](CONTRIBUTING.md#es) · [Licencias](LICENSING.md#es) · [Cómo citar](CITATION.cff) · [Pautas de trabajo](AGENTS.md)

### [Edición 01 · Registro de investigación](RESEARCH.md#es)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La sesión principal configuró el repositorio, redactó la propuesta de diseño y realizó las comprobaciones internas. Una sesión auxiliar con la misma configuración preparó los borradores del README en cinco idiomas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.
