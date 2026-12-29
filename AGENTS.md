# wom · Working agreement

Browse [the index](INDEX.en.md) or read [documents.tsv](documents.tsv) at the same revision. Each row identifies one entry by its repository-relative directory. Follow the language column for the guide or, for a code-only example, the program. Optional columns point to a claim table or input and a check script. A blank field makes no assertion about coverage. Read the guide and dependencies before running code. Preserve document IDs and check all five routes after moving a file.

Start with [README](README.en.md), [contribution guidance](CONTRIBUTING.md#en), [research record](RESEARCH.md#en) and [licensing](LICENSING.md#en). Codex and Claude share these instructions.

Keep **wom** lowercase. Work on language design here. Use the research archive for existing implementations. Label every construct as proposed, specified or implemented. Avoid presenting illustrative notation as accepted syntax. Keep observations, transformations, claims and assumptions distinct. Test proposed rules with a worked case, an edge case and a counterexample.

Check [the design note](docs/design.md#en) against the [reference example](https://github.com/Metasociology/wom-research/tree/main/examples/01-advice). There is no wom runtime yet.

## 역할 전환 / Role assignment

- The researcher's latest assignment controls this task. Either tool can implement or review. A new assignment supersedes an old handoff. “역할 교대” swaps the last confirmed pair. Without a known pair, ask only which role is missing. A topic alone starts source mapping and analysis. Keep unpublished drafts in a local private directory. Never assume another model participated or send material to it without authorization.
- Check the worktree, branch, outstanding changes and existing PR before edits. Preserve other sessions' work. State scope, owner, plan and acceptance test. Coordinate one writer per file. Record changes of plan and what evidence prompted them.
- **Implementer** translates the claim and prepares reproducible examples. **Reviewer** works read-only on an identified revision, derives expectations independently, looks for counterexamples and reports evidence. Keep self-checks distinct from separate review. Reproduce findings before fixing. Human decisions and unresolved differences stay visible.
- At handoff give the topic, target commit, assigned roles, relevant files, commands, results, known limits and next question. Put public evidence in the research record or PR and keep unpublished notes outside Git. Never infer completion or approval.

## Publication

- Keep all five language editions aligned. Check field-specific terms, units, direction, uncertainty, examples and links. Leave unpublished drafts and private research material outside Git.
- For each revision identify the tool provider, tool, exact model ID, reasoning effort, role and scope of every lead, support and review session. Use verified settings, document any missing evidence, and separate self-checks from external review. Reflect this in each summary and the research record. Record model identifiers unchanged in every language.
- Protect personal identifiers, private communications, authentication details, access paths and restricted source texts. Preserve scholarly citations. Check licenses, the public diff, author information, branch state and links before publishing. Respect the researcher's review and release instructions.

## Reproducing examples 02 and 03

Use [claims.tsv](examples/claims.tsv) from the repository root. Version 1 is UTF-8 TSV with a header, one claim per row and no missing fields. Use the claim ID and the numbered item in the matching example README. The module column names the function in the source file. Input and assumptions describe the fixed synthetic case. Run the execute column with Python 3.12 and assertions enabled. Compare its output with the expected result and the limit in the same row. The SHA-256 identifies the script bytes. A failed assertion means the expected behavior was not reproduced. No external data or packages are required. Keep the scope and review history in [RESEARCH](RESEARCH.md#en). Cite [wom contributors](CITATION.cff), example ID and commit.

## Reproducing example 04

[Panel claims](examples/04-panel/claims.tsv) uses the same ten fields as the earlier index. Here module is the script containing the calculation. Its bytes are identified by sha256. Run execute from the repository root with Python 3.12 and SQLite available through the standard library. The basic command ends with `04 core OK`, the full one with `04 full OK`. See the [supplement](examples/04-panel/REPORT.md#en) for the distinction between field counts and reports. The simulated data and programs are local to this example.

## Study 31

Read [the study](studies/31-restoration/README.en.md) and [claims.json](studies/31-restoration/claims.json). Schema 1 uses one claim per stage. The two zero-based array paths select overwrite and preserve rows in that order. Check SHA-256 values for the three named files. From the repository root run `python -X utf8 -B studies/31-restoration/check.py` with Python 3.12. The script compares its full output with [results.json](studies/31-restoration/results.json) before printing. It accepts LF or CRLF and exits with status 1 on a mismatch. Keep the initial record and the active exclusion separate. A restoration never certifies eligibility. No additional packages or network access are needed.

## Study 34

Read [the study](studies/34-transition/README.en.md) and [claims.json](studies/34-transition/claims.json). Schema 1 maps each claim ID to JSON Pointer paths in [results.json](studies/34-transition/results.json). Verify the five SHA-256 entries. Run `python -X utf8 -B studies/34-transition/check.py` from the repository root with Python 3.12. The script compares its full output with [results.json](studies/34-transition/results.json) before printing. It accepts LF or CRLF and exits with status 1 on a mismatch. Preserve the direction of each permission and distinguish before from after the first correction. No additional packages or network access are needed.

## Study 49

Read [the study](studies/49-preconditions/README.en.md) and [claims.json](studies/49-preconditions/claims.json). Schema 1 links claims to JSON Pointer paths in [results.json](studies/49-preconditions/results.json). Verify the three SHA-256 entries. Run `python -X utf8 -B studies/49-preconditions/check.py` from the repository root with Python 3.12. The script compares its full output with [results.json](studies/49-preconditions/results.json) before printing. It accepts LF or CRLF and exits with status 1 on a mismatch. Only the fixed generator is in scope. Do not execute the generated examples. Keep unsupported cases distinct from detected defects. Both checks share a path reader. No additional packages or network access are needed.

## Public checks

Run `python -X utf8 -B tools/verify_public.py all` from the repository root. Read [the scope](docs/ci.md#en) and keep the indexes and saved results aligned. When adding an example or study, include it in the reproduction checks.

## Studies 67–75

Start with the [research note](studies/67-75/README.en.md) and [claims.json](studies/67-75/claims.json). In schema 1 each id has a program and JSON Pointer paths into [results.json](studies/67-75/results.json). Source file SHA-256 values refer to LF checkouts. Verify trusted revision and inputs separately. Run `python -X utf8 -B studies/67-75/check.py` from the repository root using Python 3.12 with SQLite. The entry point runs the ten calculations locally. Only the combined entry point compares all recomputed results before printing JSON. LF and CRLF are equivalent for the results file. A missing or different result returns exit status 1. Intermediate results 69, 70 and 70-cost are also inputs to subsequent checks. Distinguish a missing reply from a wrong one, a finding from its citations and a withheld verdict from uncertainty about a verdict. No new syntax or compiler is specified.

## Rounding and evidence

Use the [guide](studies/rounding/README.en.md) and [claim index](studies/rounding/claims.json). Match each claim to the listed JSON Pointer paths in [results.json](studies/rounding/results.json). Keep occurrences, distinct observations and proposed citations separate. The default Python and SQLite check includes reconstructed reference columns. Only the separate `--native` command checks the two pinned runtimes directly. Do not infer the original authors' arithmetic or an actual correction from a synthetic example.
