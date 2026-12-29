# Does the model still lead without the rounding assumption?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

A model can retain its lead even when the evidence cited for it needs to change. R and Julia perform binary floating-point operations in the same order here. Their agreement shows reproducibility across these environments. It does not independently establish the validity of the arithmetic.

## Which labels change?

Table 4 of the paper below reports accuracy for 2004, 2005 and 2006 as 56% and 69%, 60% and 70%, and 50% and 72%, respectively. We use 200 simulated articles per year. The first value is for always predicting the majority class in the training data. The second is for the model. We chose the example because several integer counts can yield the same printed percentages.

For the first year, assume the training majority was cited. Count only citations made within 3 years of publication. We change the labels of 12 articles initially classified correctly as uncited because citations within the window were discovered later. Predictions stay fixed. Initially the model got all P cited articles and T articles in total right, outperforming both constant predictions. The corrected counts are

- Model  `T − 12`
- Always cited  `P + 12`
- Always uncited  `188 − P`

The model retains a strict lead over both baselines exactly when T − P > 24. We did not establish that any citations were missed or how the authors computed their scores.

## Which evidence still supports the claim?

Assume the same display function never decreases as the number correct rises. If 113 yields 57%, P for the printed 56% can be at most 112. Under rounding to the nearest integer, T for 69% must be at least 137. The gap is at least 25, guaranteeing a lead.

Withdraw the rounding assumption and that response alone no longer suffices. If a response of 68% for 136 was already available, citing both responses recovers the lower bound. Otherwise withhold judgment. A later reply supports a citation to both responses. Reinstating the assumption without a new reply supports citing the first response and the reinstated assumption.

Conversely, if 113 gives 56% and 137 gives 69%, a tie at 125 correct after correction is possible. This counterexample defeats the guarantee without identifying the original counts.

We report a lead only if it holds in every case compatible with the replies and active assumptions. Reporting a tie witness requires both direct responses. Otherwise we withhold judgment. A possible tie can prevent a guarantee even before we have the evidence needed to cite that tie.

## What counts as one record?

We used 5 generators. Three handle exact halfway cases by rounding up, down or to even. Two divide first. The recipient also allows other nondecreasing functions. We use all 16 subsets of responses at 113, 114, 136 and 137. When active, the rounding assumption limits the discrepancy to 0.5 percentage points.

| Before and after withdrawal | Occurrences | Distinct observations |
|---|---:|---:|
| Starting records | 80 | 32 |
| Initially decided | 36 | 20 |
| Same tie witness retained | 4 | 4 |
| Lead retained with revised support | 16 | 8 |
| Lead now withheld | 16 | 8 |

To count distinct observations, we ignored generator names and matched response positions, values and the status of the assumption. Both columns describe the same data. Of 160 branches with one further response, 20 already had a decision. Of the 140 pending, 40 were resolved and 100 remained pending. The 240 histories, including branches without another response, do not estimate real frequencies.

We prefer fewer responses, breaking ties by earliest position. We omit the assumption if unnecessary. The 10,240 proposals combine generators, subsets received and cited, assumption status and use, and either a guaranteed lead or the specified tie. Only 207 sufficed. Among rejected proposals, 1,585 had the right answer but cited unavailable responses or lacked adequate support.

## What can be reproduced?

For the full output sequence, candidate count pairs across all years and the first-year lead, we checked predictions from probes (1, 3, 115), (1, 3, 29) and (1, 29) respectively against full calculations. In both languages, two formulas starting with the error rate differed from ties-to-even at 85 and 91. The 4 full-sequence misclassifications share one pattern. The candidate pairs and lead were correctly identified. The probes need revalidation for new implementations.

From the repository root the first command checks decisions and evidence with Python 3.12 and SQLite and reconstructs the reference columns. Use the second only with Rscript 4.6.2 and Julia 1.13.6 on PATH. It directly checks 201 rows and 7 output columns per runtime. Default automated checks omit the second command.

```sh
python -X utf8 -B studies/rounding/check.py
python -X utf8 -B studies/rounding/check.py --native
```

A missing or different saved result causes failure. The index covers evidence changes, proposed citations and arithmetic, in that order. We did not assess input authenticity, user time or error rates, or the need for a separate syntax. Existing tools could express the scope and check the cited evidence.

[claims.json](claims.json) · [results.json](results.json) · [Python](check.py) · [SQLite](bounds.sql) · [SQL](support.sql) · [ports.py](ports.py) · [R](counts.R) · [Julia](counts.jl)

## Source and contributions

Dani Yogatama, Michael Heilman, Brendan O’Connor, Chris Dyer, Bryan R. Routledge & Noah A. Smith (2011). [Predicting a Scientific Community’s Response to an Article](https://aclanthology.org/D11-1055/). *EMNLP*, 594–604, §2.2, §5.3.

wom contributors (2026) · [CITATION.cff](../../CITATION.cff) · [LICENSE](../../LICENSE) · [LICENSING](../../LICENSING.md#en)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

The researcher requested a comparison with existing tools. We constructed the simulated corrections and checks for this study. An OpenAI Codex Desktop session designed, implemented, translated and checked the work. A separate session using the same model reviewed earlier computations and corrections. Anthropic Claude Code identified the need to report distinct observations and the limits of shared arithmetic. Its review excluded the combined program and the five full texts. No human review. Separate review of this edition covers reproduction of the combined checks and comparison of meaning across the five texts.

[wom](../../README.en.md) · [RESEARCH](../../RESEARCH.md#en)
