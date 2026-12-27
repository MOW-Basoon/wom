# 04 · When does a blank identifier require a follow-up?

[한국어](README.md) · [English](README.en.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Did the proportion answering “yes” increase among people actually surveyed at both waves? At each wave the three rows are A, B and a person whose identifier is blank. The links for A and B are confirmed. Neither unidentified row belongs to A or B. The two rows may represent the same person or different people. This experiment assumes an external source can check that link.

**One correction changes the question we need to ask.** With 1 meaning “yes” at both waves, take `000 → 010`. If the two people differ, the two confirmed pairs give an increase of 1/2. If they are the same person, the increase is 1/3 among three pairs. We know there was an increase. Its size requires the link. Correcting just the last earlier response gives `001 → 010`. Now the change is 0 if the link holds. Even the direction requires clarification.

## Check the response and the code separately

`?` denotes nonresponse. A recorded 0 can mean “yes”. If 0 means “yes” at both waves and all three people match, `000 → 00?` permits −1/3 and 0. We subtract the earlier proportion from the later one. Imputing “no” gives −1/3. Filling in raw 0 gives 0. Withdrawing the imputation assumption retires the conditional question and leaves both original possibilities intact.

Each missing answer can independently be yes or no. An increase is confirmed if every possible difference is positive, refuted if all are at most 0 and open otherwise. In `000 → 01?` with 1 meaning “yes”, the increase is certain even without the link. The possible changes are 1/3, 1/2 and 2/3.

[panel.py](panel.py) · [paired.sql](paired.sql) · [compare.py](compare.py) · [questions.py](questions.py)

## Which fields did we ask for?

There are 729 assignments of 0, 1 or missing to 6 responses. Combining each with 8 assignments to the link and the 2 yes codes gives 5,832 cases. Python enumerated all missing responses. For each link hypothesis SQLite counted the difference in observed yes counts and nonresponses at each wave. Subtract the earlier missing count and add the later missing count to get the two endpoints. Dividing each integer in that span by the number of pairs gives the same set as enumeration. We take the union across link hypotheses.

Only the link and the two codes are available for follow-up. We do not collect missing responses. Give each assignment equal weight. The batch method picks the smallest sufficient set of fields before seeing any reply. The adaptive method picks the next field after each reply to minimize total checks. Ties favor the link, then the earlier and later codes. The unit is one field checked. The last two columns split the adaptive total.

| Goal | All fields | Minimum batch | Adaptive | Complete, 512 | With nonresponse, 5,320 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Increase | 17,496 | 13,536 | 8,880 | 784 | 8,096 |
| Point change or unresolved | 17,496 | 2,784 | 2,192 | 1,232 | 960 |
| All possible changes | 17,496 | 16,168 | 13,992 | 1,232 | 12,760 |
| Increase after imputation | 17,496 | 11,072 | 7,424 | 784 | 6,640 |
| Point change after imputation | 17,496 | 16,096 | 13,328 | 1,232 | 12,096 |

In 5,000 cases even knowing the link and both codes does not identify a single change. The option to report “unresolved” reduces the number of questions. With complete responses, the point change required more checks than the direction.

## After corrections and withdrawals

In the main edit grid we separately correct or fill the earlier answer for A and the later answer in the unidentified row. We withdraw B’s later answer when observed and swap the earlier answers of A and B only if they differ. Other experiments use different edits.

[updates.py](updates.py) · [library.py](library.py) · [preserve.py](preserve.py)

We separately corrected, supplied or withdrew a response, exchanged the earlier values for A and B, revised or withdrew link or coding evidence, withdrew imputation or renamed the record. Evaluating 5 goals separately on the same 66,096 edits gives 330,480 trials. These are dependent comparisons. We retired 11,664 evaluations tied to the withdrawn assumption. For the remaining 318,816, asking from scratch required 458,520 field checks. Keeping still-valid replies required 100,220, including 56,944 renewed checks on changed versions and 43,276 first requests.

Ignoring version changes gave 40,280 wrong answers. Another 16,816 matched the answer but lacked sufficient current evidence. The three methods below received the current data and notices. We applied the same selection rule to Python data and a JSON record carrying the same information. Answers and question order agreed. This comparison does not establish an advantage for the shared representation itself.

| Previously retained | Goal evaluations with a rebuild | Conditional outputs recomputed |
| --- | ---: | ---: |
| One answer and its supporting fields | 160,104 | 384,692 |
| Also mark conditions yielding that answer | 155,548 | 361,488 |
| Eight conditional outputs | 69,200 | 218,148 |

The first count covers evaluations that rebuilt at least one conditional output. The second counts the individual conditional outputs rebuilt for the planner. Even with eight outputs retained, 36,918 evaluations had the same final answer after rebuilding. That does not establish that all those computations could have been skipped in advance. We did not measure storage costs, validation costs or human time.

Of the 56,944 renewed checks under the original adaptive rule, 15,428 concerned the link, 13,964 the earlier code and 27,552 the later code.

**A smaller total can hide longer individual paths.** Suppose the earlier yes code is 0, the later code is 1 and the two unidentified people differ. After checking only the earlier code in `000 → 001`, correct the panel to `100 → 001`. Starting over requires only the later code. Keeping the earlier answer and breaking a tie in favor of the link prompts checks of both the link and the later code. This reversal occurred in 114 trials. [Preferring the fresh order on ties](priority.py) reduced this count to 0 and raised the total from 100,220 to 100,276. Originally only the later code had unchanged reissues. In a separate comparison of 174,960 version changes, reversals and unchanged reissues were equally frequent for each of the three fields. Each policy then required 99,616 checks.

## A shortcut that fails on the second edit

[chains.py](chains.py) · [notice.py](notice.py) · [complement.py](complement.py)

Suppose 1 means “yes” and the unidentified rows are known to be different people. In `000 → 001`, correcting the last later response to 0 leaves the two current pairs unchanged. If the link is then corrected to “same person”, the third pair matters. The old table incorrectly gives an increase. The actual change is 0. Among 8,560 trials where reuse was verified for one branch only, treating every branch as current gave 6,838 errors on a link correction and 4,598 on withdrawal of the link evidence.

For 116,640 version changes, naming the revised field alone led to 70,112 further checks. Always including the new value or a trusted transformation rule reduced follow-up checks to 13,072 in either case. This sent additional information on all 116,640 notices. Assuming every new version reverses the old binary value gave 13,632 errors.

Reversing both yes codes negates the set of possible changes in the original data. When imputing “no”, the new change equals (later respondent count − earlier respondent count) / number of pairs − change before reversal. Simple negation failed in 1,832 of 2,916 comparisons. Given the two respondent counts for each link hypothesis and the numerical results for four conditions, we reconstructed the other four.

## What if the full current table is unavailable?

Above, the recipient saw the entire corrected table. In the [patch experiment](patches.py) the recipient keeps only counts and the two separate unidentified responses, then learns that A’s earlier response was withdrawn. Panels `010 → 010` and `100 → 010` had the same summaries and all eight outputs. With different unidentified people and 1 meaning “yes”, the increase is refuted after withdrawal in the first panel and open in the second.

Replacing A’s earlier answer with a different symbol gave 1,458 edits under 8 conditions each. In 1,232 of 11,664 cases the same retained information permitted different verdicts on the increase. These are ambiguous cases, not observed errors. All results were recovered with either the trusted old value or one bit recording which of the two sorted earlier values belongs to A. Sort A and B’s replies in `0, 1, ?` order and use the first position on ties. This suffices for editing just A’s response at that wave among two fixed people.

**Design judgment.** Existing tools could select follow-up questions and checks here. We still had to define the population, trusted changes and treatment of withdrawn claims. A summary for group proportions cannot tell us who moved from “no” to “yes”. The experiment does not establish a need for a standalone language.

## Reproduction

Run the [entry point](check.py) in this folder. Tested with Python 3.12.10 and SQLite 3.49.1 using the standard library only. The default run covers the examples and initial questions. The full run adds corrections and transfer checks.

```sh
python -B check.py
python -B check.py --full
python -B crosscheck.py
python -B report.py
```

## Design, execution and checks

Imputing “no” assigns that meaning to a missing answer. We count fields checked and do not measure human time. Python and SQLite are compared on the same simulated data. The data and code are original examples. Cite example 04 and the commit used. [wom contributors (2026)](../../CITATION.cff) · [Apache-2.0 / CC BY 4.0](../../LICENSING.md#en)

[Sharing checks across goals](REPORT.md#en) · [Claim index](claims.tsv) · [RESEARCH](../../RESEARCH.md#en)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data and programs and compared the main text and supplement in full across all five languages. A separate reviewer with the same settings is responsible for replication and document checks in the integrated edition.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

For the previous draft this reviewer recalculated the first table and compared the definitions, first table and initial interpretation in five languages. Only the Korean text was read in full for the remaining sections and supplement. There was no human scholarly or translation review or user study. The syntax of wom remains open.
