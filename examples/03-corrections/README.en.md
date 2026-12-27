# Does the evidence still hold after a correction?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

A synthetic nomination survey shows when a late reply ends an assumption and what can still support an earlier conclusion.

Each of A, B, C and D may nominate at most one other person. Run the example from the repository root with the Python 3.12 standard library.

```sh
python -B examples/03-corrections/check.py
```

```text
two = yes open no conflict
C = -:2 A:2 B:3 D:2
tie = BAAB A=2 B=2
total = 0:no 1:no 2:open
```

1. A and D name B. B names nobody. C has yet to reply. Did B receive exactly two nominations? Treating C as naming nobody only while the reply is missing gives yes. Dropping that assumption leaves the answer open. If C then reports naming B, the temporary assumption expires and the answer is no. A separate record that still requires C to have named nobody would conflict with the reply.

2. Compare four possible replies from C. Naming nobody (-), A or D gives B two nominations. Naming B gives B three. We need C’s reply to settle the exact count, but B is already the sole leader.

3. In a separate case, BAAB lists the nominees chosen by A, B, C and D in that order. A and B each receive two nominations. “Exactly two” and “exactly two and the sole leader” are different questions.

4. Now only the total number of nominations is known. A correction from 0 to 1 still rules out two nominations for B, although the total supporting that conclusion has changed. With a total of 2, B may or may not have received both.

The example takes the scope of the assumption as input. It cannot infer that scope from the data or establish a need for a separate programming language. The syntax of wom remains open.

[Code](check.py) · [Design](../../docs/design.md#en) · [Research record](../../RESEARCH.md#en) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#en)

The data and code were created for these examples. Cite the example number and the commit used. [wom contributors (2026)](../../CITATION.cff) · [Claim index](../claims.tsv)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data, code and five editions and ran the checks. A separate reviewer with the same settings is responsible for checking the examples and documentation links in this revision.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

A separate reviewer recalculated key results for the earlier drafts of 02 and 03 and compared the five editions of 03. Integration and wording changes followed that review. No human scholarly review, translation review or user study was conducted.
