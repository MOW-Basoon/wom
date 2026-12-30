# 31 · ¿Qué se recupera al reincorporar una versión?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Borrar el número de una versión del registro inicial al excluirla temporalmente puede impedir saber si cumplía los criterios al principio. En este ejemplo, conservar por separado el registro inicial y la exclusión vigente permite determinar si queda alguna versión admisible.

Un artículo ficticio tiene entre 1 y 4 versiones. Una versión debe tener un resumen ordinario, contener la frase buscada y haberse hecho pública a más tardar en el momento de recepción del artículo. Se incluye la coincidencia temporal. Cada versión admite 8 combinaciones de las tres condiciones. En cada uno de los 4680 catálogos se registran como máximo los dos primeros números admisibles en orden ascendente. Los identificadores son fijos y los avisos son fiables y llegan en orden.

Compárese un catálogo en el que ninguna de las dos versiones cumple los criterios con otro en el que solo los cumple la primera. Si se borra el número registrado al excluir la primera versión, ambos registros quedan vacíos. Al reincorporarla, el primer catálogo carece de versiones admisibles y el segundo tiene una. Levantar la exclusión no acredita que se cumplieran los criterios iniciales.

| Etapa | Sobrescritura · grupos ambiguos | Sobrescritura · historiales en ellos | Conservación · grupos ambiguos | Conservación · historiales en ellos |
|---|---:|---:|---:|---:|
| 31.1 · Excluir una versión | 0/45 | 0/18056 | 0/75 | 0/18056 |
| 31.2 · Reincorporarla | 10/45 | 12272/18056 | 0/75 | 0/18056 |
| 31.3 · Excluir otra versión | 20/62 | 40508/52352 | 0/182 | 0/52352 |

El numerador cuenta grupos en los que el mismo registro recibido es compatible tanto con la presencia como con la ausencia de versiones admisibles, o los historiales de esos grupos. El denominador cuenta todos los grupos o historiales para esa etapa y ese método. La etapa final incluye la elección de otra versión que se excluirá. Las fracciones no estiman tasas reales de error.

Solo se permite una exclusión a la vez, de modo que no se pueden perder ambos números iniciales. Si solo se anotó uno, era el único admisible. Con el registro conservado se puede determinar si queda alguna versión admisible e identificar una de ellas. No se verificaron el número exacto restante, las exclusiones simultáneas, los avisos fuera de orden ni el almacenamiento mínimo con reincorporación. Las herramientas existentes resuelven el ejemplo. La necesidad de un lenguaje independiente sigue abierta.

Ejecutar con Python 3.12 desde la raíz del repositorio. Python enumera los catálogos y SQLite los genera por separado y los agrupa. Antes de mostrar el resultado, check.py compara toda la salida calculada con results.json. Se admiten los finales de línea LF y CRLF. Ante cualquier otra diferencia, el programa termina con el código 1 sin mostrar el resultado. Cada etapa de claims.json remite a dos filas en el orden de sobrescritura y conservación.

```sh
python -X utf8 -B studies/31-restoration/check.py
```

[check.py](check.py) · [restore.sql](restore.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Exclusión y reincorporación de versiones. Estudio 31, revisión 2. Datos sintéticos y código originales de este repositorio. Al citar, indicar el commit utilizado.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño preparó los datos sintéticos, la implementación, las traducciones y las comprobaciones propias. Otro revisor con la misma configuración verificó la revisión del estudio. La integración para publicación y las traducciones completas tienen un alcance de revisión separado. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor señaló el supuesto sobre la reincorporación en una versión anterior y recalculó las seis filas de la revisión. La integración y las traducciones completas son posteriores. La revisión no constituye una autorización para publicar.

[Inicio](../../README.es.md) · [RESEARCH](../../RESEARCH.md#es) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#es)
