# 67–75 · What can we ask in advance and verify later?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Can we reuse a finding after a correction? Its supporting records can change even when its value stays the same. And each pair of answers can be plausible without all three fitting together. We test both issues with simulated disclosure policies and nominations.

## 67·68 · What if a reply goes missing?

Checks S and N take the value 1 on success. There are 15 partitions of the original states z=2N+S by earlier records. Number the groups from 0 in order of first appearance and read their labels in state order as a four-digit base-4 number. Set S to pass if the target f is 0, or N if it is 1, even if it already passed. If bit 2z+f of policy p is set, report whether the two values now differ. Otherwise the recipient sees a withheld answer. There are 256 policies.

The recipient knows the policy. Disallow it if any message uniquely identifies a previously ambiguous original state. Whether the recipient also learns the target is fixed before constructing the table. An analyst unaware of the fixed partition can ask only whether an individual policy is allowed. Answers are exact and questions have equal cost. The goal is to reconstruct every decision. The weights 75·45·45·77 are positive and do not affect whether any new identification is possible.

| Target disclosed | Fixed minimum | Adaptive minimax | Fixed minimum with one missing position |
|---|---:|---:|---:|
| No | 5 | 4 | 7 |
| Yes | 6 | 6 | 12 |

We seek columns separating every pair of the 15 partitions. An adaptive split must work on both branches. Merge branches only when the sets remaining after a yes coincide. Without target disclosure, each of 4 fixed questions would need a 7-to-8 split. All such combinations distinguish at most 9 partitions. With disclosure, the only column types separating partition 20 from six particular alternatives are all different.

If the missing position is known and gives no clue, each pair must differ in at least two positions, which also suffices. Without disclosure, exhaustive branching ruled out length 6. With disclosure, each required type needs two positions. Losing an entire type such as policies 64·128·192 leaves partitions 20 and 1 indistinguishable. Examples use the lexicographically smallest ambiguous pair. Without disclosure, among 75 single flips in the chosen minimum fixed list, 36 produced another admissible record. Consistency guarantees neither truth nor anonymity.

[67](policies.py) · [68](policies.py)

## 69·70 · Reusing findings and explanations

Each of A, B, C and D nominates one other person or nobody. There are 256 assignments. A and D nominate B, and B nominates nobody. We initially impute no nomination for C’s missing answer, withdraw only that assumption, then observe C nominating B. Does B receive exactly two nominations (E)? Is B the unique leader (T)? A question is settled if all compatible assignments agree and left open if both truth values occur.

We varied the selected evidence and examples for each possible answer. Of 1248 reports, 6 reproduced the designated record. Including these, 73 preserved the set of possible answers and supplied examples consistent with all the data. An observation and an imputation for C have different origins even when equal.

Crossing 6 states of C with a change to at most one other response yields 78 inputs. Among 5694 comparisons, 1931 kept the same verdict. For a settled verdict, it suffices that the new data imply the earlier supporting constraints and admit an assignment. For an open verdict, it suffices that both earlier examples remain possible. These sufficient tests certified 328 comparisons. The other 1603 unchanged verdicts required further checking.

The supplement to 70 fixes one report per stage and question across 468 cells. Among 96 portfolios matched for counts of supporting items and examples, every increase from 40 certified cells to the maximum of 41 gained 5 and lost 4. Keeping all previously certified cells allowed at most 40.

[69](study-69/check.py) · [70](study-70/check.py) · [70-cost](study-70-cost/compare.py)

## 71·72 · Which question cited which record?

We combined earlier citation choices with specified changes including retention, reissue, withdrawal and replacement in 1728 cases, scoring two questions separately. Of 3456 cells, 1089 retained the verdict but lost at least one citation. Conversely, 84 changed verdict without losing a citation. All had empty original citation lists.

Permission to calculate and permission to cite differ. At the last stage G asks if B has at least two nominations. Citing ABC for G and BCD for T or swapping the lists gives identical counts per item. Forbidding only G to cite A has different effects. With three citations per question and changes to at most two permissions, among 2064 cases counts alone left the invalidated locations ambiguous in 1152. For E and T the list for E was fixed, so all 516 cases were resolved.

[71](study-71/check.py) · [72](study-72/check.py)

## 73·74 · Hidden answers and joint consistency

Allow all admissible responses again. V is visible. Only the researcher sees and uses H. D is excluded from the calculation, leaving every allowed value possible. At most two positions are H or D. For each assignment to H, the recipient varies D to derive the researcher’s verdict. Among 3456 single-question views, 762 did not identify a unique verdict. A recipient may be unable to verify a reported open verdict.

Check E, G and T with a common assignment to H. Suppose B nominates A, D nominates B and the answers of A and C are H. Each pair in “no, yes, no” is possible. But the first two answers require three nominations for B, so T must be yes. Crossing 1152 views with 27 verdict combinations gives 31104 cases, including 9 that passed every pairwise check yet were jointly impossible.

[73](study-73/check.py) · [74](study-74/check.py)

## 75 · Before changing the survey rules

Vary roster size from 4 to 6, the set of eligible nominators and the individual limit of 1 or 2. Must B be the unique leader with at least three nominations? Of 224 settings, 136 made the premise impossible. Of the rest, 44 upheld the implication and 44 had counterexamples. If A and D each nominate B and C, B nominates C and C nominates B, they tie at three. Comparing the vote counts for B and each rival jointly detected this tie. It cannot establish whether the declared limit is true.

[75](study-75/check.py)

## Reproduction and scope

Run from the repository root with Python 3.12 and its bundled SQLite. SQL cross-checks verdicts and combinations. Python solves the minimum question problems. Some steps read stored intermediate results, so their recomputation is checked as well. Matching source digests and full results produce JSON and exit status 0. A missing results file or a mismatch apart from line endings gives exit status 1 without printing results.

```sh
python -X utf8 -B studies/67-75/check.py
```

[check.py](check.py) · [claims.json](claims.json) · [results.json](results.json)

wom contributors (2026). Studies 67–75, revision 1. Original synthetic data and code in this repository. No survey sample or observation period. We did not evaluate truthful reporting, real frequencies, human time or the need for a separate language. Syntax and compiler remain undecided.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

One session handled design, implementation, drafts in five languages and self-checks. A separate session with the same model reviewed the underlying calculations and the correction to 67. The combined entry point and guide are in scope for a separate review with the same settings.

Anthropic Claude Code · `claude-opus-5-6` · `high`

Reviewed the underlying experiments and summaries and independently recalculated key results. That review did not cover the new combined runner or the five full texts. No human review.

[Home](../../README.en.md) · [RESEARCH](../../RESEARCH.md#en) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#en)
