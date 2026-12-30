# wom

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

wom is a programming language under development for expressing measurement rules and the assumptions behind inferences in social research. The syntax is still under discussion and there is no runtime yet.

[Full index](INDEX.en.md) · [documents.tsv](documents.tsv)

## Metasociology research programme · 2/4

1. [wom-research](https://github.com/Metasociology/wom-research/blob/main/README.en.md) · Implement measurement rules from social science papers in several languages and identify when the same inputs yield different results.
2. **wom** · Design a language that records assumptions behind measurement and inference alongside conclusions and evidence so that the reasoning can be checked again.
3. [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.en.md) · Compare citation links with semantic similarity between papers and examine which interpretations the context of a citation supports.
4. [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.en.md) · Study how psychological and social conditions interact to shape the ways people speak and write.

[Connections between studies and scope of editorial review](RESEARCH.md#en)

## Research

- [Design proposal](docs/design.md#en)
- [Does the evidence still hold after a correction?](examples/03-corrections/README.en.md)
- [67–75 · What can we ask in advance and verify later?](studies/67-75/README.en.md)
- [Does the model still lead without the rounding assumption?](studies/rounding/README.en.md)

<details>
<summary>Introductory example</summary>

In a simulated survey, two people name B. C could also name B, but C’s entry is blank. What can we report about the number of nominations B received?

Run from the repository root with Python 3.12.

```sh
python -B examples/02-evidence/check.py
```

In the first Python example, B may have received two or three nominations if C did not respond. If C explicitly named no one, B received exactly two.

[Passing on responses and evidence](examples/02-evidence/README.en.md) · [claims.tsv](examples/claims.tsv)

</details>

## Credits and contributions

[Research record and AI contributions](RESEARCH.md#en) · [Citation](CITATION.cff) · [Contributing](CONTRIBUTING.md#en) · [Licensing](LICENSING.md#en) · [Agent instructions](AGENTS.md)

<details>
<summary>Examples and checks</summary>

- [04 · When does a blank identifier require a follow-up?](examples/04-panel/README.en.md) · [claims.tsv](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)
- [04–06 · Which assumptions can software check?](studies/04-06/README.en.md) · [check.py](studies/04-06/check.py)
- [31 · What does reinstating a version restore?](studies/31-restoration/README.en.md) · [claims.json](studies/31-restoration/claims.json) · [check.py](studies/31-restoration/check.py)
- [34 · Can a decision survive a change in correction rules?](studies/34-transition/README.en.md) · [claims.json](studies/34-transition/claims.json) · [check.py](studies/34-transition/check.py)
- [49 · Can we catch a missing premise before running a program?](studies/49-preconditions/README.en.md) · [claims.json](studies/49-preconditions/claims.json) · [check.py](studies/49-preconditions/check.py)

[Report](examples/04-panel/REPORT.md#en) · [Compare implementations of the same survey](https://github.com/Metasociology/wom-research/blob/main/examples/01-advice/README.en.md) · [CI](docs/ci.md#en)

</details>

<details>
<summary>AI contributions to prior work</summary>

[AI contributions to prior work](RESEARCH.md#en) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

[README and index](RESEARCH.md#en) · OpenAI Codex `gpt-6.3-astra` (`high`) · No independent review

The researcher chose to move this repository to Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) handled the transfer, link and citation updates, edits in five languages and self-checks. A supporting session with the same settings inspected the links before the move. Research results are unchanged.

</details>
