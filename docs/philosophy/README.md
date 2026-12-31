# What grounds an AI’s judgment, and what may it do on our behalf?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Suppose an AI solves a long-standing problem in the social sciences today. Its answer is right. It takes scholars a century to establish that it is right. When will they find time to check all the answers it produces in the meantime?

A century is a thought experiment. The difficulty arises even when the AI is right. As we turn to AI for explanations of human affairs as well as problems in engineering and the natural sciences, an explanation may shape decisions about people’s lives long before anyone has checked it. This is the risk behind the image of the ark in [the wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md).

## An argument someone else can check

[The joint statement on verifying the Riemann hypothesis in Lean](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) distinguishes two checks. Does the formal statement capture the question mathematicians meant to ask? Does the submitted proof establish that very statement? Skip the first check and a valid proof could answer a different question.

In social science, the link between a concept and a record deserves similar scrutiny. Suppose a community of constant size records 40 punishments in one period and 20 in another of equal length. For simplicity, assume at most one punishment per offense and no wrongful punishments.

If there were 100 offenses in the first period, 40% were punished. In the second period, offenses might have fallen to 50 with the same proportion punished. Or there might still have been 100 offenses, of which only 20% came to light and led to punishment. Both accounts yield 20 recorded punishments. There are other possibilities.

Withdraw the assumption that the proportion punished stayed constant and the counts still stand. What needs another look is the conclusion that offenses fell by half. We want an AI to use wom to state what it observed, how it measured each concept and which assumptions and calculations support its conclusion. Someone else could then change an assumption and look for a counterexample in the same data.

Reproducing that argument cannot establish that the model arrived at its answer by the same route. How well the data represent the world and what outcomes we value remain separate questions.

## From “Left, face!” to the human computer in *The Three-Body Problem*

“Left, face!” One command turns a whole formation to the left. The soldiers have learned the movement. They also know whose commands to follow and when. They don’t turn every time an instructor says “Left, face!” while explaining what it means.

Now imagine that one soldier’s movement becomes the next soldier’s cue. Specify whose signals each soldier watches and how to respond, and the formation can perform a computation. This is the principle behind the human computer in Liu Cixin’s *The Three-Body Problem*.

To illustrate the idea, consider a one-bit adder. Two flag colors stand for 0 and 1. Two soldiers each hold up a flag. A third signals 1 only if both inputs are 1. Together they compute AND. A fourth signals 1 only when the inputs differ, computing exclusive OR (XOR). With two 1s, the carry is 1 and the units digit is 0. In binary, 10 means two.

Feed one group’s output into another and give the formation a way to store intermediate values. It can now repeat a calculation, for instance estimating the positions and velocities of three bodies a short time later and feeding those estimates back in.

When an AI works through other programs, one system’s output likewise becomes another’s input. A program can execute a request in an agreed format and return a result. The AI can use that result to make its next request.

Even if every soldier followed the rules exactly, we still wouldn’t know who had the authority to command the formation. The format of an AI’s request tells us just as little about what the user authorized.

## From a conclusion to an action

If an AI was asked only to analyze punishment records, does a correct calculation give it authority to change the rules? Conversely, would permission to change them make the records alone sufficient evidence that the rules worked?

We want wom to distinguish the grounds for a judgment, the action requested and the authority delegated by a person. To prevent an unauthorized action, the program that carries it out must check that authority independently, including whether it has been withdrawn. This matters both when someone deliberately misuses an AI and when no one intended the outcome.

These are criteria for assessing the design of wom. There is no runtime yet.

---

[Design proposal](../design.md#en) · [Attempts to bypass LLM providers’ system instructions](../../cases/README.md) · [Research record](../../RESEARCH.md#en-delegation)
