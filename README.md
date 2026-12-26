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

## 관련 연구

- [wom-research](https://github.com/MOW-Basoon/wom-research) · 사회과학 문헌의 주장을 여러 언어로 구현하고 비교한다.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · 논문 간 의미적 유사성과 인용 관계의 연관성을 연구한다.

[기여 방법](CONTRIBUTING.md#ko) · [이용 조건](LICENSING.md#ko) · [인용 정보](CITATION.cff) · [작업 지침](AGENTS.md)

### [01판 · 연구 기록](RESEARCH.md#ko)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

주 세션이 저장소 설정, 설계안 작성과 자체 검사를 맡았다. 같은 설정의 보조 세션 1개가 다섯 언어로 README 초안을 작성했다. 독립적인 학술 검토와 번역 감수는 아직 받지 않았다.
