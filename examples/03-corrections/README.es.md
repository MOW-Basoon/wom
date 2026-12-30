# ¿Sigue siendo válida la evidencia tras una corrección?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Una encuesta ficticia de nominaciones permite examinar cuándo deja de aplicarse un supuesto al llegar una respuesta tardía y qué evidencia sigue respaldando la conclusión previa.

Cada participante (A, B, C y D) puede nominar como máximo a otra persona. Se usa la biblioteca estándar de Python 3.12. El comando se ejecuta desde la raíz del repositorio.

```sh
python -B examples/03-corrections/check.py
```

```text
two = yes open no conflict
C = -:2 A:2 B:3 D:2
tie = BAAB A=2 B=2
total = 0:no 1:no 2:open
```

1. A y D nominan a B. B no nomina a nadie. C aún no ha respondido. ¿Recibió B exactamente dos nominaciones? Si se supone que C no nominó a nadie solo mientras falta la respuesta, la afirmación queda confirmada (yes). Al retirar el supuesto, queda pendiente (open). Si C responde que nominó a B, el supuesto temporal deja de aplicarse y la afirmación queda refutada (no). Si un registro independiente sigue indicando que C no nominó a nadie, hay una contradicción (conflict).

2. Se comparan cuatro posibles respuestas de C. Si C no nomina a nadie (-), o si nomina a A o a D, B recibe dos nominaciones. Si C nomina a B, B recibe tres. Hace falta la respuesta de C para determinar el número exacto, pero B ya ocupa el primer puesto en solitario.

3. En otro caso, BAAB indica a quién nominaron A, B, C y D, en ese orden. A y B reciben dos nominaciones cada uno. «Exactamente dos» y «exactamente dos y el primer puesto en solitario» son preguntas distintas.

4. Ahora solo se conoce el total de nominaciones. Si se corrige de 0 a 1, se sigue descartando que B recibiera dos, aunque cambia el total que fundamenta esa conclusión. Con un total de 2, es posible que B recibiera ambas o que no fuera así.

El alcance del supuesto se indica al inicio. Este ejemplo no permite inferirlo solo a partir de los datos ni demuestra que se necesite un lenguaje de programación independiente. La sintaxis de wom sigue abierta.

[Código](check.py) · [Diseño](../../docs/design.md#es) · [Registro de investigación](../../RESEARCH.md#es) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#es)

Los datos y el código se crearon para estos ejemplos. Al citarlos, indica el número del ejemplo y el commit utilizado. [wom contributors (2026)](../../CITATION.cff) · [Índice de afirmaciones](../claims.tsv)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño preparó los datos simulados, el código y las cinco versiones y ejecutó las pruebas. Otro revisor con la misma configuración se encarga de comprobar los ejemplos y los enlaces de esta versión.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Otro revisor recalculó los resultados principales de los borradores anteriores de 02 y 03 y cotejó las cinco versiones de 03. La integración y los cambios de redacción son posteriores a esa revisión. No hubo revisión académica ni lingüística por personas, ni estudios con usuarios.
