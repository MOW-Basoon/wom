# wom

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**처음에 세운 가정 하나를 거두면 어떤 결론을 다시 검토해야 할까?**

wom(옴)은 사회과학 연구를 위해 설계 중인 프로그래밍 언어다. 무엇을 어떻게 측정했고 어떤 가정에서 어떤 결론을 내렸는지 코드에 남기려 한다. 가정이 바뀌면 다시 검토해야 할 결론을 컴퓨터가 짚어 주도록 하는 것이 목표다. 문법은 아직 정하지 않았고 실행기도 없다.

[전체 목록](INDEX.ko.md) · [documents.tsv](documents.tsv)

<a id="metasociology-연구-프로그램--24"></a>

## Metasociology의 두 번째 갈래

첫 번째 갈래인 wom-research에서 찾아낸 가정과 결론의 관계를 wom의 설계 사례로 삼는다. ‘처벌 건수가 줄었으니 잘못도 줄었다’는 추론에는 사람들이 예전만큼 자기 잘못을 인정한다는 가정이 숨어 있을 수 있다.

기존 언어로도 처벌 건수를 계산하고 가정을 코드에 남길 수 있다. 다만 연구마다 가정을 적는 방식이 다르면, 검토자는 매번 코드에서 그 가정이 어디에 쓰였는지부터 찾아야 한다. 사회과학 연구에 특화된 언어를 만들려는 이유가 여기에 있다. 어떤 관측과 가정에서 어떤 결론을 이끌어 냈는지 연구자들이 같은 방식으로 기록하고 확인할 수 있게 하려 한다.

사람들이 예전만큼 잘못을 인정한다는 가정을 거두면, ‘잘못이 줄었다’는 결론을 인용한 논문 중 어느 것을 다시 읽어야 할까? 이 질문은 세 번째 갈래인 Black Box et al.로 이어진다.

wom은 [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md#name-and-scope)에서 이름을 따왔다.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ko.md) · [wom 문제](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md) · [wom-research의 꼭지별 안내](https://github.com/Metasociology/wom-research/blob/main/INDEX.ko.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ko.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.ko.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.ko.md)

[편집·검토 기록](RESEARCH.md#ko-research-design)

## 판단의 근거와 위임의 범위

연구자가 분석을 AI에 맡기면, 다른 연구자의 분석을 검토할 때처럼 AI가 어떤 자료와 가정을 근거로 결론을 내렸는지 확인할 수 있어야 한다. AI가 그 결론에 따라 행동하려 할 때는 누가 어떤 일까지 맡겼는지도 따로 확인해야 한다.

- [설계 철학](docs/philosophy/README.ko.md)
- **사례 모음** · [LLM 제공사의 시스템 지침을 우회하려는 시도](cases/README.ko.md)
  - [제보 사례의 연구 윤리](cases/README.ko.md#ethics)
  - [사례 01 · 공결 신청을 둘러싼 다회차 탈옥 시도](cases/01/README.ko.md) · [대화 바로 보기](https://metasociology.github.io/wom/cases/01/ko.html)

## 연구 자료

- [설계안](docs/design.md#ko)
- [정정 뒤에도 근거가 남는가](examples/03-corrections/README.ko.md)
- [67–75 · 미리 물어볼 수 있는 것과 나중에 확인할 수 있는 것](studies/67-75/README.ko.md)
- [반올림 전제를 거둬도 모형이 앞서는가](studies/rounding/README.ko.md)

<details>
<summary>입문 예제</summary>

가상 조사에서 두 사람이 B를 지명했다. C도 B를 지명할 수 있었지만 C의 응답란은 비어 있다. B가 몇 번 지명됐다고 말할 수 있을까?

저장소 최상위에서 Python 3.12로 실행한다.

```sh
python -B examples/02-evidence/check.py
```

첫 번째 예제에서 C가 무응답이면 B가 받은 지명 수는 2회 또는 3회다. C가 아무도 지명하지 않았다고 답했다면 2회로 확정된다.

[응답과 근거를 넘길 때](examples/02-evidence/README.ko.md) · [claims.tsv](examples/claims.tsv)

</details>

## 기록과 기여

[연구 기록과 AI 기여](RESEARCH.md#ko) · [인용](CITATION.cff) · [기여 방법](CONTRIBUTING.md#ko) · [이용 조건](LICENSING.md#ko) · [AI 작업 지침](AGENTS.md)

<details>
<summary>예제와 검사</summary>

- [04 · 식별 표시가 비었을 때, 언제 다시 물어야 할까?](examples/04-panel/README.ko.md) · [claims.tsv](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)
- [04–06 · 전제는 어디까지 자동으로 확인할 수 있을까?](studies/04-06/README.ko.md) · [check.py](studies/04-06/check.py)
- [31 · 제외했던 판본을 다시 포함하면 무엇이 복원될까?](studies/31-restoration/README.ko.md) · [claims.json](studies/31-restoration/claims.json) · [check.py](studies/31-restoration/check.py)
- [34 · 규칙을 바꿔도 이전 판정을 쓸 수 있을까?](studies/34-transition/README.ko.md) · [claims.json](studies/34-transition/claims.json) · [check.py](studies/34-transition/check.py)
- [49 · 빠뜨린 전제를 실행 전에 찾을 수 있을까?](studies/49-preconditions/README.ko.md) · [claims.json](studies/49-preconditions/claims.json) · [check.py](studies/49-preconditions/check.py)

[보고서](examples/04-panel/REPORT.md#ko) · [같은 설문을 여러 언어로 비교](https://github.com/Metasociology/wom-research/blob/main/examples/01-advice/README.ko.md) · [CI](docs/ci.md#ko)

</details>

<details>
<summary>기존 연구의 AI 기여</summary>

[기존 연구의 AI 기여](RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

[초기 첫 화면과 색인](RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` (`high`) · 별도 검토 없음

연구자의 결정으로 저장소를 Metasociology로 옮겼다. OpenAI Codex `gpt-6.3-astra` (`ultra`)가 이전과 주소·인용 정보 갱신, 다섯 언어 문서 수정 및 자체 점검을 맡았다. 같은 설정의 보조 세션이 이전 전 링크를 조사했다. 연구 결과는 그대로다.

</details>
