<a id="wom"></a>
<h1 align="center">
  <a href="#logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wom-horizontal-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/wom-horizontal.svg">
      <img src="assets/brand/wom-horizontal.svg" alt="wom" width="255">
    </picture>
  </a>
</h1>

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**처음에 세운 가정 하나를 거두면 어떤 결론을 다시 검토해야 할까?**

wom(옴)은 사회과학 연구를 위해 설계 중인 **AI 친화적인 프로그래밍 언어**다. 연구자는 AI에게 무엇을 알아내야 하는지, 어디까지 행동해도 되는지 알려 준다. AI는 어떤 자료를 썼고 무엇을 어떻게 측정했으며 어떤 가정과 계산을 거쳐 결론에 이르렀는지 사람이 검증할 수 있는 형태로 돌려준다. 연구자의 요청과 AI의 답을 같은 규칙에 따라 구조화하는 것이 목표다. 아직 문법은 확정하지 않았고 실행기도 없다.

사회과학 분야에서는 오래전부터 Python이나 R로 분석 코드를 짜고 Stata·SPSS·SAS 같은 통계 소프트웨어를 써 왔다. 연구 설계를 코드로 옮겨 모의실험으로 점검할 때는 R 패키지 [DeclareDesign](https://declaredesign.org/r/declaredesign/)을, 여러 행위자가 저마다의 규칙에 따라 서로 영향을 주고받는 과정을 모형화할 때는 [SDML](https://cfpm.org/sdml/) 같은 언어를 쓸 수 있다.

이런 연구에 AI가 참여하면 누가 어떤 판단을 했는지도 중요해진다. 연구자가 제공한 자료와 가정, AI에 허용한 행동을 기록해 두면 AI가 보탠 판단과 그 근거, 실제로 한 행동을 하나씩 대조할 수 있다. wom을 처음부터 AI 친화적으로 설계하는 이유다.

사회과학자가 연구에서 무엇을 표현해야 하는지, AI가 어떤 표현을 정확하고 효율적으로 배우고 조합하고 고칠 수 있는지를 함께 연구한다. 같은 분석이라도 표현 방식에 따라 AI가 실수하는 지점과 오류를 바로잡는 데 필요한 계산량이 달라질 수 있다. [AI의 학습과 추론을 고려한 언어 설계](docs/design.md#ko-expression)

[전체 목록](INDEX.ko.md) · [documents.tsv](documents.tsv)

<a id="metasociology-연구-프로그램--24"></a>

## Metasociology의 두 번째 갈래

첫 번째 갈래인 wom-research에서는 같은 분석을 여러 언어로 구현하고 가정을 바꾸면 결론이 달라지는 반례를 찾는다. 구현 사례와 반례를 대조하면서 wom에서 어떤 정보를 어떤 형식으로 남길지 구체화한다.

‘처벌 건수가 줄었으니 잘못도 줄었다’는 추론에는 사람들이 잘못을 저질렀을 때 이를 인정할 확률이 예전과 같다는 가정이 숨어 있을 수 있다. 이 확률과 잘못이 처벌로 이어질 확률은 구분해야 한다. 잘못을 인정해도 처벌받지 않을 수 있고, 부인해도 다른 증거로 잘못이 드러날 수 있다.

AI가 처벌 기록을 이렇게 해석했다면, 잘못을 인정할 확률이 그대로라는 가정은 연구자가 제시했을까, AI가 보탰을까? 연구자와 AI가 같은 규칙에 따라 관측과 가정, 결론을 연결해 적으면 누가 어떤 가정을 보탰는지 사람이 확인할 수 있다. 또 가정을 하나 거두었을 때 어떤 결론을 다시 검토해야 하는지 컴퓨터가 짚어 줄 수 있다.

이 가정을 거두면 ‘잘못이 줄었다’는 결론을 인용한 논문 중 어느 것을 다시 읽어야 할까? 이 질문은 세 번째 갈래인 Black Box et al.로 이어진다.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ko.md) · [wom 문제](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md) · [wom-research의 꼭지별 안내](https://github.com/Metasociology/wom-research/blob/main/INDEX.ko.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.ko.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.ko.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.ko.md)

[편집·검토 기록](RESEARCH.md#ko-ai) · OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) · 범위·용어 정리, 편집·자체 점검, 별도 문안 검토, 조율·게시 검증

## 판단의 근거와 위임의 범위

처벌 기록을 분석해 달라는 요청을 받은 AI가 처벌 기준을 바꾸자고 제안했다고 하자. 사람은 그 제안의 근거를 검토할 수 있어야 한다. 제안을 전달받은 프로그램은 기준을 실제로 바꾸기 전에 사람이 그 권한까지 맡겼는지 따로 확인해야 한다. AI의 제안 내용과 실제 변경 여부도 따로 기록해야 한다.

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

<a id="logo"></a>

## 이름과 로고

<img align="right" src="assets/brand/wom-symbol.svg" width="88" height="88" alt="한쪽 눈을 찡긋한 리트리버">

wom은 [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md#name-and-scope)에서 이름을 따왔다.

내가 좋아하는 리트리버를 wom의 상징으로 삼았다. 사람과 반려견이 서로의 곁을 지키듯, 사람과 AI도 서로를 아끼고 서로에게 꼭 필요한 존재가 되기를 바란다.

리트리버의 웃는 입매는 `w`, 동그란 코는 `o`, 늘어진 귀는 `m`이다. 한쪽 눈을 찡긋한 모습은 터미널의 명령 프롬프트를 떠올리게 하는 두 기호 `>`와 `-`로 그렸다.

[심벌](assets/brand/wom-symbol.svg) · [가로형 로고](assets/brand/wom-horizontal.svg) · [워드마크](assets/brand/wom-wordmark.svg) · [디자인 기록](RESEARCH.md#ko-logo)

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
