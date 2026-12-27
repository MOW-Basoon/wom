# Passing on responses and evidence

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Three synthetic surveys illustrate what the next analyst needs to reproduce a result. These are design examples under review. Run the following command from the repository root with Python 3.12 and its standard library.

```sh
python -B examples/02-evidence/check.py
```

```text
1  no_reply={2,3}  explicit_none={2}
2  total=54  B_alone=3  BC_mutual=1  both=0
3  increased=yes  change_pp={+20,+40}  exact_needs=B
```

1. Two people have already named B. In this CSV example, both a missing response from C and an explicit choice of nobody leave an empty cell. Keeping a separate response flag preserves the distinction. B may receive 2 or 3 nominations in the first case and exactly 2 in the second.

2. Each of four people may name at most one other person. Only the total of two nominations is known. Of 54 possible configurations, B leads outright in 3 and B and C name one another in 1. Both conditions hold in 0 configurations. Reciprocal nominations use both votes and create a tie.

3. One of five people previously answered yes. The later responses are (0, 1) on form A and (0, 0, 1) on form B. The share increased regardless of whether each form codes yes as 0 or 1. The change is +20 or +40 percentage points. Only the coding of B is needed to determine which.

Each line describes a separate survey. A and B in the third example are forms. Counts of possibilities do not give probabilities. These examples establish neither a need for a separate language nor time savings for researchers.

[Code](check.py) · [Design proposal](../../docs/design.md#en) · [Research record](../../RESEARCH.md#en) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#en)

The data and code were created for these examples. Cite the example number and the commit used. [wom contributors (2026)](../../CITATION.cff) · [Claim index](../claims.tsv)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data, code and five editions and ran the checks. A separate reviewer with the same settings is responsible for checking the examples and documentation links in this revision.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

A separate reviewer recalculated key results for the earlier drafts of 02 and 03 and compared the five editions of 03. Integration and wording changes followed that review. No human scholarly review, translation review or user study was conducted.
