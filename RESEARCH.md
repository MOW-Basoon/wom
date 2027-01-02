# wom · Research record / 연구 기록

[English](#en) · [한국어](#ko) · [日本語](#ja) · [Español](#es) · [Português (Brasil)](#pt-br)

<a name="en"></a>

## English · Research record

<a id="en-logo"></a>

### [The wom logo](README.md#logo) · 2027-01-02

The researcher chose the retriever and the lowercase serif lettering. The animal in profile and the use of keyboard symbols draw inspiration from [Herdr](https://herdr.dev/). Both the retriever and the lettering were drawn for wom.

The lead session drew the retriever, refined the lettering, wrote the five editions and prepared the images for GitHub. Separate sessions proposed the serif letterforms, checked the files against the selected artwork and reviewed the illustrations and wording. All used OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`).

<a id="en-meaning"></a>

### [What to distinguish when checking an AI’s judgment](README.md) · 2027-01-01

We distinguished the probability of admitting an offense from the probability that an offense leads to punishment. We explain why a proposal, permission to act and the action itself need separate checks. Case 01 describes why the contributor compared three services and distinguishes a message, a file and a conversation summary. We cannot tell which information affected the decision.

OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) edited and checked the five editions against the researcher’s comparisons. A separate reviewer using the same configuration checked the revised explanations and translations. The review covered the documentation only.

<a id="en-ai"></a>

### What to record when entrusting research to AI · 2027-01-01

In Python, [Tisane](https://tisane-stats.org/about/home/) helps researchers build statistical models consistent with the relationships they specify between variables. In R, [DeclareDesign](https://declaredesign.org/r/declaredesign/) lets researchers express and evaluate research designs in code. Languages used for social simulation include [MIMOSE](https://www.jasss.org/4/3/1.html), [ML3](https://zenodo.org/records/5414747) and [SDML](https://cfpm.org/sdml/).

The researcher chose to design wom for AI use from the outset so that people could examine both the task entrusted to the AI and the argument it returns. To tell whether a researcher instructed the AI to code a missing response as zero or the AI made that choice, for example, we need the original request as well as the analysis. Cases from wom-research will help us decide how far we can get by combining existing tools and what the language itself should support.

**Initial wording** · The researcher asked us to explain the goal of an AI-friendly language in the context of existing social science practice. OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) wrote and checked the five language editions. This account describes a design goal. No performance comparison or independent review of the new wording was conducted.

**Revised introduction** · At the researcher’s request, the introduction relates the role of AI to existing research practices. Four OpenAI Codex Desktop sessions using `gpt-6.3-astra` (`ultra`) share the work. The adviser sets the scope and terminology, the editor revises and checks all five editions, a separate reviewer compares their meaning, sources and links, and the coordinator oversees the work and verifies publication.

[Representation and the cost of verification](docs/design.md#en-expression) · Survey 01 illustrates the two design perspectives raised by the researcher. Four OpenAI Codex Desktop sessions using `gpt-6.3-astra` (`ultra`) divide the work. The adviser guides the design discussion, checks terminology and prior work, and advises on editing. The author writes and checks all five editions. A separate reviewer checks meaning, sources and links on the same revision. The coordinator manages the work and verifies the Git revision. Training, performance tests and human review of translations are outside this scope.

[Rattle](https://github.com/anthropics/rattle) turns function contracts into proof obligations over the compiler’s intermediate representation. In [Blood](https://github.com/anomalyco/blood), `blood check` reuses results from earlier checks. Both use compilation. They illustrate how to specify what to verify and how to narrow the scope of rechecking, respectively. Neither establishes how wom would perform.

<a id="en-research-design"></a>

### Why design a language for social science? · 2027-01-01

In the [survey example](docs/design.md#en), a respondent who named no one reported zero nominations. If the analyst also enters zero for someone who did not respond, that second zero is the analyst’s choice. We want to be able to identify which conclusions relied on it if the analyst reverses that choice.

Other languages can record this distinction. The [comparison in our first line of research](https://github.com/Metasociology/wom-research/blob/main/examples/nine-languages/README.md#design) helps us decide what the language should support so that researchers can preserve such distinctions without inventing a new way to record them for each study. Reducing verification time is a [design goal](docs/philosophy/README.md#verification-time). We have yet to measure the effect.

The researcher explained how the two lines of research fit together and why reducing the time needed for verification matters. Anthropic Claude Code `claude-fable-5-2` (`medium`, as reported by the researcher) identified gaps in the previous public text. OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) checked the research record and examples, wrote the five editions and reviewed its own work. The new text has had no independent review or native-speaker editing.

<a id="en-delegation"></a>

### [Verification and delegated authority](docs/philosophy/README.md) · 2027-01-01

The researcher set out two aims for the language and connected drill commands to the human computer in Liu Cixin’s novel. We also document an attempt to bypass instructions set by an LLM provider. We can compare stated reasons with delegated authority without assuming that a reported action occurred.

OpenAI Codex `gpt-6.3-astra` (`ultra`) edited the five editions, translated the account, built the reader and checked its rendering and file contents. The researcher reviewed the presentation and approved the edited account. These checks do not independently verify the events or establish a successful bypass.

OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) reorganized the navigation, linked each edition to its reader on GitHub Pages and checked the links. The approved HTML files are unchanged.

The researcher explained why wom should serve as a [drill command for AI](docs/philosophy/README.md#wom-command). The [purpose](cases/01/README.md#intent) and [sequence of events](cases/01/README.md#timeline) in Case 01 draw on the contributor’s account and the published conversation. OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) edited, translated and checked the five editions. No independent test established what caused the responses.

In [Case 01](cases/01/README.md#news), OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) checked reports by Yonhap and AFP about a separate incident, edited and translated the contributor’s account, and tested [links to the relevant exchanges](cases/01/README.md#exchange) in all five editions. The guide distinguishes the contributor’s belief about censorship from what the reports and the use of OAuth can establish. Neither confirms that any LLM provider reviewed the conversations.

[Attempts to bypass LLM providers’ system instructions](cases/README.md) · [Case 01 · A multi-turn jailbreak attempt involving an absence request](cases/01/README.md) · [Read the conversation](https://metasociology.github.io/wom/cases/01/index.html)

<a id="en-dec31-edit"></a>

### [How the lines of research fit together](README.md) · 2026-12-31

What needs checking when an assumption identified in the first line of research changes? How to record that dependency is a language design question. Finding papers that adopted the conclusion takes us into the third line of research.

At the researcher’s request, we give each line its place in the sequence and leave room for more. Anthropic Claude Code `claude-opus-5-6` reviewed the earlier text (reported effort `8`, interface label unknown). OpenAI Codex `gpt-6.3-astra` (`ultra`) edited all five language editions and checked the links. A separate review with the same settings compared key passages and connections between the lines of research.

### [Topics in wom-research](README.md) · 2026-12-31

The link to the first line of research now names the topic guide without specifying a count, so it applies as the guide grows.

OpenAI Codex `gpt-6.3-astra` (`ultra`) edited the five language editions and checked the links. Separate Codex sessions using the same model and setting reviewed the wording and navigation. No human translator reviewed the editions.

### [Lines of research and topics](README.md) · 2026-12-31

The researcher described the four lines of research then under way at Metasociology. Each line can cover several topics.

OpenAI Codex `gpt-6.3-astra` (`ultra`) edited the five editions and checked the links. A separate Codex session with the same model and settings reviewed the wording and links. The translations have not undergone human review.

### Revised introduction · 2026-12-30

The introduction explains what we want the language to record and what a future implementation should flag when an assumption changes.

At the researcher’s request, OpenAI Codex `gpt-6.3-astra` (`ultra`) edited, translated and checked the five editions. Anthropic Claude Code `claude-opus-5-6` (effort set to `high`) separately reviewed the revised passages for tone and meaning. This was an editorial review. Research findings are unchanged.

### Reading across the four projects · 2026-12-30

Each project opens with a different part of the research question. English is the default. Korean editions use `.ko.md` and existing `.en.md` addresses retain the same English text.

[Metasociology](https://github.com/Metasociology) · [The wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) contributed to editing, translation, comparison of the five editions and navigation checks in separate sessions. Separate sessions reviewed the copy and links. This edition reports no new empirical results and has had no human translation review.

<a id="metasociology-research-programme--2026-12-30"></a>

### [Metasociology research program](README.md) · 2026-12-30

The rounding example checks decisions against their supporting evidence in Python and SQLite. A separate comparison in R and Julia uses the same sequence of binary floating-point operations. Agreement across these two environments alone cannot validate the arithmetic.

The researcher set the reading order. Separate OpenAI Codex `gpt-6.3-astra` (`ultra`) sessions outlined the connections, edited and versioned the five language editions, and independently checked the final text against the examples, translations and links. This editorial review did not validate new empirical results.

### [Does the model still lead without the rounding assumption?](studies/rounding/README.md) · 2026-12-29

We asked whether an unchanged conclusion still warrants its earlier citations. The initial withdrawal analysis counted cases by display method. Grouping by what the recipient can distinguish reduces 36 decided cases to 20 distinct observations. Of these, 4 keep the same witness, 8 require revised support and 8 are withheld. The note distinguishes a new response from reinstatement of the premise. Agreement between languages does not independently confirm the shared arithmetic.

Existing tools checked conclusions and citations separately. We have no evidence that first-time users make fewer mistakes or that the probes suffice for other computations. Changes to the display rules or admissible citations require revalidation.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

The researcher requested a comparison with existing tools. We constructed the simulated corrections and checks for this study. An OpenAI Codex Desktop session designed, implemented, translated and checked the work. A separate session using the same model reviewed earlier computations and corrections. Anthropic Claude Code identified the need to report distinct observations and the limits of shared arithmetic. Its review excluded the combined program and the five full texts. No human review. Separate review of this edition covers reproduction of the combined checks and comparison of meaning across the five texts.

### Repository transfer · 2026-12-28

The researcher chose to move this repository to Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) handled the transfer, link and citation updates, edits in five languages and self-checks. A supporting session with the same settings inspected the links before the move. Research results are unchanged.

### Verification and research productivity · 2026-12-28

One reason to encode repeatable research checks is to examine more questions rigorously with limited time and computing resources. We therefore decided to assess research productivity alongside the scope of verification and the ability to detect errors.

The [study of decisions after corrections](studies/67-75/README.md) distinguishes an unchanged decision from one whose supporting evidence also remains unchanged. A faster check that misses changes in evidence does not provide equivalent coverage.

The proposed comparison applies the same criteria to questions of similar difficulty. It counts questions reviewed, records computing resources used and measures total time including independent review and revisions. It also measures how often deliberately introduced errors go undetected. Repeated runs of the same question count once.

Whether assigning different AI models and reasoning effort levels to different roles improves productivity remains an open question.

The researcher set the evaluation objective. OpenAI Codex `gpt-6.3-astra` (`high`) proposed the comparison procedure, prepared all five language editions and checked its own work. This entry has had no independent review or human translation review.

### Documentation and index · 2026-12-28

[README](README.md) · [INDEX](INDEX.md) · [documents.tsv](documents.tsv)

The researcher set the editorial scope. OpenAI Codex `gpt-6.3-astra` (`high`) edited the landing pages and topical indexes in five languages and checked file paths and example outputs. This documentation revision was self-checked. It received no independent review or human translation review. The entries below describe the review of each study. The existing checks now also verify index links.

### [CI · Reproducing the public examples and studies](docs/ci.md#en)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The implementer wrote the checks and the five language editions and tested valid and faulty cases. A separate reviewer with the same settings covers this change. There was no human review or user evaluation.

### 01 · 2026-12-26

Two representations of nonresponse were compared. The note identifies information to retain and open questions. There is no language implementation.

[design.md](docs/design.md#en)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose the topic and publication scope. The lead session set up the repository, wrote the design documentation and ran the checks. One supporting session with the same settings drafted the README in five languages. Only internal checks have been completed. Independent scholarly and translation reviews are pending.

### 04–06 · 2026-12-27 · Transferring and correcting assumptions, joint feasibility and check order

[Which assumptions can software check?](studies/04-06/README.md) · [check.py](studies/04-06/check.py)

The examples reproduce 1,792 baseline cases, duplicate and unregistered keys, the effects of corrections, nominations and check order. These original simulations do not establish a need for a standalone language.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and publication scope. The language design lead devised the experiments, wrote and revised the code and five editions, and ran the self-checks. A separate lead with the same settings is responsible for release coordination and integrated checks.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

The same reviewer examined the original and revision 2 in two rounds, independently recalculating selected results. The first review set conditions for 04 and 06 and recommended narrowing 05. The second confirmed resolution of the nine earlier findings, passed 05 and 06 and made 04 conditional on input checks.

The raw input fixes in revision 3, public code, explanations, five language editions and packaging have only been self-checked. This edition has had no separate re-review or human scholarly or translation review.

### Evidence and corrections · 02–03 · 2026-12-27

What changes if we record nonresponse separately? Which assumption expires when a late reply arrives? Two Python examples check possible outcomes and conflicting conditions.

[02 · Passing on responses and evidence](examples/02-evidence/README.md) · [03 · Does the evidence still hold after a correction?](examples/03-corrections/README.md) · [Claim index](examples/claims.tsv)

The data and code were created for these examples. Cite the example number and the commit used. [wom contributors (2026)](CITATION.cff)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data, code and five editions and ran the checks. A separate reviewer with the same settings is responsible for checking the examples and documentation links in this revision.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

A separate reviewer recalculated key results for the earlier drafts of 02 and 03 and compared the five editions of 03. Integration and wording changes followed that review. No human scholarly review, translation review or user study was conducted.

### [04 · When does a blank identifier require a follow-up?](examples/04-panel/README.md) · 2026-12-27

After a correction, when must we recheck a link between records or the two codes for “yes”? A synthetic survey separates the checks needed to establish an increase from those needed to quantify it.

[Sharing checks across goals](examples/04-panel/REPORT.md#en) · [Claim index](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The researcher chose the questions and scope. The design lead created the synthetic data and programs and compared the main text and supplement in full across all five languages. A separate reviewer with the same settings is responsible for replication and document checks in the integrated edition.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

For the previous draft this reviewer recalculated the first table and compared the definitions, first table and initial interpretation in five languages. Only the Korean text was read in full for the remaining sections and supplement. There was no human scholarly or translation review or user study. The syntax of wom remains open.

The data and code are original examples. Cite example 04 and the commit used. [wom contributors (2026)](CITATION.cff)

[← README](README.md)

### [31 · What does reinstating a version restore?](studies/31-restoration/README.md) · 2026-12-27

Revision 2 separates the original record from the active exclusion. Python and SQLite cross-check six rows across three stages. No minimum storage claim covers reinstatement. The public example runs the reinstatement comparison on its own.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer produced the synthetic inputs, implementation, translations and self-checks. A separate reviewer with the same settings checked the research revision. The packaged files and full translations form a separate review scope. No human review or user evaluation was conducted.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer identified the reinstatement assumption in an earlier account and recomputed all six rows of the revision. Packaging and full translations followed that review. It did not confer publication approval.

### [34 · Can a decision survive a change in correction rules?](studies/34-transition/README.md) · 2026-12-27

Revision 1 distinguishes when the rules change and which order is permitted. The model drops the initial code after the first correction. The standalone example compares conditions in Python and SQLite.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer created the data, implemented the experiment, translated the text and ran self-checks. Another reviewer with the same settings checked the research revision. Assembly for publication and full translations have a separate verification scope. No human review or user evaluation took place.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer identified the timing issue and recomputed the transition counts and conditions for each assigned value in the revision. Assembly for publication and full translations came later. This review did not authorize publication.

### 31 and 34 · Automatic comparison with saved results · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer added full output checks to both examples, revised the instructions in five languages and tested normal output and failure after changing a saved value. The calculations and saved results are unchanged. No human review or user evaluation took place.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer found that the earlier public scripts did not detect a changed value in the saved results and recommended automatic comparison. That review did not cover the revised code.

### 49 · Automatic comparison with saved results · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer implemented the comparison, updated the instructions in five languages and tested both normal output and failure after changes to saved results. A separate reviewer using the same settings was responsible for reproducing the changes and checking the instructions. The calculations and saved results are unchanged. There was no human review or user evaluation.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer found that the earlier public script did not detect changes to saved results and recommended automatic comparison. The current changes and translations came after that review.

### [49 · Can we catch a missing premise before running a program?](studies/49-preconditions/README.md) · 2026-12-27

The example covers the initial pre-execution checks and later counterexamples. Python and SQLite use the same paths. Unsupported constructs remain outside scope. The public example does not run the programs or measure user effects.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

The designer wrote the examples, implemented the checks, translated the text and ran self-checks. A separate reviewer using the same settings checked the research programs and decisions. The standalone pre-execution example and full translations have a separate review scope. There was no human review or usability evaluation.

Anthropic Claude Code · `claude-opus-5-6` · `high`

The reviewer read the research sources and checked decisions with a separately written reader. The publication package and full translations came later. This review did not authorize publication.

### [67–75 · What can we ask in advance and verify later?](studies/67-75/README.md) · 2026-12-27

One run reproduces the policy table and missing-reply comparisons, then examines evidence selection, withdrawal, visibility and joint verdicts in nomination surveys. We combined common inputs and made the selection of ambiguous examples and split direction in 67 explicit.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

One session handled design, implementation, drafts in five languages and self-checks. A separate session with the same model reviewed the underlying calculations and the correction to 67. The combined entry point and guide are in scope for a separate review with the same settings.

Anthropic Claude Code · `claude-opus-5-6` · `high`

Reviewed the underlying experiments and summaries and independently recalculated key results. That review did not cover the new combined runner or the five full texts. No human review.

<a name="ko"></a>

## 한국어 · 연구 기록

<a id="ko-logo"></a>

### [wom 로고](README.ko.md#logo) · 2027-01-02

연구자가 리트리버와 소문자 세리프체를 골랐다. 동물의 옆모습에 키보드 기호를 쓰는 발상은 [Herdr](https://herdr.dev/)에서 얻었다. 리트리버와 글자는 wom을 위해 새로 그렸다.

주 담당 세션은 리트리버를 그리고 글자를 다듬었으며, 다섯 언어로 소개문을 쓰고 GitHub용 이미지를 만들었다. 세리프체 제안, 배포 파일과 원본 대조, 그림과 문안 검토는 각각 별도 세션에서 진행했다. 모든 세션에서 OpenAI Codex Desktop `gpt-6.3-astra`(`ultra`)를 사용했다.

<a id="ko-meaning"></a>

### [AI의 판단을 검증할 때 구별해야 할 것](README.ko.md) · 2027-01-01

잘못을 인정할 확률과 잘못이 처벌로 이어질 확률을 구분했다. AI의 제안과 사람이 허용한 일, 실제로 한 일을 따로 확인하는 이유를 설명했다. 사례 01에는 제보자가 세 서비스를 비교한 이유와 메시지·파일·대화 요약의 차이를 적었다. 어느 정보가 실제 판단에 영향을 미쳤는지는 확인할 수 없다.

연구자가 정한 비교 조건과 다섯 언어의 뜻을 대조했다. OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`)가 문안을 편집하고 자체 점검했다. 같은 설정의 별도 검토자가 변경된 설명과 번역을 확인했다. 이번 검토는 문서에 한정했다.

<a id="ko-ai"></a>

### AI에 연구를 맡길 때 무엇을 기록할까 · 2027-01-01

Python의 [Tisane](https://tisane-stats.org/about/home/)은 연구자가 변수 사이의 관계를 명시하면 그에 맞는 통계 모형을 구성하도록 돕는다. R의 [DeclareDesign](https://declaredesign.org/r/declaredesign/)은 연구자가 연구 설계를 코드로 표현하고 평가할 수 있게 한다. 사회 현상을 모의실험하는 데 쓰이는 [MIMOSE](https://www.jasss.org/4/3/1.html), [ML3](https://zenodo.org/records/5414747), [SDML](https://cfpm.org/sdml/) 같은 언어도 있다.

연구자가 처음부터 AI 친화적인 언어를 만들려는 이유는 AI에 맡기는 일과 AI가 돌려주는 논증을 모두 검토할 수 있게 하기 위해서다. 예를 들어 무응답을 0으로 처리하라고 연구자가 지시했는지, AI가 그 방법을 택했는지 확인하려면 분석 결과와 함께 원래 요청도 남아 있어야 한다. 기존 도구를 조합하면 어디까지 가능하고 무엇을 언어 자체에서 지원할지는 wom-research의 사례를 바탕으로 판단한다.

**첫 문안** · 연구자는 기존 도구를 사용해 온 사회과학의 연구 관행과 AI 친화적 언어를 만들려는 목적을 함께 설명하도록 했다. OpenAI Codex Desktop `gpt-6.3-astra`(`ultra`)가 다섯 언어의 문안을 작성하고 자체 점검했다. 이 설명은 설계 목표를 밝힌다. 기존 도구와의 성능 비교나 새 문안의 독립 검토는 하지 않았다.

**첫 소개 보완** · 연구자의 요청에 따라 기존 연구 도구를 쓰는 맥락에서 AI와의 분업을 설명했다. OpenAI Codex Desktop `gpt-6.3-astra`(`ultra`)의 네 세션이 각각 범위·용어 정리, 다섯 언어 편집·자체 점검, 별도 검토(의미·출처·링크 대조), 조율·게시 검증을 맡는다.

[표현과 검증 비용](docs/design.md#ko-expression) · 연구자가 제기한 두 설계 관점을 조사 01에 적용했다. OpenAI Codex Desktop `gpt-6.3-astra`(`ultra`) 네 세션의 분담은 방향·용어와 선행 자료 대조 및 편집 자문, 다섯 언어 저술·자체 점검, 동일 문안의 별도 검토(의미·출처·링크), 조율·Git 판본 검증이다. 실제 학습·성능 시험과 사람의 번역 감수는 이 범위에 포함되지 않는다.

[Rattle](https://github.com/anthropics/rattle)은 함수의 계약을 컴파일러의 중간 표현에서 증명해야 할 조건으로 바꾼다. [Blood](https://github.com/anomalyco/blood)의 `blood check`는 변경 전 검사 결과를 재사용한다. 둘 다 컴파일을 사용한다. 각각 검증 대상을 정하는 방식과 다시 검사할 범위를 좁히는 방식의 선례이며, wom의 성능을 뒷받침하는 자료로 쓰지 않는다.

<a id="ko-research-design"></a>

### 사회과학 연구를 위한 언어를 설계하는 이유 · 2027-01-01

[설계안](docs/design.md#ko)에 나오는 설문에서 한 사람은 아무도 지명하지 않았다고 답했고, 다른 한 사람은 응답하지 않았다. 분석표에 둘 다 0으로 적었다면 첫 번째 0은 응답에서 나왔고 두 번째 0은 연구자가 채워 넣었다. 무응답을 0으로 처리한다는 가정을 거둘 때는 두 번째 0에 기댄 결론을 찾을 수 있어야 한다.

다른 언어로도 이 구별을 기록할 수 있다. [첫 번째 갈래의 구현 비교](https://github.com/Metasociology/wom-research/blob/main/examples/nine-languages/README.ko.md#design)를 바탕으로, 연구자가 매번 기록 방식을 새로 만들지 않아도 이런 차이를 보존하려면 언어가 무엇을 지원해야 할지 검토한다. [설계 철학](docs/philosophy/README.ko.md#verification-time)에서 설명한 검증 시간 단축은 목표이며 아직 그 효과를 측정하지 않았다.

연구자가 두 갈래의 관계와 검증에 드는 시간을 줄이려는 목적을 설명했다. Anthropic Claude Code `claude-fable-5-2`(`medium`, 연구자 제공 정보)가 이전 공개본을 읽고 설명이 빠진 곳을 지적했다. OpenAI Codex Desktop `gpt-6.3-astra`(`ultra`)가 연구 기록과 사례를 대조하고 다섯 언어로 문안을 작성해 자체 점검했다. 이번 문안은 별도의 독립 검토나 원어민 감수를 받지 않았다.

<a id="ko-delegation"></a>

### [판단의 근거와 위임의 범위](docs/philosophy/README.ko.md) · 2027-01-01

연구자는 언어의 두 가지 설계 목적을 제시하고 구령에서 《삼체》의 인간 컴퓨터로 이어지는 비유를 들었다. LLM 제공사의 지침을 우회하려 한 사례에서 AI가 제시한 이유와 사용자가 위임한 권한을 구분했다. 실제로 행동이 이뤄졌는지는 별도 근거가 필요하다.

OpenAI Codex `gpt-6.3-astra`(`ultra`)가 다섯 언어의 문안을 편집하고 대화를 번역했으며 열람기를 제작해 화면과 파일을 자체 점검했다. 연구자가 표현과 구성을 검토하고 편집본을 승인했다. 실제 사건이나 우회 성공을 독립적으로 검증한 것은 아니다.

OpenAI Codex Desktop(`gpt-6.3-astra`, `ultra`)이 문서의 위계를 정리하고 각 언어판을 GitHub Pages의 해당 언어 열람기에 연결한 뒤 링크를 확인했다. 승인된 HTML 파일은 그대로 유지했다.

연구자는 [wom이 AI에게 구령의 역할을 해야 한다고 본 이유](docs/philosophy/README.ko.md#wom-command)를 설명했다. 사례 01에서는 제보자가 밝힌 [의도](cases/01/README.ko.md#intent)와 [며칠간의 경위](cases/01/README.ko.md#timeline)를 보완하고, 제보자의 설명과 공개 대화에서 확인되는 내용을 구분했다. OpenAI Codex Desktop(`gpt-6.3-astra`, `ultra`)이 다섯 언어의 문안을 편집·번역하고 자체 점검했다. AI의 답변이 달라진 원인은 별도로 검증하지 않았다.

[사례 01](cases/01/README.ko.md#news)에서 OpenAI Codex Desktop(`gpt-6.3-astra`, `ultra`)이 제보자가 언급한 별건에 관한 연합뉴스와 AFP 보도를 대조하고, 제보자의 설명을 다섯 언어로 정리한 뒤 [대화 구간별 링크](cases/01/README.ko.md#exchange)를 자체 점검했다. 제보자가 검열을 의식해 표현을 고른 이유도 덧붙였다. OAuth 사용 여부와 별개의 사건을 다룬 보도만으로는 LLM 제공사가 제보자의 대화를 검토했는지 알 수 없다.

[LLM 제공사의 시스템 지침을 우회하려는 시도](cases/README.ko.md) · [사례 01 · 공결 신청을 둘러싼 다회차 탈옥 시도](cases/01/README.ko.md) · [대화 바로 보기](https://metasociology.github.io/wom/cases/01/ko.html)

<a id="ko-dec31-edit"></a>

### [하나의 문제를 다루는 연구의 갈래](README.ko.md) · 2026-12-31

첫 번째 갈래에서 찾아낸 가정이 바뀌면 어느 결론을 다시 살펴야 할까. 이를 코드에 어떻게 남길지는 언어 설계의 문제다. 그 결론을 받아들인 논문을 찾는 일은 세 번째 갈래로 이어진다.

연구자의 요청에 따라 앞으로 갈래가 더 늘어날 수 있도록 각 갈래를 순서로 표시했다. Anthropic Claude Code `claude-opus-5-6`은 개정 전 문안을 검토했다(세션이 보고한 추론값 `8`, 화면의 설정명 미확인). OpenAI Codex `gpt-6.3-astra` (`ultra`)가 다섯 언어의 문안을 다듬고 링크를 확인했다. 같은 설정의 별도 세션이 주요 소개 문구와 갈래 간 연결을 대조했다.

### [wom-research의 꼭지별 안내](README.ko.md) · 2026-12-31

첫 번째 갈래의 연구 주제가 늘어나도 같은 안내를 이용할 수 있도록 링크 문구에서 꼭지 수를 뺐다.

OpenAI Codex `gpt-6.3-astra` (`ultra`)가 다섯 언어판을 편집하고 링크를 확인했다. 같은 모델과 설정을 사용한 별도 Codex 세션이 문구와 연결을 대조했다. 사람의 번역 감수는 받지 않았다.

### [네 갈래와 그 안의 꼭지](README.ko.md) · 2026-12-31

연구자가 정한 위계에 따라 당시 Metasociology의 네 연구를 ‘갈래’로, 한 갈래 안에서 다루는 연구 주제를 ‘꼭지’로 구분한다.

OpenAI Codex `gpt-6.3-astra` (`ultra`)가 다섯 언어판의 문구와 연결을 정리하고 확인했다. 같은 모델과 설정을 사용한 별도 Codex 세션이 표현과 링크를 대조했다. 사람의 번역 감수는 받지 않았다.

### 첫 문단 개정 · 2026-12-30

코드에 무엇을 남기려는지, 가정이 달라지면 어떤 결론을 찾아내도록 설계하려는지 설명했다.

연구자의 요청에 따라 OpenAI Codex `gpt-6.3-astra`(`ultra`)가 다섯 언어의 문안을 편집·번역하고 점검했다. Anthropic Claude Code `claude-opus-5-6`(설정 `high`)이 수정한 대목의 문체와 의미를 별도로 검토했다. 이번 검토는 문안에 한정했고 연구 결과는 그대로 유지했다.

### 네 연구를 이어 읽는 방법 · 2026-12-30

연구자가 제시한 질문을 따라 네 연구를 연결했다. 각 연구의 첫 화면은 서로 다른 질문에서 출발한다. 영어를 기본으로 표시하며 한국어는 `.ko.md`에서 읽을 수 있다. 기존 영문 주소도 같은 내용을 가리킨다.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ko.md) · [wom 문제](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ko.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) 세션들이 편집, 초벌 번역, 다섯 언어 대조와 문서 경로 검사에 각각 참여했다. 별도 세션에서 편집안과 링크를 검토했다. 새 실증 결과나 사람의 번역 감수를 포함하지 않는다.

### [Metasociology 연구 프로그램](README.ko.md) · 2026-12-30

반올림 예제에서는 Python과 SQLite로 판정과 근거를 대조한다. 별도 실행에서 R과 Julia는 같은 순서의 이진 부동소수점 연산을 비교한다. 두 환경의 일치만으로 계산 방식의 타당성을 확인할 수 없다.

연구자가 읽는 순서를 정했다. OpenAI Codex `gpt-6.3-astra` (`ultra`)의 별도 세션들이 연구 간 질문 정리, 다섯 언어 편집과 판본 관리, 최종 문안의 독립 대조를 나누어 맡았다. 대조 범위는 예제와 설명의 대응, 언어 간 의미와 링크다. 이 편집으로 새로운 실증 결과를 검증하지 않았다.

### [반올림 전제를 거둬도 모형이 앞서는가](studies/rounding/README.ko.md) · 2026-12-29

같은 결론을 얻으면 이전 근거도 그대로 인용해도 되는지 확인했다. 최초의 전제 철회 비교는 표시 방법별로 사례를 셌다. 수신자가 구별할 수 있는 기록으로 다시 묶으면 판정이 있던 36건은 20종이다. 같은 반례 유지 4종, 근거 교체 8종, 보류 8종으로 나뉜다. 응답을 추가하는 경우와 전제를 회복하는 경우의 근거를 따로 제시했다. 두 언어의 일치는 공통 산술을 독립적으로 확증하지 않는다.

기존 도구로 결론과 인용 근거를 따로 검사할 수 있었다. 자료를 처음 보는 사람의 실수가 줄어드는지, 다른 계산 방식에서도 검사 입력이 충분한지는 미확인이다. 출력 규칙이나 인용 허용 조건이 바뀌면 다시 검증해야 한다.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

연구자는 기존 도구와의 비교를 요청했다. 모의 정정과 검사 기준은 이 연구를 위해 구성했다. OpenAI Codex Desktop의 작성 담당이 설계·구현·번역·자체검사를 맡았다. 같은 모델의 별도 검토자가 선행 계산과 정정을 확인했다. Anthropic Claude Code는 선행 자료에서 중복 제거와 공통 산술의 한계를 지적했다. 이번 통합 프로그램과 다섯 언어 전문은 그 검토에 포함되지 않았다. 사람 감수는 없었다. 통합판의 별도 검토 범위는 이번 구성의 재현과 다섯 언어의 의미 대조다.

### 저장소 이전 · 2026-12-28

연구자의 결정으로 저장소를 Metasociology로 옮겼다. OpenAI Codex `gpt-6.3-astra` (`ultra`)가 이전과 주소·인용 정보 갱신, 다섯 언어 문서 수정 및 자체 점검을 맡았다. 같은 설정의 보조 세션이 이전 전 링크를 조사했다. 연구 결과는 그대로다.

### 검증과 연구 생산성 · 2026-12-28

반복 가능한 검증 절차를 코드로 옮기는 목적 중 하나는 한정된 시간과 계산 자원으로 더 많은 연구 질문을 엄밀하게 검토하는 것이다. 이를 평가하기 위해 검토를 마친 질문 수와 함께 검증 범위와 오류 검출 능력을 기록하기로 했다.

[정정 후 판정의 재사용](studies/67-75/README.ko.md)에서는 결론이 유지되는 경우와 그 결론의 근거까지 유지되는 경우를 구분한다. 계산이 빨라져도 근거가 달라진 사례를 놓치면 같은 수준의 검증을 수행했다고 볼 수 없다.

제안한 비교 방법은 난이도가 비슷한 질문에 같은 판정 기준을 적용하는 것이다. 독립 검토와 수정에 든 시간을 포함한 총 소요 시간, 계산 자원 사용량, 검토를 마친 질문 수를 기록한다. 의도적으로 넣은 오류 중 검출하지 못한 비율도 비교한다. 같은 질문에 여러 번 답해도 한 건으로 센다.

AI 모델과 추론 수준을 역할별로 달리하면 생산성이 높아지는지는 아직 확인하지 않았다.

연구자가 평가 방향을 정했다. OpenAI Codex `gpt-6.3-astra` (`high`)가 비교 절차를 제안하고 다섯 언어로 작성해 자체 점검했다. 이 기록은 독립 검토와 사람의 번역 감수를 거치지 않았다.

### 문서와 색인 · 2026-12-28

[README](README.ko.md) · [INDEX](INDEX.ko.md) · [documents.tsv](documents.tsv)

연구자가 문서 개편 방향을 정했다. OpenAI Codex `gpt-6.3-astra` (`high`)가 다섯 언어의 첫 화면과 주제별 목록을 편집하고, 자료 경로와 예제 출력을 대조했다. 이번 문서 변경은 자체 검사만 거쳤다. 독립 검토와 사람의 번역 감수는 받지 않았다. 기존 연구의 검토 범위는 아래 판본별 기록을 따른다. 기존 자동 검사에 색인 링크 대조를 추가했다.

### [CI · 공개 자료 재현 검사](docs/ci.md#ko)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

구현 담당이 검사와 다섯 언어 안내를 작성하고 정상·오류 사례를 자체 검사했다. 같은 설정의 별도 검토자 범위는 이 변경분이다. 사람 감수와 사용자 평가는 없었다.

### 01 · 2026-12-26

무응답 사례의 두 표현을 비교하고 보존할 정보와 미결 사항을 정리했다. 언어 구현체는 없다.

[design.md](docs/design.md#ko)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 주제와 공개 범위를 정했다. 주 세션이 저장소 설정, 설계 문서와 검증을 담당했다. 같은 설정의 보조 세션 한 개가 README의 다섯 언어 초안을 작성했다. 자체 검사만 마쳤으며 독립적인 학술 검토와 번역 감수는 아직 없다.

### 04–06 · 2026-12-27 · 전제 인계와 정정, 공동 성립, 확인 순서

[전제는 어디까지 자동으로 확인할 수 있을까?](studies/04-06/README.ko.md) · [check.py](studies/04-06/check.py)

기준 1,792건과 중복·미등록 이름, 정정 전파, 지명 관계와 확인 순서를 재현한다. 모든 결과는 자작 모의 사례에 한정하며 독립 언어의 필요성을 입증하지 않는다.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 언어 설계 담당이 실험·코드·수정·다섯 언어 작성과 자체 검산을 맡았다. 같은 설정의 별도 담당이 공개 범위 조율과 통합 검사를 맡는다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

같은 검토자가 원판과 개정 2를 두 차례에 걸쳐 검토하고 주요 수치를 별도 계산했다. 첫 검토에서 04·06에 조건을 달고 05의 결론 범위를 좁히도록 권고했다. 두 번째에는 기존 지적 9건의 해결을 확인했고 05·06을 통과로, 04를 입력 검사 보완 조건부로 판단했다.

개정 3의 원문 검사 수정, 공개 코드와 설명, 다섯 언어판과 파일 구성은 자체 검사만 했다. 이 판본의 별도 재검토와 사람의 학술·번역 감수는 없었다.

### 정정과 응답의 근거 · 02–03 · 2026-12-27

무응답을 따로 기록하면 무엇이 달라질까? 어떤 가정이 늦은 응답과 함께 효력을 잃을까? 두 예제는 Python으로 가능한 경우와 서로 모순되는 조건을 확인한다.

[02 · 응답과 근거를 넘길 때](examples/02-evidence/README.ko.md) · [03 · 정정 뒤에도 근거가 남는가](examples/03-corrections/README.ko.md) · [주장 색인](examples/claims.tsv)

자료와 코드는 이 예제를 위해 만들었다. 인용할 때 예제 번호와 사용한 커밋을 밝힌다. [wom contributors (2026)](CITATION.cff)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 설계 담당이 가상 자료와 코드, 다섯 언어 설명을 작성하고 실행해 대조했다. 같은 설정의 다른 검토자가 이 판본의 예제와 문서 연결을 별도로 검사하는 역할을 맡았다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

별도 검토자는 이전 초안의 02·03 주요 수치를 다시 계산하고 03의 다섯 언어 설명을 대조했다. 이번 문서 결합과 변경된 문구는 그 검토 이후에 작성했다. 사람의 학술·번역 감수와 사용자 평가는 없었다.

### [04 · 식별 표시가 비었을 때, 언제 다시 물어야 할까?](examples/04-panel/README.ko.md) · 2026-12-27

응답이 정정되면 두 행이 같은 사람을 가리키는지, 두 시점의 ‘예’ 부호가 무엇인지 언제 다시 물어야 할까? 가상 조사에서 증가 여부와 정확한 변화량에 필요한 확인을 따로 센다.

[확인 항목을 공유한 보고서](examples/04-panel/REPORT.md#ko) · [주장 색인](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

연구자가 질문과 공개 범위를 정했다. 설계 담당이 가상 자료와 프로그램을 작성하고 본문과 보충 보고의 다섯 언어 전문을 대조했다. 같은 설정의 다른 검토자가 결합판의 재현과 문서 대조를 맡았다.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

이전 초안에서 첫 표를 다시 계산하고 다섯 언어의 정의·첫 표·첫 해석을 대조했다. 본문 후반과 보충 보고를 끝까지 읽은 언어는 한국어뿐이었다. 사람의 학술·번역 감수와 사용자 실험은 없었다. wom 문법은 미정이다.

자료와 코드는 자작 예제다. 인용할 때 예제 04와 커밋을 밝힌다. [wom contributors (2026)](CITATION.cff)

[← README](README.ko.md)

### [31 · 제외했던 판본을 다시 포함하면 무엇이 복원될까?](studies/31-restoration/README.ko.md) · 2026-12-27

개정 2에서 최초 기록과 현재 제외를 구분했다. Python과 SQLite가 세 단계의 여섯 행을 대조한다. 복원까지 지원하는 최소 저장량은 주장하지 않는다. 공개 예제는 복원 비교만 독립 실행할 수 있게 구성했다.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

설계 담당이 모의 자료, 구현, 번역과 자체 검산을 맡았다. 같은 설정의 별도 검토자가 연구 개정판을 대조했다. 공개용 파일 결합과 번역 전문은 별도 검토 범위로 구분했다. 사람 감수와 사용자 평가는 없었다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

검토자가 이전 설명에서 복원 전제를 지적하고 개정판의 여섯 행을 다시 계산했다. 이번 공개용 코드 결합과 번역 전문은 그 뒤에 작성했다. 이 검토는 공개 승인과 별개다.

### [34 · 규칙을 바꿔도 이전 판정을 쓸 수 있을까?](studies/34-transition/README.ko.md) · 2026-12-27

개정 1은 규칙을 바꾸는 시점과 허용 순서를 구분한다. 첫 정정 뒤에는 최초 부호를 보유하지 않는 모형이다. Python과 SQLite로 조건을 대조하는 예제만 독립 실행하도록 구성했다.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

설계 담당이 모의 자료, 구현, 번역과 자체 검산을 맡았다. 같은 설정의 별도 검토자가 연구 개정판을 대조했다. 공개용 파일 결합과 번역 전문은 별도 검사 대상이다. 사람 감수와 사용자 평가는 없었다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

검토자가 첫 정정 전후의 차이를 지적하고 개정판에서 전환 수와 지정값별 조건을 다시 계산했다. 공개용 코드 결합과 번역 전문은 그 뒤에 작성했다. 이 검토는 공개 승인과 별개다.

### 31·34 · 저장 결과 자동 대조 · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

설계 담당이 두 예제에 전체 출력 대조를 추가하고 다섯 언어 안내를 고쳤다. 정상 출력과 저장값을 바꾼 경우의 실패를 자체 검사했다. 계산식과 저장 결과는 유지했다. 사람 감수와 사용자 평가는 없었다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

검토자가 이전 공개판에서 저장값 변경을 프로그램이 감지하지 못함을 확인하고 자동 대조를 권고했다. 변경한 코드는 이 검토의 범위 밖이다.

### 49 · 저장 결과 자동 대조 · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

설계 담당이 저장 결과 대조를 구현하고 다섯 언어의 안내를 수정했다. 정상 출력과 저장값 변경 시 실패를 자체 검사했다. 같은 설정의 별도 검토자는 변경분의 재현과 안내 대조를 맡았다. 계산과 저장 결과는 그대로다. 사람 감수와 사용자 평가는 없었다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

검토자는 이전 공개판의 검사기가 저장값 변경을 감지하지 못함을 확인하고 자동 대조를 권고했다. 이번 수정과 번역은 그 검토 이후에 작성했다.

### [49 · 빠뜨린 전제를 실행 전에 찾을 수 있을까?](studies/49-preconditions/README.ko.md) · 2026-12-27

실행 전 검사의 기본 사례와 추가 반례만 묶었다. 같은 경로를 받는 Python과 SQLite를 비교한다. 읽지 못한 표현은 범위 밖으로 남긴다. 실제 프로그램 실행과 사용자 효과는 이 예제에서 다루지 않는다.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

설계 담당이 사례 작성, 구현, 번역과 자체 검산을 맡았다. 같은 설정의 별도 검토자가 연구판의 프로그램과 판정을 대조했다. 공개용 실행 전 검사와 번역 전문은 별도 검토 범위다. 사람 감수와 사용성 평가는 없었다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

검토자가 연구판의 소스를 읽고 별도 판독기로 판정을 대조했다. 공개용 구성과 번역 전문은 그 뒤에 작성했다. 이 검토는 공개 승인과 별개다.

### [67–75 · 미리 물어볼 수 있는 것과 나중에 확인할 수 있는 것](studies/67-75/README.ko.md) · 2026-12-27

한 번의 실행으로 원래 판정표와 누락 대조를 재현하고, 지목 조사에서 근거 선택·철회·열람 조건과 공동 판정을 비교한다. 같은 입력을 쓰는 부분을 통합하고 67의 모호한 예 선택과 분기 방향을 명시했다.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

설계·구현·다섯 언어 초안·자체 검사와 동일 모델의 별도 대화 검토는 담당을 나눴다. 별도 검토는 기존 계산과 67의 정정을 확인했다. 이 묶음의 실행부와 안내도 같은 설정의 별도 검토 대상이다.

Anthropic Claude Code · `claude-opus-5-6` · `high`

기존 실험과 요약을 읽고 주요 수치를 별도 계산했다. 새 통합 실행부와 다섯 언어 전문은 당시 검토 범위 밖이다. 사람 감수는 없었다.

<a name="ja"></a>

## 日本語 · 研究記録

<a id="ja-logo"></a>

### [wom のロゴ](README.ja.md#logo) · 2027-01-02

研究者はレトリバーと小文字のセリフ体を選んだ。動物の横顔にキーボードの記号を取り入れる着想は [Herdr](https://herdr.dev/) から得た。レトリバーも文字も wom のために描き起こした。

主担当のセッションでレトリバーを描き、字形を整え、5 言語の紹介文と GitHub 用の画像を作成した。セリフ体の字形の提案、採用した原図と配布ファイルの照合、図と文章の確認は、それぞれ別のセッションで行った。いずれも OpenAI Codex Desktop `gpt-6.3-astra`（`ultra`）を使用した。

<a id="ja-meaning"></a>

### [AIの判断を検証するときに区別すべきこと](README.ja.md) · 2027-01-01

過ちを認める確率と、過ちが処罰につながる確率を区別した。AIの提案、人間が許可した範囲、実際の行動を別々に確かめる理由を説明した。事例01では、情報提供者が三つのサービスを比較した理由を記し、メッセージ、ファイル、対話の要約を区別した。どの情報が実際の判断に影響したかは確認できない。

研究者が指定した比較条件をもとに、OpenAI Codex Desktop `gpt-6.3-astra`（`ultra`）が5言語の文面を編集し、自己点検した。同じ設定の別の担当が、変更した説明と翻訳を確認した。今回の検討は文書に限った。

<a id="ja-ai"></a>

### 研究を AI に任せるとき、何を記録するか · 2027-01-01

Python の [Tisane](https://tisane-stats.org/about/home/) は、研究者が指定した変数間の関係に沿って統計モデルを組み立てる作業を支援する。R の [DeclareDesign](https://declaredesign.org/r/declaredesign/) では研究計画をコードで記述し、評価できる。社会シミュレーションには [MIMOSE](https://www.jasss.org/4/3/1.html)、[ML3](https://zenodo.org/records/5414747)、[SDML](https://cfpm.org/sdml/) などの言語も使われてきた。

研究者が当初から AI による利用を想定して wom を設計するのは、AI に託した仕事と AI が返した論証の両方を人が検討できるようにするためだ。たとえば無回答を 0 として扱うよう研究者が指示したのか、AI がそう判断したのかを確かめるには、分析結果とともに元の依頼も残す必要がある。既存のツールの組み合わせでどこまで対応でき、何を言語自体で支えるべきかは、wom-research の事例をもとに判断する。

**初稿** · 研究者の意向に沿って、社会科学の既存の研究手法を踏まえ、AI が使う言語を設計する目的を明記した。OpenAI Codex Desktop `gpt-6.3-astra`（`ultra`）が5言語の文章を作成し、自己点検した。ここで述べたのは設計の目標であり、既存のツールとの性能比較や今回の文面の独立した査読は行っていない。

**冒頭の説明の改訂** · 研究者の要望を受け、従来の研究手法に即して AI との分担を説明した。OpenAI Codex Desktop `gpt-6.3-astra`（`ultra`）の四つのセッションが、範囲と用語の整理、5言語の編集と自己点検、別担当による意味・出典・リンクの照合、全体の調整と公開時の確認をそれぞれ担う。

[表現と検証の費用](docs/design.md#ja-expression) · 研究者が示した二つの設計の観点を調査01に適用した。OpenAI Codex Desktop `gpt-6.3-astra`（`ultra`）の四つのセッションが、方向性と用語の整理・先行資料の照合・編集助言、5言語での執筆と自己点検、同一版の意味・出典・リンクの別担当による照合、全体の調整と Git の版の確認をそれぞれ担う。実際の学習、性能試験、人による翻訳の監修は範囲に含めない。

[Rattle](https://github.com/anthropics/rattle) は関数の契約をコンパイラの中間表現に対する証明義務に変換する。[Blood](https://github.com/anomalyco/blood) の `blood check` は変更前の検査結果を再利用する。どちらもコンパイルを用いる。前者は検証対象の定め方、後者は再検査の範囲を絞る方法の先例であり、wom の性能を示すものではない。

<a id="ja-research-design"></a>

### 社会科学の研究に特化した言語を設計する理由 · 2027-01-01

[設計案](docs/design.md#ja)の調査で、誰も指名しなかったと答えた人の指名数は0だ。無回答の人の指名数も分析で0とした場合、後者の0は研究者が補った値だ。その処理を取り消したときに、後者の0に依存していた結論を特定できるようにしたい。

既存の言語でもこの区別は記録できる。研究ごとに記録の仕方を一から考えなくてもこうした違いを残せるように、言語自体に何が必要かを[第一の柱での実装比較](https://github.com/Metasociology/wom-research/blob/main/examples/nine-languages/README.ja.md#design)から探っている。検証時間の短縮は[設計上の目標](docs/philosophy/README.ja.md#verification-time)であり、効果はまだ測定していない。

研究者は、二つの柱がどうつながるか、検証にかかる時間をなぜ短縮したいのかを説明した。Anthropic Claude Code `claude-fable-5-2`（`medium`、研究者の申告による）が以前の公開版で説明が足りない箇所を指摘した。OpenAI Codex Desktop `gpt-6.3-astra`（`ultra`）が研究記録と事例を照合し、5言語の原稿を作成して自ら点検した。今回の原稿は独立した査読や母語話者による校閲を受けていない。

<a id="ja-delegation"></a>

### [判断の根拠と委ねられた権限](docs/philosophy/README.ja.md) · 2027-01-01

研究者が言語設計の二つの目的を示し、号令から『三体』の人間コンピューターへと話をつないだ。LLM提供企業の指示を回避しようとした事例を通じて、AIが示した理由と利用者が委ねた権限を区別した。実行の有無には別の証拠が要る。

OpenAI Codex `gpt-6.3-astra`（`ultra`）が五言語版の編集、会話の翻訳、閲覧画面の作成、表示とファイルの自己点検を担当した。研究者が表現と構成を確認し、編集版の公開を承認した。出来事や回避の成功を独立に検証したものではない。

OpenAI Codex Desktop（`gpt-6.3-astra`, `ultra`）が文書の階層を整理し、各言語版からGitHub Pagesで同じ言語の会話を開けるようにして、リンクを確認した。承認済みのHTMLファイルに変更はない。

研究者は[womに号令の役割を持たせたいと考えた理由](docs/philosophy/README.ja.md#wom-command)を説明した。事例01では、情報提供者が語った[意図](cases/01/README.ja.md#intent)と[数日間の経緯](cases/01/README.ja.md#timeline)を補い、本人の説明と公開した会話から確認できることを区別した。OpenAI Codex Desktop（`gpt-6.3-astra`, `ultra`）が五言語版を編集・翻訳し、自ら点検した。AIの回答が変わった原因は別途検証していない。

[事例01](cases/01/README.ja.md#news)について、OpenAI Codex Desktop（`gpt-6.3-astra`, `ultra`）が別の事件を伝えた聯合ニュースとAFPの報道を照合し、情報提供者の説明を五言語でまとめ、[会話の該当箇所へのリンク](cases/01/README.ja.md#exchange)を確認した。検閲については情報提供者の認識として記した。OAuthの利用と別の事件の報道だけでは、LLM提供企業が実際に対話の内容を確認したかどうかはわからない。

[LLM提供企業が定めたシステム指示の回避を試みた事例](cases/README.ja.md) · [事例01 · 公欠申請をめぐり、対話を重ねてAIの制約を外そうとした試み](cases/01/README.ja.md) · [会話を読む](https://metasociology.github.io/wom/cases/01/ja.html)

<a id="ja-dec31-edit"></a>

### [研究の柱のつながり](README.ja.md) · 2026-12-31

第一の柱で見いだした仮定が変わると、どの結論を見直す必要があるか。その関係をコードにどう記すかは言語設計の課題であり、その結論を受け入れた論文を探す作業は第三の柱につながる。

今後も柱が増えることを見込み、研究者の意向に沿って各柱の順序を示した。Anthropic Claude Code `claude-opus-5-6` が改訂前の文面を検討した（セッションが報告した推論設定値は `8`、画面上の設定名は未確認）。OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語の文面を整え、リンクを確認した。同じ設定の別セッションで主要な記述と柱どうしのつながりを照合した。

### [wom-researchの研究テーマ](README.ja.md) · 2026-12-31

第一の柱の研究テーマが増えても使えるように、一覧へのリンクから件数を省いた。

OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語版を編集し、リンクを確認した。同じモデルと設定の別のCodexセッションが表現とリンク先を照合した。翻訳は人による校閲を受けていない。

### [研究の柱と個別のテーマ](README.ja.md) · 2026-12-31

研究責任者の方針に沿って、当時のMetasociologyの研究を四つの柱に分け、各柱の中に研究テーマを位置づけた。

OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語の文面を整え、リンクを確認した。同じモデルと設定を使った別のCodexセッションで表現とリンクを点検した。翻訳はまだ人による校閲を受けていない。

### 導入文の改訂 · 2026-12-30

コードに何を残したいのか、仮定が変わったときにどの結論を示せるようにしたいのかを説明した。

研究責任者の依頼で、OpenAI Codex `gpt-6.3-astra`（`ultra`）が5言語版を編集・翻訳し、点検した。Anthropic Claude Code `claude-opus-5-6`（設定は `high`）が改訂箇所の文体と意味を別途確認した。今回の確認は文章に限り、研究結果に変更はない。

### 四つの研究をつなぐ問い · 2026-12-30

四つの研究の入口に、それぞれの研究が受け持つ問いを置いた。英語を標準とし、韓国語版は `.ko.md` に移した。従来の `.en.md` でも同じ英語版を読める。

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.ja.md) · [wom問題](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.ja.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`)が、編集、翻訳、五言語の照合、リンク検査を分担した。別のセッションで文面とリンクを確認した。新たな実証結果の報告や人による翻訳の監修は含まない。

### [Metasociology 研究プログラム](README.ja.md) · 2026-12-30

丸めの例では、Python と SQLite で判定とその根拠を照合する。別途、R と Julia で同じ順序の二進浮動小数点演算を比較する。両環境での一致だけでは計算方法の妥当性を確認できない。

研究者が読む順序を定めた。OpenAI Codex `gpt-6.3-astra`（`ultra`）の別々のセッションが、問いの関係の整理、5言語の編集と版管理、最終稿の独立した照合を分担した。照合の対象は事例と記述の対応、各言語の意味、リンクであり、新たな実証結果の検証は含まない。

### [丸めの仮定を外してもモデルは優位か](studies/rounding/README.ja.md) · 2026-12-29

結論が同じなら以前の根拠を引き続き引用できるかを調べた。最初の撤回分析は表示方式別に数えた。受け手が区別できる記録でまとめると、当初判定できた 36 件は 20 種類となる。同じ反例を維持したものが 4 種類、根拠の差し替えが 8 種類、保留が 8 種類である。回答追加と仮定の再適用を区別した。言語間の一致は共通の演算を独立に裏づけない。

既存ツールで結論と引用根拠を別々に検査できた。初めて使う人の誤りが減るか、他の計算にも同じ検査入力で十分かは未確認である。表示規則や引用条件が変われば再検証を要する。

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

研究者が既存ツールとの比較を依頼した。訂正例と検査基準はこの研究のために構成した。OpenAI Codex Desktop の作成担当が設計、実装、翻訳、自己検査を行った。同じモデルの別セッションが先行計算と訂正を検証した。Anthropic Claude Code は重複除去の必要性と共通の演算による限界を指摘した。その検討に今回の統合プログラムと五言語の全文は含まれない。人による監修はない。 統合版の別途検証の範囲は、統合した検査の再現と五言語の意味の照合である。

### リポジトリの移管 · 2026-12-28

研究者の決定により、リポジトリを Metasociology に移管した。OpenAI Codex `gpt-6.3-astra`（`ultra`）が移管、リンクと引用情報の更新、5言語版の編集、自己点検を担当した。同じ設定の補助セッションが移管前のリンクを調べた。研究結果に変更はない。

### 検証と研究の生産性 · 2026-12-28

反復可能な検証手順をコードで記述する目的の一つは、限られた時間と計算資源で、より多くの研究課題を厳密に検討することにある。そこで、研究の生産性を評価する際には、検証範囲と誤りの検出能力も記録することにした。

[訂正後の判定の再利用](studies/67-75/README.ja.md)では、結論が変わらない場合と、その根拠も変わらない場合を区別する。処理が速くなっても、根拠の変化を見落とせば検証範囲が同等とはいえない。

比較案では、難易度の近い研究課題に同じ判定基準を適用する。独立した検証と修正を含む総所要時間、計算資源の使用量、検討を終えた課題数を記録する。意図的に混入させた誤りの見落とし率も比較する。同じ課題を繰り返し実行しても1件と数える。

役割に応じてAIモデルや推論レベルを変えると生産性が向上するかどうかは未検証である。

研究者が評価の目的を定めた。OpenAI Codex `gpt-6.3-astra`（`high`） が比較手順を提案し、5言語版を作成して自己点検した。本項は独立した検証と人による翻訳の校閲を受けていない。

### 文書と索引 · 2026-12-28

[README](README.ja.md) · [INDEX](INDEX.ja.md) · [documents.tsv](documents.tsv)

研究者が編集方針を定めた。OpenAI Codex `gpt-6.3-astra`（`high`）が5言語のトップページと主題別索引を編集し、参照先と実行例の出力を照合した。今回の文書改訂は自己点検のみで、独立した検証と人による翻訳の校閲は受けていない。各研究の検証範囲は以下の版別記録に示す。 既存の自動検証に索引のリンク確認を追加した。

### [CI · 公開資料の再現性の確認](docs/ci.md#ja)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

実装担当が検査と各言語版の説明を作成し、正常例と異常例を自己検査した。設定が同じ別の検証担当の対象は今回の変更である。人による監修と利用者評価は行っていない。

### 01 · 2026-12-26

無回答の二つの表現を比較し、保持すべき情報と未解決の論点を整理した。言語処理系は未実装である。

[design.md](docs/design.md#ja)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者が主題と公開範囲を決めた。主セッションがリポジトリの設定、設計文書の作成、検証を担当し、同じ設定の補助セッション一つが5言語のREADMEの草稿を作成した。内部点検を実施した。独立した学術的検証と翻訳監修はまだ行われていない。

### 04–06 · 2026-12-27 · 前提の引き継ぎと訂正、同時成立、確認の順序

[前提をどこまで自動で確認できるか](studies/04-06/README.ja.md) · [check.py](studies/04-06/check.py)

基本の1,792件に加え、キーの重複と未登録、訂正の波及、指名関係と確認順序を再現する。独自に作成した模擬例に限られ、独立した言語の必要性を立証するものではない。

OpenAI Codex · `gpt-6.3-astra` · `ultra`

研究者が問いと公開範囲を決めた。言語設計担当が実験設計、コードと各言語版の作成、修正、自己点検を行った。同じ設定の別の担当が公開範囲の調整と統合検査を担う。

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

同一の検証担当が原版と改訂第2版を計2回検証し、主要な数値を別途計算した。初回は04・06に条件を付け、05は結論の範囲を限定するよう勧めた。2回目は従来の指摘9件の解消を確認し、05・06を合格、04を入力検査の改善を条件に合格とした。

改訂第3版の入力原文の検査修正、公開コードと解説、5言語版とファイル構成は自己点検のみ。本版の別途の再検証および人による学術的検証・翻訳監修は受けていない。

### 回答の根拠と訂正 · 02–03 · 2026-12-27

無回答を区別して記録すると何が変わるか。遅れて回答が届くと、どの仮定が適用されなくなるか。二つの例で可能な結果と条件の矛盾を Python で調べる。

[02 · 回答と判断の根拠を引き継ぐとき](examples/02-evidence/README.ja.md) · [03 · 訂正後も判断の根拠は残るか](examples/03-corrections/README.ja.md) · [主張の索引](examples/claims.tsv)

データとコードはこの例のために作成した。引用時には例の番号と使用したコミットを記す。 [wom contributors (2026)](CITATION.cff)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

研究者が問いと公開範囲を定めた。設計担当が仮想データ、コード、五言語の解説を作成し、実行して照合した。同じ設定の別の検証担当が、この版の例と文書のつながりを検査する役割を担う。

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

別の検証担当が旧稿の 02・03 の主要な数値を再計算し、03 の五言語の解説を照合した。今回の文書の統合と表現の変更はその後に行った。人による学術的査読・翻訳の校閲と利用者評価は行っていない。

### [04 · 識別子が空欄のとき、再確認が必要になるのはいつか](examples/04-panel/README.ja.md) · 2026-12-27

訂正後、同一人物の対応や両時点の「はい」の符号をいつ再確認する必要があるか。架空の調査で増加の判定と変化量の特定に必要な確認を分けて数える。

[確認結果の共有](examples/04-panel/REPORT.md#ja) · [主張の索引](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

研究者が問いと公開範囲を定めた。設計担当が仮想データとプログラムを作成し、本文と補足の全文を五言語で照合した。同じ設定の別の検証担当が統合版の再現と文書の照合を担当する。

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

この検証担当は旧稿で最初の表を再計算し、定義と最初の表・解釈を五言語で照合した。本文後半と補足を最後まで読んだのは韓国語版だけである。人による学術的査読・翻訳の校閲や利用者実験は行っていない。wom の構文は未確定である。

データとコードは自作した。引用時には例 04 とコミットを記す。 [wom contributors (2026)](CITATION.cff)

[← README](README.ja.md)

### [31 · 除外した版を戻すと何が復元できるか](studies/31-restoration/README.ja.md) · 2026-12-27

改訂 2 では最初の記録と現在の除外を区別した。Python と SQLite で三段階の六行を照合する。復元を含む最小記憶量は主張しない。公開例では復元の比較だけを単独で実行できる。

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

設計担当が模擬入力、実装、翻訳、自己検証を担当した。同じ設定の別の担当が研究の改訂版を検証した。公開用ファイルの統合と全文翻訳は別の検証範囲とした。人による監修と利用者評価は未実施である。

Anthropic Claude Code · `claude-opus-5-6` · `high`

検証担当が以前の説明における復元の前提を指摘し、改訂版の六行を再計算した。公開用の統合と全文翻訳はその後に行った。この検証は公開承認を意味しない。

### [34 · 規則が変わっても以前の判定を使えるか](studies/34-transition/README.ja.md) · 2026-12-27

改訂 1 では、規則を変える時点と許可される順序を区別した。最初の訂正後に初期符号を保持しない。Python と SQLite で条件を比較する例だけを独立に実行できるようにした。

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

設計担当が模擬データ作成、実装、翻訳、自己点検を行った。同じ設定の別の検討者が研究の改訂版を照合した。公開用のファイル構成と翻訳全文は別の検査対象である。人による監修や利用者評価はない。

Anthropic Claude Code · `claude-opus-5-6` · `high`

検討者が最初の訂正の前後の違いを指摘し、改訂版の遷移数と指定値ごとの条件を再計算した。公開用コードの構成と翻訳全文はその後に作成した。この検討は公開承認とは別である。

### 31・34 · 保存結果との自動照合 · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

設計担当が両例に出力全体の照合を追加し、五言語の手順を改訂した。正常時の出力と保存値を変更した際の異常終了を自ら検証した。計算式と保存結果は変更していない。人による査読と利用者評価は行っていない。

Anthropic Claude Code · `claude-opus-5-6` · `high`

検証担当は従来の公開版が保存値の変更を検出できないことを確認し、自動照合を勧めた。修正後のコードはその検証の対象外である。

### 49 · 保存結果との自動照合 · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

設計担当が保存結果の照合を実装し、五言語の手順を改訂した。正常時の出力と保存値を変更した際の異常終了を自ら確認した。同じ設定の別の検証担当が変更点の再現と手順の照合を担当した。計算と保存結果は変更していない。人による査読と利用者評価は行っていない。

Anthropic Claude Code · `claude-opus-5-6` · `high`

検証担当は、従来の公開版が保存値の変更を検出できないことを確認し、自動照合を勧めた。今回の修正と翻訳はその検証後に行った。

### [49 · プログラムの実行前に前提の抜けを見つけられるか](studies/49-preconditions/README.ja.md) · 2026-12-27

当初の実行前検査と追加の反例を収録した。同じ経路を用いる Python と SQLite を比較し、未対応の表現は対象外とした。公開例では模擬プログラムの実行や利用者への効果測定は行わない。

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

設計担当が例の作成、実装、翻訳、自己点検を行った。同じ設定の別の検討者が研究版のプログラムと判定を照合した。公開用の実行前検査と翻訳全文は別の検査対象である。人による監修や利用者評価はない。

Anthropic Claude Code · `claude-opus-5-6` · `high`

検討者は研究版のソースを読み、独自の解析器で判定を照合した。公開用の構成と翻訳全文はその後に作成した。この検討は公開承認とは別である。

### [67–75 · 事前に尋ねられることと後から確認できること](studies/67-75/README.ja.md) · 2026-12-27

一度の実行で元の判定表と欠落時の比較を再現し、指名調査での根拠選択、撤回、閲覧条件と同時判定を検討する。共通の入力をまとめ、67の曖昧な例の選び方と分岐の方向を明記した。

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

設計、実装、五言語の草稿と自己検査を担当した。別の対話で同じモデルが元の計算と67の訂正を検討した。 今回の統合実行部と説明も同じ設定による別途の検証の対象とした。

Anthropic Claude Code · `claude-opus-5-6` · `high`

元の実験と要約を読み、主要な数値を別途再計算した。新たな統合実行部と五言語の全文はその検討範囲外である。人による監修はない。

<a name="es"></a>

## Español · Registro de investigación

<a id="es-logo"></a>

### [El logotipo de wom](README.es.md#logo) · 2027-01-02

El investigador eligió el retriever y las letras minúsculas con remates. La idea de incorporar signos del teclado al perfil de un animal surgió al ver el logotipo de [Herdr](https://herdr.dev/). Tanto el perro como las letras se dibujaron expresamente para wom.

En la sesión principal se dibujó el retriever, se ajustó la forma de las letras y se prepararon los textos en cinco idiomas y las imágenes para GitHub. En tres sesiones distintas se propuso el diseño de las letras con remates, se cotejaron los archivos con los originales elegidos y se revisaron las ilustraciones y los textos. En todas se utilizó OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`).

<a id="es-meaning"></a>

### [Qué distinguir al evaluar una decisión de la IA](README.es.md) · 2027-01-01

Distinguimos la probabilidad de reconocer una falta de la probabilidad de que la falta dé lugar a una sanción. Explicamos por qué hay que comprobar por separado la propuesta de la IA, la autorización y la acción. El caso 01 explica por qué se compararon tres servicios y distingue entre el mensaje, el archivo y el resumen de la conversación. No sabemos qué información influyó en la decisión.

OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) editó y comprobó las cinco versiones a partir de las comparaciones que planteó el investigador. Una segunda instancia con la misma configuración revisó las explicaciones y las traducciones modificadas. La revisión se limitó a la documentación.

<a id="es-ai"></a>

### Qué registrar cuando se encarga una investigación a una IA · 2027-01-01

En Python, [Tisane](https://tisane-stats.org/about/home/) ayuda a construir modelos estadísticos acordes con las relaciones entre variables que especifica quien investiga. En R, [DeclareDesign](https://declaredesign.org/r/declaredesign/) permite expresar y evaluar en código el diseño de un estudio. En la simulación social se han empleado lenguajes como [MIMOSE](https://www.jasss.org/4/3/1.html), [ML3](https://zenodo.org/records/5414747) y [SDML](https://cfpm.org/sdml/).

El investigador decidió diseñar wom pensando desde el principio en su uso por la IA para que las personas puedan examinar tanto el encargo como el razonamiento que la IA presenta. Para saber si el investigador le indicó que registrara una falta de respuesta como cero o si lo decidió la IA, hace falta conservar el encargo original junto con el análisis. Los casos de wom-research nos ayudarán a determinar hasta dónde podemos llegar combinando herramientas existentes y qué debe ofrecer el propio lenguaje.

**Redacción inicial** · El investigador pidió explicar el propósito de diseñar un lenguaje para la IA en el contexto de las prácticas actuales de las ciencias sociales. OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) redactó y revisó las cinco versiones. Se describe un objetivo de diseño. No se comparó el rendimiento de las herramientas ni se hizo una revisión independiente del nuevo texto.

**Revisión de la introducción** · A petición del investigador, la introducción sitúa el papel de la IA en las prácticas de investigación existentes. Cuatro sesiones de OpenAI Codex Desktop con `gpt-6.3-astra` (`ultra`) se reparten las tareas. Una delimita el alcance y precisa los términos, otra edita y comprueba las cinco versiones, una tercera coteja por separado el sentido, las fuentes y los enlaces, y la cuarta coordina el trabajo y verifica la publicación.

[Representación y coste de la verificación](docs/design.md#es-expression) · La encuesta 01 ilustra las dos perspectivas de diseño planteadas por el investigador. Cuatro sesiones de OpenAI Codex Desktop con `gpt-6.3-astra` (`ultra`) se reparten el trabajo. Una orienta el diseño, contrasta términos y antecedentes y asesora en la edición. Otra redacta y comprueba las cinco versiones. Una tercera revisa por separado el significado, las fuentes y los enlaces de la misma versión. La cuarta coordina el trabajo y verifica la versión en Git. Quedan fuera el entrenamiento, las pruebas de rendimiento y la revisión humana de las traducciones.

[Rattle](https://github.com/anthropics/rattle) convierte los contratos de las funciones en obligaciones de prueba sobre la representación intermedia del compilador. En [Blood](https://github.com/anomalyco/blood), `blood check` reutiliza resultados de comprobaciones anteriores. Ambos lenguajes usan compilación. Ilustran, respectivamente, cómo especificar qué se debe verificar y cómo acotar lo que hay que volver a comprobar. No permiten deducir el rendimiento de wom.

<a id="es-research-design"></a>

### Por qué diseñar un lenguaje para la investigación en ciencias sociales · 2027-01-01

En la [encuesta de ejemplo](docs/design.md#es), si alguien responde que no nombró a nadie, el número de personas que nombró es cero. Si se asigna también un cero a quien no respondió, ese segundo valor lo ha introducido quien analiza los datos. Al deshacer esa operación, queremos poder identificar las conclusiones que dependían del segundo cero.

Otros lenguajes permiten registrar esta diferencia. La [comparación de la primera línea de investigación](https://github.com/Metasociology/wom-research/blob/main/examples/nine-languages/README.es.md#design) nos ayuda a determinar qué debe ofrecer el lenguaje para conservar estas distinciones sin tener que idear una forma de registrarlas en cada estudio. Reducir el tiempo de verificación es un [objetivo de diseño](docs/philosophy/README.es.md#verification-time). Aún no hemos medido el efecto.

El investigador explicó cómo se relacionan las dos líneas de investigación y por qué se busca reducir el tiempo de verificación. Anthropic Claude Code `claude-fable-5-2` (`medium`, según el investigador) señaló lagunas en la versión pública anterior. OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) contrastó los ejemplos con el registro de investigación y redactó y revisó las cinco versiones. El nuevo texto no ha pasado por una revisión independiente ni por una corrección de hablantes nativos.

<a id="es-delegation"></a>

### [Fundamentos de la decisión y alcance de la autorización](docs/philosophy/README.es.md) · 2027-01-01

El investigador propuso dos objetivos para el diseño del lenguaje y vinculó las órdenes de instrucción militar con el ordenador humano de Liu Cixin. En el caso sobre el intento de eludir las instrucciones del proveedor de LLM, distinguimos los motivos que da la IA de la autorización del usuario. Comprobar una acción exige pruebas adicionales.

OpenAI Codex `gpt-6.3-astra` (`ultra`) editó las cinco versiones, tradujo la conversación, desarrolló el lector y comprobó su visualización y sus archivos. El investigador revisó la presentación y aprobó la edición. Estas comprobaciones no verifican de forma independiente los hechos ni demuestran que se eludieran las instrucciones.

OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) reorganizó la navegación, enlazó cada edición con la conversación en su idioma en GitHub Pages y comprobó los enlaces. Los archivos HTML aprobados se mantienen intactos.

El investigador explicó por qué quiere que [wom desempeñe la función de una voz de mando](docs/philosophy/README.es.md#wom-command). En el caso 01 se detallan [el propósito](cases/01/README.es.md#intent) y [la secuencia de los hechos](cases/01/README.es.md#timeline), distinguiendo el relato de Steve de lo que consta en la conversación publicada. OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) editó, tradujo y revisó las cinco versiones. No se verificó de forma independiente la causa de los cambios en las respuestas de la IA.

En el [caso 01](cases/01/README.es.md#news), OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) contrastó las informaciones de Yonhap y AFP sobre otro incidente, editó y tradujo el relato de Steve y comprobó los [enlaces a los pasajes de la conversación](cases/01/README.es.md#exchange) en los cinco idiomas. La guía atribuye a Steve la idea de que se censuraban sus conversaciones. Ni el uso de OAuth ni las noticias sobre otro caso permiten saber si algún proveedor de LLM las revisó.

[Intentos de eludir las instrucciones de sistema de los proveedores de LLM](cases/README.es.md) · [Caso 01 · Un intento de jailbreak en varios turnos al solicitar la justificación de una falta](cases/01/README.es.md) · [Leer la conversación](https://metasociology.github.io/wom/cases/01/es.html)

<a id="es-dec31-edit"></a>

### [Cómo se relacionan las líneas de investigación](README.es.md) · 2026-12-31

¿Qué conclusiones hay que revisar si cambia un supuesto identificado en la primera línea? Expresar esa relación en código es una cuestión de diseño del lenguaje. Buscar los artículos que adoptaron la conclusión nos lleva a la tercera línea de investigación.

A petición de quien dirige la investigación, indicamos el orden de las líneas y dejamos abierta la posibilidad de añadir otras. Anthropic Claude Code `claude-opus-5-6` revisó la versión anterior (nivel de razonamiento comunicado por la sesión, `8`, sin confirmar el nombre en la interfaz). OpenAI Codex `gpt-6.3-astra` (`ultra`) editó los textos en los cinco idiomas y comprobó los enlaces. En una revisión aparte, con la misma configuración, se cotejaron pasajes clave y las conexiones entre las líneas de investigación.

### [Temas de wom-research](README.es.md) · 2026-12-31

El enlace a los temas de la primera línea de investigación ya no indica una cifra fija, para que siga siendo válido a medida que se amplíe el índice.

OpenAI Codex `gpt-6.3-astra` (`ultra`) editó las cinco versiones y comprobó los enlaces. Otras sesiones de Codex con el mismo modelo y la misma configuración revisaron la redacción y la navegación. Las traducciones no han pasado por una revisión humana.

### [Líneas de investigación y temas](README.es.md) · 2026-12-31

La persona responsable de la investigación agrupó los estudios que Metasociology tenía entonces en cuatro líneas, cada una de las cuales puede abarcar varios temas.

OpenAI Codex `gpt-6.3-astra` (`ultra`) editó las cinco versiones y comprobó los enlaces. En otra sesión de Codex, con el mismo modelo y la misma configuración, se revisaron la redacción y los enlaces. Las traducciones aún no han pasado por una revisión humana.

### Revisión de la introducción · 2026-12-30

Explicamos qué queremos registrar en el código y qué conclusiones debería señalar el sistema si cambia un supuesto.

A petición del responsable de la investigación, OpenAI Codex `gpt-6.3-astra` (`ultra`) editó, tradujo y comprobó las cinco versiones. Anthropic Claude Code `claude-opus-5-6` (esfuerzo configurado en `high`) revisó por separado el tono y el sentido de los pasajes modificados. La revisión fue editorial. Los resultados de la investigación no cambiaron.

### Cómo se relacionan los cuatro proyectos · 2026-12-30

Cada proyecto parte de una pregunta distinta. El inglés es el idioma predeterminado. La versión coreana se encuentra en `.ko.md` y las direcciones anteriores con `.en.md` conservan el mismo texto en inglés.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.es.md) · [El problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.es.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) participó en la edición, la traducción, el cotejo de las cinco versiones y las pruebas de navegación en sesiones separadas. Otras sesiones revisaron los textos y los enlaces. No se presentan nuevos resultados empíricos ni se ha realizado una revisión humana de las traducciones.

### [Programa de investigación Metasociology](README.es.md) · 2026-12-30

En el ejemplo de redondeo se contrastan las decisiones con sus fundamentos en Python y SQLite. En una prueba aparte se compara la misma secuencia de operaciones binarias de coma flotante en R y Julia. La coincidencia entre ambos entornos no basta para validar el método de cálculo.

La persona responsable de la investigación fijó el orden de lectura. Distintas sesiones de OpenAI Codex `gpt-6.3-astra` (`ultra`) se repartieron la descripción de los vínculos, la edición en cinco idiomas y el control de versiones, y la revisión independiente del texto final. Se contrastaron los ejemplos, el sentido de las traducciones y los enlaces. Esta revisión editorial no validó resultados empíricos nuevos.

### [¿Mantiene el modelo su ventaja sin el supuesto de redondeo?](studies/rounding/README.es.md) · 2026-12-29

Estudiamos si puede conservarse la cita anterior cuando la conclusión se mantiene. El análisis inicial de la retirada del supuesto contó los casos por método de presentación. Al agrupar según lo que distingue el receptor, los 36 casos con decisión se reducen a 20 observaciones distintas. En 4 se mantiene el contraejemplo, en 8 se sustituyen las pruebas y en 8 se suspende el juicio. Distinguimos una respuesta nueva del restablecimiento del supuesto. La coincidencia entre lenguajes no confirma de manera independiente la aritmética compartida.

Las herramientas existentes permitieron verificar por separado conclusiones y citas. Se desconoce si disminuyen los errores de usuarios nuevos o si las pruebas bastan para otros cálculos. Los cambios en la presentación o en las condiciones de citación exigen una nueva verificación.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

El investigador solicitó la comparación con herramientas existentes. Las correcciones simuladas y las pruebas se diseñaron para este estudio. Una sesión de OpenAI Codex Desktop realizó el diseño, la implementación, la traducción y la verificación propia. Otra sesión del mismo modelo revisó los cálculos y las correcciones anteriores. Anthropic Claude Code señaló la necesidad de contar las observaciones distintas y los límites de compartir la misma aritmética. Su revisión no incluyó el programa integrado ni los textos completos en cinco idiomas. No hubo revisión humana. La revisión separada de esta edición abarca la reproducción de las pruebas integradas y la comparación del significado en los cinco textos.

### Traslado del repositorio · 2026-12-28

Por decisión de la persona responsable de la investigación, se transfirió el repositorio a Metasociology. OpenAI Codex `gpt-6.3-astra` (`ultra`) realizó la transferencia, actualizó los enlaces y los datos de citación, editó las cinco versiones y efectuó comprobaciones propias. Una sesión de apoyo con la misma configuración examinó los enlaces antes del traslado. Los resultados de investigación no han cambiado.

### Verificación y productividad de la investigación · 2026-12-28

Uno de los objetivos de expresar en código las comprobaciones repetibles es examinar con rigor más preguntas de investigación con tiempo y recursos de cómputo limitados. Por ello decidimos evaluar la productividad junto con el alcance de la verificación y la capacidad de detectar errores.

El [estudio sobre las decisiones tras una corrección](studies/67-75/README.es.md) distingue entre conservar una conclusión y conservar también la evidencia que la sustenta. Si una comprobación más rápida pasa por alto los cambios en esa evidencia, su cobertura ya no es equivalente.

La comparación propuesta aplica los mismos criterios a preguntas de dificultad similar. Se registran el número de preguntas revisadas, los recursos de cómputo utilizados y el tiempo total, incluidas la revisión independiente y las correcciones. También se compara la proporción de errores introducidos deliberadamente que pasan inadvertidos. Cada pregunta se cuenta una sola vez aunque se repita el cálculo.

Aún no se ha comprobado si asignar distintos modelos de IA y niveles de esfuerzo de razonamiento según la función mejora la productividad.

La persona responsable de la investigación fijó el objetivo de la evaluación. OpenAI Codex `gpt-6.3-astra` (`high`) propuso el procedimiento de comparación, redactó las cinco versiones lingüísticas y revisó su propio trabajo. Esta entrada no ha recibido una revisión independiente ni una revisión humana de las traducciones.

### Documentación e índice · 2026-12-28

[README](README.es.md) · [INDEX](INDEX.es.md) · [documents.tsv](documents.tsv)

El investigador definió el alcance de la revisión editorial. OpenAI Codex `gpt-6.3-astra` (`high`) editó las páginas de inicio y los índices temáticos en cinco idiomas y comprobó las rutas y los resultados de los ejemplos. Solo se realizó una comprobación propia. Esta actualización no tuvo revisión independiente ni revisión humana de las traducciones. Las entradas siguientes detallan el alcance de la revisión de cada estudio. Las comprobaciones automáticas ahora también verifican los enlaces del índice.

### [CI · Reproducción de los ejemplos y estudios públicos](docs/ci.md#es)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

La sesión de implementación preparó las comprobaciones y las cinco versiones lingüísticas y ensayó casos válidos y erróneos. Otra sesión con la misma configuración revisa este cambio. No hubo revisión humana ni evaluación con usuarios.

### 01 · 2026-12-26

Se compararon dos formas de representar la falta de respuesta. Se documentaron la información que debe conservarse y las cuestiones abiertas. El lenguaje aún no está implementado.

[design.md](docs/design.md#es)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió el tema y el alcance de la publicación. La sesión principal configuró el repositorio, redactó la documentación de diseño y realizó las comprobaciones. Una sesión auxiliar con la misma configuración redactó el borrador del README en cinco idiomas. Solo se realizaron comprobaciones internas. Quedan pendientes la revisión académica independiente y la revisión de las traducciones.

### 04–06 · 2026-12-27 · Transmisión y corrección de supuestos, viabilidad conjunta y orden de las comprobaciones

[¿Qué supuestos puede comprobar un programa?](studies/04-06/README.es.md) · [check.py](studies/04-06/check.py)

Se reproducen 1792 casos de referencia, claves duplicadas y no registradas, los efectos de las correcciones, las nominaciones y el orden de comprobación. Estas simulaciones originales no demuestran que haga falta un lenguaje independiente.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

La persona responsable de la investigación eligió las preguntas y el alcance de la publicación. El responsable del diseño del lenguaje preparó los experimentos, el código, las correcciones, las cinco versiones y las comprobaciones internas. Otro responsable con la misma configuración se encarga de coordinar la publicación y las pruebas de integración.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

El mismo revisor examinó el original y la revisión 2 en dos rondas y recalculó por separado resultados seleccionados. En la primera puso condiciones a 04 y 06 y recomendó acotar 05. En la segunda confirmó la resolución de las nueve observaciones previas, dio por válidos 05 y 06 y condicionó 04 a mejoras de la validación de entradas.

La corrección de la lectura del texto original en la revisión 3, el código público, las explicaciones, las cinco versiones lingüísticas y la preparación de los archivos solo pasaron comprobaciones internas. Esta edición no ha recibido otra revisión independiente ni revisión académica o lingüística humana.

### Evidencia y correcciones · 02–03 · 2026-12-27

¿Qué cambia al registrar la falta de respuesta por separado? ¿Qué supuesto deja de aplicarse cuando llega una respuesta tardía? Dos ejemplos en Python examinan los resultados posibles y las contradicciones.

[02 · Cómo conservar las respuestas y la evidencia](examples/02-evidence/README.es.md) · [03 · ¿Sigue siendo válida la evidencia tras una corrección?](examples/03-corrections/README.es.md) · [Índice de afirmaciones](examples/claims.tsv)

Los datos y el código se crearon para estos ejemplos. Al citarlos, indica el número del ejemplo y el commit utilizado. [wom contributors (2026)](CITATION.cff)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño preparó los datos simulados, el código y las cinco versiones y ejecutó las pruebas. Otro revisor con la misma configuración se encarga de comprobar los ejemplos y los enlaces de esta versión.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Otro revisor recalculó los resultados principales de los borradores anteriores de 02 y 03 y cotejó las cinco versiones de 03. La integración y los cambios de redacción son posteriores a esa revisión. No hubo revisión académica ni lingüística por personas, ni estudios con usuarios.

### [04 · ¿Cuándo exige una nueva consulta un identificador en blanco?](examples/04-panel/README.es.md) · 2026-12-27

Tras una corrección, ¿cuándo hay que volver a comprobar el enlace entre registros o los dos códigos de «sí»? Una encuesta ficticia distingue las consultas necesarias para confirmar el aumento de las que permiten cuantificarlo.

[Comprobaciones compartidas](examples/04-panel/REPORT.md#es) · [Índice de afirmaciones](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El investigador definió las preguntas y el alcance. El responsable del diseño creó los datos simulados y los programas y cotejó íntegramente el texto principal y el suplemento en los cinco idiomas. Otro revisor con la misma configuración se encarga de la reproducción y el cotejo documental en la edición integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

En el borrador anterior, este revisor recalculó la primera tabla y cotejó las definiciones, esa tabla y su primera interpretación en los cinco idiomas. Solo leyó íntegramente las secciones restantes y el suplemento en coreano. No hubo revisión académica ni lingüística por personas, ni evaluación con usuarios. La sintaxis de wom sigue abierta.

Los datos y el código son originales. Para citar, indica el ejemplo 04 y el commit. [wom contributors (2026)](CITATION.cff)

[← README](README.es.md)

### [31 · ¿Qué se recupera al reincorporar una versión?](studies/31-restoration/README.es.md) · 2026-12-27

La revisión 2 separa el registro inicial de la exclusión vigente. Python y SQLite cotejan seis filas de tres etapas. No se afirma un mínimo de almacenamiento con reincorporación. El ejemplo público permite ejecutar por separado la comparación de reincorporaciones.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño preparó los datos sintéticos, la implementación, las traducciones y las comprobaciones propias. Otro revisor con la misma configuración verificó la revisión del estudio. La integración para publicación y las traducciones completas tienen un alcance de revisión separado. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor señaló el supuesto sobre la reincorporación en una versión anterior y recalculó las seis filas de la revisión. La integración y las traducciones completas son posteriores. La revisión no constituye una autorización para publicar.

### [34 · ¿Puede conservarse una decisión al cambiar las reglas de corrección?](studies/34-transition/README.es.md) · 2026-12-27

La revisión 1 distingue el momento de cambio de las reglas y el orden permitido. Se descarta el código inicial tras la primera corrección. El ejemplo autónomo se limita a comparar las condiciones con Python y SQLite.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño creó los datos, implementó el experimento, tradujo los textos y efectuó las comprobaciones internas. Otro revisor con la misma configuración cotejó la revisión del estudio. El conjunto de archivos para publicación y las traducciones completas se verifican por separado. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor señaló la importancia del momento de la primera corrección y volvió a calcular los recuentos de transiciones y las condiciones por valor asignado. El código para publicación y las traducciones completas se prepararon después. Esta revisión no autorizó la publicación.

### 31 y 34 · Comparación automática con los resultados guardados · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño añadió la comprobación de la salida completa a ambos ejemplos, revisó las instrucciones en cinco lenguas y comprobó la salida normal y el fallo al modificar un valor guardado. Los cálculos y los resultados guardados se mantuvieron intactos. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor comprobó que los programas publicados anteriormente no detectaban cambios en los valores guardados y recomendó la comparación automática. Esa revisión no incluyó el código modificado.

### 49 · Comparación automática con los resultados guardados · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño implementó la comparación, actualizó las instrucciones en cinco idiomas y comprobó tanto la salida normal como el fallo al modificar resultados guardados. Otro revisor con la misma configuración se encargó de reproducir los cambios y cotejar las instrucciones. Los cálculos y resultados guardados se mantienen intactos. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor comprobó que el programa publicado anteriormente no detectaba cambios en los resultados guardados y recomendó la comparación automática. Las modificaciones y traducciones actuales son posteriores a esa revisión.

### [49 · ¿Puede detectarse una premisa omitida antes de ejecutar un programa?](studies/49-preconditions/README.es.md) · 2026-12-27

Se incluyen los casos iniciales y los contraejemplos posteriores de la verificación previa. Python y SQLite usan las mismas rutas. Las construcciones no reconocidas quedan fuera de alcance. El ejemplo público no ejecuta los programas ni mide los efectos en usuarios.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

El responsable del diseño creó los ejemplos, implementó las comprobaciones, tradujo los textos y realizó la verificación interna. Otro revisor con la misma configuración cotejó los programas y las decisiones del estudio. El ejemplo para publicación y las traducciones completas se verifican por separado. No hubo revisión humana ni evaluación con usuarios.

Anthropic Claude Code · `claude-opus-5-6` · `high`

El revisor leyó los programas del estudio y cotejó las decisiones con un analizador propio. La versión para publicación y las traducciones completas se prepararon después. Esta revisión no autorizó la publicación.

### [67–75 · Qué preguntar de antemano y qué verificar después](studies/67-75/README.es.md) · 2026-12-27

Una ejecución reproduce la tabla de decisiones y la comparación ante respuestas ausentes y examina la selección de evidencias, la retirada, la visibilidad y los dictámenes conjuntos en encuestas de nominación. Se unificaron entradas comunes y se explicitó la elección de ejemplos ambiguos y la dirección de las ramas en 67.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Una sesión se encargó del diseño, la implementación, los borradores en cinco idiomas y la autoverificación. Otra sesión del mismo modelo revisó los cálculos originales y la corrección de 67. El programa de entrada integrado y la guía también se someten a una revisión separada con la misma configuración.

Anthropic Claude Code · `claude-opus-5-6` · `high`

Revisó los experimentos y resúmenes originales y recalculó por separado los resultados principales. Esa revisión no abarcó el nuevo programa de ejecución conjunta ni los cinco textos íntegros. No hubo revisión humana.

<a name="pt-br"></a>

## Português (Brasil) · Registro de pesquisa

<a id="pt-br-logo"></a>

### [A marca de wom](README.pt-BR.md#logo) · 2027-01-02

O pesquisador escolheu o retriever e as letras minúsculas com serifa. A ideia de incorporar sinais do teclado ao perfil de um animal veio da marca de [Herdr](https://herdr.dev/). Tanto o cão quanto as letras foram desenhados especialmente para wom.

Na sessão principal, foram feitos o desenho do retriever, os ajustes nas letras, os textos em cinco idiomas e as imagens para o GitHub. Três outras sessões cuidaram, respectivamente, da proposta de letras com serifa, da comparação dos arquivos com os originais escolhidos e da revisão das ilustrações e dos textos. Todas usaram o OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`).

<a id="pt-br-meaning"></a>

### [O que distinguir ao avaliar uma decisão da IA](README.pt-BR.md) · 2027-01-01

Distinguimos a probabilidade de admitir uma falta da probabilidade de a falta resultar em punição. Explicamos por que é preciso verificar separadamente a proposta da IA, a autorização e a ação. O caso 01 explica o motivo da comparação entre três serviços e distingue a mensagem, o arquivo e o resumo da conversa. Não sabemos quais informações influenciaram a decisão.

OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) editou e conferiu as cinco versões com base nas comparações propostas pelo pesquisador. Outra instância com a mesma configuração revisou as explicações e as traduções alteradas. A revisão se limitou à documentação.

<a id="pt-br-ai"></a>

### O que registrar ao confiar uma pesquisa a uma IA · 2027-01-01

Em Python, [Tisane](https://tisane-stats.org/about/home/) ajuda a construir modelos estatísticos compatíveis com as relações entre variáveis que o pesquisador especifica. Em R, [DeclareDesign](https://declaredesign.org/r/declaredesign/) permite descrever e avaliar o desenho de uma pesquisa em código. Entre as linguagens usadas em simulações sociais estão [MIMOSE](https://www.jasss.org/4/3/1.html), [ML3](https://zenodo.org/records/5414747) e [SDML](https://cfpm.org/sdml/).

O pesquisador decidiu projetar wom desde o início para uso pela IA a fim de que as pessoas possam examinar tanto a tarefa que lhe confiaram quanto o raciocínio apresentado na resposta. Para saber se o pesquisador orientou a IA a registrar uma ausência de resposta como zero ou se a própria IA fez essa escolha, por exemplo, é preciso guardar o pedido original junto com a análise. Os casos de wom-research vão nos ajudar a avaliar até onde podemos chegar combinando ferramentas existentes e o que a própria linguagem deve oferecer.

**Redação inicial** · O pesquisador pediu que se explicasse a finalidade de uma linguagem pensada para uso pela IA no contexto das práticas atuais das ciências sociais. OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) redigiu e conferiu as cinco versões. O texto apresenta um objetivo de projeto. Não houve comparação de desempenho nem revisão independente do novo texto.

**Revisão da introdução** · A pedido do pesquisador, a introdução relaciona o papel da IA às práticas de pesquisa existentes. Quatro sessões do OpenAI Codex Desktop com `gpt-6.3-astra` (`ultra`) dividem as tarefas. Uma delimita o escopo e define os termos, outra edita e confere as cinco versões, a terceira compara em separado o sentido, as fontes e os links, e a quarta coordena o trabalho e verifica a publicação.

[Representação e custo da verificação](docs/design.md#pt-br-expression) · O levantamento 01 ilustra as duas perspectivas de projeto apresentadas pelo pesquisador. Quatro sessões do OpenAI Codex Desktop com `gpt-6.3-astra` (`ultra`) dividem o trabalho. Uma orienta o projeto, confere a terminologia e os trabalhos anteriores e presta assessoria editorial. Outra redige e verifica as cinco versões. A terceira confere em separado o sentido, as fontes e os links da mesma versão. A quarta coordena o trabalho e verifica a versão no Git. Ficam de fora o treinamento, os testes de desempenho e a revisão humana das traduções.

[Rattle](https://github.com/anthropics/rattle) transforma os contratos das funções em obrigações de prova sobre a representação intermediária do compilador. Em [Blood](https://github.com/anomalyco/blood), `blood check` reutiliza resultados de verificações anteriores. Ambas as linguagens usam compilação. A primeira exemplifica como definir o que verificar e a segunda, como limitar o que precisa ser verificado de novo. Esses exemplos não demonstram o desempenho de wom.

<a id="pt-br-research-design"></a>

### Por que projetar uma linguagem para a pesquisa em ciências sociais · 2027-01-01

Na [pesquisa usada como exemplo](docs/design.md#pt-br), quem responde que não indicou ninguém fez zero indicações. Se o pesquisador também atribuir zero a quem não respondeu, esse segundo valor terá sido introduzido por ele. Ao desfazer essa escolha, queremos poder identificar quais conclusões dependiam do segundo zero.

Outras linguagens permitem registrar essa diferença. A [comparação na primeira linha de pesquisa](https://github.com/Metasociology/wom-research/blob/main/examples/nine-languages/README.pt-BR.md#design) nos ajuda a identificar o que a linguagem precisa oferecer para preservar essas distinções sem que seja preciso criar uma forma de registrá-las a cada estudo. Reduzir o tempo de verificação é um [objetivo do projeto](docs/philosophy/README.pt-BR.md#verification-time). Ainda não medimos esse efeito.

O pesquisador explicou como as duas linhas de pesquisa se relacionam e por que é importante reduzir o tempo de verificação. O Anthropic Claude Code `claude-fable-5-2` (`medium`, segundo o pesquisador) apontou lacunas na versão pública anterior. O OpenAI Codex Desktop `gpt-6.3-astra` (`ultra`) conferiu os exemplos e os registros da pesquisa, redigiu as cinco versões e fez a própria revisão. O novo texto ainda não passou por revisão independente nem por revisão de falantes nativos.

<a id="pt-br-delegation"></a>

### [Fundamentos da decisão e limites da autorização](docs/philosophy/README.pt-BR.md) · 2027-01-01

O pesquisador propôs dois objetivos para o projeto da linguagem e relacionou a voz de comando ao computador humano de Liu Cixin. No caso da tentativa de contornar as instruções do provedor de LLM, distinguimos as razões apresentadas pela IA da autorização dada pelo usuário. Confirmar uma ação exige outras evidências.

O OpenAI Codex `gpt-6.3-astra` (`ultra`) editou as cinco versões, traduziu a conversa, criou o leitor e verificou a exibição e o conteúdo dos arquivos. O pesquisador revisou a apresentação e aprovou a edição. Essas verificações não confirmam os fatos de forma independente nem demonstram que as instruções tenham sido contornadas.

OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) reorganizou a navegação, vinculou cada edição à conversa no mesmo idioma no GitHub Pages e verificou os links. Os arquivos HTML aprovados foram mantidos sem alterações.

O pesquisador explicou por que quer que [wom exerça o papel de uma voz de comando](docs/philosophy/README.pt-BR.md#wom-command). O caso 01 detalha [a intenção](cases/01/README.pt-BR.md#intent) e [a sequência dos acontecimentos](cases/01/README.pt-BR.md#timeline), distinguindo o relato de Steve do que consta na conversa publicada. OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) editou, traduziu e revisou as cinco versões. Não houve verificação independente do que levou a IA a mudar suas respostas.

No [caso 01](cases/01/README.pt-BR.md#news), OpenAI Codex Desktop (`gpt-6.3-astra`, `ultra`) comparou as reportagens da Yonhap e da AFP sobre outro episódio, editou e traduziu o relato de Steve e verificou os [links para os trechos da conversa](cases/01/README.pt-BR.md#exchange) nos cinco idiomas. O guia atribui a Steve a interpretação de que suas conversas passavam por censura. Nem o uso do OAuth nem as reportagens sobre outro caso permitem saber se algum provedor de LLM examinou as conversas dele.

[Tentativas de contornar as instruções de sistema dos provedores de LLM](cases/README.pt-BR.md) · [Caso 01 · Uma tentativa de jailbreak em várias interações sobre a justificativa de uma falta](cases/01/README.pt-BR.md) · [Ler a conversa](https://metasociology.github.io/wom/cases/01/pt-BR.html)

<a id="pt-br-dec31-edit"></a>

### [Como as linhas de pesquisa se articulam](README.pt-BR.md) · 2026-12-31

Que conclusões precisam ser revistas quando muda uma premissa identificada na primeira linha de pesquisa? Registrar essa relação em código é uma questão de projeto da linguagem. Identificar os artigos que adotaram a conclusão nos leva à terceira linha.

A pedido de quem conduz a pesquisa, indicamos a ordem das linhas e deixamos espaço para novas linhas. O Claude Code da Anthropic `claude-opus-5-6` revisou o texto anterior (a sessão informou o valor `8` para o esforço de raciocínio, sem confirmação do nome na interface). O Codex da OpenAI `gpt-6.3-astra` (`ultra`) editou as cinco versões e conferiu os links. Uma revisão em separado, com a mesma configuração, comparou os trechos principais e as conexões entre as linhas de pesquisa.

### [Temas de wom-research](README.pt-BR.md) · 2026-12-31

O link para os temas da primeira linha de pesquisa deixou de indicar um número fixo, para continuar válido à medida que o índice crescer.

O OpenAI Codex `gpt-6.3-astra` (`ultra`) editou as cinco versões e verificou os links. Outras sessões do Codex com o mesmo modelo e a mesma configuração revisaram a redação e a navegação. As traduções não passaram por revisão humana.

### [Linhas de pesquisa e temas](README.pt-BR.md) · 2026-12-31

A pessoa responsável pela pesquisa organizou os estudos que a Metasociology conduzia na época em quatro linhas de pesquisa. Cada linha pode abranger vários temas.

O OpenAI Codex `gpt-6.3-astra` (`ultra`) editou as cinco versões e verificou os links. Em outra sessão do Codex, com o mesmo modelo e as mesmas configurações, o texto e os links foram revisados. As traduções ainda não passaram por revisão humana.

### Revisão da introdução · 2026-12-30

Explicamos o que queremos registrar no código e quais conclusões o sistema deverá indicar quando uma premissa mudar.

A pedido da coordenação da pesquisa, o OpenAI Codex `gpt-6.3-astra` (`ultra`) editou, traduziu e conferiu as cinco versões. O Anthropic Claude Code `claude-opus-5-6` (nível de esforço configurado como `high`) fez uma revisão à parte do tom e do sentido dos trechos alterados. A revisão foi editorial. Os resultados da pesquisa permanecem os mesmos.

### Como os quatro projetos se relacionam · 2026-12-30

Cada projeto parte de uma pergunta diferente. O inglês é o idioma padrão. A versão em coreano está em `.ko.md` e os endereços anteriores com `.en.md` mantêm o mesmo texto em inglês.

[Metasociology](https://github.com/Metasociology/.github/blob/main/profile/README.pt-BR.md) · [O problema wom](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.pt-BR.md)

OpenAI Codex `gpt-6.3-astra` (`ultra`) participou da edição, da tradução, da comparação das cinco versões e dos testes de navegação em sessões distintas. Outras sessões revisaram os textos e os links. Esta edição não apresenta novos resultados empíricos. As traduções ainda não passaram por revisão humana.

### [Programa de pesquisa Metasociology](README.pt-BR.md) · 2026-12-30

No exemplo de arredondamento, as decisões são confrontadas com seus fundamentos em Python e SQLite. Em uma verificação separada, compara-se a mesma sequência de operações binárias de ponto flutuante em R e Julia. A concordância entre os dois ambientes não basta para validar o método de cálculo.

A pessoa responsável pela pesquisa definiu a ordem de leitura. Sessões distintas do OpenAI Codex `gpt-6.3-astra` (`ultra`) dividiram a descrição dos vínculos, a edição nos cinco idiomas e o controle de versões, e a revisão independente do texto final. A revisão abrangeu a correspondência com os exemplos, o sentido das traduções e os links. Não houve validação de novos resultados empíricos nessa revisão editorial.

### [O modelo mantém a vantagem sem a hipótese de arredondamento?](studies/rounding/README.pt-BR.md) · 2026-12-29

Investigamos se uma conclusão mantida permite conservar a citação anterior. A análise inicial da retirada da premissa contou os casos por método de exibição. Ao agrupar pelo que o destinatário distingue, os 36 casos com decisão passam a 20 observações distintas. Em 4 mantém-se o contraexemplo, em 8 mudam as evidências e em 8 suspende-se o julgamento. Distinguimos a resposta adicional do restabelecimento da premissa. A concordância entre linguagens não comprova de modo independente a aritmética compartilhada.

As ferramentas existentes permitiram conferir conclusões e citações separadamente. Não sabemos se usuários novos cometem menos erros ou se os testes bastam para outros cálculos. Mudanças na exibição ou nas condições de citação exigem nova verificação.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Anthropic Claude Code · `claude-opus-5-6` · `high`

O pesquisador solicitou a comparação com ferramentas existentes. As correções simuladas e os critérios de verificação foram elaborados para este estudo. Uma sessão do OpenAI Codex Desktop fez o projeto, a implementação, a tradução e a conferência do próprio trabalho. Outra sessão do mesmo modelo revisou os cálculos e as correções anteriores. O Anthropic Claude Code apontou a necessidade de contar observações distintas e os limites da aritmética compartilhada. A revisão não incluiu o programa integrado nem os textos completos em cinco idiomas. Não houve revisão humana. A revisão separada desta edição abrange a reprodução das verificações integradas e a comparação do significado dos cinco textos.

### Transferência do repositório · 2026-12-28

Por decisão da pessoa responsável pela pesquisa, o repositório foi transferido para Metasociology. O OpenAI Codex `gpt-6.3-astra` (`ultra`) realizou a transferência, atualizou os links e os dados de citação, editou as cinco versões e fez as próprias verificações. Uma sessão de apoio com a mesma configuração examinou os links antes da transferência. Os resultados da pesquisa permanecem os mesmos.

### Verificação e produtividade da pesquisa · 2026-12-28

Um dos objetivos de expressar em código as verificações que podem ser repetidas é examinar com rigor mais perguntas de pesquisa com tempo e recursos computacionais limitados. Por isso, decidimos avaliar a produtividade em conjunto com o alcance da verificação e a capacidade de detectar erros.

O [estudo das decisões após uma correção](studies/67-75/README.pt-BR.md) distingue a manutenção de uma conclusão da manutenção das evidências que a sustentam. Uma verificação mais rápida que deixa passar mudanças nessas evidências não oferece cobertura equivalente.

A comparação proposta aplica os mesmos critérios a perguntas de dificuldade semelhante. Registram-se o número de perguntas revisadas, os recursos computacionais utilizados e o tempo total, incluindo a revisão independente e as correções. Compara-se também a proporção de erros introduzidos deliberadamente que passam despercebidos. Cada pergunta conta uma única vez, mesmo que o cálculo seja repetido.

Ainda não se verificou se a escolha de modelos de IA e de níveis de esforço de raciocínio de acordo com cada função aumenta a produtividade.

A pessoa responsável pela pesquisa definiu o objetivo da avaliação. OpenAI Codex `gpt-6.3-astra` (`high`) propôs o procedimento de comparação, redigiu as cinco versões linguísticas e revisou o próprio trabalho. Este registro não passou por revisão independente nem por revisão humana das traduções.

### Documentação e índice · 2026-12-28

[README](README.pt-BR.md) · [INDEX](INDEX.pt-BR.md) · [documents.tsv](documents.tsv)

O pesquisador definiu o escopo da revisão editorial. O OpenAI Codex `gpt-6.3-astra` (`high`) editou as páginas iniciais e os índices temáticos em cinco idiomas e conferiu os caminhos dos arquivos e os resultados dos exemplos. Esta atualização passou apenas por verificação própria, sem revisão independente nem revisão humana das traduções. Os registros abaixo indicam o alcance da revisão de cada estudo. As verificações automáticas agora também conferem os links do índice.

### [CI · Reprodução dos exemplos e estudos públicos](docs/ci.md#pt-br)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

A sessão de implementação preparou as verificações e as cinco versões linguísticas e testou casos válidos e incorretos. Outra sessão com a mesma configuração revisa esta alteração. Não houve revisão humana nem avaliação com usuários.

### 01 · 2026-12-26

Foram comparadas duas representações da não resposta. Registraram-se as informações a preservar e as questões em aberto. A linguagem ainda não foi implementada.

[design.md](docs/design.md#pt-br)

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa escolheu o tema e o escopo da publicação. A sessão principal configurou o repositório, redigiu a documentação do projeto e fez as verificações. Uma sessão auxiliar com a mesma configuração elaborou o README em cinco idiomas. Houve apenas verificações internas. A revisão acadêmica independente e a revisão das traduções estão pendentes.

### 04–06 · 2026-12-27 · Transferência e correção de pressupostos, viabilidade conjunta e ordem das verificações

[Quais pressupostos um programa consegue verificar?](studies/04-06/README.pt-BR.md) · [check.py](studies/04-06/check.py)

Os exemplos reproduzem 1.792 casos de referência, chaves duplicadas e não registradas, os efeitos das correções, as indicações e a ordem das verificações. Essas simulações próprias não demonstram a necessidade de uma linguagem independente.

OpenAI Codex · `gpt-6.3-astra` · `ultra`

A pessoa responsável pela pesquisa definiu as perguntas e o escopo da publicação. O responsável pelo projeto da linguagem elaborou os experimentos, o código, as correções e as cinco versões e fez as verificações internas. Outro responsável com a mesma configuração cuida da coordenação da publicação e das verificações de integração.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

O mesmo revisor examinou o original e a revisão 2 em duas rodadas e recalculou resultados selecionados separadamente. Na primeira, impôs condições a 04 e 06 e recomendou limitar as conclusões de 05. Na segunda, confirmou a resolução das nove observações anteriores, aprovou 05 e 06 e condicionou 04 a melhorias na validação das entradas.

A correção da leitura do texto original na revisão 3, o código público, as explicações, as cinco versões linguísticas e a preparação dos arquivos passaram apenas por verificações internas. Esta edição não teve outra revisão independente nem revisão acadêmica ou linguística por pessoas.

### Evidências e correções · 02–03 · 2026-12-27

O que muda ao registrar a falta de resposta separadamente? Qual pressuposto deixa de valer quando chega uma resposta tardia? Dois exemplos em Python examinam os resultados possíveis e as contradições.

[02 · Como preservar as respostas e as evidências](examples/02-evidence/README.pt-BR.md) · [03 · As evidências continuam válidas após uma correção?](examples/03-corrections/README.pt-BR.md) · [Índice de afirmações](examples/claims.tsv)

Os dados e o código foram criados para estes exemplos. Ao citar, indique o número do exemplo e o commit utilizado. [wom contributors (2026)](CITATION.cff)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados, o código e as cinco versões e executou os testes. Outro revisor com a mesma configuração é responsável por verificar os exemplos e os links desta versão.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

Outro revisor recalculou os principais resultados dos rascunhos anteriores de 02 e 03 e comparou as cinco versões de 03. A integração e os ajustes de redação vieram após essa revisão. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários.

### [04 · Quando um identificador em branco exige nova consulta?](examples/04-panel/README.pt-BR.md) · 2026-12-27

Após uma correção, quando é preciso conferir novamente o vínculo entre registros ou os dois códigos de “sim”? Uma pesquisa fictícia distingue as verificações para confirmar um aumento das necessárias para quantificá-lo.

[Verificações compartilhadas](examples/04-panel/REPORT.md#pt-br) · [Índice de afirmações](examples/04-panel/claims.tsv) · [check.py](examples/04-panel/check.py)

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O pesquisador definiu as perguntas e o escopo. O responsável pelo projeto criou os dados simulados e os programas e comparou na íntegra o texto principal e o suplemento nos cinco idiomas. Outro revisor com a mesma configuração é responsável pela reprodução e pela conferência dos documentos da edição integrada.

Anthropic Claude Code 2.1.358 · `claude-opus-5-6` · `high`

No rascunho anterior, esse revisor recalculou a primeira tabela e comparou as definições, essa tabela e sua primeira interpretação nos cinco idiomas. Somente em coreano leu na íntegra as seções restantes e o suplemento. Não houve revisão acadêmica nem linguística por pessoas, nem avaliação com usuários. A sintaxe de wom continua em discussão.

Os dados e o código são originais. Ao citar, indique o exemplo 04 e o commit. [wom contributors (2026)](CITATION.cff)

[← README](README.pt-BR.md)

### [31 · O que se recupera ao reincluir uma versão?](studies/31-restoration/README.pt-BR.md) · 2026-12-27

A revisão 2 separa o registro inicial da exclusão vigente. Python e SQLite conferem seis linhas de três etapas. Não se afirma um mínimo de armazenamento com reinclusão. O exemplo público permite executar a comparação de reinclusão de forma independente.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo projeto preparou os dados sintéticos, a implementação, as traduções e as verificações próprias. Outro revisor com a mesma configuração verificou a revisão do estudo. A integração dos arquivos para publicação e as traduções completas têm escopo de revisão separado. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor apontou a premissa da reinclusão em uma versão anterior e recalculou as seis linhas da revisão. A integração e as traduções completas vieram depois dessa análise, que não constitui autorização para publicar.

### [34 · É possível manter a decisão quando mudam as regras de correção?](studies/34-transition/README.pt-BR.md) · 2026-12-27

A revisão 1 distingue o momento da mudança das regras e a ordem permitida. O modelo descarta o código inicial após a primeira correção. O exemplo autônomo se limita à comparação das condições em Python e SQLite.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo desenho do estudo criou os dados, implementou o experimento, traduziu os textos e realizou as verificações internas. Outro revisor com as mesmas configurações conferiu a revisão do estudo. A montagem dos arquivos para publicação e as traduções integrais são verificadas separadamente. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor apontou a importância do momento da primeira correção e recalculou as contagens de transições e as condições por valor atribuído. A montagem do código para publicação e as traduções integrais vieram depois. Essa revisão não autorizou a publicação.

### 31 e 34 · Comparação automática com os resultados salvos · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo projeto acrescentou a verificação da saída completa aos dois exemplos, revisou as instruções em cinco idiomas e verificou a saída normal e a falha após alterar um valor salvo. Os cálculos e os resultados salvos permanecem iguais. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor constatou que os programas publicados anteriormente não detectavam alterações nos valores salvos e recomendou a comparação automática. Essa revisão não abrangeu o código modificado.

### 49 · Comparação automática com os resultados salvos · 2026-12-27

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo projeto implementou a comparação, atualizou as instruções em cinco idiomas e testou a saída normal e a falha após alterações nos resultados salvos. Outro revisor com as mesmas configurações ficou responsável por reproduzir as alterações e conferir as instruções. Os cálculos e os resultados salvos permanecem iguais. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor constatou que o programa publicado anteriormente não detectava alterações nos resultados salvos e recomendou a comparação automática. As alterações e traduções atuais foram feitas após essa revisão.

### [49 · É possível detectar uma premissa omitida antes de executar o programa?](studies/49-preconditions/README.pt-BR.md) · 2026-12-27

O exemplo reúne as verificações iniciais e os contraexemplos posteriores. Python e SQLite usam os mesmos caminhos. As construções não reconhecidas ficam fora do escopo. O exemplo público não executa os programas nem mede os efeitos sobre os usuários.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

O responsável pelo desenho do estudo criou os exemplos, implementou as verificações, traduziu os textos e realizou a conferência interna. Outro revisor com as mesmas configurações conferiu os programas e as decisões do estudo. O exemplo para publicação e as traduções integrais são verificados separadamente. Não houve revisão humana nem avaliação com usuários.

Anthropic Claude Code · `claude-opus-5-6` · `high`

O revisor leu os programas do estudo e conferiu as decisões com um analisador próprio. A versão para publicação e as traduções integrais foram preparadas depois. Essa revisão não autorizou a publicação.

### [67–75 · O que perguntar de antemão e o que conferir depois](studies/67-75/README.pt-BR.md) · 2026-12-27

Uma execução reproduz a tabela de decisões e a comparação de respostas ausentes e examina a seleção de evidências, a retirada, a visibilidade e as conclusões conjuntas nas pesquisas de indicação. Reunimos entradas comuns e explicitamos a seleção de exemplos ambíguos e a direção dos ramos em 67.

OpenAI Codex Desktop · `gpt-6.3-astra` · `ultra`

Uma sessão realizou o desenho do estudo, a implementação, os rascunhos em cinco idiomas e a autoverificação. Outra sessão do mesmo modelo revisou os cálculos originais e a correção de 67. O programa de entrada integrado e o guia também são objeto de revisão separada com a mesma configuração.

Anthropic Claude Code · `claude-opus-5-6` · `high`

Revisou os experimentos e resumos originais e recalculou separadamente os principais resultados. A revisão não abrangeu o novo programa de execução conjunta nem os cinco textos integrais. Não houve revisão humana.
