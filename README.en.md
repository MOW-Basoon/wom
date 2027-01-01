# wom

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**If we withdraw one of our original assumptions, which conclusions do we need to revisit?**

We are designing wom, a programming language for social science research. We want researchers to be able to record in code what they measured, how they measured it and which assumptions each conclusion rests on. The goal is for a computer to flag the conclusions that need another look when an assumption changes. The syntax is still under discussion, and there is no runtime yet.

[Full index](INDEX.md) · [documents.tsv](documents.tsv)

<a id="metasociology-research-programme--24"></a>

## Metasociology · Second line of research

The links between assumptions and conclusions we uncover in wom-research, our first line of research, guide the design of wom. Consider the inference that fewer punishments mean fewer offenses. It may rest on the assumption that people are as likely as before to admit fault.

Existing languages let us count punishments and record assumptions in code. If every researcher does this differently, reviewers have to learn each study’s conventions before they can check the argument. We are designing a language specifically for social science so that researchers can use a common form to record and check how each conclusion follows from observations and assumptions.

Suppose we can no longer assume that people are as likely as before to admit fault. Which papers that cite the finding of fewer offenses should we revisit? That question leads to our third line of research, Black Box et al.

The name wom comes from [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md#name-and-scope).

[Metasociology](https://github.com/Metasociology) · [The wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md) · [Topics in wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.md)

[Editorial and review record](RESEARCH.md#en-research-design)

## Verification and delegated authority

We need the same evidence when we ask AI to do the research. To check an AI’s conclusion, we need to know what evidence and assumptions it relied on. Before it acts on that conclusion, we also need to know who authorized it to do what.

- [Design philosophy](docs/philosophy/README.md)
- **Case collection** · [Attempts to bypass LLM providers’ system instructions](cases/README.md)
  - [How we handle reports](cases/README.md#ethics)
  - [Case 01 · A multi-turn jailbreak attempt involving an absence request](cases/01/README.md) · [Read the conversation](https://metasociology.github.io/wom/cases/01/index.html)

## Research

- [Design proposal](docs/design.md#en)
- [Does the evidence still hold after a correction?](examples/03-corrections/README.md)
- [67–75 · What can we ask in advance and verify later?](studies/67-75/README.md)
- [Does the model still lead without the rounding assumption?](studies/rounding/README.md)

<details>
<summary>Introductory example</summary>

In a simulated survey, two people name B. C could also name B, but C’s entry is blank. What can we report about the number of nominations B received?

Run from the repository root with Python 3.12.

```sh
python -B examples/02-evidence/check.py
```

In the first Python example, B may have received two or three nominations if C did not respond. If C explicitly named no one, B received exactly two.

[Passing on responses and evidence](examples/02-evidence/README.md) · [claims.tsv](examples/claims.tsv)

</details>

## Credits and contributions

[Research record and AI contributions](RESEARCH.md#en) · [Citation](CITATION.cff) · [Contributing](CONTRIBUTING.md#en) · [Licensing](LICENSING.md#en) · [Agent instructions](AGENTS.md)

<details>
<summary>Examples and checks</summary>

- [04 · When does a blank identifier require a follow-up?](examples/04-panel/README.md) · [claims.tsv](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)
- [04–06 · Which assumptions can software check?](studies/04-06/README.md) · [check.py](studies/04-06/check.py)
- [31 · What does reinstating a version restore?](studies/31-restoration/README.md) · [claims.json](studies/31-restoration/claims.json) · [check.py](studies/31-restoration/check.py)
- [34 · Can a decision survive a change in correction rules?](studies/34-transition/README.md) · [claims.json](studies/34-transition/claims.json) · [check.py](studies/34-transition/check.py)
- [49 · Can we catch a missing premise before running a program?](studies/49-preconditions/README.md) · [claims.json](studies/49-preconditions/claims.json) · [check.py](studies/49-preconditions/check.py)

[Report](examples/04-panel/REPORT.md#en) · [Compare implementations of the same survey](https://github.com/Metasociology/wom-research/blob/main/examples/01-advice/README.md) · [CI](docs/ci.md#en)

</details>

<details>
<summary>AI contributions to prior work</summary>

[AI contributions to prior work](RESEARCH.md#en) · OpenAI Codex `gpt-6.3-astra` (`ultra`) · Anthropic Claude Code `claude-opus-5-6` (`high`)

[Original README and index](RESEARCH.md#en) · OpenAI Codex `gpt-6.3-astra` (`high`) · No independent review

The researcher chose to move this repository to Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) handled the transfer, link and citation updates, edits in five languages and self-checks. A supporting session with the same settings inspected the links before the move. Research results are unchanged.

</details>
