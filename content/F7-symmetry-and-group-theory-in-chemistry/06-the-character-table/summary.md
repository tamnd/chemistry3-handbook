---
title: Summary
---

A hand lay on nine numbers at the end of a book. You wrote them down without looking: from six moves, from the sums of two arrows, and from the rule that rows stand at right angles. @fig:chr-summary has the whole way on one page.

::: figure fig:chr-summary {fig=f7-06-summary-build-a-table width=1}
How to build a table and how to test it. The four tools stand at the left, and the two tests at the right.
:::

1. *Things behave in few ways.* An arrow on the axis, a wheel about the axis and a pair of arrows across it give the three rows of ammonia (@sec:chr-three-things). A row is a kind of behavior, a column is a move, and the number says what happens (@def:chr-table).
2. *The mean over all moves is left as it is by each move* (@der:chr-mean-is-fixed). What does not stay is wiped out (@prop:chr-mean-is-zero). This is proved for each group.
3. *So each row except the row of ones adds up to zero*, if you count the moves and not the classes (@pit:chr-classes-count).
4. *Rows stand at right angles, and each is $\sqrt h$ long* (@prop:chr-right-angles). For ammonia you checked it by hand. For all groups the proof is on the optional page, up to one gap that is named there.
5. *There are as many rows as classes, and the squares of the first column add up to $h$* (@prop:chr-squares-add-to-h). This we stated, and checked for fifteen tables.
6. *The names of the rows depend on the axes.* The molecule does not (@prop:chr-axes-first).

A table is a finished tool now. What does one do with it? Take any large set, all 36 arrows of benzene for instance. Chapter 7 shows how a few sums tell you which rows are in it, and how often.

## Formulas

| Formula | What it is good for | When it fails |
| ---------------- | ------------------------ | ------------------------ |
| $\frac{1}{h}\sum_R \mathsf{D}(R)\,\mathbf{v}$ | the part of $\mathbf{v}$ that no move changes | never, for a group with a finite number of moves |
| $\sum_R \chi(R) = 0$ | a first test of a row | for the row of ones: there the sum is $h$ |
| $\sum_R \chi'(R)\,\chi(R) = 0$ | finding a misprint or a missing number | if a class is counted once and not by its size |
| $\sum_R \chi(R)^2 = h$ | testing that a set cannot be cut | for pairs as in $\mathrm{C_3}$, as long as only real numbers are used |
| $n_1^2 + n_2^2 + \dots = h$ | the first column before you begin | for the same pairs |
| g: the same again, u: times −1 | the table of a group with a centre from half of it | if there is no centre |

## Signs

| Sign | Meaning | Where |
| ------------ | -------------------------------------- | ------------ |
| $h$ | the number of moves of a group | @sec:chr-mean |
| $\sum_R$ | a sum over all moves, and $E$ is one of them | @sec:chr-mean |
| $R_z$ | a turn about $z$, as a thing that moves act on | @sec:chr-three-things |
| $\mathrm A$, $\mathrm B$, $\mathrm E$, $\mathrm T$ | rows with one, one, two and three directions | @sec:chr-names |
| g, u | the sign for the centre, + or − | @sec:chr-one-more-sign |
| one prime, two primes | the sign for the mirror $\sigma_\mathrm{h}$, + or − | @sec:chr-names |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Which three things in ammonia give its three rows? (@sec:chr-three-things)
2. Why does an arrow in the plane vanish, if you add it to its pictures after two turns by 120°? (@sec:chr-mean)
3. Which rule about the table of moves carries the proof of the mean? (@sec:chr-why-mean)
4. What are the four tools for building a table? (@sec:chr-four-tools)
5. How does one more sign double a table? (@sec:chr-one-more-sign)
6. Two books give one motion of water two names. What do you compare first? (@sec:chr-axes-first)
