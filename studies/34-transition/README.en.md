# 34 · Can a decision survive a change in correction rules?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Reversing the permitted order of corrections can produce two answers from the same record. Study 34 compares what can be transferred to a new rule before and just after the first correction.

## Synthetic data and decision

For a hypothetical article version, record whether it has a standard abstract (R), matches the target phrase (P) and was public by receipt (T), in that order. Simultaneous publication counts. False is 0, true is 1 and only 111 passes. There are 8 states. The first correction may assign either value to any field, including its current value. The first field restricts the second correction. Encoding permissions from the least significant bit in the order RR, RP, RT, PR, PP, PT, TR, TP, TT gives 512 tables. For example, PT permits correcting T after P.

## 34.1 · Before the first correction

Under the old table, states with identical current and permitted future decisions receive the same code. Transfer is possible if each old code determines a single new code. Count a pair of distinct fields if at least one order is allowed. For example, either RP or PR is enough to count R and P as a pair. Transfer works for all initial records if and only if the new table adds no such pair. The direction still matters when authorizing an actual correction.

Of 261632 ordered pairs of distinct tables, 140096 meet this condition. Of these, 120925 can lose the guarantee for some first field and value. The guarantee survives every possible first correction in 19171 pairs. Python separately found 31232 pairs with identical numeric initial codes under this numbering.

## 34.2 · Just after the first correction

Keep only the first field and assigned value, the current decision and all subsequent answers permitted by the old table. Discard the original state and initial code. With a first value of 0, correcting another field still yields a failure. Only newly permitting the same field breaks the guarantee. With a first value of 1, the result of correcting that field again is already determined. Only newly permitting a different field breaks the guarantee. Both values are covered exactly when the new row adds no action after that first field.

There are 3 choices of first field × 8 old rows × 8 new rows, giving 192 rows. Neither value is guaranteed in 21 rows, only 1 in 27, only 0 in 63 and both in 81. Row bits run from least significant to most significant in R, P, T order.

## 34.3 · Reversing the order

Old table 32 allows only PT and new table 128 only TP. Transfer works before the first correction. T1 sets T to true. The old table then permits no next action, so both records retain only a failure. Applying P1 under the new table separates the outcomes.

| Initial RPT | After T1 | Old record | After P1 | Decision |
|---|---|---|---|---|
| 000 | 001 | 0 | 011 | 0 |
| 100 | 101 | 0 | 111 | 1 |

## Limits

The version, both tables, the corrected field and its value are taken as accurate. Individual records may transfer even if the guarantee fails. Recovery of past decisions, actual authorization, longer histories and user benefit were not tested. Existing tools can compute this model. The need for a separate language is unproven.

## Reproduction

Run from the repository root with Python 3.12. Python applies corrections to states. SQLite constructs the possible states immediately after correction separately. The two methods compare rows and transition totals. Before printing, check.py compares the complete computed output with results.json. It accepts LF and CRLF line endings. Any other difference results in exit status 1 without printing the result. The paths in claims.json locate the results for each section.

```sh
python -X utf8 -B studies/34-transition/check.py
```

[machine.py](machine.py) · [transfer.py](transfer.py) · [check.py](check.py) · [step.sql](step.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Changes to correction rules and record transfer. Study 34, revision 1. Original synthetic data and code. Cite the commit used.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer created the data, implemented the experiment, translated the text and ran self-checks. Another reviewer with the same settings checked the research revision. Assembly for publication and full translations have a separate verification scope. No human review or user evaluation took place.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer identified the timing issue and recomputed the transition counts and conditions for each assigned value in the revision. Assembly for publication and full translations came later. This review did not authorize publication.

[Home](../../README.en.md) · [RESEARCH](../../RESEARCH.md#en) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#en)
