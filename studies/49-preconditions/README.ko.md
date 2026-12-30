# 49 · 빠뜨린 전제를 실행 전에 찾을 수 있을까?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

같은 프로그램도 연구 계획에 따라 빠진 검사가 있을 수 있다. 연구 49에서는 Python으로 작성한 검사기와 SQLite로 표현한 wom 설계 후보가 같은 누락을 찾았다. 두 방식 모두 읽지 못한 프로그램도 있었다.

## 비교 조건

가상의 판본을 분석하기 전에 공통 자료(`origin=shared`), 판본(`edition=v1`), 분석 규칙(`policy=A` 또는 `B` 중 계획에서 정한 값), 승인 표시(`approval=yes`)를 확인해야 한다. 각 반환 경로에서 검사한 항목과 값이 계획과 정확히 같고 호출할 규칙도 맞아야 한다. 같은 검사를 반복해도 된다. 승인 표시가 실제 승인에 부합하는지는 이 정보로 판단할 수 없다.

## 49.1 · 한 줄이 빠지면

다음은 `A-drop_approval`이다. `need`는 항목과 값을 확인하고 `issue`는 지정한 규칙으로 계산을 요청한다. 이 코드는 문법 검사를 통과하지만 승인 표시를 확인하지 않는다. 두 검사기 모두 거절한다. 승인 표시가 필요 없는 별도 탐색 계획에서는 둘 다 같은 코드를 허용한다. 그 판정으로 실제 실행 권한이 생기지는 않는다.

```python
def report(row):
    need(row, 'origin', 'shared')
    need(row, 'edition', 'v1')
    need(row, 'policy', 'A')
    return issue(row, 'A')
```

## 49.2 · 무엇을 읽을 수 있었나

기본 44개 프로그램은 결함 32개와 정상 12개다. 두 계획에서 순서 변경과 중복, 분기, 검사의 누락·값 변경, 조기 반환, 잘못된 규칙 호출 등을 비교했다. `compile`은 Python 기본 컴파일이다. 연구 계획을 검사하지 않는다. 두 검사기는 같은 Python 구문 트리에서 조건이 거짓일 때와 참일 때의 경로를 함께 읽는다. Python은 집합을 비교하고 SQLite는 양방향 차집합을 검사한다. 두 방식의 결과가 같아 아래 세 단계는 각각 한 행으로 표시했다.

`basic`은 개별 호출을 읽는다. `expanded`는 묶음 호출도 읽는다. `unrolled`는 상수 목록을 도는 단순 반복문까지 읽는다. 범위 밖은 실행을 허용하지 않으며 결함을 찾아낸 것으로 세지 않는다.

| 단계 | 결함 거절 | 결함 허용 | 결함 범위 밖 | 정상 허용 | 정상 거절 | 정상 범위 밖 |
|---|---:|---:|---:|---:|---:|---:|
| compile | 0 | 32 | 0 | 12 | 0 | 0 |
| basic | 30 | 0 | 2 | 8 | 0 | 4 |
| expanded | 30 | 0 | 2 | 10 | 0 | 2 |
| unrolled | 32 | 0 | 0 | 12 | 0 | 0 |

## 49.3 · 추가 반례

기본 사례를 보고 판독기를 확장한 뒤 중간에 `break`가 있는 프로그램 4개를 추가했다. 정상 2개에서는 중단 조건이 성립하지 않는다. 결함 2개에서는 승인 검사 직전에 반복을 끝낸다. 두 검사기 모두 네 프로그램 전체를 범위 밖으로 분류했다.

## 한계

자작 모의 프로그램으로 실행 전 검사만 비교했다. Python 기본 컴파일에 검사를 추가한 효과와 입력 표현의 효과를 구분해야 한다. 두 검사기는 같은 판독기가 놓친 경로를 함께 놓칠 수 있다. 임의의 Python 프로그램, 실행 중의 결과, 사용자 행동이나 독립 언어의 필요성은 검증하지 않았다. 독립 언어를 구현한 실험도 아니다. 불완전한 자료에서 가능한 모든 경우에 공통인 답을 구하는 문제와 구별된다. 여기서는 미리 정한 경로의 요구 사항을 대조한다. 아래 논문의 SQL 보장이나 상태 최소화 정리를 가정하지 않는다.

## 재현

저장소 루트에서 Python 3.12로 실행한다. 생성한 소스를 컴파일하고 읽기만 한다. 예시 함수는 실행하지 않는다. check.py는 출력 전에 계산 결과 전체를 results.json과 대조한다. 줄바꿈은 LF와 CRLF를 허용한다. 그 밖의 차이가 있으면 결과를 출력하지 않고 종료 코드 1을 반환한다. `cases`는 기본 사례, `transfer`는 추가 사례다. 각 단계의 두 판정은 Python, SQLite 순이다. `aggregate`에서 `native`는 기본 컴파일이며 수치는 허용·거절·범위 밖 순이다. claims.json은 절별 결과 위치를 연결한다.

```sh
python -X utf8 -B studies/49-preconditions/check.py
```

[check.py](check.py) · [rules.sql](rules.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). 프로그램 실행 전 연구 전제 검사. 연구 49, 개정 1. 직접 만든 가상 자료와 코드다. 사용한 커밋을 함께 인용한다. 확실한 답 개념의 비교 문헌은 아래와 같다.

Leonid Libkin (2015). [SQL’s Three-Valued Logic and Certain Answers](https://doi.org/10.4230/LIPIcs.ICDT.2015.94). ICDT, LIPIcs 31, 94–109, p. 95 (3).

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

설계 담당이 사례 작성, 구현, 번역과 자체 검산을 맡았다. 같은 설정의 별도 검토자가 연구판의 프로그램과 판정을 대조했다. 공개용 실행 전 검사와 번역 전문은 별도 검토 범위다. 사람 감수와 사용성 평가는 없었다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

검토자가 연구판의 소스를 읽고 별도 판독기로 판정을 대조했다. 공개용 구성과 번역 전문은 그 뒤에 작성했다. 이 검토는 공개 승인과 별개다.

[첫 화면](../../README.ko.md) · [RESEARCH](../../RESEARCH.md#ko) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#ko)
