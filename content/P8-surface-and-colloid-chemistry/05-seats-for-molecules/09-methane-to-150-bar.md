---
title: Methane to 150 Bar
---

**Not yet tested by a person.** A program did the fits. Nobody has done this lab with a pencil and a clock.

The butane had a curve that never ended. Here is one that bends well before its last point. But it has a question of its own: may you trust the points?

::: lab lab:sts-methane-to-150-bar (Methane to 150 bar) {kind=data data=P8/methane-on-mof5 materials=none}

The table has 13 of the 26 points of methane on MOF-5 at 298 K [@pygaps2026]. It is a lab with numbers on paper. No reader handles a gas under pressure.

| Pressure, bar | Uptake, mmol/g | Pressure, bar | Uptake, mmol/g |
| ---: | ---: | ---: | ---: |
| 1 | 0.438 | 60 | 16.80 |
| 5 | 2.208 | 70 | 17.80 |
| 10 | 4.389 | 80 | 18.68 |
| 20 | 8.370 | 100 | 19.98 |
| 30 | 11.49 | 120 | 20.93 |
| 40 | 13.79 | 150 | 21.99 |
| 50 | 15.51 | | |

1. *Guess first.* At which uptake is this crystal full? I expect ______ mmol/g.
2. Up to which pressure is the beginning straight? Divide $n$ by $p$ for each point, and mark the first one where the ratio is more than 5 percent below its first value.
3. Read $n_\mathrm{m}K$ from the straight part.
4. Draw $p/n$ against $p$ for *all* points. Is it one line? Fit it by eye at the upper half, from 50 bar on. What are $n_\mathrm{m}$ and $K$?
5. Multiply the two numbers of step 4. Do you get the number of step 3 again? You should, if one law holds from 0 to 150 bar.
6. One gram of MOF-5 at 150 bar: how many grams of methane does it hold?
7. The file gives the uptake at 1 bar with twelve digits, and all pressures are round numbers. What does this say about the points? Which of your results do you still believe?
:::

## What you should find {#sec:sts-lab-methane}

Cover this part until you have answered question 7.

*The straight part.* The ratio $n/p$ is 0.438 at 1 bar, 0.442 at 5, 0.439 at 10 and 0.419 at 20 bar. At 30 bar it is 0.383, and this is the first one that is far below. So the beginning is straight up to nearly 20 bar, and $n_\mathrm{m}K = 0.44$ mmol/g per bar.

*The upper half.* From 50 bar on the plot of $p/n$ is a line that nobody could draw better, with $R^2 = 0.99996$. It gives $n_\mathrm{m} = 27.7$ mmol/g and $K = 0.0256$ per bar.

*And now the test.* $27.7\times0.0256 = 0.71$. The straight part says 0.44. So the law that is perfect from 50 bar on is wrong by more than half at 1 bar. Put the pressure 10 bar into it, and it gives 5.7 where the table has 4.4. The curve begins *flatter* than Langmuir allows. Later it climbs faster. This is the mark of the third assumption: the first guests help the next ones a little. In the wide holes of MOF-5 a methane finds the wall and, when there are enough of them, other methane too.

*The amount.* 22.0 mmol are $0.0220\times16.04 = 0.35$ g of methane in one gram of the crystal.

*The points.* No instrument gives round pressures and twelve digits. We think that a program computed them or read them from a fitted curve. So $R^2 = 0.99996$ says nothing about nature here. A formula agrees with a formula. What remains is the exercise: *a law must hold at both ends, and one good end proves nothing.*

## It did not work? {#sec:sts-methane-not}

*The line in step 4 looked straight from 0 on.* Draw it larger. The first points, below 20 bar, lie nearly level at 2.28. The line of the others would meet the axis at 1.41.

*You found 31 mmol/g.* Then you used all points. That is the third witness again.

## Change one thing {#sec:sts-methane-change}

Ethane on the same solid takes 0.181, 0.976, 2.17, 8.79, 13.1, 16.3 and 19.9 mmol/g at 0.1, 0.5, 1, 3, 5, 10 and 50 bar. Compute $n/p$ for each. The ratio first goes *up*. What do the molecules of ethane do to each other?
