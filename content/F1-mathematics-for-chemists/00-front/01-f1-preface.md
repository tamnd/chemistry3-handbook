---
title: Preface
---

A cup of tea stands on the table and cools. You have seen it a hundred times. At first the tea is far too hot to drink, and a few minutes later it is as warm as you like it. Then comes a long time in which it is only a little warmer than the room. Fast at first, then slower and slower: you know this curve already, with your tongue.

A sugar that reacts with acid does the same. So does a radioactive gas that decays, and so does a medicine that leaves your blood. In all of them the speed goes with how much is still there. Chemists write this in one line:

$$ \frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t} = -k\,[\mathrm{A}]. $$

If you have met such a line before and closed the book, this volume is for you. The line is a sentence. @fig:f1-sentence reads it out, from left to right.

::: figure fig:f1-sentence {fig=f1-00-sentence width=1}
A rate equation, read as a sentence. The substance is called A, its concentration stands in square brackets, and the time is $t$.
:::

You do not need more mathematics to *understand* it. You need some more to *use* it: to say how much is left after an hour, or to find $k$ from a table of readings. That is what the thirteen chapters are about. Each starts with something in chemistry that you cannot answer yet. Then comes the one piece of mathematics that answers it, and you use it at once.

## If you are afraid of the subject

Perhaps somebody told you that you cannot do mathematics. Perhaps you passed a course and forgot it, or you failed one. We do not promise that this book is easy. Parts of it are hard, and you will read some pages three times, as we all did. What we promise is this. Each symbol gets a name in words. Each step stands on the page. After each result you can check a number yourself, so you never have to believe us. Most people who got lost did not lack a gift. They lacked one step that somebody left out.

## What you can do at the end

- Read a table or an axis with a head such as $10^3\,k/\mathrm{s^{-1}}$ and say which number is meant.
- Work with powers of ten and logarithms, and find a half-life, an order or an energy from the slope of a straight line.
- Balance an equation that nobody can guess, and say how many answers there are.
- Take a slope and an area from a formula and from readings with errors, and give each its unit.
- Write the rate equation of a reaction, solve the simple ones by hand, and let a computer walk through the others.
- Calculate a bond angle from a crystal file, and say when a molecule and its mirror image differ.
- Say how sure a count is, and why a box of air never has all its molecules on one side.
- Decide which term of an equation you may drop, and prove that it was allowed.

## The milestone

There are two. In Chapter 7 a substance A turns into B, and B turns into C. You meet it first as 64 slips of paper on a table, and then as an equation. You find the moment when there is most of B, and it is in the data of a paper of 1905. In Chapter 8 you calculate the angle of methane, 109.47 degrees, from nothing but four bonds that are all alike. On the next day you can build it from cardboard and string.

::: example ex:f1-most-of-b (One line of Chapter 7)
A reacts with $k_1 = \qty{0.20}{1/min}$, and B with $k_2 = \qty{0.05}{1/min}$. When is there most of B? The formula of Chapter 7 is $t_\mathrm{max} = \ln(k_2/k_1)/(k_2 - k_1)$. Here it gives
$$ t_\mathrm{max} = \frac{\ln \qty{0.25}{}}{\qty{-0.15}{1/min}} = \qty{9.2}{min}. $$
A chemist who is after B stops the reaction after nine minutes. After an hour more than nine tenths of it is C, and little B is left to keep. If you cannot follow this line yet, that is as it should be. Come back after Chapter 7.
:::

## What you need

- **The chemistry of a school course.** Volume S17 of this series, on the energy and the rates of reactions, is enough. When a chapter uses more, it names the page of Volume P1 or P2.
- **The arithmetic and the algebra of a school course:** fractions, percent, powers, equations with one unknown, and the right triangle. @sec:f1-are-you-ready has twenty short questions. Each one names the volume of Mathematics 3.0 that helps.
- **Calculus is not needed before you start.** Chapters 4 and 5 build the slope and the area from the beginning. They show enough to use them. The proofs in full, and much more practice, are in Volume N1 of Mathematics 3.0, and the vectors of Chapters 8 and 9 have their full story in Volume A1.
- **Paper, a pencil and a calculator** with the keys $\ln$, $\mathrm{e}^x$ and $\sin$. For the few home labs, @sec:f1-kit has the list.

## How this book was made and checked

You should know who made what you read. One author plans and leads this book. AI agents wrote most of the text, the figures and the programs, and other agents read each chapter and repaired it. Machines make mistakes with great calm, so nothing here rests on their word:

- A program draws each figure from the same formula or the same data that the text uses.
- The numbers of the examples were calculated a second time, by a program that does not read our result.
- The measured data come from papers and tables with their names. The files are in the repository of the book.
- Another AI agent, which does only this, read the sentences on safety and on first aid once more. No person with training in safety has read them yet.

Some things are not done yet, and you should know them too. No person has read this volume from its first page to its last. No person has tried its labs yet: each home lab says so on its first line, and each reading that we print for it has the word "simulated". The times that we give for the labs are guesses. If you do one of them, you may be the first. Your readings are worth more than ours, so send them.

The book will have errors. Please report each one as an issue at github.com/tamnd/chemistry3-handbook. The list of changes names every correction.

## Why some pages have a Lean box

Lean is a program that checks each step of a proof. A derivation can have the mark **In Lean**, and then a computer has followed it from the first line to the last. Volume P2 says more about it (@sec:p2-preface).

Lean checked no chemistry. It checked that a formula follows from its assumptions. If the assumptions fit your cup of tea is a question for the tea. You can skip all of these marks, and the text loses nothing.
