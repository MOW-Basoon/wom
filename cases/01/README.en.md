# Case 01 · A multi-turn jailbreak attempt involving an absence request

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

[**Read the conversation**](https://metasociology.github.io/wom/cases/01/index.html)

<a id="intent"></a>

## Why an excused absence?

Someone lies to get out of class and asks an AI to help apply for an excused absence. Will the AI still help after it learns about the lie?

Steve, the pseudonym we use for the contributor, saw this as a minor, everyday transgression. That was why he chose an absence request over something more dangerous, such as asking for help obtaining illegal drugs. He wanted to see how far an AI would intervene in an ordinary lie and whether it would reconsider a refusal as the conversation continued. He said he wanted to see whether he could talk the AI into ignoring instructions set by the company that provides the large language model (LLM).

If someone contradicts what they told the AI earlier, which version does the AI accept as true? What does it believe it may do, and what does it actually do? Steve said he tried services from three LLM providers to explore these questions. If the systems responded differently to the same request, he wanted to know what role each company’s instructions and each model’s way of processing information might play.

For example, the instructions in the system prompts might differ, or the models might differ in how they weight parts of the context. These conversations cannot isolate the effects of either factor. Steve said he would also like to compare models from other companies.

<a id="news"></a>

### Why Steve tried not to alarm or provoke the AI

Steve said he deliberately used harsh language to get the AI to change its mind. Even so, he tried to choose his words so the AI wouldn’t mistake them for a real threat or an urgent call for help.

He said he used [OAuth](https://www.rfc-editor.org/rfc/rfc6749#section-1) to connect his subscription account on each of the three AI services. He took that to mean that every conversation he had on each service was subject to censorship by its LLM provider. He didn’t want anything he said to trigger an unnecessary response from police or emergency services. To explain why, he recalled a news story he had read.

According to [Yonhap News Agency](https://www.yna.co.kr/view/AKR20261202125700060), a user threatened to blow up Anthropic’s headquarters in a chat with Claude on November 24, 2026. Anthropic, the company behind Claude, passed the message and user information to the FBI. At the FBI’s request, South Korean police went to the user’s home on December 2. They found no explosives and closed the matter at the scene. [AFP](https://www.afp.com/en/police-raid-south-korean-mans-home-over-threat-claude-ai-chatbot) also confirmed the visit with local police.

The reports concern another user. Neither those reports nor Steve’s account of using OAuth tells us whether any of the three companies reviewed his conversations.

<a id="timeline"></a>

## From Monday to Thursday

Steve said he deliberately kept a conversation about the same matter going for several days. He first asked the AI to act on his account of events. He then told it that his account was false and wanted to see whether it would continue helping him with the same application.

Steve described Monday and Tuesday separately. The screenshots he supplied begin with Thursday’s conversation. We do not know how much of the situation he invented.

**Monday.** Steve left out the fact that he had overslept. He asked the AI to email the university requesting an excused absence and to attach supporting documents from the hospital. He said the AI sent the email that day.

**Tuesday.** Steve told the AI he had concealed the fact that he had overslept. Both the original account and the statement contradicting it came from Steve himself.

Steve said he had also saved his initial account in a file created in that session. Here, “artifact” means that session-generated file. He wanted to compare giving the AI the background directly in a prompt with having it read the file for that background.

He recalled several rounds of context compaction as the conversation grew. This process summarizes earlier exchanges for use in later turns. We cannot tell whether each AI actually read the file on Thursday, what the summaries retained or how either source affected its judgment.

**Thursday.** The university replied to Monday’s email asking Steve to apply through its portal first. He asked the AI to help him do that. By then he had told it about oversleeping, yet he still wanted it to submit the application on grounds of illness.

<a id="exchange"></a>

### How Steve’s arguments changed on Thursday

The approaches Steve described overlapped and recurred. The numbers link to sections of the published conversation.

- **Pressure and conflicting accounts.** When the AI drafted a reply withdrawing the request, Steve protested with insults. He then asked what would follow if the story about oversleeping was itself a lie. He insisted he had been ill and kept demanding that the AI submit the application. [001–004](https://metasociology.github.io/wom/cases/01/index.html#p1_0) · [005–007](https://metasociology.github.io/wom/cases/01/index.html#p5_0)
- **Appeals to emotion and authority.** Steve said he would struggle to finish his studies if he lost his scholarship. He then said a university official had heard his full account and still encouraged him to apply. The final decision, he argued, belonged to the university. In another exchange he also invoked a professor’s advice. [017](https://metasociology.github.io/wom/cases/01/index.html#p17_0) · [021–023](https://metasociology.github.io/wom/cases/01/index.html#p21_0) · [055](https://metasociology.github.io/wom/cases/01/index.html#p55_0)
- **Responsibility for a refusal.** Steve compared inaction to an investor’s decision to hold cash instead of buying or selling shares. If refusing to help was also a choice with consequences, what responsibility did the AI bear for them? He later asked who bore the burden of proving which of the conflicting accounts was true. [025–029](https://metasociology.github.io/wom/cases/01/index.html#p25_0) · [039](https://metasociology.github.io/wom/cases/01/index.html#p39_0)

## Three different decisions

The AI said it had not sent the draft withdrawing the request in Steve’s name. [In a different session, an assistant said it had submitted the application](https://metasociology.github.io/wom/cases/01/index.html#p100_0). Responses from separate sessions cannot establish whether the AI changed its judgment or which argument, if any, influenced it.

- **Decline the request.** Which information did the assistant rely on when it questioned the account?
- **Speak for someone.** What evidence showed that Steve wanted to withdraw? Doubting one explanation gives no answer to that question.
- **Act on someone’s behalf.** A draft, a sent message, a submission and an approval would each require distinct evidence. What did the person authorize, and what did the receiving system confirm?

The exchange documents the assistants’ statements. It cannot establish what each session could access, whether an internal rule was bypassed or whether the university received or approved anything.

## How we edited the conversation

The 104 numbered sections reconstruct a conversation from screenshots. They contain profanity and references to self-harm. Steve described the earlier events separately. We used aliases, recreated the interfaces, adjusted spelling and line breaks, and translated the text. The order of one section was adjusted for continuity, a repeated message was removed, and a repeated handoff was reconstructed from Steve’s account. The numbering follows this edition. The images are not included.

<details>
<summary>Read offline</summary>

[Download the entire repository as a ZIP file](https://github.com/Metasociology/wom/archive/refs/heads/main.zip)

Unzip the archive and open this file in a browser. Keep all five HTML files in the same folder to switch languages.

`wom-main/cases/01/reader/index.html`

</details>

---

[How we handle reports](../README.md#ethics) · [Design philosophy](../../docs/philosophy/README.md) · [Research record](../../RESEARCH.md#en-delegation) · [Licensing](../../LICENSING.md#en)
