---
title: Four Rounds in a Table
---

**Not yet tested by a person.** The answers below come from a program. No one has done this lab for us yet.

## The question {#sec:lif-lab-question}

A bottle maker asks for the viscosity, and you want to know the cuts. Can you turn the one into the other? And do two instruments tell the same story? The numbers are measured [@strakova2026], and we read them from the graphs of the paper. You need an hour, paper, a calculator, and a library or the internet for step 3.

| Rounds | $M_\mathrm{n}$ in g/mol | $M_\mathrm{w}$ in g/mol | Limiting viscosity number in dL/g | Crystalline share, % |
| --- | --- | --- | --- | --- |
| 0 | 28,200 | 73,000 | 0.84 | 22.6 |
| 1 | 24,300 | 71,500 | 0.71 | 25.3 |
| 2 | 23,300 | 68,500 | 0.63 | 25.4 |
| 3 | 18,700 | 49,000 | 0.57 | 26.1 |
| 4 | 14,900 | 43,000 | 0.52 | 29.4 |

::: lab lab:lif-four-rounds (Cuts from a viscosity) {kind=data data=M1/pet-four-rounds materials=none}

The limiting viscosity number goes with a power of the molar mass: $[\eta] = K M^a$ (Chapter 2, @sec:gnt-eight-samples).

1. *Guess first.* The viscosity number falls by 38 percent. Has the number average fallen by less, by the same, or by more?
2. Compute the cuts for each chain from the number average, $q = M_\mathrm{n,0}/M_\mathrm{n} - 1$, for each round.
3. Look for the exponent $a$ of PET. You may find more than one. Write down each value with its source, its solvent and its temperature. If you find none, take 0.5, 0.7 and 0.8, the range for coils.
4. Turn the viscosity into cuts: $q = ([\eta]_0/[\eta])^{1/a} - 1$. Which silent assumption about Đ is in this step?
5. Draw both rows of $q$ against the rounds, on @fig:lif-datalab-table. Do they agree within the spread of $a$?
6. The abstract of the same paper says 0.80 dL/g at the start and 0.65 after four rounds. Compute $q$ from these two numbers too.
7. The error bars of the number average are about 2000 g/mol up and down. Between which values does the $q$ of round 4 lie?
8. Write one sentence: "After four rounds each chain has had ... cuts, and I am sure of ..., but not of ...".

:::

::: figure fig:lif-datalab-table {fig=m1-14-datalab-table width=1}
The empty table and the axes for step 5.
:::

## What we found {#sec:lif-lab-found}

Do your own work first.

| Rounds | $q$ from $M_\mathrm{n}$ | $q$ from $[\eta]$, $a = 0.5$ | $a = 0.7$ | $a = 0.8$ |
| --- | --- | --- | --- | --- |
| 1 | 0.16 | 0.40 | 0.27 | 0.23 |
| 2 | 0.21 | 0.78 | 0.51 | 0.43 |
| 3 | 0.51 | 1.17 | 0.74 | 0.62 |
| 4 | 0.89 | 1.61 | 0.98 | 0.82 |

*The mass falls by more than the viscosity.* The number average loses 47 percent and the viscosity number 38. The power $a$ is less than one, so a viscosity hides a part of the damage.

*After four rounds the two agree.* With 0.7 or 0.8 the viscosity says 0.98 or 0.82, and the number average says 0.89. That is a good match.

*In between they do not.* After two rounds the viscosity says two times as many cuts, for any exponent up to 0.8. One of the two rows is off, or the assumption of step 4 fails. In that step we took it that the crowd keeps its shape, so that all averages fall by the same factor. Look at the table: from round 0 to round 2 the mass average falls by 6 percent only and the number average by 17. The shape has changed.

*And the paper does not agree with itself.* With 0.80 and 0.65 from the abstract one gets 0.51, 0.35 and 0.30 cuts. This is a third of what the graph gives. We do not know which pair is right. There is one more thing to know: the group did not measure the viscosity number in a thin solution. They computed it from how fast the *melt* flows, with a formula. So it is a clever guess about the chain and not a second scale.

*How sure is it?* With bars of 2000 g/mol for each number average the $q$ of round 4 lies between 0.55 and 1.3. So an honest sentence would be: "After four rounds each chain has had about one cut. I am sure that it is more than a third and less than two. I am not sure how the cuts were shared among the rounds."

Is this a poor result? We think it is a good one. The paper is open, all its graphs are there, and so you can find the places where they do not fit. Most of the numbers that you meet in the news do not give you this chance.
