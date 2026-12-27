# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom is a programming language being designed to make concepts, measurement rules and assumptions underlying inferences in social research explicit and open to verification. The syntax is still under discussion. There is no language implementation, interpreter or compiler yet.

[Design proposal](docs/design.md#en)

## Survey nonresponse and explicit non-nomination

In a survey asking whom respondents sought advice from, A names B and C. Counting how many people each respondent names requires distinguishing two records.

| Respondent | Response | Number of people named |
| --- | --- | --- |
| B | Explicitly reports seeking advice from nobody | 0 |
| C | No response | Unknown |

We cannot tell whom C would have named. We can still count A’s nomination of C. One design question is what assumption a researcher must state to count a missing response as zero.

This table is independent of any programming language. [Implementations in other languages](https://github.com/MOW-Basoon/wom-research/tree/main/examples/01-advice)

## Evidence and corrections

What changes if we record nonresponse separately? Which assumption expires when a late reply arrives? Two Python examples check possible outcomes and conflicting conditions.

[02 · Passing on responses and evidence](examples/02-evidence/README.en.md) · [03 · Does the evidence still hold after a correction?](examples/03-corrections/README.en.md) · [Claim index](examples/claims.tsv) · [Research record](RESEARCH.md#en)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data, code and five editions and ran the checks. A separate reviewer with the same settings is responsible for checking the examples and documentation links in this revision.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

A separate reviewer recalculated key results for the earlier drafts of 02 and 03 and compared the five editions of 03. Integration and wording changes followed that review. No human scholarly review, translation review or user study was conducted.

## [04 · When does a blank identifier require a follow-up?](examples/04-panel/README.en.md)

After a correction, when must we recheck a link between records or the two codes for “yes”? A synthetic survey separates the checks needed to establish an increase from those needed to quantify it.

[Sharing checks across goals](examples/04-panel/REPORT.md#en) · [Claim index](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data and programs and compared the main text and supplement in full across all five languages. A separate reviewer with the same settings is responsible for replication and document checks in the integrated edition.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

For the previous draft this reviewer recalculated the first table and compared the definitions, first table and initial interpretation in five languages. Only the Korean text was read in full for the remaining sections and supplement. There was no human scholarly or translation review or user study. The syntax of wom remains open.

## [04–06 · Which assumptions can software check?](studies/04-06/README.en.md)

Which conclusions need another look when coding changes or a late response arrives? Synthetic records let us compare how tools pass assumptions along, test joint possibilities in nominations and check survey codes again.

[check.py](studies/04-06/check.py) · [Research record and review scope](RESEARCH.md#en)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and publication scope. The language design lead devised the experiments, wrote and revised the code and five editions, and ran the self-checks. A separate lead with the same settings is responsible for release coordination and integrated checks.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

The same reviewer examined the original and revision 2 in two rounds, independently recalculating selected results. The first review set conditions for 04 and 06 and recommended narrowing 05. The second confirmed resolution of the nine earlier findings, passed 05 and 06 and made 04 conditional on input checks.

The raw input fixes in revision 3, public code, explanations, five language editions and packaging have only been self-checked. This edition has had no separate re-review or human scholarly or translation review.

## [31 · What does reinstating a version restore?](studies/31-restoration/README.en.md)

Deleting a version number from the initial record during a temporary exclusion can make its original eligibility impossible to recover. Keeping the initial record and the active exclusion separate lets us decide whether any eligible version remains in this example.

## [34 · Can a decision survive a change in correction rules?](studies/34-transition/README.en.md)

Reversing the permitted order of corrections can produce two answers from the same record. Study 34 compares what can be transferred to a new rule before and just after the first correction.

## [49 · Can we catch a missing premise before running a program?](studies/49-preconditions/README.en.md)

Whether a check is missing depends on the research plan. In study 49 a Python checker and a candidate rule for wom expressed in SQLite detected the same omissions. Some programs were beyond the reach of both checkers.

## [67–75 · What can we ask in advance and verify later?](studies/67-75/README.en.md)

Can we reuse a finding after a correction? Its supporting records can change even when its value stays the same. And each pair of answers can be plausible without all three fitting together. We test both issues with simulated disclosure policies and nominations.

## Related research

- [wom-research](https://github.com/MOW-Basoon/wom-research) · Compares implementations of claims from the social science literature across programming languages.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · Studies the relationship between semantic similarity and citation links among scholarly articles.

[Contributing](CONTRIBUTING.md#en) · [Licensing](LICENSING.md#en) · [Citation](CITATION.cff) · [Working guidelines](AGENTS.md)

### [Edition 01 · Research record](RESEARCH.md#en)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The lead session set up the repository, drafted the design proposal and ran internal checks. One supporting session with the same settings drafted the README in five languages. Independent scholarly review and translation review are pending.
