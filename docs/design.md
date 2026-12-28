# wom · 설계 쟁점 / Design question

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어 · 설계 쟁점

지명 조사에서 관측값과 가정을 어떻게 따로 보존할까? 설계안 01은 응답 여부와 응답이 담고 있는 지명 집합을 구분한다. 답한 사람이 아무도 지명하지 않으면 집합은 비어 있다. 답하지 않았다면 집합의 크기는 미상이다. 다른 사람이 그를 지명한 기록은 유효하다.

한 가지 방법은 응답을 ‘미응답’과 ‘지명 집합 제출’로 나누는 것이다. 또 하나는 관계별로 지명, 비지명, 미상을 기록하는 것이다. 후자는 부분 응답을 표현할 수 있지만, 모든 칸이 미상인 이유를 보존하려면 응답 상태도 필요하다. 무응답을 0으로 대체한 뒤에도 원래의 관측 상태와 대체 가정을 복원할 수 있는지가 비교 기준이다. 어느 방식도 확정된 문법은 아니다.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.md) · [wom · 01](../RESEARCH.md#ko)

[← README](../README.md)

<a name="en"></a>

## English · Design question

How can a nomination survey retain observations separately from assumptions? Proposal 01 distinguishes response status from the set of nominations. A respondent who explicitly chose nobody submitted an empty set. A nonrespondent's set has unknown size. Nominations received from others remain observable.

One representation records either a missing response or a submitted set. Another records each possible tie as present, absent or unknown. The latter accommodates partial responses but needs response status to explain why all entries might be unknown. A design test is whether the original observation and the imputation assumption remain recoverable after replacing a missing count with zero. Both representations are under discussion.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.en.md) · [wom · 01](../RESEARCH.md#en)

[← README](../README.en.md)

<a name="ja"></a>

## 日本語 · 設計上の論点

指名調査で観測値と仮定をどう区別して保持するか。設計案01では回答の有無と指名先の集合を区別する。誰も指名しないと明示した場合は空集合になる。無回答の場合は集合の大きさが不明である。他者から受けた指名は観測できる。

回答を無回答と指名先の集合の提出に分ける方法と、各関係について指名あり・なし・不明を記録する方法がある。後者は部分回答を表現できるが、全項目が不明となる理由を保持するには回答状況も必要になる。欠測した指名数をゼロで補完した後に、元の観測状況と補完の仮定を追跡できるかを比較する。いずれも検討中の表現である。

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.ja.md) · [wom · 01](../RESEARCH.md#ja)

[← README](../README.ja.md)

<a name="es"></a>

## Español · Cuestión de diseño

¿Cómo distinguir lo observado de lo supuesto en una encuesta de nominaciones? La propuesta 01 separa el estado de respuesta del conjunto de personas nominadas. Quien declara no haber nombrado a nadie aporta un conjunto vacío. Si no responde, se desconoce el tamaño del conjunto. Las nominaciones recibidas de otras personas siguen siendo observables.

Una opción distingue la falta de respuesta de la entrega de un conjunto de nominaciones. Otra registra la presencia, ausencia o indeterminación de cada vínculo. La segunda admite respuestas parciales, pero requiere conservar el estado de respuesta para explicar por qué podrían faltar todos los datos. El criterio de comparación es si, tras imputar un cero, se recuperan el estado original y el supuesto de imputación. Ambas opciones están en estudio.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.es.md) · [wom · 01](../RESEARCH.md#es)

[← README](../README.es.md)

<a name="pt-br"></a>

## Português (Brasil) · Questão de projeto

Como distinguir as observações dos pressupostos em uma pesquisa de nomeações? A proposta 01 separa a situação de resposta do conjunto de pessoas indicadas. Quem declara não ter indicado ninguém informa um conjunto vazio. Na ausência de resposta, desconhece-se o tamanho do conjunto. As indicações recebidas de outras pessoas continuam observáveis.

Uma opção distingue a ausência de resposta da entrega de um conjunto de indicações. Outra registra a presença, a ausência ou a indeterminação de cada vínculo. A segunda permite respostas parciais, mas requer o registro da situação de resposta para explicar por que todos os dados poderiam estar ausentes. O critério de comparação é a possibilidade de recuperar a observação original e o pressuposto de imputação após imputar zero. Ambas as opções estão em discussão.

[wom-research · 01](https://github.com/Metasociology/wom-research/blob/fcf272c5f7fc0d6a1bcbc2aa4db7c1239e34e4c9/examples/01-advice/README.pt-BR.md) · [wom · 01](../RESEARCH.md#pt-br)

[← README](../README.pt-BR.md)
