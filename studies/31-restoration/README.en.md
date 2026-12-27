# 31 · What does reinstating a version restore?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Deleting a version number from the initial record during a temporary exclusion can make its original eligibility impossible to recover. Keeping the initial record and the active exclusion separate lets us decide whether any eligible version remains in this example.

A fictional paper has 1–4 versions. A version qualifies if it has a standard abstract, contains the target phrase and was public by submission, including publication at that instant. Each version has 8 possible combinations of the three conditions. Across all 4680 catalogs, record up to the first two qualifying numbers in ascending order. Identifiers are fixed. Notices are trusted and arrive in order.

Compare a catalog in which neither version qualifies with one in which only the first qualifies. Deleting the stored number when the first version is excluded leaves both records empty. On reinstatement the first catalog has no qualifying version and the second has one. Reinstatement only lifts the exclusion. It supplies no evidence of original eligibility.

| Stage | Overwrite · ambiguous groups | Overwrite · histories in them | Preserve · ambiguous groups | Preserve · histories in them |
|---|---:|---:|---:|---:|
| 31.1 · Exclude one version | 0/45 | 0/18056 | 0/75 | 0/18056 |
| 31.2 · Reinstate it | 10/45 | 12272/18056 | 0/75 | 0/18056 |
| 31.3 · Exclude a different version | 20/62 | 40508/52352 | 0/182 | 0/52352 |

The numerator counts groups in which the same received record is compatible with both presence and absence, or histories in those groups. The denominator counts all groups or histories for that stage and method. The final stage includes the choice of a different version to exclude. These fractions do not estimate real error rates.

At most one version can be excluded at once, so the first two qualifying numbers cannot both be lost. If only one was recorded, it was the only qualifying version. The preserved record supports existence and the identification of one remaining version. The test does not establish an exact remaining count, simultaneous exclusions, reordered delivery or minimum storage with reinstatement. Existing tools handle the example. The need for a separate language remains open.

Run Python 3.12 from the repository root. Python enumerates catalogs and SQLite generates the same catalogs separately and groups them. Before printing, check.py compares the complete computed output with results.json. It accepts LF and CRLF line endings. Any other difference results in exit status 1 without printing the result. Each stage in claims.json points to two rows in overwrite and preserve order.

```sh
python -X utf8 -B studies/31-restoration/check.py
```

[check.py](check.py) · [restore.sql](restore.sql) · [results.json](results.json) · [claims.json](claims.json)

wom contributors (2026). Exclusion and reinstatement of versions. Study 31, revision 2. Original synthetic data and code in this repository. Include the commit used when citing.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer produced the synthetic inputs, implementation, translations and self-checks. A separate reviewer with the same settings checked the research revision. The packaged files and full translations form a separate review scope. No human review or user evaluation was conducted.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer identified the reinstatement assumption in an earlier account and recomputed all six rows of the revision. Packaging and full translations followed that review. It did not confer publication approval.

[Home](../../README.en.md) · [RESEARCH](../../RESEARCH.md#en) · [CITATION.cff](../../CITATION.cff) · [LICENSING](../../LICENSING.md#en)
