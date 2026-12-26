# 04–06 · Which assumptions can software check?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**Existing tools supported all three sets of checks.** Given a rule saying whether 0 or 1 means “yes”, a program can identify conclusions to revisit after a coding change. If the change leaves no trace, the same observations can support different answers. These comparisons did not identify a problem requiring a standalone language.

## Reproduce the results

Run from the repository root. Tested with Python 3.12.10, SQLite 3.49.1 and Node.js 24.14.0. No extra packages or external data are needed. The [runner](check.py) ends with `04-06 OK`.

```sh
python -B studies/04-06/check.py
```

The counts come from exhaustive enumeration of original synthetic cases. We did not measure researchers’ error rates or time. The experimenter supplied the assumptions. The examples leave wom syntax and implementation open.

## 04 · What gets lost when a survey changes hands?

[handoff.py](handoff.py) · [receiver.mjs](receiver.mjs) · [receiver.sql](receiver.sql)

We distinguished four quantities in one survey. These were the change among people responding at both waves, the difference in the proportion answering “yes” among respondents at each wave, the range of possible changes for the full roster and the result when imputing zero for missing responses after coding “yes” as 1 and “no” as 0. This assumes no “yes” for a missing response, regardless of what raw survey code 0 means. All differences are later minus earlier.

Two rosters × 8 coding combinations × 4 questions gave 64 reference records. For each we tested 5 valid variants, 11 missing fields one at a time, 11 single changes and 1 substitution of another question’s conditions. The shared and tool-specific names correspond one to one, so agreement under the same rules is expected. Each receiver got the same 1,792 pairs of raw texts for each naming scheme (shared, JavaScript and SQL). Counts are per receiver per scheme.

| Check | Valid accepted | Errors blocked | Errors accepted | Valid blocked |
| --- | ---: | ---: | ---: | ---: |
| Presence | 320 | 704 | 768 | 0 |
| Meaning | 320 | 1472 | 0 | 0 |
| Exact labels too | 128 | 1472 | 0 | 192 |

The meaning check treats `30d` and `P30D` as equivalent by stipulation and allows the display tag to change or disappear. Copying an erroneous value into the reference as well let all 704 errors through.

**Check names in the raw text first.** Both orders of `"window":"90d","window":"30d"` are rejected. Previously the last value overwrote the first, and receivers disagreed on unknown names. JavaScript now decodes names individually and SQLite counts rows from `json_each`. Both require flat JSON objects with string values for the reference and the input. Tests cover `\u0077indow` and `window` as well as the corresponding tool names `lookback` and `period`. All 18,432 duplicates and 1,152 unknown-key cases per scheme were rejected. Even harmless notes on the reference alone or on both sides are blocked. The same three zeros now come with a reason such as `unknown-key`, `missing-field` or `duplicate-key`.

**Repeated entry.** In both representations the numbers of stored values and places to correct one common code were 88/8 for separate copies, 40/2 for one source per tool and 20/1 for a shared source. Each of two tools receives 8 common and 3 question-specific fields for each of four questions. The initial experiment generated the four end conditions and the two intermediate conditions were calculated separately. This version runs all six. In each, 88 values reach the tools and 8 change.

### What changes after a correction?

[corrections.py](corrections.py)

For two people we varied one response, membership flag, form, code, imputation rule or label at a time. We ran the grid twice, fixing the initial earlier “yes” code at 1 and then 0. In each set of 176,256 comparisons the evidence changed 65,680 times, the numerical result or status 52,984 times and the verdict 34,024 times. Tracking only previous contributors missed 6,552 verdict changes. A late response can bring a new person into the analysis.

In the same 16 delivery sequences missing the final correction, a stale version index yielded 35 answers, 24 with wrong evidence and 8 with wrong verdicts. Requiring the versions specified in the current index yielded only 11 answers and neither error. The index must be accurate and complete. Swapping opposite codes preserved the “yes” total in 0/24, 8/32, 6/18 and 6/30 cases for group sizes (2,3), (3,3), (2,2) and (2,4), respectively.

## 05 · Can separate possibilities hold together?

[nominations.py](nominations.py)

