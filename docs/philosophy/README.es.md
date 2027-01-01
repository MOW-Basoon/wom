# ¿En qué basa una IA sus decisiones y hasta dónde puede actuar en nuestro nombre?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Supongamos que hoy una IA resuelve un problema difícil de las ciencias sociales. La respuesta es correcta. Los investigadores tardan un siglo en comprobarlo. ¿Cuándo podrán verificar todas las respuestas que la IA produzca entretanto?

El siglo es una hipótesis. La dificultad se presenta incluso cuando la IA acierta. Si recurrimos a ella para explicar la conducta humana y la vida en sociedad, como ya hacemos para abordar problemas de ingeniería y ciencias naturales, sus explicaciones pueden influir en decisiones que afectan a las personas mucho antes de que alguien las compruebe. De ahí la imagen del arca en [el problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md).

## Un argumento que otros puedan revisar

[La declaración conjunta sobre la verificación de la hipótesis de Riemann en Lean](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) distingue dos comprobaciones. ¿Expresa el enunciado formal el problema que los matemáticos querían resolver? ¿Demuestra la prueba presentada precisamente ese enunciado? Si se omite la primera comprobación, una prueba válida podría dar respuesta a otra pregunta.

En las ciencias sociales, el vínculo entre los conceptos y los registros exige un cuidado parecido. En una comunidad de población constante se registran 40 sanciones en un período y 20 en otro de igual duración. Para simplificar, supongamos que a cada infracción le corresponde como máximo una sanción y que nadie recibe una sanción por error.

Si en el primer período hubo 100 infracciones, se sancionó el 40 %. En el segundo, las infracciones pudieron bajar a 50 sin que cambiara esa proporción. También pudo haber 100 infracciones, de las que solo el 20 % salieron a la luz y se sancionaron. Ambos escenarios dejan 20 sanciones en el registro. Caben otras explicaciones.

Si retiramos el supuesto de que se sancionó la misma proporción de infracciones, los recuentos siguen en pie. Lo que debemos revisar es la conclusión de que las infracciones se redujeron a la mitad. Queremos que una IA pueda expresar en wom qué observó, cómo midió cada concepto y en qué supuestos y cálculos basa su conclusión. Así, otra persona podrá cambiar un supuesto y buscar un contraejemplo en los mismos datos.

<a id="verification-time"></a>

Supongamos que una IA analiza los registros de sanciones de muchas regiones. Para saber en cuáles dio por hecho que la proporción de infracciones sancionadas se mantuvo constante, quizá haya que leer los análisis uno por uno. Si desde el principio se vincula cada conclusión con los supuestos en que se apoya, el ordenador podrá señalar qué conclusiones hay que revisar al retirar uno de ellos.

El ordenador se encargaría de repetir los cálculos y localizar las conclusiones afectadas. Las personas podrían examinar los datos de cada región y evaluar si en verdad se mantuvo la proporción de infracciones sancionadas. Así queremos reducir el tiempo que lleva verificar las explicaciones de la IA.

Reproducir ese argumento no demuestra que el modelo siguiera internamente los mismos pasos. La fidelidad de los datos a la realidad y el valor que atribuimos a los resultados requieren juicios propios.

## De «¡Izquierda, ar!» al ordenador humano de *El problema de los tres cuerpos*

Una sola orden hace girar a toda una formación. Los soldados han aprendido el movimiento. También saben cuándo obedecer y a quién. No giran cada vez que el instructor dice «¡Izquierda, ar!» para explicar qué significa la orden.

Imaginemos ahora que el movimiento de un soldado sirve de señal al siguiente. Si cada uno sabe a quién observar y cómo responder, la formación entera puede realizar un cálculo. Así funciona el ordenador humano de la novela de Liu Cixin.

Veamos el principio con una suma de un bit. Dos colores de bandera representan el 0 y el 1. Dos soldados levantan una bandera cada uno. Un tercero indica 1 solo si ambas entradas son 1. Los tres calculan la conjunción lógica (AND). Un cuarto soldado indica 1 solo si las entradas difieren. Calcula la disyunción exclusiva (XOR). Al sumar 1 y 1, el acarreo es 1 y la cifra de las unidades es 0. En binario, 10 equivale a dos.

Si conectamos la salida de un grupo a la entrada del siguiente y guardamos los valores intermedios, podemos repetir el cálculo. Por ejemplo, a partir de las posiciones y velocidades de tres cuerpos podemos estimar sus posiciones y velocidades un instante después y usar esas estimaciones como nuevas entradas.

Cuando una IA trabaja con otros programas, la salida de uno también se convierte en la entrada de otro. Un programa puede ejecutar una petición en el formato acordado y devolver el resultado. A partir de ese resultado, la IA puede formular su siguiente petición.

<a id="wom-command"></a>

## wom como voz de mando

Cada soldado, aun de uniforme y en formación, piensa y juzga por sí mismo. Sin embargo, al oír «¡Izquierda, ar!», todos giran a la vez.

Creo que pronto reconoceremos a la IA como un actor social por derecho propio. Cuanta más autonomía tenga para decidir y actuar, más necesitaremos medios para controlar sus acciones. **Quiero que wom cumpla para la IA la función de una voz de mando.**

Para ello, me propongo estructurar tanto la entrada como la salida de la IA. En la entrada se indica quién encargó la tarea, en qué consiste y hasta dónde llega la autorización. En la salida se indica qué decidió la IA, en qué se basó y qué se propone hacer a partir de esa decisión.

Volvamos al ejemplo anterior. Supongamos que solo encargamos a la IA analizar los registros de sanciones. A partir del análisis, la IA podría recomendar que se cambiaran los criterios para imponer sanciones. ¿Qué ocurriría si el siguiente programa interpretara esa recomendación como una voz de mando para cambiar los criterios?

El programa encargado de ejecutar el cambio debe cotejar la petición de la IA con lo que la persona autorizó. Si la autorización se limita al análisis, el programa debe dejar los criterios intactos. Lo mismo ocurre si la persona había autorizado el cambio y después revocó el permiso. Tanto si alguien engañó a la IA a propósito como si hubo un malentendido involuntario, el formato de la petición no basta para autorizar su ejecución.

Un análisis correcto no confiere a la IA autoridad para cambiar los criterios. A la inversa, la autorización para cambiarlos tampoco demuestra que el análisis sea correcto.

Decidí crear wom para que podamos verificar las conclusiones de la IA y decidir hasta dónde puede llegar la IA al actuar en función de ellas. Estos dos objetivos orientan el diseño del lenguaje. Aún no hay un entorno de ejecución.

---

[Propuesta de diseño](../design.md#es) · [Intentos de eludir las instrucciones del sistema de los proveedores de modelos de lenguaje](../../cases/README.es.md) · [Registro de investigación](../../RESEARCH.md#es-delegation)
