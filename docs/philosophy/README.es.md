# ¿En qué basa una IA sus decisiones y hasta dónde puede actuar en nuestro nombre?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Supongamos que hoy una IA resuelve un problema difícil de las ciencias sociales. La respuesta es correcta. Los investigadores tardan un siglo en comprobarlo. ¿Cuándo podrán verificar todas las respuestas que la IA produzca entretanto?

El siglo es una hipótesis. La dificultad se presenta incluso cuando la IA acierta. Si recurrimos a ella para explicar la conducta humana y la vida en sociedad, como ya hacemos para abordar problemas de ingeniería y ciencias naturales, sus explicaciones pueden influir en decisiones que afectan a las personas mucho antes de que alguien las compruebe. De ahí la imagen del arca en [el problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md).

## Un argumento que otros puedan revisar

[La declaración conjunta sobre la verificación de la hipótesis de Riemann en Lean](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) distingue dos comprobaciones. ¿Expresa el enunciado formal el problema que los matemáticos querían resolver? ¿Demuestra la prueba presentada precisamente ese enunciado? Si se omite la primera comprobación, una prueba válida podría dar respuesta a otra pregunta.

En las ciencias sociales, el vínculo entre los conceptos y los registros exige un cuidado parecido. En una comunidad de población constante se registran 40 sanciones en un período y 20 en otro de igual duración. Para simplificar, supongamos que a cada infracción le corresponde como máximo una sanción y que nadie recibe una sanción por error.

Si en el primer período hubo 100 infracciones, se sancionó el 40 %. En el segundo, las infracciones pudieron bajar a 50 sin que cambiara esa proporción. También pudo haber 100 infracciones, de las que solo el 20 % salieron a la luz y se sancionaron. Ambos escenarios dejan 20 sanciones en el registro. Caben otras explicaciones.

Si retiramos el supuesto de que se sancionó la misma proporción de infracciones, los recuentos siguen en pie. Lo que debemos revisar es la conclusión de que las infracciones se redujeron a la mitad. Queremos que una IA pueda expresar en wom qué observó, cómo midió cada concepto y en qué supuestos y cálculos basa su conclusión. Así, otra persona podrá cambiar un supuesto y buscar un contraejemplo en los mismos datos.

Reproducir ese argumento no demuestra que el modelo siguiera internamente los mismos pasos. La fidelidad de los datos a la realidad y el valor que atribuimos a los resultados requieren juicios propios.

## De «¡Izquierda, ar!» al ordenador humano de *El problema de los tres cuerpos*

Una sola orden hace girar a toda una formación. Los soldados han aprendido el movimiento. También saben cuándo obedecer y a quién. No giran cada vez que el instructor dice «¡Izquierda, ar!» para explicar qué significa la orden.

Imaginemos ahora que el movimiento de un soldado sirve de señal al siguiente. Si cada uno sabe a quién observar y cómo responder, la formación entera puede realizar un cálculo. Así funciona el ordenador humano de la novela de Liu Cixin.

Veamos el principio con una suma de un bit. Dos colores de bandera representan el 0 y el 1. Dos soldados levantan una bandera cada uno. Un tercero indica 1 solo si ambas entradas son 1. Los tres calculan la conjunción lógica (AND). Un cuarto soldado indica 1 solo si las entradas difieren. Calcula la disyunción exclusiva (XOR). Al sumar 1 y 1, el acarreo es 1 y la cifra de las unidades es 0. En binario, 10 equivale a dos.

Si conectamos la salida de un grupo a la entrada del siguiente y guardamos los valores intermedios, podemos repetir el cálculo. Por ejemplo, a partir de las posiciones y velocidades de tres cuerpos podemos estimar sus posiciones y velocidades un instante después y usar esas estimaciones como nuevas entradas.

Cuando una IA trabaja con otros programas, la salida de uno también se convierte en la entrada de otro. Un programa puede ejecutar una petición en el formato acordado y devolver el resultado. A partir de ese resultado, la IA puede formular su siguiente petición.

Que todos los soldados hayan seguido las reglas al pie de la letra no nos dice quién tenía autoridad para dar la orden. Tampoco el formato de una petición de la IA nos dice si el usuario le encomendó esa tarea.

## Del juicio a la acción

Si solo encargamos a la IA analizar las sanciones, ¿le da un cálculo correcto autoridad para cambiar los criterios de sanción? A la inversa, si la autorizamos a cambiarlos, ¿bastan los registros para demostrar la eficacia de la medida?

Queremos distinguir en wom el fundamento de una decisión, la acción que se solicita y el alcance de la autorización concedida por una persona. Para impedir una acción no autorizada, el programa que la ejecuta debe comprobar por su cuenta si existe esa autorización y si sigue vigente. La distinción importa tanto si alguien hace un uso indebido de la IA a propósito como si nadie pretendía provocar el resultado.

Estos dos objetivos orientan la evaluación del diseño de wom. El lenguaje aún no dispone de un entorno de ejecución.

---

[Propuesta de diseño](../design.md#es) · [Intentos de eludir las instrucciones del sistema de los proveedores de modelos de lenguaje](../../cases/README.es.md) · [Registro de investigación](../../RESEARCH.md#es-delegation)