No self-nomination is allowed. `-` means explicitly nominating nobody and `?` denotes nonresponse. We considered unrestricted totals, a specified exact total and an assumption replacing nonresponse with no nominations. A claim is confirmed if true in every feasible network, refuted if false in all, and unresolved if both are possible. An empty set signals conflicting assumptions.

X means B receives exactly two nominations, Y that B ranks first alone and Z that B and C nominate each other. With four nonrespondents, at most one nomination per person and exactly two overall, 54 networks are feasible. Y holds in 3 and Z in 1, with 0 satisfying both. Reciprocal nominations use both votes and force a tie. The last two columns count erroneous inferences of joint possibility from separate possibilities.

| People | Cap | Inputs | Feasible | X and Y | Y and Z |
| --- | ---: | ---: | ---: | ---: | ---: |
| 4 | 1 | 4375 | 2375 | 0 | 32 |
| 4 | 2 | 45056 | 16384 | 643 | 161 |
| 5 | 1 | 62208 | 29808 | 168 | 274 |

In A–E order, `?A??A` and `?-??-` give the same three verdicts with no total specified. A already has two nominations in the first, so B cannot lead alone with two. In the second B can. Keeping only the three verdicts, identities of nonrespondents and the additional condition leaves 2,100, 633 and 24,281 inputs indistinguishable for X with Y, Y with Z and A–D reciprocity, respectively. Adding individual count ranges leaves 0, 0 and 6,622. The 2,100 include every input in a group sharing a summary but differing in answers. The 168 above count actual inference errors.

Raising the cap from 1 to 2 on the same four-person records preserved all six verdicts for 2,375 feasible inputs. Another 200 became feasible and 1,800 remained inconsistent. On all 40,050 edits feasible before and after, the selection rule rechecked Y and both conjunctions involving Y. There is no evidence of savings for those three questions.

## 06 · Which code should we check first?

[questions.py](questions.py)

Observe the earlier “yes” count among 5 people and the later counts of code 1 on forms A (2 people) and B (3). Question 0 asks whether the “yes” proportion increased, 1 whether it now exceeds half, 2 whether A’s later proportion exceeds B’s and 3 the exact change in proportion. With the denominator fixed at 5, the fourth value in `answers()` stores the numerator, the integer difference in “yes” counts. Divide it by 5 to obtain the difference in proportions. With all three observed counts zero, “yes” codes (0,1) give two yeses on A alone. Codes (1,1) give none. Answers 0 and 2 reverse.

Count each coding combination once and stop when only one answer vector remains. There are 72 count triples × 9 states of code knowledge × 15 question sets, or 9,720 states. **The minimum cost is equal by definition because priority only breaks ties among equally costly choices.** The first check differed in 444 states. Question order mattered for 4 sets with A priority and 3 with B priority. The table compares planning for the whole set with the range across sequential orders. Units are total individual code checks across 288 cases starting with both codes unknown.

| Goals | Joint | A first | B first |
| --- | ---: | ---: | ---: |
| 0 + 1 | 336 | 336–368 | 336–352 |
| 0 + 2 | 352 | 368–376 | 368–384 |
| 1 + 2 | 336 | 336–384 | 336–336 |
| 0 + 1 + 2 | 368 | 368–400 | 368–384 |

With the same checker, CSV and JSON gave identical answers and check sequences. Processing the same four questions twice took 2,624 checks when starting fresh per question, 960 with reuse within each tool and 480 when carrying evidence across tools for the same form and version. When a reversal on A was marked by a new version, version-based reuse made 0 errors. Without a version signal, 496 of 1,152 answers after transfer were wrong. Both representations need evidence of the change.

## Design and review

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and publication scope. The language design lead devised the experiments, wrote and revised the code and five editions, and ran the self-checks. A separate lead with the same settings is responsible for release coordination and integrated checks.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

The same reviewer examined the original and revision 2 in two rounds, independently recalculating selected results. The first review set conditions for 04 and 06 and recommended narrowing 05. The second confirmed resolution of the nine earlier findings, passed 05 and 06 and made 04 conditional on input checks.

The raw input fixes in revision 3, public code, explanations, five language editions and packaging have only been self-checked. This edition has had no separate re-review or human scholarly or translation review.

[← wom](../../README.en.md) · [Research record and review scope](../../RESEARCH.md#en) · [Licensing](../../LICENSING.md#en)
