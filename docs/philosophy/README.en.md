# What grounds an AI’s judgment, and what may it do on our behalf?

[English](README.md) · [한국어](README.ko.md) · [日本語](README.ja.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md)

Suppose an AI solves a long-standing problem in the social sciences today. Its answer is right. It takes scholars a century to establish that it is right. When will they find time to check all the answers it produces in the meantime?

A century is a thought experiment. The difficulty arises even when the AI is right. As we turn to AI for explanations of human affairs as well as problems in engineering and the natural sciences, an explanation may shape decisions about people’s lives long before anyone has checked it. This is the risk behind the image of the ark in [the wom problem](https://github.com/Metasociology/wom-research/blob/main/references/wom-problem/README.md).

## An argument someone else can check

[The joint statement on verifying the Riemann hypothesis in Lean](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) distinguishes two checks. Does the formal statement capture the question mathematicians meant to ask? Does the submitted proof establish that very statement? Skip the first check and a valid proof could answer a different question.

In social science, the link between a concept and a record deserves similar scrutiny. Suppose a community of constant size records 40 punishments in one period and 20 in another of equal length. For simplicity, assume at most one punishment per offense and no wrongful punishments.

If there were 100 offenses in the first period, 40% were punished. In the second period, offenses might have fallen to 50 with the same proportion punished. Or there might still have been 100 offenses, of which only 20% came to light and led to punishment. Both accounts yield 20 recorded punishments. There are other possibilities.

Withdraw the assumption that the proportion punished stayed constant and the counts still stand. What needs another look is the conclusion that offenses fell by half. We want an AI to use wom to state what it observed, how it measured each concept and which assumptions and calculations support its conclusion. Someone else could then change an assumption and look for a counterexample in the same data.

<a id="verification-time"></a>

Suppose an AI analyzes punishment records for many regions. To find out where it assumed that the proportion of offenses punished stayed constant, a reviewer might have to read every analysis. If each conclusion is linked to the assumptions behind it from the start, a computer could flag the conclusions to revisit when we withdraw one of those assumptions.

The computer could repeat the calculations and trace the affected conclusions. The reviewer could then examine the evidence from each region to judge whether the proportion really did stay constant. This is how we hope to reduce the time people need to check the explanations AI produces.

Reproducing that argument cannot establish that the model arrived at its answer by the same route. How well the data represent the world and what outcomes we value remain separate questions.

## From “Left, face!” to the human computer in *The Three-Body Problem*

“Left, face!” One command turns a whole formation to the left. The soldiers have learned the movement. They also know whose commands to follow and when. They don’t turn every time an instructor says “Left, face!” while explaining what it means.

Now imagine that one soldier’s movement becomes the next soldier’s cue. Specify whose signals each soldier watches and how to respond, and the formation can perform a computation. This is the principle behind the human computer in Liu Cixin’s *The Three-Body Problem*.

To illustrate the idea, consider a one-bit adder. Two flag colors stand for 0 and 1. Two soldiers each hold up a flag. A third signals 1 only if both inputs are 1. Together they compute AND. A fourth signals 1 only when the inputs differ, computing exclusive OR (XOR). With two 1s, the carry is 1 and the units digit is 0. In binary, 10 means two.

Feed one group’s output into another and give the formation a way to store intermediate values. It can now repeat a calculation, for instance estimating the positions and velocities of three bodies a short time later and feeding those estimates back in.

When an AI works through other programs, one system’s output likewise becomes another’s input. A program can execute a request in an agreed format and return a result. The AI can use that result to make its next request.

<a id="wom-command"></a>

## The role of a drill command

Every soldier in uniform is a person who can think and judge independently. Yet the whole formation turns at the words “Left, face!”

I expect that we will soon recognize AI as an actor in society in its own right. The more an AI can decide and act on its own, the more we need a way to control what it does. **I want wom to play the role of a drill command for AI.**

That means giving both the input and the output of an AI a structure. The input records who assigned the task, what it was and how far the authorization extended. The output records the AI’s judgment, the grounds it gives for that judgment and the action it proposes to take.

Suppose the only task we assigned in the earlier example was to analyze punishment records. The AI might recommend changing the criteria for punishment. What happens if the next program mistakes that recommendation for a drill command to change the criteria?

The program that would carry out the change must check the AI’s request against what a person actually authorized. If the authorization covers analysis alone, the program must leave the criteria in place. The same applies if permission to change them has since been withdrawn. Whether someone deliberately misled the AI or a misunderstanding arose that no one intended, the format of the request alone cannot establish permission.

A correct analysis gives the AI no authority to change the criteria. Conversely, the authority to change them says nothing about whether the analysis is correct.

I decided to build wom so that people could check the conclusions an AI draws and decide how far it may go in acting on them. These two aims guide the design of the language. There is no runtime yet.

---

[Design proposal](../design.md#en) · [Attempts to bypass LLM providers’ system instructions](../../cases/README.md) · [Research record](../../RESEARCH.md#en-delegation)
