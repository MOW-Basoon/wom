# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom(옴)은 사회과학 연구에서 사용하는 개념과 측정 규칙, 추론의 전제를 명시하고 검증하기 위해 설계 중인 프로그래밍 언어다. 아직 문법을 확정하지 않았으며 인터프리터나 컴파일러 등 언어 구현체도 없다.

[설계안](docs/design.md#ko)

## 무응답과 명시적 비지명

조언을 구한 상대를 묻는 조사에서 A는 B와 C를 지명했다. 응답자별로 지명한 사람 수를 집계하려면 다음 두 기록을 구별해야 한다.

| 응답자 | 응답 | 지명한 사람 수 |
| --- | --- | --- |
| B | 아무에게도 조언을 구하지 않았다고 응답 | 0 |
| C | 무응답 | 알 수 없음 |

C가 누구를 지명했을지는 알 수 없지만, A가 C를 지명했다는 기록은 집계에 쓸 수 있다. 무응답을 0으로 처리하려면 어떤 가정을 명시해야 할까? 이 질문은 언어 설계에서 검토할 문제 중 하나다.

이 표는 특정 언어의 문법에 의존하지 않는 예다. [다른 언어로 구현한 예제](https://github.com/MOW-Basoon/wom-research/tree/main/examples/01-advice)

## 정정과 응답의 근거

무응답을 따로 기록하면 무엇이 달라질까? 어떤 가정이 늦은 응답과 함께 효력을 잃을까? 두 예제는 Python으로 가능한 경우와 서로 모순되는 조건을 확인한다.

[02 · 응답과 근거를 넘길 때](examples/02-evidence/README.md) · [03 · 정정 뒤에도 근거가 남는가](examples/03-corrections/README.md) · [주장 색인](examples/claims.tsv) · [연구 기록](RESEARCH.md#ko)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 설계 담당이 가상 자료와 코드, 다섯 언어 설명을 작성하고 실행해 대조했다. 같은 설정의 다른 검토자가 이 판본의 예제와 문서 연결을 별도로 검사하는 역할을 맡았다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

별도 검토자는 이전 초안의 02·03 주요 수치를 다시 계산하고 03의 다섯 언어 설명을 대조했다. 이번 문서 결합과 변경된 문구는 그 검토 이후에 작성했다. 사람의 학술·번역 감수와 사용자 평가는 없었다.

## [04 · 식별 표시가 비었을 때, 언제 다시 물어야 할까?](examples/04-panel/README.md)

응답이 정정되면 두 행이 같은 사람을 가리키는지, 두 시점의 ‘예’ 부호가 무엇인지 언제 다시 물어야 할까? 가상 조사에서 증가 여부와 정확한 변화량에 필요한 확인을 따로 센다.

[확인 항목을 공유한 보고서](examples/04-panel/REPORT.md#ko) · [주장 색인](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 설계 담당이 가상 자료와 프로그램을 작성하고 본문과 보충 보고의 다섯 언어 전문을 대조했다. 같은 설정의 다른 검토자가 결합판의 재현과 문서 대조를 맡았다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

이전 초안에서 첫 표를 다시 계산하고 다섯 언어의 정의·첫 표·첫 해석을 대조했다. 본문 후반과 보충 보고를 끝까지 읽은 언어는 한국어뿐이었다. 사람의 학술·번역 감수와 사용자 실험은 없었다. wom 문법은 미정이다.

## [04–06 · 전제는 어디까지 자동으로 확인할 수 있을까?](studies/04-06/README.md)

조사표의 부호가 바뀌거나 응답이 뒤늦게 확인되면 어느 결론을 다시 계산해야 할까? 합성 자료로 전제 전달, 지명의 공동 성립, 부호 재확인을 비교했다. 기존 도구에서 구현한 범위와 남은 한계를 함께 제시한다.

[check.py](studies/04-06/check.py) · [연구 기록과 검토 범위](RESEARCH.md#ko)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 언어 설계 담당이 실험·코드·수정·다섯 언어 작성과 자체 검산을 맡았다. 같은 설정의 별도 담당이 공개 범위 조율과 통합 검사를 맡는다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

같은 검토자가 원판과 개정 2를 두 차례에 걸쳐 검토하고 주요 수치를 별도 계산했다. 첫 검토에서 04·06에 조건을 달고 05의 결론 범위를 좁히도록 권고했다. 두 번째에는 기존 지적 9건의 해결을 확인했고 05·06을 통과로, 04를 입력 검사 보완 조건부로 판단했다.

개정 3의 원문 검사 수정, 공개 코드와 설명, 다섯 언어판과 파일 구성은 자체 검사만 했다. 이 판본의 별도 재검토와 사람의 학술·번역 감수는 없었다.

## 관련 연구

- [wom-research](https://github.com/MOW-Basoon/wom-research) · 사회과학 문헌의 주장을 여러 언어로 구현하고 비교한다.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · 논문 간 의미적 유사성과 인용 관계의 연관성을 연구한다.

[기여 방법](CONTRIBUTING.md#ko) · [이용 조건](LICENSING.md#ko) · [인용 정보](CITATION.cff) · [작업 지침](AGENTS.md)

### [01판 · 연구 기록](RESEARCH.md#ko)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

주 세션이 저장소 설정, 설계안 작성과 자체 검사를 맡았다. 같은 설정의 보조 세션 1개가 다섯 언어로 README 초안을 작성했다. 독립적인 학술 검토와 번역 감수는 아직 받지 않았다.
