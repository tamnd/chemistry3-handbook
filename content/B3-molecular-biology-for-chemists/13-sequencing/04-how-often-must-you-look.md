---
title: How often must you look?
---

Each method gives snips from chance places, with faults. Two questions follow, and both are questions of chance. *How much of the text have I never seen?* And: *how sure am I of what I have seen?*

## Rain on a line {#sec:sqc-rain}

Think of a dry road on which rain begins to fall. The first drops all hit dry stone. Soon more and more drops fall on places that are wet already. When as much water has fallen as would wet the whole road, there are still many dry spots.

::: figure fig:sqc-rain {fig=b3-13-rain-on-a-line width=1 interactive=rain-on-a-line}
Reads fall on a text by chance. Simulated with a fixed seed. The red pieces of the line are letters that nobody has seen yet. In the moving figure you let the reads fall one after the other.
:::

::: definition def:sqc-coverage (Coverage) {lean="none: a definition, with nothing to prove"}
The **sequencing coverage** $c$ is the number of letters in all reads, divided by the number of letters in the text:
$$ c = \frac{N\,l}{L} , $$ {#eq:sqc-coverage}
for $N$ reads of the length $l$ on a text of the length $L$.
:::

A coverage of 1 is "once over", as in your prediction. It is a *mean*. It does not say that each letter was read once, just as six throws of a die do not give each face once.

## Once over {#sec:sqc-once-over}

Look at one letter of the text and ask which reads miss it. A read covers it only if it begins at this letter or at one of the $l - 1$ letters before it. For a read from a chance place this has the chance $l/L$. So the read misses our letter with $1 - l/L$, and all $N$ reads miss it with
$$ \left(1 - \frac{l}{L}\right)^{N} . $$

When the reads are short beside the text, this power is as good as $\mathrm{e}^{-Nl/L}$. And $Nl/L$ is the coverage.

::: law law:sqc-unread (Letters that nobody has seen) {lean="none: derived here for chance places and short reads, with the approximation of a small l/L"}
Reads fall on a text at places that only chance chooses, and they are short beside the text. Then the share of the letters that no read has met is
$$ \frac{\text{unread}}{L} = \mathrm{e}^{-c} . $$ {#eq:sqc-unread}
:::

So the answer to the prediction is 37 percent, for $\mathrm{e}^{-1} = 0.37$. More than a third of the text is still in the dark after you have read as many letters as it has. If you said "none", you thought of a reader who begins at the first page. If you said 14 percent, you were at a coverage of 2.

::: example ex:sqc-unread (How much is missing?)
The human text has $3.055 \times 10^9$ letters.

At $c = 1$ the share $\mathrm{e}^{-1} = 0.37$ is unread. These are 1.1 thousand million letters.

At $c = 5$ it is $\mathrm{e}^{-5} = 0.0067$, or 21 million letters.

At $c = 10$ it is $\mathrm{e}^{-10} = 4.5 \times 10^{-5}$. This looks like nothing, and it is still 139,000 letters.

To have less than one unread letter you need $\mathrm{e}^{-c} \times 3.055 \times 10^9 < 1$. This gives $c > \ln(3.055 \times 10^9) = 21.8$.
:::

::: figure fig:sqc-unread {fig=b3-13-unread-letters width=1}
The unread share against the coverage. The line is $\mathrm{e}^{-c}$. The points come from real reads of the phage lambda [@ena2020lambda], each as the mean of 35 to 40 groups of reads.
:::

Does it hold for real reads? We took the first 4000 reads of a run with a pore, in the order in which they came, and laid them on the known text of the phage lambda. We cut the row into groups with a coverage of 1 and asked each time which letters no read had met. In the mean it was 32 percent, not 37. At a coverage of 5 it was 0.94 percent, not 0.67.

*Both differences have a reason.* At low coverage the real reads do better, because they are not short beside this text. A read of 10,000 letters covers a fifth of it in one piece, without overlap with itself. At high coverage they do worse, because the places are not only a matter of chance. The ends of the text are met less often than its middle, and a letter that is hard to meet stays dark. So @eq:sqc-unread is an honest first guess and no promise.

## Let them vote {#sec:sqc-votes}

Coverage has a second use. A letter that was read once may be wrong. A letter that was read nine times has nine voices.

::: example ex:sqc-votes (Five voices, nine voices)
A read is wrong at a given letter with the chance 0.05, and the reads do not know of each other. You have five of them and take the letter that most of them give. How often is the vote wrong?

At least three of the five must be wrong:
$$ \binom{5}{3}\, \qty{0.05}{}^3 \times \qty{0.95}{}^2 + \binom{5}{4}\, \qty{0.05}{}^4 \times \qty{0.95}{} + \qty{0.05}{}^5 = \qty{0.0012}{} . $$
So the vote is wrong in 0.12 percent of the cases, and a single read in 5 percent. With nine reads at least five must be wrong, and the same sum gives $3.3 \times 10^{-5}$.
:::

This sum is on the safe side, for three wrong voices often name different letters, and then they do not win. The gain is large. *Nine poor voices are better than one good one.* A single read of this kind has 50 errors in 1000 letters, and the vote of nine has one in 30,000.

::: figure fig:sqc-votes {fig=b3-13-votes width=1}
How often a vote is wrong, for reads with 1, 5 and 10 percent of errors. For errors that fall by chance.
:::

## When all make the same mistake {#sec:sqc-same-mistake}

Read the example once more and look for the weak word. It is this: "the reads do not know of each other". The chance of one error times the chance of the next one, as in @law:rpl-product-of-errors, holds only when the errors are independent.

Here is a case where they are not. In the text of the phage lambda the letters 24,878 to 24,885 are AAAAAAAA, eight times A. In our 4000 reads there are 120 that cross this place and are clean on both sides of it. How many A does each of them give?

| Number of A | 5 | 6 | 7 | 8 | 9 | more | other faults |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Reads | 8 | 40 | 31 | 26 | 8 | 2 | 5 |

The most common answer is *six*. The truth is eight, and only about one read in five has it. Would 1000 reads help? No. They would make the vote for "six" even safer. All of these reads have the same difficulty in the same place, a long silence in the current (@sec:sqc-silence). *More voices help against chance. They do not help against a habit.*

What does help is a witness with other habits: reads of another method, or a program that has learned what a silence of eight letters looks like. In the great projects of the last years two or three methods worked side by side for this reason [@nurk2022].
