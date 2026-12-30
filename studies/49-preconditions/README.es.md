# 49 · ¿Puede detectarse una premisa omitida antes de ejecutar un programa?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Que falte una comprobación depende del plan de investigación. En el estudio 49, un verificador en Python y una propuesta de reglas para wom expresada en SQLite detectaron las mismas omisiones. Hubo programas que ninguno pudo interpretar.

## Condiciones de comparación

Antes de analizar una versión simulada se deben comprobar los datos compartidos (`origin=shared`), la edición (`edition=v1`), la regla de análisis (`policy=A` o `B`, según el plan) y el indicador de aprobación (`approval=yes`). En cada ruta que devuelve un resultado, los campos y valores comprobados deben coincidir exactamente con el plan, al igual que la regla invocada. Se permiten comprobaciones idénticas repetidas. El indicador no acredita la aprobación real.

## 49.1 · Una línea omitida

Este es el ejemplo `A-drop_approval`. `need` coteja un campo con un valor e `issue` solicita el cálculo con la regla indicada. El código compila, pero omite la comprobación de aprobación. Ambos verificadores lo rechazan. Con otro plan exploratorio que prescinde del indicador, ambos admiten el mismo código. Esa decisión no concede permiso real de ejecución.

```python
def report(row):
    need(row, 'origin', 'shared')
    need(row, 'edition', 'v1')
    need(row, 'policy', 'A')
    return issue(row, 'A')
```

## 49.2 · Qué se pudo interpretar

Los 44 programas iniciales comprenden 32 defectuosos y 12 válidos. Los dos planes incluyen cambios de orden, repeticiones, bifurcaciones, comprobaciones omitidas, valores alterados, retornos prematuros y llamadas a una regla incorrecta, entre otros casos. `compile` es la compilación ordinaria de Python, que no comprueba el plan. Un analizador común extrae del mismo árbol sintáctico de Python las rutas para la condición falsa y verdadera. Python compara conjuntos y SQLite comprueba las diferencias en ambos sentidos. Como los verificadores coinciden, se presenta una sola fila para cada una de las tres etapas siguientes.

`basic` reconoce llamadas individuales. `expanded` añade las agrupadas. `unrolled` también admite un bucle sencillo sobre una secuencia constante. Los casos no admitidos por el analizador quedan sin ejecutar y no se cuentan como defectos detectados.

| Etapa | Defectuosos rechazados | Defectuosos admitidos | Defectuosos fuera de alcance | Válidos admitidos | Válidos rechazados | Válidos fuera de alcance |
|---|---:|---:|---:|---:|---:|---:|
| compile | 0 | 32 | 0 | 12 | 0 | 0 |
| basic | 30 | 0 | 2 | 8 | 0 | 4 |
| expanded | 30 | 0 | 2 | 10 | 0 | 2 |
| unrolled | 32 | 0 | 0 | 12 | 0 | 0 |

## 49.3 · Contraejemplos adicionales

Tras ampliar el analizador a la vista de los casos iniciales, se añadieron 4 programas con `break`. En los 2 válidos nunca se cumple la condición de parada. En los 2 defectuosos el bucle termina justo antes de comprobar la aprobación. Ambos verificadores clasificaron los cuatro programas como fuera de alcance.

## Límites

Solo se compararon comprobaciones previas a la ejecución en programas simulados de elaboración propia. Conviene distinguir el efecto de añadir una comprobación a la compilación de Python del efecto de la notación. Ambos verificadores pueden omitir una ruta que el analizador común no detecta. Este ejemplo no evalúa código Python arbitrario, resultados en ejecución, conducta de los usuarios ni la necesidad de un lenguaje independiente. No se implementó un lenguaje independiente. Las respuestas ciertas se refieren a lo que se cumple en todas las formas posibles de completar datos incompletos. Aquí se comprueban requisitos en rutas predefinidas. No se presupone una garantía general para SQL a partir del artículo citado ni se aplica un teorema de minimización de estados.

## Reproducción

Ejecutar desde la raíz del repositorio con Python 3.12. El código generado se compila y analiza sin ejecutar las funciones de ejemplo. Antes de mostrar el resultado, check.py compara toda la salida calculada con results.json. Se admiten los finales de línea LF y CRLF. Ante cualquier otra diferencia, el programa termina con el código 1 sin mostrar el resultado. `cases` contiene los ejemplos iniciales y `transfer` los adicionales. Las decisiones se presentan en el orden Python, SQLite. En `aggregate`, `native` indica la compilación y los recuentos siguen el orden admitir, rechazar, fuera de alcance. Las rutas de claims.json localizan los resultados por sección.

```sh
python -X utf8 -B studies/49-preconditions/check.py
```

[check.py](check.py) · [rules.sql](rules.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Verificación de premisas de investigación antes de la ejecución. Estudio 49, revisión 1. Materiales simulados y código propios. Citar el commit utilizado. Se incluye una referencia sobre respuestas ciertas.

Leonid Libkin (2015). [SQL’s Three-Valued Logic and Certain Answers](https://doi.org/10.4230/LIPIcs.ICDT.2015.94). ICDT, LIPIcs 31, 94–109, p. 95 (3).

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño creó los ejemplos, implementó las comprobaciones, tradujo los textos y realizó la verificación interna. Otro revisor con la misma configuración cotejó los programas y las decisiones del estudio. El ejemplo para publicación y las traducciones completas se verifican por separado. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor leyó los programas del estudio y cotejó las decisiones con un analizador propio. La versión para publicación y las traducciones completas se prepararon después. Esta revisión no autorizó la publicación.

[Inicio](../../README.es.md) · [RESEARCH](../../RESEARCH.md#es) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#es)
