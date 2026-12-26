---
title: Summary
---

A slip of paper had ten numbers and no words. Now it says that one molecule vibrates in six ways, and to which rows they belong. The tool was the shadow of an arrow. @fig:apt-summary has the whole way on one page.

::: figure fig:apt-summary {fig=f7-07-summary-take-apart width=1}
From a list of characters to its parts, and the two tests that belong to it.
:::

1. *The mean of the characters counts the patterns that no move changes* (@der:apt-count-of-ones). This is proved for each group with a finite number of moves.
2. *The reduction formula measures the shadow of a set on a row* (@prop:apt-reduction). It works for one row at a time, because the rows stand at right angles.
3. *The result is whole, and never negative* (@prop:apt-whole-numbers). A fraction proves an error, and its size points to the class (@eq:apt-shift). Whole numbers do not prove that the list is right (@pit:apt-whole-and-wrong).
4. *The characters of a product are the products of the characters* (@def:apt-row-times-row). The first row is in a product of two rows only if they are the same (@prop:apt-only-with-itself). Chapter 9 lives on this sentence.
5. *Tables grow out of smaller tables.* Two boxes with the same table of moves share their numbers (@sec:apt-same-numbers), and one more sign doubles them (@sec:apt-double).
6. *The number of different things is the mean number of drawings that a turn leaves* (@der:apt-count-the-forms). With it you have counted the forms of an octahedral complex.

What do you do with a list of characters now? You take it apart. But where does the list for the vibrations come from, and what became of the flying and the tumbling of the whole molecule? Chapter 8 counts them.

## Formulas

| Formula | What it is good for | When it fails |
| ---------------- | ------------------------ | ------------------------ |
| $n = \frac1h\sum_R \chi(R)$ | how many patterns stay as they are | never, for a group with a finite number of moves |
| $n_i = \frac1h\sum_R \chi(R)\,\chi_i(R)$ | how often a row is in a set | if a class is counted once; for rows with complex numbers one factor needs its conjugate |
| $k\,\delta\,\chi_i/h$ | the trace of a wrong number in the results | if two numbers are wrong at once |
| $\chi(R)\,\chi'(R)$ | the character of all products of two things | for the products of a thing with *itself*: some of them are the same |
| number of things $= \frac1h\sum_R$ (drawings left by $R$) | counting coloured bodies and isomers | if a colour may be exchanged for another one |

## Signs

| Sign | Meaning | Where |
| ------------ | -------------------------------------- | ------------ |
| $n_i$ | how often the row $i$ is in a set | @sec:apt-shadow |
| $\delta$ | the error of one number in the list | @sec:apt-which-class |
| $k$ | how many moves a class has | @sec:apt-which-class |
| $\mathrm{E}\times\mathrm{E}$ | the products of two things that belong to $\mathrm{E}$ | @sec:apt-two-things |
| $\mathrm{O}$, $\mathrm{O_h}$ | the 24 turns of the octahedron, and all its 48 moves | @sec:apt-octahedron |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. What does the mean of the characters count, and why must it be whole? (@sec:apt-ones)
2. Why does the sum for one row not care about the other rows? (@sec:apt-shadow)
3. You find 2.33. What have you probably forgotten? (@sec:apt-three-errors)
4. When is the first row in a product of two rows? (@sec:apt-first-row)
5. How do ten rows come from five? (@sec:apt-square)
6. How do you count the forms of a complex without drawing all of them? (@sec:apt-counting)
