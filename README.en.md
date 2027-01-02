<a id="wom"></a>
<h1 align="center">
  <a href="#logo">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wom-horizontal-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="assets/brand/wom-horizontal.svg">
      <img src="assets/brand/wom-horizontal.svg" alt="wom" width="255">
    </picture>
  </a>
</h1>

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

**If we withdraw one of our original assumptions, which conclusions do we need to revisit?**

We are designing wom as an **AI-friendly programming language for social science research**. The aim is to use one language for both sides of a research task. Researchers specify the question they are asking an AI system to investigate and what they authorize it to do. The AI returns an account of the data, measurements, assumptions and calculations behind its conclusion in a form people can check. The syntax is still open, and there is no runtime yet.

In the social sciences, researchers have long written analysis code in Python or R and used statistical software such as Stata, SPSS and SAS. They can use the R package [DeclareDesign](https://declaredesign.org/r/declaredesign/) to express a study design in code and test it through simulation. To model how agents influence one another as each follows its own rules, they can use a language such as [SDML](https://cfpm.org/sdml/).

When AI takes part in this work, it matters who made each judgment. A record of the data and assumptions researchers supplied and the actions they authorized lets people check which judgments the AI added, what evidence it used and what it actually did. That is why we are designing wom with AI in mind from the outset.

We study what social scientists need to express and which forms of expression AI can learn, combine and revise accurately and efficiently. Even for the same analysis, the way it is written may affect where AI makes mistakes and how much computation it takes to correct them. [Designing a language with AI learning and inference in mind](docs/design.md#en-expression)

[Full index](INDEX.md) · [documents.tsv](documents.tsv)

<a id="metasociology-research-programme--24"></a>

## Metasociology · Second line of research

In wom-research, our first line of research, we implement the same analysis in several languages and look for counterexamples where changing an assumption changes the conclusion. Comparing the implementations and counterexamples helps us decide what wom should record and in what form.

Consider the inference that fewer punishments mean fewer offenses. It may rest on the assumption that people are as likely as before to admit fault. We need to distinguish the likelihood of admitting an offense from the likelihood of being punished for it. Someone may admit an offense and go unpunished. Even if they deny it, other evidence may bring it to light.

Suppose an AI system produces the analysis above. Did the researcher assume that the likelihood of admitting fault had stayed the same, or did the AI add that assumption? We want researchers and AI systems to use the same rules to link observations, assumptions and conclusions. That would let people see who introduced each assumption and let a computer flag the conclusions to revisit if we withdraw it.

If we withdraw that assumption, which papers that cite the finding of fewer offenses should we revisit? That question leads to our third line of research, Black Box et al.

[Metasociology](https://github.com/Metasociology) · [The wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md) · [Topics in wom-research](https://github.com/Metasociology/wom-research/blob/main/INDEX.md)

[wom-research](https://github.com/Metasociology/wom-research/blob/main/README.md) · **wom** · [Black Box et al.](https://github.com/Metasociology/black-box-et-al/blob/main/README.md) · [Words & Conditions](https://github.com/Metasociology/words-and-conditions/blob/main/README.md)

[Editorial and review record](RESEARCH.md#en-ai) · OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) · Scope and terminology, editing and self-checks, separate review, coordination and publication checks

## Verification and delegated authority

Suppose an AI system asked to analyze punishment records recommends changing the criteria for punishment. People need to be able to check the reasoning behind that recommendation. Before making any change, a program that receives the recommendation must separately check whether a person authorized that change. The record should distinguish what the AI recommended from what, if anything, actually changed.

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

<a id="logo"></a>

## The name and the logo

<img align="right" src="assets/brand/wom-symbol.svg" width="88" height="88" alt="A winking retriever">

The name wom comes from [*Widesider of Modernity*](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md#name-and-scope).

I chose a retriever because I love these dogs. I hope people and AI will come to care for one another and become as indispensable to each other as a person and their faithful dog.

The retriever’s smile traces a `w`, its round nose an `o`, and its floppy ear an `m`. The `>` and `-` form a wink that looks like a command prompt.

[Symbol](assets/brand/wom-symbol.svg) · [Horizontal logo](assets/brand/wom-horizontal.svg) · [Wordmark](assets/brand/wom-wordmark.svg) · [Design credits](RESEARCH.md#en-logo)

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
