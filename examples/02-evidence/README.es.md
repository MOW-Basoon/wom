# Cómo conservar las respuestas y la evidencia

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Tres encuestas ficticias muestran qué información necesita otra persona para reproducir el análisis. Son ejemplos de diseño en revisión. Ejecuta el siguiente comando desde la raíz del repositorio con Python 3.12 y su biblioteca estándar.

```sh
python -B examples/02-evidence/check.py
```

```text
1  no_reply={2,3}  explicit_none={2}
2  total=54  B_alone=3  BC_mutual=1  both=0
3  increased=yes  change_pp={+20,+40}  exact_needs=B
```

1. Dos personas ya han nombrado a B. En este CSV, tanto la falta de respuesta de C como la declaración explícita de que no nombró a nadie dejan la misma celda en blanco. Un indicador de respuesta permite distinguir los casos. B puede recibir 2 o 3 nominaciones en el primero y exactamente 2 en el segundo.

2. Cada una de cuatro personas puede nombrar como máximo a otra. Solo se sabe que hay dos nominaciones en total. De las 54 configuraciones posibles, B ocupa el primer lugar sin empate en 3, y B y C se nombran mutuamente en 1. Las dos condiciones se cumplen a la vez en 0 casos. La nominación recíproca produce un empate.

3. Antes, una de las cinco personas respondió «sí». Las respuestas posteriores son (0, 1) en el formulario A y (0, 0, 1) en el B. La proporción aumentó tanto si el «sí» se codificó como 0 como si se codificó como 1 en cada formulario. El cambio es de +20 o +40 puntos porcentuales. Basta comprobar la codificación de B para precisar el valor.

Cada línea corresponde a una encuesta distinta. En la tercera, A y B son formularios. El número de casos posibles no indica su probabilidad. Los ejemplos no demuestran que haga falta un lenguaje independiente ni que se ahorre tiempo en la práctica.

[Código](check.py) · [Propuesta de diseño](../../docs/design.md#es) · [Registro de investigación](../../RESEARCH.md#es) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#es)

Los datos y el código se crearon para estos ejemplos. Al citarlos, indica el número del ejemplo y el commit utilizado. [wom contributors (2026)](../../CITATION.cff) · [Índice de afirmaciones](../claims.tsv)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño preparó los datos simulados, el código y las cinco versiones y ejecutó las pruebas. Otro revisor con la misma configuración se encarga de comprobar los ejemplos y los enlaces de esta versión.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Otro revisor recalculó los resultados principales de los borradores anteriores de 02 y 03 y cotejó las cinco versiones de 03. La integración y los cambios de redacción son posteriores a esa revisión. No hubo revisión académica ni lingüística por personas, ni estudios con usuarios.
