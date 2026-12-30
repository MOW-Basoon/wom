# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom(옴)은 사회과학 연구의 측정 규칙과 추론에 필요한 전제를 표현하기 위해 설계 중인 프로그래밍 언어다. 문법은 미정이며 아직 실행기는 없다.

[전체 목록](INDEX.md) · [documents.tsv](documents.tsv)

## Metasociology 연구 프로그램 · 2/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.md) · 사회과학 논문의 측정 규칙을 여러 언어로 구현하고 같은 입력에서 결과가 달라지는 조건을 확인한다.
2. **wom** · 판단을 다시 검토할 수 있도록 측정과 추론의 전제, 결론과 근거를 함께 기록하는 언어를 설계한다.
3. [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.md) · 논문의 인용 관계와 의미 유사도를 비교하고, 인용 문맥에서 어떤 해석을 뒷받침할 수 있는지 연구한다.
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.md) · 사람이 말하고 쓰는 방식에 영향을 미치는 심리적·사회적 조건과 그 상호작용을 연구한다.

[연구 간 연결과 편집·검토 범위](RESEARCH.md#ko)

## 연구 자료

- [설계안](docs/design.md#ko)
- [정정 뒤에도 근거가 남는가](examples/03-corrections/README.md)
- [67–75 · 미리 물어볼 수 있는 것과 나중에 확인할 수 있는 것](studies/67-75/README.md)
- [반올림 전제를 거둬도 모형이 앞서는가](studies/rounding/README.md)

<details>
<summary>입문 예제</summary>

가상 조사에서 두 사람이 B를 지명했다. C도 B를 지명할 수 있었지만 C의 응답란은 비어 있다.

저장소 최상위에서 Python 3.12로 실행한다.

```sh
python -B examples/02-evidence/check.py
```

첫 번째 예제에서 C가 무응답이면 B가 받은 지명 수는 2회 또는 3회다. C가 아무도 지명하지 않았다고 답했다면 2회로 확정된다.

[응답과 근거를 넘길 때](examples/02-evidence/README.md) · [claims.tsv](examples/claims.tsv)

</details>

## 기록과 기여

[연구 기록과 AI 기여](RESEARCH.md#ko) · [인용](CITATION.cff) · [기여 방법](CONTRIBUTING.md#ko) · [이용 조건](LICENSING.md#ko) · [AI 작업 지침](AGENTS.md)

<details>
<summary>예제와 검사</summary>

- [04 · 식별 표시가 비었을 때, 언제 다시 물어야 할까?](examples/04-panel/README.md) · [claims.tsv](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)
- [04–06 · 전제는 어디까지 자동으로 확인할 수 있을까?](studies/04-06/README.md) · [check.py](studies/04-06/check.py)
- [31 · 제외했던 판본을 다시 포함하면 무엇이 복원될까?](studies/31-restoration/README.md) · [claims.json](studies/31-restoration/claims.json) · [check.py](studies/31-restoration/check.py)
- [34 · 규칙을 바꿔도 이전 판정을 쓸 수 있을까?](studies/34-transition/README.md) · [claims.json](studies/34-transition/claims.json) · [check.py](studies/34-transition/check.py)
- [49 · 빠뜨린 전제를 실행 전에 찾을 수 있을까?](studies/49-preconditions/README.md) · [claims.json](studies/49-preconditions/claims.json) · [check.py](studies/49-preconditions/check.py)

[보고서](examples/04-panel/REPORT.md#ko) · [같은 설문을 여러 언어로 비교](https://github.com/Metasociology/wom-research/blob/main/examples/01-advice/README.md) · [CI](docs/ci.md#ko)

</details>

<details>
<summary>기존 연구의 AI 기여</summary>

[기존 연구의 AI 기여](RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

[첫 화면과 색인](RESEARCH.md#ko) · OpenAI Codex `gpt-6.3-astra` (`high`) · 별도 검토 없음

연구자의 결정으로 저장소를 Metasociology로 옮겼다. OpenAI Codex `gpt-6.3-astra` (`ultra`)가 이전과 주소·인용 정보 갱신, 다섯 언어 문서 수정 및 자체 점검을 맡았다. 같은 설정의 보조 세션이 이전 전 링크를 조사했다. 연구 결과는 그대로다.

</details>
