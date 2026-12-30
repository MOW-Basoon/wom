# 34 · ¿Puede conservarse una decisión al cambiar las reglas de corrección?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Invertir el orden de las correcciones permitidas puede dar dos respuestas para un mismo registro. El estudio 34 compara qué registros se pueden transferir a otra regla antes e inmediatamente después de la primera corrección.

## Datos simulados y decisión

Para una versión ficticia de un artículo se registra, en este orden, si tiene un resumen ordinario (R), si coincide con la frase buscada (P) y si se hizo pública a más tardar en el momento de recepción del artículo (T). Se incluye la publicación simultánea. Falso se representa con 0 y verdadero con 1. Solo se acepta 111. Hay 8 estados. En la primera corrección se puede asignar cualquier valor a cualquier campo, incluso el valor actual. El primer campo restringe la segunda corrección. Si se codifican los permisos desde el bit menos significativo en el orden RR, RP, RT, PR, PP, PT, TR, TP, TT, hay 512 tablas. Por ejemplo, PT permite corregir T después de P.

## 34.1 · Antes de la primera corrección

Los estados con la misma decisión actual y las mismas decisiones posteriores permitidas por la tabla anterior reciben el mismo código. La transferencia es posible si cada código anterior determina un único código nuevo. Se cuenta un par de campos distintos si se permite al menos un orden. Por ejemplo, basta con que se admita RP o PR para contar el par R y P. Se pueden transferir todos los registros iniciales si y solo si la nueva tabla no añade ningún par de este tipo. La dirección sigue contando al autorizar cada corrección.

De 261632 pares ordenados de tablas distintas, 140096 cumplen esta condición. De estos, 120925 pueden perder la garantía para algún primer campo y valor. En 19171 pares se mantiene tras cualquier primera corrección. Python comprobó por separado que 31232 pares tienen idénticos códigos numéricos iniciales con esta numeración.

## 34.2 · Justo después de la primera corrección

Se conservan únicamente el primer campo y su valor asignado, la decisión actual y todas las respuestas posteriores permitidas por la tabla anterior. Se descartan el estado y el código iniciales. Si el primer valor es 0, corregir otro campo mantiene el rechazo. Solo se pierde la garantía si se habilita por primera vez el mismo campo. Si el primer valor es 1, el resultado de volver a corregir ese campo ya está determinado. Solo se pierde la garantía si se habilita un campo distinto antes prohibido. Ambos valores quedan cubiertos si y solo si la nueva fila no añade acciones tras ese primer campo.

Hay 3 primeros campos posibles × 8 filas anteriores × 8 filas nuevas, en total 192 filas. No se garantiza ningún valor en 21 filas, solo el 1 en 27, solo el 0 en 63 y ambos en 81. Los bits de cada fila se leen desde el menos significativo en orden R, P, T.

## 34.3 · Contraejemplo al invertir el orden

La tabla anterior 32 solo admite PT y la nueva 128 solo admite TP. Es posible transferir el registro antes de la primera corrección. T1 asigna verdadero a T. Como la tabla anterior no permite más acciones, en ambos registros solo queda el rechazo. Al aplicar P1 con la nueva tabla los resultados difieren.

| RPT inicial | Tras T1 | Registro anterior | Tras P1 | Decisión |
|---|---|---|---|---|
| 000 | 001 | 0 | 011 | 0 |
| 100 | 101 | 0 | 111 | 1 |

## Límites

Se suponen correctas la versión, las tablas y la información sobre el campo corregido y su valor. Algunos registros pueden transferirse aunque falle la garantía general. No se evaluaron la recuperación de decisiones pasadas, la autorización real, los historiales más largos ni la utilidad para los usuarios. Las herramientas existentes permiten calcular este modelo. La necesidad de un lenguaje independiente sigue sin demostrarse.

## Reproducción

Ejecutar desde la raíz del repositorio con Python 3.12. Python aplica las correcciones a los estados y SQLite construye por separado los estados posibles tras la corrección. Se cotejan las filas y los totales de transiciones. Antes de mostrar el resultado, check.py compara toda la salida calculada con results.json. Se admiten los finales de línea LF y CRLF. Ante cualquier otra diferencia, el programa termina con el código 1 sin mostrar el resultado. Las rutas de claims.json señalan los resultados de cada sección.

```sh
python -X utf8 -B studies/34-transition/check.py
```

[machine.py](machine.py) · [transfer.py](transfer.py) · [check.py](check.py) · [step.sql](step.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Cambios en las reglas de corrección y transferencia de registros. Estudio 34, revisión 1. Datos simulados y código propios. Citar la revisión de Git utilizada.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño creó los datos, implementó el experimento, tradujo los textos y efectuó las comprobaciones internas. Otro revisor con la misma configuración cotejó la revisión del estudio. El conjunto de archivos para publicación y las traducciones completas se verifican por separado. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor señaló la importancia del momento de la primera corrección y volvió a calcular los recuentos de transiciones y las condiciones por valor asignado. El código para publicación y las traducciones completas se prepararon después. Esta revisión no autorizó la publicación.

[Inicio](../../README.es.md) · [RESEARCH](../../RESEARCH.md#es) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#es)
