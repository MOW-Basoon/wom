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

## Related research

- [wom-research](https://github.com/MOW-Basoon/wom-research) · Compares implementations of claims from the social science literature across programming languages.
- [Black Box et al.](https://github.com/MOW-Basoon/black-box-et-al) · Studies the relationship between semantic similarity and citation links among scholarly articles.

[Contributing](CONTRIBUTING.md#en) · [Licensing](LICENSING.md#en) · [Citation](CITATION.cff) · [Working guidelines](AGENTS.md)

### [Edition 01 · Research record](RESEARCH.md#en)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The lead session set up the repository, drafted the design proposal and ran internal checks. One supporting session with the same settings drafted the README in five languages. Independent scholarly review and translation review are pending.
