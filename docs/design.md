# wom · Design question / 설계 쟁점

[English](#en) · [한국어](#ko) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="en"></a>

## English · Design question

How can a nomination survey retain observations separately from assumptions? Proposal 01 distinguishes response status from the set of nominations. A respondent who explicitly chose nobody submitted an empty set. If someone did not respond, we do not know whom they nominated or how many people they named. Any nominations they received from others remain on record.

One representation records either a missing response or a submitted set. Another records each possible tie as present, absent or unknown. The latter accommodates partial responses but needs response status to explain why every entry in one person’s row of nominations might be unknown. A design test is whether the original observation and the imputation assumption remain recoverable after replacing a missing count with zero. Both representations are under discussion.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.en.md) · [wom · 01](../RESEARCH.md#en)

<a id="en-expression"></a>

### Withdrawing the assumption that a missing response counts as zero

The survey in [proposal 01](#en) covers four people. A nominated B and C, and D nominated B. B explicitly nominated nobody. C did not respond. Suppose the researcher authorizes the AI only to tally nominations with missing responses counted as zero. The tally shows zero nominations made by B and zero made by C. Under that assumption, exactly two people nominated B.

Withdrawing the assumption leaves the nominations by A and D on record. B still nominated zero people. What needs another look is **exactly two**. C might also have nominated B, so either two or three people nominated B. The change gives the AI no permission to invent an answer for C or to contact C.

#### Which distinctions belong in the language?

Consider [primitive expressions, combination and abstraction](https://sicp.sourceacademy.org/chapters/1.1.html) in this survey. We could start with response status and individual nominations, group the responses that name the same person and count them. Wrapping that calculation in a procedure that takes a person as its argument lets us use it for someone other than B. We still need to trace each result back to the responses, the rule for imputing zero and the limits on its use.

We could build these links into the language or express them with types and libraries in an existing language. Storing both zeros alike and discarding their origins can give the right total yet leave us unable to tell which zero to withdraw. Someone who can follow the claim back to the evidence can judge whether nonresponse warrants a zero. A formal check can test compliance with an explicit rule. Assessing how well the assumption fits the world requires survey evidence. Checking who authorized which action requires a record of the delegation.

#### How AI learns and revises an analysis

- **Pretraining.** Where the [mix of code in the training data](https://arxiv.org/abs/2409.04556) is documented, we can examine whether exposure to similar code affects how accurately an AI combines expressions. Separately, we can record how different [tokenizers](https://arxiv.org/html/2407.21783v2) split the same expression and how many tokens each produces.
- **Post-training.** We could compare two forms of [feedback from automated checks](https://arxiv.org/html/2501.12948v1). One accepts the answer “two.” The other also checks that withdrawing the assumption leaves B’s zero in place and removes C’s. Which errors does each help the AI correct?
- **Inference.** We can vary [how the AI spends a fixed compute budget](https://arxiv.org/abs/2408.03314) by changing its opportunities to reread authorized responses, run a checker or revise an answer.

When another AI takes over, people should still be able to tell what each zero means, what supports it and which actions are allowed. Only for handoffs that preserve all three would we compare token counts, bytes actually transmitted and the number of requests for clarification, each measured separately.

Comparisons with Python or R would use the same data, permissions, model, tools, compute budget and chances to revise. We would measure time and memory for any compilation steps separately from execution and check whether rechecking only the parts that depend on the assumption gives the same conclusions as a full check. We would also measure the time and memory each check takes. We would count both conclusions wrongly retained and those unnecessarily reopened, and time how long people spend checking the evidence. This is a design proposal. The syntax and execution model remain open, and we have no performance measurements.

[← README](../README.md)

<a name="ko"></a>

## 한국어 · 설계 쟁점

지명 조사에서 관측값과 가정을 어떻게 따로 보존할까? 설계안 01은 응답 여부와 응답이 담고 있는 지명 집합을 구분한다. 아무도 지명하지 않았다고 답하면 그 집합은 비어 있다. 응답하지 않은 사람이 누구를 몇 명 지명했는지는 알 수 없다. 다른 사람이 그를 지명한 기록은 그대로 남는다.

한 가지 방법은 응답을 ‘미응답’과 ‘지명 집합 제출’로 나누는 것이다. 또 하나는 관계별로 지명, 비지명, 미상을 기록하는 것이다. 후자는 부분 응답을 표현할 수 있지만, 한 사람의 지명란이 모두 미상인 이유를 보존하려면 응답 상태도 필요하다. 무응답을 0으로 대체한 뒤에도 원래의 관측 상태와 대체 가정을 복원할 수 있는지가 비교 기준이다. 어느 방식도 확정된 문법은 아니다.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.md) · [wom · 01](../RESEARCH.md#ko)

<a id="ko-expression"></a>

### 무응답을 0으로 처리한다는 가정을 거두면

[설계안 01](#ko)의 지명 조사 대상은 A, B, C, D 네 명이다. A는 B와 C를, D는 B를 지명했다. B는 아무도 지명하지 않았다고 답했고 C는 답하지 않았다. 연구자가 AI에게 무응답을 0건으로 처리해 집계하는 일만 허용했다고 하자. 집계표에서 B가 지명한 사람 수와 C가 지명한 사람 수는 모두 0이다. 그 가정 아래에서 B를 지명한 사람은 정확히 두 명이다.

그 가정을 거둬도 A와 D가 B를 지명했다는 기록은 남는다. B가 지명한 사람은 여전히 0명이다. 다시 살펴야 할 말은 **정확히 두 명**이다. C도 B를 지명했을 수 있으므로 B를 지명한 사람은 두 명 또는 세 명이다. C의 답을 지어내거나 C에게 연락할 권한까지 생기지는 않는다.

#### 언어에 담을 구별

[프로그램의 기본 표현과 결합, 추상화](https://sicp.sourceacademy.org/chapters/1.1.html)를 이 사례에 적용해 보자. 응답 여부와 개별 지명을 기본으로 두고, 같은 사람을 지명한 응답들을 모아 수를 센다. 지명받은 사람을 입력으로 받아 지명자 수를 돌려주는 절차에 이름을 붙이면 B 외의 사람에게도 같은 계산을 적용할 수 있다. 그때도 결과에서 원래 응답, 0을 채운 규칙, 그 규칙을 허용한 범위까지 거슬러 갈 수 있어야 한다.

이 연결을 언어에 내장하는 방안과 기존 언어의 자료형과 라이브러리로 표현하는 방안을 비교할 수 있다. 두 0을 똑같이 저장하고 출처를 버리면 합계가 맞아도 나중에 어느 0을 거둬야 할지 알 수 없다. 반대로 사람이 결론에서 근거까지 따라갈 수 있으면, 응답이 없다는 이유만으로 0을 채울 만한지 검토할 수 있다. 형식 검사는 명시한 규칙을 따랐는지 살핀다. 가정이 현실에 맞는지, 누가 어떤 작업을 허용했는지는 각각 조사 근거와 위임 기록에 비춰 따로 확인해야 한다.

#### AI가 배우고 수정할 때

- **사전학습** 중 [학습 자료에 코드를 얼마나 섞었는지](https://arxiv.org/abs/2409.04556) 확인할 수 있다면, 비슷한 코드를 접한 정도에 따라 표현을 조합하는 정확도가 달라지는지 살핀다. 같은 표현도 [토큰화 방식](https://arxiv.org/html/2407.21783v2)에 따라 어떤 단위로 나뉘고 토큰 수가 어떻게 달라지는지 따로 기록한다.
- **사후학습**에서는 [검사 결과를 학습에 돌려주는 방식](https://arxiv.org/html/2501.12948v1)을 비교할 수 있다. ‘두 명’이라는 답만 확인할 때와 가정을 거둔 뒤 B의 0은 남고 C의 0은 사라져야 한다는 점까지 확인할 때, AI가 어떤 오류를 고치는지 본다.
- **추론**에서는 [주어진 계산량을 어떻게 쓰는지](https://arxiv.org/abs/2408.03314)에 주목한다. 같은 예산에서 AI가 허용된 응답 자료를 다시 읽고 검사기를 실행해 답을 고칠 기회를 얼마나 갖는지 달리해 본다.

다른 AI가 분석을 이어받은 뒤에도 사람이 두 0의 뜻과 근거, 허용한 행동의 범위를 그대로 확인할 수 있어야 한다. 이 조건을 충족한 경우에 한해 전달에 쓴 토큰 수와 실제 전송량(바이트), 다시 물어본 횟수를 따로 비교한다.

Python이나 R로 같은 문제를 풀 때도 자료와 허용된 작업, 모델과 도구, 계산 예산과 수정 기회를 맞춘다. 각 방식에서 컴파일이 필요한 단계와 실행에 드는 시간·메모리를 나눠 재고, 가정에 의존한 부분만 다시 검사했을 때 전체를 다시 검사한 것과 결론이 일치하는지, 시간과 메모리는 얼마나 드는지 확인한다. 잘못 유지한 결론과 불필요하게 다시 검토한 결론을 모두 세고 사람이 근거를 확인하는 시간도 잰다. 이 비교는 설계 제안이다. 문법이나 실행 방식은 정해지지 않았고 성능을 측정하지 않았다.

[← README](../README.ko.md)

<a name="ja"></a>

## 日本語 · 設計上の論点

指名調査で観測値と仮定をどう区別して保持するか。設計案01では回答の有無と指名先の集合を区別する。誰も指名しないと明示した場合は空集合になる。回答しなかった人が誰を何人指名したかは分からない。他の人がその人を指名した記録は残る。

回答を無回答と指名先の集合の提出に分ける方法と、各関係について指名あり・なし・不明を記録する方法がある。後者は部分回答を表現できるが、ある人の指名欄がすべて不明となる理由を保持するには回答状況も必要になる。欠測した指名数をゼロで補完した後に、元の観測状況と補完の仮定を追跡できるかを比較する。いずれも検討中の表現である。

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.ja.md) · [wom · 01](../RESEARCH.md#ja)

<a id="ja-expression"></a>

### 無回答をゼロとして扱う仮定を取り下げると

[設計案01](#ja)の指名調査の対象者は4人だ。A は B と C を、D は B を指名した。B は誰も指名しなかったと答え、C は回答しなかった。研究者は、無回答を指名数ゼロとして集計することだけを AI に許可したとする。集計表では B と C がそれぞれ指名した人数はどちらもゼロになる。この仮定のもとで B を指名したのはちょうど2人だ。

仮定を取り下げても、A と D が B を指名した記録は残る。B が指名した人数もゼロのままだ。見直す必要があるのは**ちょうど2人**という結論だ。C も B を指名した可能性があるため、B を指名したのは2人または3人となる。仮定を取り下げても、C の回答を創作したり、C に連絡したりする権限は AI に与えられない。

#### 言語で何を区別するか

この例に[基本式、組合せ、抽象化](https://sicp.sourceacademy.org/chapters/1.1.html)を当てはめてみる。応答状況と個々の指名を基本とし、同じ人を指名した回答を集めて数える。ある人を受け取ってその人を指名した人数を返す手続きに名前を付ければ、B 以外の人にも適用できる。その場合も、結果から元の回答、ゼロで補完した規則、その使用が許可された範囲までたどれる必要がある。

この関係を言語に組み込む方法と、既存言語の型やライブラリで表す方法を比較できる。二つのゼロを同じ値として記録し由来を捨てると、集計値が合っていてもどちらのゼロを取り消せばよいか分からなくなる。人が結論から根拠までたどれれば、無回答をゼロとみなす妥当性を検討できる。形式的な検査では明示した規則に従ったかを調べる。仮定が実態に合うかは調査の根拠に、誰がどの行為を許可したかは委任の記録に照らして確かめる。

#### AI が学び、分析を修正するとき

- **事前学習**では、[学習データに占めるコードの割合](https://arxiv.org/abs/2409.04556)が分かる場合、類似のコードに触れた程度によって表現を組み合わせる正確さが変わるかを調べる。[トークン化の方法](https://arxiv.org/html/2407.21783v2)によって、同じ表現がどの単位に分かれ、何トークンになるかは別に記録する。
- **事後学習**では、[検査結果を学習に反映させる方法](https://arxiv.org/html/2501.12948v1)を比較できる。「2人」という答えだけを確認する場合と、仮定を取り下げた後に B のゼロは残り C のゼロは消えることまで確認する場合で、AI がどの誤りを修正するかを調べる。
- **推論**では、[限られた計算量の配分](https://arxiv.org/abs/2408.03314)に着目する。計算予算を一定にして、許可された回答を読み返す機会、検査を実行する機会、答えを修正する機会を変えてみる。

別の AI に引き継いだ後も、二つのゼロの意味と根拠、許可された行為の範囲を人が確認できる必要がある。この条件を満たす場合に限り、引継ぎに使ったトークン数、実際の転送量（バイト数）、再質問の回数を別々に比較する。

Python や R との比較では、同じ課題についてデータ、権限、モデル、ツール、計算予算、修正の機会をそろえる。必要なコンパイルと実行にかかる時間とメモリを分けて測る。仮定に依存する部分だけを再検査したときに全体を再検査したときと結論が一致するかを確かめ、双方の所要時間とメモリも測る。誤って残した結論と不要な見直しをした結論の数に加え、人が根拠の確認に費やす時間も記録する。これは設計上の提案であり、構文や実行方式は未定で、性能は測定していない。

[← README](../README.ja.md)

<a name="es"></a>

## Español · Cuestión de diseño

¿Cómo distinguir lo observado de lo supuesto en una encuesta de nominaciones? La propuesta 01 separa el estado de respuesta del conjunto de personas nominadas. Quien declara no haber nombrado a nadie aporta un conjunto vacío. Si una persona no responde, no sabemos a cuántas personas nombró ni a quiénes. Se conservan las nominaciones que recibió de otras personas.

Una opción distingue la falta de respuesta de la entrega de un conjunto de nominaciones. Otra registra la presencia, ausencia o indeterminación de cada vínculo. La segunda admite respuestas parciales, pero requiere conservar el estado de respuesta para explicar por qué todas las casillas de nominación de una persona podrían figurar como desconocidas. El criterio de comparación es si, tras imputar un cero, se recuperan el estado original y el supuesto de imputación. Ambas opciones están en estudio.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.es.md) · [wom · 01](../RESEARCH.md#es)

<a id="es-expression"></a>

### Al retirar el supuesto de que la falta de respuesta cuenta como cero

La encuesta de nominaciones de la [propuesta 01](#es) se dirige a cuatro personas. A nombró a B y a C, y D nombró a B. B respondió que no había nombrado a nadie y C no respondió. Supongamos que el equipo solo autoriza a la IA a hacer el recuento imputando cero nominaciones a quien no haya respondido. En el recuento, tanto B como C figuran con cero nominaciones emitidas. Bajo ese supuesto, exactamente dos personas nombraron a B.

Al retirar el supuesto, se conserva el registro de que A y D nombraron a B. El número de personas a las que B nombró sigue siendo cero. Lo que debe revisarse es la afirmación de que fueron **exactamente dos** quienes nombraron a B. C también pudo hacerlo, de modo que pudieron ser dos o tres. Retirar el supuesto no autoriza a la IA a inventar una respuesta para C ni a ponerse en contacto con C.

#### Qué distinciones conviene expresar en el lenguaje

Apliquemos a este caso las nociones de [expresiones primitivas, combinación y abstracción](https://sicp.sourceacademy.org/chapters/1.1.html). Podemos partir del estado de respuesta y de cada nominación, agrupar las respuestas que nombran a una misma persona y contarlas. Si damos nombre al procedimiento que recibe como argumento a una persona y devuelve el número de quienes la nombraron, podremos aplicarlo también a otras personas. En cada caso debe ser posible remontarse desde el resultado hasta las respuestas originales, la regla de imputación de ceros y los límites de la autorización para aplicarla.

Podríamos incorporar estos vínculos al lenguaje o expresarlos mediante tipos y bibliotecas de un lenguaje existente. Si guardamos los dos ceros de la misma manera y descartamos su procedencia, el total puede ser correcto y aun así resultar imposible saber qué cero retirar. Quien pueda rastrear el fundamento de la conclusión podrá juzgar si la falta de respuesta justifica imputar un cero. La verificación formal permite comprobar si se siguió una regla explícita. Para valorar si el supuesto se ajusta a la realidad hay que consultar las pruebas de la encuesta. Para determinar quién autorizó cada acción hay que consultar el registro de la delegación.

#### Cómo aprende la IA y cómo corrige un análisis

- **Preentrenamiento.** Cuando se conoce la [proporción de código en los datos de entrenamiento](https://arxiv.org/abs/2409.04556), podemos estudiar si la exposición a código similar influye en la precisión con que la IA combina expresiones. Registramos por separado en qué unidades y en cuántos tokens se divide una misma expresión según el [método de tokenización](https://arxiv.org/html/2407.21783v2).
- **Postentrenamiento.** Podemos comparar dos formas de [incorporar los resultados de las comprobaciones al aprendizaje](https://arxiv.org/html/2501.12948v1). Una solo comprueba la respuesta «dos personas». La otra comprueba además que, al retirar el supuesto, se conserve el cero de B y se retire el de C. Nos interesa qué errores ayuda a corregir cada una.
- **Inferencia.** Estudiamos [cómo se distribuye un presupuesto de cómputo fijo](https://arxiv.org/abs/2408.03314) al variar las oportunidades de releer las respuestas autorizadas, ejecutar una comprobación o corregir el resultado.

Cuando otra IA retoma el análisis, las personas deben poder seguir comprobando el significado y el fundamento de cada cero, así como las acciones permitidas. Solo si se conserva esa información comparamos por separado el número de tokens, los bytes efectivamente transmitidos y las solicitudes de aclaración.

En la comparación con Python o R mantendríamos constantes los datos, los permisos, el modelo, las herramientas, el presupuesto de cómputo y las oportunidades de revisión para la misma tarea. Mediríamos por separado el tiempo y la memoria que requieren las etapas de compilación que correspondan y la ejecución. Comprobaríamos si revisar solo lo que depende del supuesto lleva a las mismas conclusiones que repetir la verificación completa y mediríamos el tiempo y la memoria de ambas opciones. Contaríamos las conclusiones que se mantuvieron por error y las que se revisaron sin necesidad, y mediríamos el tiempo que dedican las personas a comprobar las pruebas. Se trata de una propuesta de diseño. No se han fijado la sintaxis ni el modelo de ejecución y no se ha medido el rendimiento.

[← README](../README.es.md)

<a name="pt-br"></a>

## Português (Brasil) · Questão de projeto

Como distinguir as observações dos pressupostos em uma pesquisa de nomeações? A proposta 01 separa a situação de resposta do conjunto de pessoas indicadas. Quem declara não ter indicado ninguém informa um conjunto vazio. Se uma pessoa não responde, não sabemos quem ela indicou nem quantas pessoas indicou. As indicações que ela recebeu de outras pessoas continuam registradas.

Uma opção distingue a ausência de resposta da entrega de um conjunto de indicações. Outra registra a presença, a ausência ou a indeterminação de cada vínculo. A segunda permite respostas parciais, mas requer o registro da situação de resposta para explicar por que todos os campos de indicação de uma pessoa podem constar como desconhecidos. O critério de comparação é a possibilidade de recuperar a observação original e o pressuposto de imputação após imputar zero. Ambas as opções estão em discussão.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.pt-BR.md) · [wom · 01](../RESEARCH.md#pt-br)

<a id="pt-br-expression"></a>

### Ao retirar a premissa de que a falta de resposta conta como zero

A pesquisa de nomeações da [proposta 01](#pt-br) abrange quatro pessoas. A indicou B e C, e D indicou B. B respondeu que não havia indicado ninguém e C não respondeu. Suponha que a equipe autorize a IA apenas a fazer a contagem atribuindo zero indicações a quem não respondeu. Na tabela, tanto B quanto C aparecem com zero indicações feitas. Sob essa premissa, exatamente duas pessoas indicaram B.

Mesmo depois de retirada a premissa, fica registrado que A e D indicaram B. O número de pessoas que B indicou continua sendo zero. É preciso rever a afirmação de que foram **exatamente duas** as pessoas que indicaram B. Como C também pode ter indicado B, o total pode ser dois ou três. Retirar a premissa não autoriza a IA a inventar uma resposta para C nem a entrar em contato com C.

#### Quais distinções expressar na linguagem

Podemos aplicar a este caso as noções de [expressões primitivas, combinação e abstração](https://sicp.sourceacademy.org/chapters/1.1.html). Partimos da situação de resposta e de cada indicação, reunimos as respostas que indicam a mesma pessoa e fazemos a contagem. Ao dar um nome ao procedimento que recebe uma pessoa como argumento e devolve o número de pessoas que a indicaram, podemos aplicá-lo a outras pessoas além de B. Em cada caso, deve ser possível partir do resultado e chegar às respostas originais, à regra de imputação de zeros e aos limites da autorização para aplicá-la.

Podemos incorporar essas relações à linguagem ou representá-las com tipos e bibliotecas de uma linguagem existente. Se registrarmos os dois zeros da mesma forma e descartarmos sua origem, a contagem pode estar correta e ainda assim ser impossível identificar qual zero retirar. Quem consegue rastrear o fundamento da conclusão pode avaliar se a falta de resposta justifica imputar zero. A verificação formal permite conferir se uma regra explícita foi seguida. Para avaliar se a premissa condiz com a realidade, precisamos das evidências do levantamento. Para saber quem autorizou cada ação, precisamos do registro da delegação.

#### Como a IA aprende e corrige uma análise

- **Pré-treinamento.** Quando se conhece a [proporção de código nos dados de treinamento](https://arxiv.org/abs/2409.04556), podemos investigar se a exposição a código semelhante influencia a precisão com que a IA combina expressões. Registramos à parte em quais unidades e em quantos tokens a mesma expressão se divide conforme o [método de tokenização](https://arxiv.org/html/2407.21783v2).
- **Pós-treinamento.** Podemos comparar duas formas de [usar os resultados das verificações na aprendizagem](https://arxiv.org/html/2501.12948v1). Uma confere apenas a resposta “duas pessoas”. A outra também verifica se, ao retirar a premissa, preservamos o zero de B e retiramos o de C. Interessa saber quais erros cada forma ajuda a corrigir.
- **Inferência.** Estudamos [como distribuir um orçamento computacional fixo](https://arxiv.org/abs/2408.03314) ao variar as oportunidades de reler as respostas autorizadas, executar uma verificação ou corrigir o resultado.

Quando outra IA assume a análise, as pessoas ainda precisam conseguir verificar o significado e o fundamento de cada zero e o alcance das permissões. Só com essa informação preservada comparamos separadamente o número de tokens, o volume efetivamente transmitido em bytes e o número de pedidos de esclarecimento.

Na comparação com Python ou R, manteríamos os mesmos dados, permissões, modelo, ferramentas, orçamento computacional e oportunidades de revisão para a mesma tarefa. Mediríamos separadamente o tempo e a memória de eventuais etapas de compilação e da execução. Verificaríamos se reexaminar só o que depende da premissa leva às mesmas conclusões que repetir a verificação completa e mediríamos o tempo e a memória das duas opções. Contaríamos as conclusões mantidas por engano e as revistas sem necessidade, além de medir o tempo que as pessoas dedicam a conferir as evidências. Trata-se de uma proposta de projeto. A sintaxe e o modelo de execução continuam em aberto e o desempenho ainda não foi medido.

[← README](../README.pt-BR.md)
