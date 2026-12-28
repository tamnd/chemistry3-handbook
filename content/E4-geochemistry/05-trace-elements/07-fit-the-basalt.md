---
title: Fit the basalt
---

**Not yet tested by a person.** We did the sums with a program. Nobody has drawn the lines by hand yet.

## The question {#sec:ppm-fit-question}

A third basalt of the same cruise is waiting, 561-1-1. How much of the mantle melted to make it? This time you do all the work. You need paper, a pencil, a ruler and a calculator with a key for the logarithm. No stone and no kitchen are needed.

Before you begin, look at the first row of the table below and compare it with basalt 558-29-1, which gave 7 percent (@sec:ppm-one-that-fits). Is the share for 561-1-1 larger, smaller or nearly the same? Write down your guess: ______ percent.

::: lab lab:ppm-fit-the-basalt (How much of the mantle melted?) {kind=data data=E4/basalts-leg-82}

All contents are over the chondrite. The rock is our mantle rock with 57 percent olivine, 28 percent orthopyroxene and 15 percent diopside, and it starts with 2.7.

| | Ce | Nd | Sm | Eu | Yb | Lu |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| Basalt 561-1-1 | 40.9 | 28.0 | 21.8 | 20.0 | 14.8 | 18.0 |
| $D$ | 0.0212 | 0.0310 | 0.0459 | 0.0460 | 0.1272 | 0.1462 |
| Model, $F$ = ____ | | | | | | |
| Model, $F$ = ____ | | | | | | |
| Model, $F$ = ____ | | | | | | |

Table: Your sheet. Basalt from [@hertogen1985; @lodders2025], $D$ computed from [@arth1976].

1. **Choose three shares.** Take one that you think is too small, one that you like and one that is too large.
2. **Compute.** Work out the melt for each element and each share: $C = 2.7/(D + F(1-D))$. Those are 18 numbers. For a share of 5 percent, $F$ is 0.05.
3. **Draw them.** @fig:ppm-lab-paper has the basalt on it. Put your three models beside it, each with its own sign, and join the points of one model with straight lines.
4. **Judge by eye.** Which line lies best on the stone? Write it down before the next step.
5. **Judge by number.** For each model compute $\ln(\text{model}/\text{basalt})$ six times. Square each, take the mean of the six, and take the root.
6. **Go once more.** Choose a fourth share near the best one, and see whether the distance becomes smaller.
7. **Change the start.** Take 3.2 in the place of 2.7, and do step 2 and step 5 for 8 percent. What do you see?

:::

::: figure fig:ppm-lab-paper {fig=e4-05-lab-paper-for-the-fit width=1}
Paper for the lab. The dots are basalt 561-1-1. The upright axis goes in equal *factors*, so the way from 10 to 20 is as long as the way from 20 to 40. Data from [@hertogen1985; @lodders2025].
:::

## What we found {#sec:ppm-fit-found}

Fold the page here until you have your own numbers.

| $F$ in percent | 3 | 5 | 6 | 7 | 8 | 10 | 15 |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Distance in percent | 40 | 23 | 19 | 20 | 23 | 33 | 58 |

Table: The distance of the model from basalt 561-1-1, computed. A distance of 0.19 is written as 19 percent.

The best share is near 6 percent, and everything between 5 and 8 is nearly as good. Check your sums against the row for 6 percent: Ce 33.8, Nd 30.3, Sm 26.2, Eu 26.2, Yb 15.0, Lu 13.7.

**The eye and the number.** Did they agree? The eye looks most at the ends of a line, and there cerium lies above every good model and lutetium, too. The number counts all six alike.

**Where it misses.** At 6 percent the model has too little cerium and too much samarium and europium. The true pattern bends more than ours. More melt lowers all of them, and less melt raises all of them, so no share mends this. What could? A rock with a little more of the light brothers, or other coefficients. The measurement of lutetium is also the weakest of the six, with an uncertainty of 0.07 in 0.46 ppm.

**The start.** With 3.2 and 8 percent the distance is again 19 percent. You have walked along the valley of @fig:ppm-valley-of-pairs. The answer "6 percent" belongs to our start of 2.7, and you should never give one without the other.

**What does this answer not prove?** Write two sentences of your own. Ours are: The number does not say that the mantle below the hole is the rock that we took. And it does not say that the melt came in one batch, because the same pattern can come from many drops that were mixed.

You did with a pencil what is done with a computer for thousands of basalts. On the last page of Chapter 9 the same work waits with 558-29-1, together with a date and a rain (@lab:wea-a-date-and-a-rain).
