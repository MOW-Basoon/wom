# 04 · Sharing evidence within a report / 한 보고서에서 확인을 공유하면

[English](#en) · [한국어](#ko) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="en"></a>

## English · Sharing checks across goals

The [base example](README.md) checks each goal separately. The [supplement](report.py) produces the same five answers in one report. The fields are the link, the earlier code and the later code. Each edit supplies the full current table.

- The first 5,832 panels required 45,816 field checks when goals were handled separately and 13,992 with sharing.
- Across 66,096 edits, starting each report afresh required 150,808 checks. Keeping valid replies required 26,140 in an ordinary library both for sequential processing and for planning the goals together. Of these, 18,064 were renewed checks and 8,076 first requests. Ignoring version changes gave 40,280 wrong answers in 13,928 reports.

**When does a summary cease to suffice?** Retain the raw observations and the identities of available sources. Keep the “no” imputation assumption active. We compared all 32 subsets of the five outputs. For fixed observations and source availability, whenever two assignments of the link and codes yield different reports, the retained outputs must distinguish them. These are the minimal subsets sufficient across all cases under that criterion.

| Maximum sources lost | Outputs retained |
| --- | --- |
| 0 | Set of possible changes in the original data |
| 1 | That set and the imputed point change or unresolved status |
| 2 | Both above and the imputed increase verdict |

This distinguishes the current answers. It does not establish sufficiency for future person-specific corrections or a minimum number of bits.

In `000 → ??0`, withdraw the evidence for the link and earlier code together. Whether the later yes code is 0 or 1, the original possibility set is the same and the imputed point change is unresolved. Yet after imputation, an increase is open if 0 means yes and refuted if 1 means yes. Even keeping valid earlier replies, the middle option failed to guarantee all five answers in 112 of 5,832 cases. This counts insufficient evidence, not observed wrong answers. Overly demanding goals also matter. When link and later-code evidence were withdrawn, requesting both complete possibility sets required 1,080 checks versus 984 for the five actual answers.

In this folder run `python -B report.py` to reproduce the [output](report-results.txt).

Imputing “no” assigns that meaning to a missing answer. We count fields checked and do not measure human time. Python and SQLite are compared on the same simulated data. The data and code are original examples. Cite example 04 and the commit used. [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#en)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data and programs and compared the main text and supplement in full across all five languages. A separate reviewer with the same settings is responsible for replication and document checks in the integrated edition.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

For the previous draft this reviewer recalculated the first table and compared the definitions, first table and initial interpretation in five languages. Only the Korean text was read in full for the remaining sections and supplement. There was no human scholarly or translation review or user study. The syntax of wom remains open.

<a name="ko"></a>

## 한국어 · 확인 항목을 공유한 보고서

[기본 예제](README.ko.md)는 목표별로 따로 확인했다. [보충 검산](report.py)은 같은 다섯 답을 한 보고서에서 함께 낸다. 기준 조건은 동일인 여부, 이전 부호, 이후 부호다. 매번 정정 후 표 전체가 제공된다.

- 첫 5,832개 자료의 확인 수는 목표별로 분리하면 45,816개, 답을 공유하면 13,992개였다.
- 66,096건의 정정 뒤 보고서마다 새로 확인하면 150,808항목이었다. 유효한 이전 답을 유지하면 기존 라이브러리에서 순서대로 처리하든 한꺼번에 계획하든 26,140항목이었다. 18,064항목은 판본 정정 후 재확인이고 8,076항목은 처음 물었다. 판본 변경을 무시한 경우 13,928개 보고서에 40,280개 오답이 있었다.

**같은 요약을 계속 써도 되는가?** 원응답과 이용 가능한 근거의 종류를 알고, ‘아니오’ 대체 가정은 유지한다. 가능한 다섯 출력의 부분집합 32가지를 전부 대조했다. 같은 원자료와 같은 근거 이용 조건에서 두 부호·대응 조합의 보고서가 다르면 남긴 결과에서도 둘을 구별해야 한다. 이 기준으로 모든 경우에 충분한 최소 부분집합은 다음과 같다.

| 접근할 수 없게 된 근거 수의 상한 | 남길 출력 |
| --- | --- |
| 0 | 원자료에서 가능한 변화량 집합 |
| 1 | 위 집합과 대체 후 단일 수치 또는 미확정 |
| 2 | 위 두 출력과 대체 후 증가 판정 |

이 결과는 그 시점의 보고서 답을 구별하는 조건이다. 미래의 특정인 정정까지 처리하거나 보관 비트 수가 최소라는 뜻은 아니다.

예를 들어 `000 → ??0`에서 대응과 이전 부호의 근거를 함께 철회한다. 이후 ‘예’ 부호가 0이든 1이든 원자료의 가능 집합은 같고 대체 후 변화량은 미확정이다. 하지만 대체 후 증가는 0이 ‘예’이면 보류, 1이 ‘예’이면 반증이다. 원래 유효한 확인을 남겨도 위 표 가운데 방식만으로는 5,832건 중 112건에서 다섯 답을 보장하지 못했다. 이는 잘못 답했다는 건수와 다르다. 필요 이상의 정보를 요구해도 문제가 생긴다. 대응과 이후 부호의 근거를 철회했을 때 두 가능 집합 전체를 요구하면 1,080회, 실제 다섯 답만 요구하면 984회 확인했다.

이 폴더에서 `python -B report.py`로 [출력](report-results.txt)을 재현한다.

‘아니오’ 대체는 무응답을 의미상 ‘아니오’로 둔다. 확인 항목 수를 세며 사람의 소요 시간은 측정하지 않는다. 동일한 모의 자료에서 Python과 SQLite를 대조한다. 자료와 코드는 자작 예제다. 인용할 때 예제 04와 커밋을 밝힌다. [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#ko)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 설계 담당이 가상 자료와 프로그램을 작성하고 본문과 보충 보고의 다섯 언어 전문을 대조했다. 같은 설정의 다른 검토자가 결합판의 재현과 문서 대조를 맡았다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

이전 초안에서 첫 표를 다시 계산하고 다섯 언어의 정의·첫 표·첫 해석을 대조했다. 본문 후반과 보충 보고를 끝까지 읽은 언어는 한국어뿐이었다. 사람의 학술·번역 감수와 사용자 실험은 없었다. wom 문법은 미정이다.

<a name="ja"></a>

## 日本語 · 確認結果の共有

[基本例](README.ja.md)は目的ごとに別々に確認した。[補足実験](report.py)では同じ五つの答えを一つの報告にまとめる。確認するのは対応と前後の符号である。訂正後の表全体を毎回受け取る。

- 最初の5,832件では目的ごとに分けると45,816項目、回答を共有すると13,992項目を確認した。
- 66,096件の変更後に毎回最初から確認すると150,808項目。有効な回答を保持すると、既存のライブラリで順次処理しても一括で計画しても26,140項目だった。このうち18,064項目が版変更後の再確認、8,076項目が初回の照会だった。版変更を無視すると13,928件の報告に40,280件の誤答があった。

**いつ要約が不十分になるか。** 原回答と利用できる情報源の種類を保持し、「いいえ」の代入仮定を有効とした。五つの出力の部分集合32通りをすべて調べた。原回答と情報源の利用条件が同じでも、対応と符号の組み合わせによって報告の答えが異なるなら、残した出力から区別できる必要がある。この基準ですべての場合に十分な最小の部分集合は次のとおりである。

| 利用できなくなる情報源の上限 | 残す出力 |
| --- | --- |
| 0 | 原データで可能な変化量の集合 |
| 1 | 上の集合と代入後の単一の変化量または未確定状態 |
| 2 | 上の二つと代入後の増加判定 |

現在の答えを区別する条件に限る。将来の個人別訂正への十分性や最小ビット数を示すものではない。

`000 → ??0` で対応と前の符号の根拠を同時に撤回する。後の「はい」が0でも1でも原データの可能な値の集合は同じで、代入後の変化量は未確定である。それでも代入後の増加は0が「はい」なら保留、1なら反証となる。有効な回答を残しても中段の方法は5,832件中112件で五つの答えを保証できなかった。これは根拠不足の件数である。過剰な情報を求める場合も問題となる。対応と後の符号の根拠を撤回したとき、両方の可能な値の集合を求めると1,080項目、必要な五つの答えだけなら984項目を確認した。

このフォルダで `python -B report.py` を実行すると[出力](report-results.txt)を再現できる。

「いいえ」の代入では、無回答を意味上の「いいえ」とする。確認項目数を数え、人の所要時間は測らない。同じ仮想データで Python と SQLite を照合する。 データとコードは自作した。引用時には例 04 とコミットを記す。 [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#ja)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

研究者が問いと公開範囲を定めた。設計担当が仮想データとプログラムを作成し、本文と補足の全文を五言語で照合した。同じ設定の別の検証担当が統合版の再現と文書の照合を担当する。

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

この検証担当は旧稿で最初の表を再計算し、定義と最初の表・解釈を五言語で照合した。本文後半と補足を最後まで読んだのは韓国語版だけである。人による学術的査読・翻訳の校閲や利用者実験は行っていない。wom の構文は未確定である。

<a name="es"></a>

## Español · Comprobaciones compartidas

El [ejemplo inicial](README.es.md) comprueba cada objetivo por separado. El [suplemento](report.py) reúne las cinco respuestas en un informe. Los campos son el enlace, el código anterior y el posterior. Cada cambio aporta la tabla actual completa.

- Para los primeros 5832 paneles se consultaron 45 816 campos por separado y 13 992 al compartir las respuestas.
- Tras 66 096 cambios, empezar cada informe de cero exigió 150 808 consultas. Conservar las respuestas vigentes en una biblioteca convencional exigió 26 140 tanto en el tratamiento secuencial como en la planificación conjunta. De ellas, 18 064 fueron comprobaciones repetidas tras nuevas versiones y 8076 primeras consultas. Ignorar las versiones produjo 40 280 errores en 13 928 informes.

**¿Cuándo deja de bastar un resumen?** Se conservan las observaciones originales y la identidad de las fuentes disponibles. Se mantiene la imputación de «no». Comparamos los 32 subconjuntos de los cinco resultados. Con las mismas observaciones y fuentes disponibles, si dos configuraciones de enlace y códigos producen informes distintos, los resultados conservados deben distinguirlos. Estos son los subconjuntos mínimos suficientes para todos los casos bajo ese criterio.

| Máximo de fuentes perdidas | Resultados conservados |
| --- | --- |
| 0 | Conjunto de cambios posibles en los datos originales |
| 1 | El conjunto anterior y el cambio puntual imputado o su estado indeterminado |
| 2 | Los dos anteriores y el dictamen de aumento tras la imputación |

Esto distingue las respuestas actuales. No garantiza futuras correcciones individuales ni determina un mínimo de bits.

En `000 → ??0`, retiremos a la vez la evidencia del enlace y del código anterior. Tanto si el «sí» posterior es 0 como si es 1, el conjunto original de posibilidades es idéntico y el cambio puntual imputado queda indeterminado. Tras la imputación, el aumento queda sin resolver si 0 significa «sí» y se refuta si 1 significa «sí». Incluso conservando las respuestas vigentes, la opción intermedia no garantizó las cinco respuestas en 112 de 5832 casos. Se mide evidencia insuficiente, no errores observados. Pedir información de más también influye. Al retirar la evidencia del enlace y del código posterior, solicitar ambos conjuntos de posibilidades exigió 1080 consultas frente a 984 para las cinco respuestas requeridas.

Ejecute `python -B report.py` en esta carpeta para reproducir la [salida](report-results.txt).

Imputar «no» asigna ese significado a una respuesta ausente. Contamos campos comprobados sin medir el tiempo de las personas. Se comparan Python y SQLite con los mismos datos simulados. Los datos y el código son originales. Para citar, indica el ejemplo 04 y el commit. [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#es)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño creó los datos simulados y los programas y cotejó íntegramente el texto principal y el suplemento en los cinco idiomas. Otro revisor con la misma configuración se encarga de la reproducción y el cotejo documental en la edición integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

En el borrador anterior, este revisor recalculó la primera tabla y cotejó las definiciones, esa tabla y su primera interpretación en los cinco idiomas. Solo leyó íntegramente las secciones restantes y el suplemento en coreano. No hubo revisión académica ni lingüística por personas, ni evaluación con usuarios. La sintaxis de wom sigue abierta.

<a name="pt-br"></a>

## Português (Brasil) · Verificações compartilhadas

O [exemplo inicial](README.pt-BR.md) verifica cada objetivo separadamente. O [suplemento](report.py) reúne as cinco respostas em um relatório. Os campos são o vínculo, o código anterior e o posterior. Cada alteração fornece a tabela atual completa.

- Para os primeiros 5.832 painéis, foram verificados 45.816 campos com os objetivos separados e 13.992 com compartilhamento de respostas.
- Após 66.096 mudanças, iniciar cada relatório do zero exigiu 150.808 consultas. Manter as respostas válidas em uma biblioteca convencional exigiu 26.140 tanto no processamento sequencial quanto no planejamento conjunto. Dessas, 18.064 foram novas verificações após mudanças de versão e 8.076 foram primeiras consultas. Ignorar as versões produziu 40.280 erros em 13.928 relatórios.

**Quando o resumo deixa de bastar?** Mantemos as observações originais e a identidade das fontes disponíveis. A imputação de “não” continua ativa. Comparamos os 32 subconjuntos dos cinco resultados. Com as mesmas observações e fontes disponíveis, sempre que duas configurações de vínculo e códigos geram relatórios diferentes, os resultados mantidos devem distingui-los. Estes são os subconjuntos mínimos suficientes em todos os casos segundo esse critério.

| Máximo de fontes perdidas | Resultados mantidos |
| --- | --- |
| 0 | Conjunto de mudanças possíveis nos dados originais |
| 1 | O conjunto anterior e a mudança pontual imputada ou seu estado indeterminado |
| 2 | Os dois anteriores e o veredito de aumento após imputação |

Isso distingue as respostas atuais. Não garante correções individuais futuras nem estabelece um mínimo de bits.

Em `000 → ??0`, retire ao mesmo tempo a evidência do vínculo e do código anterior. Se o “sim” posterior for 0 ou 1, o conjunto original de possibilidades será o mesmo e a mudança pontual imputada ficará indeterminada. Após a imputação, o aumento fica em aberto se 0 significa “sim” e é refutado se 1 significa “sim”. Mesmo mantendo as respostas válidas, a opção intermediária não garantiu as cinco respostas em 112 de 5.832 casos. Isso mede insuficiência de evidência, não erros observados. Pedir informação em excesso também importa. Ao retirar a evidência do vínculo e do código posterior, solicitar os dois conjuntos de possibilidades exigiu 1.080 consultas, contra 984 para as cinco respostas necessárias.

Execute `python -B report.py` nesta pasta para reproduzir a [saída](report-results.txt).

Imputar “não” atribui esse significado a uma resposta ausente. Contamos os campos verificados sem medir o tempo das pessoas. Comparamos Python e SQLite nos mesmos dados simulados. Os dados e o código são originais. Ao citar, indique o exemplo 04 e o commit. [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#pt-br)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados e os programas e comparou na íntegra o texto principal e o suplemento nos cinco idiomas. Outro revisor com a mesma configuração é responsável pela reprodução e pela conferência dos documentos da edição integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

No rascunho anterior, esse revisor recalculou a primeira tabela e comparou as definições, essa tabela e sua primeira interpretação nos cinco idiomas. Somente em coreano leu na íntegra as seções restantes e o suplemento. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários. A sintaxe de wom continua em discussão.
