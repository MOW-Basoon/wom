# 49 · Can we catch a missing premise before running a program?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Whether a check is missing depends on the research plan. In study 49 a Python checker and a candidate rule for wom expressed in SQLite detected the same omissions. Some programs were beyond the reach of both checkers.

## Conditions for comparison

Before analysing a simulated version, check shared data (`origin=shared`), the edition (`edition=v1`), the analysis rule (`policy=A` or `B` as specified by the plan) and an approval flag (`approval=yes`). On every return path, the checked fields and values must match the plan exactly, as must the rule to be called. Repeated identical checks are allowed. The flag cannot establish actual approval.

## 49.1 · One missing line

This is `A-drop_approval`. The function `need` checks a field against a value and `issue` requests a calculation under a given rule. The code compiles but omits the approval check. Both checkers reject it. Under a separate exploratory plan that does not require the flag, both allow the same code. This decision grants no actual permission to run it.

```python
def report(row):
    need(row, 'origin', 'shared')
    need(row, 'edition', 'v1')
    need(row, 'policy', 'A')
    return issue(row, 'A')
```

## 49.2 · What could the checkers read?

The initial 44 programs comprised 32 defective and 12 valid cases. The two plans covered reordered and repeated checks, branches, omissions, altered values, early returns and calls to the wrong rule, among other cases. The `compile` row shows ordinary Python compilation, which does not check the research plan. A shared reader extracts paths for the false and true branch conditions from the same Python syntax tree. Python compares sets and SQLite checks both set differences. The two checkers agreed, so each of the next three rows reports the result for either checker.

`basic` reads individual calls. `expanded` adds grouped calls. `unrolled` also handles a simple loop over a constant list of pairs. Unsupported programs are withheld and do not count as detected defects.

| Stage | Defective rejected | Defective allowed | Defective unsupported | Valid allowed | Valid rejected | Valid unsupported |
|---|---:|---:|---:|---:|---:|---:|
| compile | 0 | 32 | 0 | 12 | 0 | 0 |
| basic | 30 | 0 | 2 | 8 | 0 | 4 |
| expanded | 30 | 0 | 2 | 10 | 0 | 2 |
| unrolled | 32 | 0 | 0 | 12 | 0 | 0 |

## 49.3 · Further counterexamples

After extending the reader in response to the initial cases, we added 4 programs containing `break`. In the 2 valid cases the stopping condition never holds. In the 2 defective cases the loop stops just before the approval check. Both checkers classified all four programs as unsupported.

## Limits

Only pre-execution checks on purpose-built programs were compared. Adding a check to basic Python compilation and changing the input notation are separate interventions. Both checkers can miss a path omitted by their shared reader. We tested neither arbitrary Python nor runtime results, user behaviour or the need for a separate language here. No independent language was implemented. Certain answers concern what holds across possible completions of incomplete data. This example checks requirements on predefined paths. It assumes no general SQL guarantee from the paper below and uses no state minimisation theorem.

## Reproduction

Run at the repository root with Python 3.12. The script compiles and parses the generated sources without running the example functions. Before printing, check.py compares the complete computed output with results.json. It accepts LF and CRLF line endings. Any other difference results in exit status 1 without printing the result. `cases` contains the initial examples and `transfer` the later examples. Paired decisions are ordered Python, SQLite. In `aggregate`, `native` denotes compilation and counts are ordered allow, reject, unsupported. The paths in claims.json locate results by section.

```sh
python -X utf8 -B studies/49-preconditions/check.py
```

[check.py](check.py) · [rules.sql](rules.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Checking research premises before execution. Study 49, revision 1. Original synthetic materials and code. Cite the commit used. Background on certain answers follows.

Leonid Libkin (2015). [SQL’s Three-Valued Logic and Certain Answers](https://doi.org/10.4230/LIPIcs.ICDT.2015.94). ICDT, LIPIcs 31, 94–109, p. 95 (3).

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer wrote the examples, implemented the checks, translated the text and ran self-checks. A separate reviewer using the same settings checked the research programs and decisions. The standalone pre-execution example and full translations have a separate review scope. There was no human review or usability evaluation.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer read the research sources and checked decisions with a separately written reader. The publication package and full translations came later. This review did not authorize publication.

[Home](../../README.en.md) · [RESEARCH](../../RESEARCH.md#en) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#en)
