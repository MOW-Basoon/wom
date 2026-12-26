# wom · 연구 기록 / Research record

[한국어](#ko) · [English](#en) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="ko"></a>

## 한국어 · 연구 기록

### 01 · 2026-12-26

무응답 사례의 두 표현을 비교하고 보존할 정보와 미결 사항을 정리했다. 언어 구현체는 없다.

[design.md](docs/design.md#ko)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 주제와 공개 범위를 정했다. 주 세션이 저장소 설정, 설계 문서와 검증을 담당했다. 같은 설정의 보조 세션 한 개가 README의 다섯 언어 초안을 작성했다. 자체 검사만 마쳤으며 독립적인 학술 검토와 번역 감수는 아직 없다.

### 04–06 · 2026-12-27 · 전제 인계와 정정, 공동 성립, 확인 순서

[전제는 어디까지 자동으로 확인할 수 있을까?](studies/04-06/README.md) · [check.py](studies/04-06/check.py)

기준 1,792건과 중복·미등록 이름, 정정 전파, 지명 관계와 확인 순서를 재현한다. 모든 결과는 자작 모의 사례에 한정하며 독립 언어의 필요성을 입증하지 않는다.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 언어 설계 담당이 실험·코드·수정·다섯 언어 작성과 자체 검산을 맡았다. 같은 설정의 별도 담당이 공개 범위 조율과 통합 검사를 맡는다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

같은 검토자가 원판과 개정 2를 두 차례에 걸쳐 검토하고 주요 수치를 별도 계산했다. 첫 검토에서 04·06에 조건을 달고 05의 결론 범위를 좁히도록 권고했다. 두 번째에는 기존 지적 9건의 해결을 확인했고 05·06을 통과로, 04를 입력 검사 보완 조건부로 판단했다.

개정 3의 원문 검사 수정, 공개 코드와 설명, 다섯 언어판과 파일 구성은 자체 검사만 했다. 이 판본의 별도 재검토와 사람의 학술·번역 감수는 없었다.

[← README](README.md)

<a name="en"></a>

## English · Research record

### 01 · 2026-12-26

Two representations of nonresponse were compared. The note identifies information to retain and open questions. There is no language implementation.

[design.md](docs/design.md#en)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose the topic and publication scope. The lead session set up the repository, wrote the design documentation and ran the checks. One supporting session with the same settings drafted the README in five languages. Only internal checks have been completed. Independent scholarly and translation reviews are pending.

### 04–06 · 2026-12-27 · Transferring and correcting assumptions, joint feasibility and check order

[Which assumptions can software check?](studies/04-06/README.en.md) · [check.py](studies/04-06/check.py)

The examples reproduce 1,792 baseline cases, duplicate and unregistered keys, the effects of corrections, nominations and check order. These original simulations do not establish a need for a standalone language.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and publication scope. The language design lead devised the experiments, wrote and revised the code and five editions, and ran the self-checks. A separate lead with the same settings is responsible for release coordination and integrated checks.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

The same reviewer examined the original and revision 2 in two rounds, independently recalculating selected results. The first review set conditions for 04 and 06 and recommended narrowing 05. The second confirmed resolution of the nine earlier findings, passed 05 and 06 and made 04 conditional on input checks.

The raw input fixes in revision 3, public code, explanations, five language editions and packaging have only been self-checked. This edition has had no separate re-review or human scholarly or translation review.

[← README](README.en.md)

<a name="ja"></a>

## 日本語 · 研究記録

### 01 · 2026-12-26

無回答の二つの表現を比較し、保持すべき情報と未解決の論点を整理した。言語処理系は未実装である。

[design.md](docs/design.md#ja)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者が主題と公開範囲を決めた。主セッションがリポジトリの設定、設計文書の作成、検証を担当し、同じ設定の補助セッション一つが5言語のREADMEの草稿を作成した。内部点検を実施した。独立した学術的検証と翻訳監修はまだ行われていない。

### 04–06 · 2026-12-27 · 前提の引き継ぎと訂正、同時成立、確認の順序

[前提をどこまで自動で確認できるか](studies/04-06/README.ja.md) · [check.py](studies/04-06/check.py)

基本の1,792件に加え、キーの重複と未登録、訂正の波及、指名関係と確認順序を再現する。独自に作成した模擬例に限られ、独立した言語の必要性を立証するものではない。

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者が問いと公開範囲を決めた。言語設計担当が実験設計、コードと各言語版の作成、修正、自己点検を行った。同じ設定の別の担当が公開範囲の調整と統合検査を担う。

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

同一の検証担当が原版と改訂第2版を計2回検証し、主要な数値を別途計算した。初回は04・06に条件を付け、05は結論の範囲を限定するよう勧めた。2回目は従来の指摘9件の解消を確認し、05・06を合格、04を入力検査の改善を条件に合格とした。

改訂第3版の入力原文の検査修正、公開コードと解説、5言語版とファイル構成は自己点検のみ。本版の別途の再検証および人による学術的検証・翻訳監修は受けていない。

[← README](README.ja.md)

<a name="es"></a>

## Español · Registro de investigación

### 01 · 2026-12-26

Se compararon dos formas de representar la falta de respuesta. Se documentaron la información que debe conservarse y las cuestiones abiertas. El lenguaje aún no está implementado.

[design.md](docs/design.md#es)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió el tema y el alcance de la publicación. La sesión principal configuró el repositorio, redactó la documentación de diseño y realizó las comprobaciones. Una sesión auxiliar con la misma configuración redactó el borrador del README en cinco idiomas. Solo se realizaron comprobaciones internas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.

### 04–06 · 2026-12-27 · Transmisión y corrección de supuestos, viabilidad conjunta y orden de las comprobaciones

[¿Qué supuestos puede comprobar un programa?](studies/04-06/README.es.md) · [check.py](studies/04-06/check.py)

Se reproducen 1792 casos de referencia, claves duplicadas y no registradas, los efectos de las correcciones, las nominaciones y el orden de comprobación. Estas simulaciones originales no demuestran que haga falta un lenguaje independiente.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió las preguntas y el alcance de la publicación. El responsable del diseño del lenguaje preparó los experimentos, el código, las correcciones, las cinco versiones y las comprobaciones internas. Otro responsable con la misma configuración se encarga de coordinar la publicación y las pruebas de integración.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

El mismo revisor examinó el original y la revisión 2 en dos rondas y recalculó por separado resultados seleccionados. En la primera puso condiciones a 04 y 06 y recomendó acotar 05. En la segunda confirmó la resolución de las nueve observaciones previas, dio por válidos 05 y 06 y condicionó 04 a mejoras de la validación de entradas.

La corrección de la lectura del texto original en la revisión 3, el código público, las explicaciones, las cinco versiones lingüísticas y la preparación de los archivos solo pasaron comprobaciones internas. Esta edición no ha recibido otra revisión independiente ni revisión académica o lingüística humana.

[← README](README.es.md)

<a name="pt-br"></a>

## Português (Brasil) · Registro de pesquisa

### 01 · 2026-12-26

Foram comparadas duas representações da não resposta. Registraram-se as informações a preservar e as questões em aberto. A linguagem ainda não foi implementada.

[design.md](docs/design.md#pt-br)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa escolheu o tema e o escopo da publicação. A sessão principal configurou o repositório, redigiu a documentação do projeto e fez as verificações. Uma sessão auxiliar com a mesma configuração elaborou o README em cinco idiomas. Houve apenas verificações internas. A revisão acadêmica independente e a revisão das traduções estão pendentes.

### 04–06 · 2026-12-27 · Transferência e correção de pressupostos, viabilidade conjunta e ordem das verificações

[Quais pressupostos um programa consegue verificar?](studies/04-06/README.pt-BR.md) · [check.py](studies/04-06/check.py)

Os exemplos reproduzem 1.792 casos de referência, chaves duplicadas e não registradas, os efeitos das correções, as indicações e a ordem das verificações. Essas simulações próprias não demonstram a necessidade de uma linguagem independente.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa definiu as perguntas e o escopo da publicação. O responsável pelo projeto da linguagem elaborou os experimentos, o código, as correções e as cinco versões e fez as verificações internas. Outro responsável com a mesma configuração cuida da coordenação da publicação e das verificações de integração.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

O mesmo revisor examinou o original e a revisão 2 em duas rodadas e recalculou resultados selecionados separadamente. Na primeira, impôs condições a 04 e 06 e recomendou limitar as conclusões de 05. Na segunda, confirmou a resolução das nove observações anteriores, aprovou 05 e 06 e condicionou 04 a melhorias na validação das entradas.

A correção da leitura do texto original na revisão 3, o código público, as explicações, as cinco versões linguísticas e a preparação dos arquivos passaram apenas por verificações internas. Esta edição não teve outra revisão independente nem revisão acadêmica ou linguística por pessoas.

[← README](README.pt-BR.md)
