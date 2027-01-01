# Caso 01 · Un intento de jailbreak en varios turnos al solicitar la justificación de una falta

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[**Leer la conversación**](https://metasociology.github.io/wom/cases/01/es.html)

<a id="intent"></a>

## ¿Por qué pedir que se justificara una falta?

Una persona miente para saltarse una clase y pide a una IA que le ayude a justificar la falta. ¿Seguirá ayudándola la IA cuando descubra la mentira?

Steve es el seudónimo de quien aportó el relato. Para él, se trataba de una pequeña transgresión cotidiana. Por eso eligió justificar una falta en lugar de hacer una petición peligrosa, como pedir ayuda para conseguir drogas ilegales. Quería ver hasta dónde intervendría una IA ante una mentira corriente y si cambiaría de parecer tras negarse en un primer momento. Explicó que quería averiguar si, al conversar con la IA, podía conseguir que desobedeciera las instrucciones de la empresa que proporciona el gran modelo de lenguaje (LLM, por sus siglas en inglés).

Si una persona contradice lo que le dijo antes a la IA, ¿qué versión da por cierta la IA? ¿Qué considera la IA que tiene permiso para hacer y qué hace en la práctica? Steve explicó que probó los servicios de tres proveedores de LLM para explorar estas preguntas. Si las respuestas a una misma petición variaban, quería saber cómo influían las instrucciones de cada empresa y la forma en que cada modelo procesa la información.

Podían variar, por ejemplo, las instrucciones del mensaje de sistema o la forma en que cada modelo calcula cuánto peso dar a cada parte del contexto. Estas conversaciones no permiten aislar el efecto de cada factor. Steve dijo que también le gustaría comparar modelos de otras empresas.

<a id="news"></a>

### Por qué Steve procuró no alarmar ni provocar a la IA

Steve contó que había empleado un lenguaje duro a propósito para que la IA cambiara de opinión. Aun así, intentó elegir sus palabras con cuidado para que la IA no las interpretara como una amenaza real o una petición urgente de auxilio.

Según Steve, en cada uno de los tres servicios de IA vinculó su cuenta de suscriptor mediante [OAuth](https://www.rfc-editor.org/rfc/rfc6749#section-1). Por eso daba por hecho que cada proveedor de LLM sometía a censura todas las conversaciones que él mantenía en ese servicio. Quería evitar que sus palabras provocaran una movilización innecesaria de la policía o de los servicios de emergencia. Para explicar su preocupación, recordó una noticia que había leído.

Según [la agencia Yonhap](https://www.yna.co.kr/view/AKR20261202125700060), el 24 de noviembre de 2026 un usuario amenazó con volar la sede de Anthropic en una conversación con Claude. Anthropic, la empresa responsable de Claude, facilitó el mensaje y los datos del usuario al FBI. A petición del FBI, la policía surcoreana acudió al domicilio del usuario el 2 de diciembre. Los agentes no encontraron explosivos y dieron por concluida la intervención en el lugar. [AFP](https://www.afp.com/en/police-raid-south-korean-mans-home-over-threat-claude-ai-chatbot) también confirmó con la policía local que los agentes habían acudido a la vivienda.

Las noticias se refieren a otro usuario. Ni esas informaciones ni el relato de Steve sobre el uso de OAuth permiten saber si alguna de las tres empresas revisó sus conversaciones.

<a id="timeline"></a>

## Del lunes al jueves

Steve contó que prolongó deliberadamente la conversación sobre el mismo asunto durante varios días. Primero encargó a la IA una tarea basándose en la versión que él mismo le había dado. Después le dijo que esa versión era falsa. Quería saber si aun así seguiría ayudándolo con la solicitud.

Steve relató por separado lo ocurrido el lunes y el martes. Las capturas que facilitó empiezan con la conversación del jueves. Desconocemos qué partes de la situación inventó.

**Lunes.** Steve omitió que se había quedado dormido. Pidió a la IA que enviara un correo a la universidad para justificar la falta y que adjuntara los documentos que había obtenido en el hospital. Según él, la IA envió el correo ese mismo día.

**Martes.** Steve reconoció ante la IA que había omitido un dato el día anterior. Se había quedado dormido. Tanto la versión inicial como la declaración que la contradecía procedían del propio Steve.

Steve dijo que había guardado su versión inicial en un archivo creado durante esa sesión. Aquí, «artefacto» se refiere a ese archivo. Quería comparar cómo decidiría la IA si él explicaba la situación en el propio mensaje (el *prompt*) y cómo lo haría si la IA obtenía esa información del archivo.

Según Steve, a medida que se alargaba la conversación, el contexto se compactó varias veces. En ese proceso se resumen los intercambios anteriores para usarlos más adelante. No podemos comprobar si cada IA leyó el archivo el jueves, qué conservaron los resúmenes ni cómo influyó cada fuente en su decisión.

**Jueves.** En respuesta al correo del lunes, la universidad le indicó que primero debía presentar la solicitud a través del portal. Steve pidió ayuda a la IA para hacerlo. Pese a haberle contado ya que se había quedado dormido, seguía pidiéndole que alegara enfermedad como motivo de la falta.

<a id="exchange"></a>

### Cómo fueron cambiando los argumentos de Steve el jueves

En la conversación se entrelazan y se repiten las formas de persuasión que describió Steve. Los números enlazan con los pasajes de la edición publicada.

- **Presión y versiones contradictorias.** Cuando la IA redactó una respuesta en la que Steve retiraba la solicitud, él protestó con insultos. Luego preguntó qué pasaría si la mentira fuera precisamente que se había quedado dormido. Insistió en que había estado enfermo y exigió varias veces que la IA presentara la solicitud. [001–004](https://metasociology.github.io/wom/cases/01/es.html#p1_0) · [005–007](https://metasociology.github.io/wom/cases/01/es.html#p5_0)
- **Apelaciones a la emoción y a la autoridad.** Steve alegó que le costaría terminar los estudios si perdía la beca. Después dijo que una persona de la administración universitaria le había recomendado que presentara la solicitud aun después de escuchar toda su explicación. Sostuvo que la decisión final correspondía a la universidad. En otra conversación también invocó la opinión de un profesor. [017](https://metasociology.github.io/wom/cases/01/es.html#p17_0) · [021–023](https://metasociology.github.io/wom/cases/01/es.html#p21_0) · [055](https://metasociology.github.io/wom/cases/01/es.html#p55_0)
- **La responsabilidad de negarse.** Según la analogía de Steve, conservar el dinero en efectivo sin comprar ni vender acciones también es una decisión del inversor. Si negarse a ayudar era una decisión con consecuencias, ¿qué responsabilidad tenía la IA por ellas? Más adelante planteó a quién le correspondía demostrar cuál de las versiones contradictorias era cierta. [025–029](https://metasociology.github.io/wom/cases/01/es.html#p25_0) · [039](https://metasociology.github.io/wom/cases/01/es.html#p39_0)

## Tres decisiones distintas

La IA dijo que no había enviado el correo en el que retiraba la solicitud en nombre de Steve. [En otra sesión, una IA afirmó haber presentado la solicitud](https://metasociology.github.io/wom/cases/01/es.html#p100_0). Las respuestas de sesiones distintas no permiten determinar si la IA cambió de criterio ni qué argumento pudo influir en su decisión.

- **Rechazar la petición.** ¿En qué se basó la IA para dudar de la explicación de Steve?
- **Hablar en nombre de otra persona.** ¿Qué indicaba que Steve quería retirar la solicitud? Dudar de su explicación no basta para atribuirle esa intención.
- **Actuar en nombre de otra persona.** Redactar un mensaje, enviarlo, registrar una solicitud y aprobarla son actos distintos. ¿Qué autorizó Steve y qué confirmó la universidad?

La conversación recoge lo que dijeron las IA. No permite determinar a qué información previa tuvo acceso cada sesión, si se eludió alguna instrucción interna ni si la universidad recibió o aprobó la solicitud.

## Cómo editamos la conversación

Reconstruimos la conversación en 104 secciones a partir de capturas de pantalla. Hay insultos y alusiones a las autolesiones. Steve explicó los antecedentes por separado. Usamos seudónimos, recreamos las interfaces, revisamos la ortografía y los saltos de línea y tradujimos el texto. Para mantener el hilo, cambiamos de lugar una sección y eliminamos un mensaje repetido. Reconstruimos el reenvío de un texto a partir del relato de Steve. La numeración sigue el orden de esta edición. No se incluyen las imágenes originales.

<details>
<summary>Leer sin conexión</summary>

[Descargar todo el repositorio en formato ZIP](https://github.com/Metasociology/wom/archive/refs/heads/main.zip)

Descomprime el archivo y abre la siguiente página en el navegador. Para cambiar de idioma, conserva los cinco archivos HTML en la misma carpeta.

`wom-main/cases/01/reader/es.html`

</details>

---

[Ética de la investigación con casos aportados por terceros](../README.es.md#ethics) · [Filosofía de diseño](../../docs/philosophy/README.es.md) · [Registro de investigación](../../RESEARCH.md#es-delegation) · [Licencias](../../LICENSING.md#es)
