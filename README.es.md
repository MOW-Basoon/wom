<a id="wom"></a>
<h1 align="center">
  <a href="#logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wom-horizontal-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/wom-horizontal.svg">
      <img src="assets/brand/wom-horizontal.svg" alt="wom" width="255">
    </picture>
  </a>
</h1>

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Si retiramos uno de los supuestos iniciales, ¿qué conclusiones tendríamos que revisar?**

Estamos diseñando wom, un lenguaje de programación para la investigación en ciencias sociales **concebido desde el principio para que lo use la IA**. Queremos que ambas partes puedan expresarse en el mismo lenguaje. Quien investiga indica qué pregunta le encarga a la IA y qué le autoriza a hacer. La IA expone qué datos utilizó, qué midió y cómo, y en qué supuestos y cálculos basó su conclusión, de modo que una persona pueda comprobarlo. La sintaxis sigue abierta y aún no existe un entorno de ejecución.

En las ciencias sociales, los investigadores escriben desde hace años código en Python o R para analizar datos y utilizan programas estadísticos como Stata, SPSS y SAS. Con el paquete de R [DeclareDesign](https://declaredesign.org/r/declaredesign/) pueden expresar en código el diseño de un estudio y evaluarlo mediante simulaciones. Para modelar cómo se influyen mutuamente varios agentes que siguen sus propias reglas, pueden usar lenguajes como [SDML](https://cfpm.org/sdml/).

Cuando la IA participa en estas investigaciones, también importa quién tomó cada decisión. Si se registran los datos y supuestos que aportó el equipo y las acciones que autorizó, se puede comprobar qué decisiones tomó la IA, en qué se basó y qué hizo en la práctica. Por eso diseñamos wom pensando desde el principio en su uso por la IA.

Estudiamos a la vez qué necesitan expresar quienes investigan en ciencias sociales y qué formas de expresión puede aprender, combinar y corregir la IA con precisión y eficiencia. Incluso en un mismo análisis, la forma de escribirlo puede influir en los errores que comete la IA y en el coste computacional de corregirlos. [Diseño de un lenguaje que tenga en cuenta el aprendizaje y la inferencia de la IA](docs/design.md#es-expression)

[Índice completo](INDEX.es.md) · [documents.tsv](documents.tsv)

<a id="programa-de-investigación-metasociology--24"></a>

## Segunda línea de investigación de Metasociology

En la primera línea de investigación, wom-research, implementamos el mismo análisis en varios lenguajes y buscamos contraejemplos en los que cambiar un supuesto altere la conclusión. Al comparar las implementaciones y los contraejemplos, concretamos qué información debe registrar wom y en qué formato.

Quien deduce de la caída del número de sanciones que se cometieron menos faltas quizá suponga que la probabilidad de reconocer una falta sigue siendo la misma. Conviene distinguir esa probabilidad de la de recibir una sanción por la falta. Una persona puede reconocerla sin recibir una sanción. Aunque la niegue, otras pruebas pueden sacarla a la luz.

Si una IA presenta el análisis anterior, ¿fue el equipo de investigación o la IA quien supuso que la probabilidad de reconocer una falta no había cambiado? Queremos que la IA y el equipo de investigación sigan las mismas reglas para vincular observaciones, supuestos y conclusiones. Así, las personas podrán ver quién introdujo cada supuesto y el programa podrá señalar qué conclusiones hay que revisar si se retira ese supuesto.

Si retiramos ese supuesto, ¿qué artículos debemos releer entre los que citan la conclusión de que se cometieron menos faltas? Esta pregunta nos lleva a la tercera línea, Black Box et al.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.es.md) · [El problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md) · [Temas de wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.es.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.es.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.es.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.es.md)

[Registro de edición y revisión](RESEARCH.md#es-ai) · OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) · Alcance y terminología, edición y comprobación propia, revisión por separado, coordinación y verificación de la publicación

## Fundamentos de la decisión y alcance de la autorización

Supongamos que una IA recibe el encargo de analizar registros de sanciones y propone cambiar los criterios para sancionar. Las personas deben poder examinar los fundamentos de la propuesta. Antes de aplicar el cambio, el programa que la recibe debe comprobar si una persona autorizó ese cambio. Debe quedar constancia por separado de lo que la IA propuso y de si los criterios cambiaron en la práctica.

- [Filosofía de diseño](docs/philosophy/README.es.md)
- **Colección de casos** · [Intentos de eludir las instrucciones de sistema de los proveedores de LLM](cases/README.es.md)
  - [Ética de la investigación con casos aportados por terceros](cases/README.es.md#ethics)
  - [Caso 01 · Un intento de jailbreak en varios turnos al solicitar la justificación de una falta](cases/01/README.es.md) · [Leer la conversación](https://metasociology.github.io/wom/cases/01/es.html)

## Estudios

- [Propuesta de diseño](docs/design.md#es)
- [¿Sigue siendo válida la evidencia tras una corrección?](examples/03-corrections/README.es.md)
- [67–75 · Qué preguntar de antemano y qué verificar después](studies/67-75/README.es.md)
- [¿Mantiene el modelo su ventaja sin el supuesto de redondeo?](studies/rounding/README.es.md)

<details>
<summary>Ejemplo introductorio</summary>

En una encuesta simulada, dos personas nominan a B. C también podría nominar a B, pero su casilla está en blanco. ¿Cuántas nominaciones recibió B?

Ejecuta el ejemplo desde la raíz del repositorio con Python 3.12.

```sh
python -B examples/02-evidence/check.py
```

En el primer ejemplo en Python, si C no respondió, B pudo recibir dos o tres nominaciones. Si C indicó expresamente que no nominaba a nadie, B recibió dos.

[Cómo conservar las respuestas y la evidencia](examples/02-evidence/README.es.md) · [claims.tsv](examples/claims.tsv)

</details>

<a id="logo"></a>

## El nombre y el logotipo

<img align="right" src="assets/brand/wom-symbol.svg" width="88" height="88" alt="Un retriever que guiña un ojo">

El nombre wom proviene de [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md#name-and-scope).

Elegí un retriever como símbolo de wom porque me encantan estos perros. Me gustaría que una persona y la IA llegaran a quererse y a ser tan indispensables la una para la otra como lo son una persona y su perro.

La sonrisa del retriever dibuja una `w`, la nariz redonda una `o` y la oreja caída una `m`. El guiño, trazado con los signos `>` y `-`, recuerda al indicador de comandos de una terminal.

[Símbolo](assets/brand/wom-symbol.svg) · [Versión horizontal](assets/brand/wom-horizontal.svg) · [Logotipo tipográfico](assets/brand/wom-wordmark.svg) · [Créditos del diseño](RESEARCH.md#es-logo)

## Créditos y contribuciones

[Registro de investigación y contribuciones de la IA](RESEARCH.md#es) · [Cómo citar](CITATION.cff) · [Cómo contribuir](CONTRIBUTING.md#es) · [Licencias](LICENSING.md#es) · [Instrucciones para agentes](AGENTS.md)

<details>
<summary>Ejemplos y comprobaciones</summary>

- [04 · ¿Cuándo exige una nueva consulta un identificador en blanco?](examples/04-panel/README.es.md) · [claims.tsv](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)
- [04–06 · ¿Qué supuestos puede comprobar un programa?](studies/04-06/README.es.md) · [check.py](studies/04-06/check.py)
- [31 · ¿Qué se recupera al reincorporar una versión?](studies/31-restoration/README.es.md) · [claims.json](studies/31-restoration/claims.json) · [check.py](studies/31-restoration/check.py)
- [34 · ¿Puede conservarse una decisión al cambiar las reglas de corrección?](studies/34-transition/README.es.md) · [claims.json](studies/34-transition/claims.json) · [check.py](studies/34-transition/check.py)
- [49 · ¿Puede detectarse una premisa omitida antes de ejecutar un programa?](studies/49-preconditions/README.es.md) · [claims.json](studies/49-preconditions/claims.json) · [check.py](studies/49-preconditions/check.py)

[Informe](examples/04-panel/REPORT.md#es) · [Comparar implementaciones de la misma encuesta](https://github.com/Metasociology/wom-research/blob/main/examples/01-advice/README.es.md) · [CI](docs/ci.md#es)

</details>

<details>
<summary>Contribuciones de la IA a los estudios previos</summary>

[Contribuciones de la IA a los estudios previos](RESEARCH.md#es) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

[Portada e índice originales](RESEARCH.md#es) · OpenAI Codex `gpt-6.3-astra` (`high`) · Sin revisión independiente

Por decisión de la persona responsable de la investigación, se transfirió el repositorio a Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) realizó la transferencia, actualizó los enlaces y los datos de citación, editó las cinco versiones y efectuó comprobaciones propias. Una sesión de apoyo con la misma configuración examinó los enlaces antes del traslado. Los resultados de investigación no han cambiado.

</details>
