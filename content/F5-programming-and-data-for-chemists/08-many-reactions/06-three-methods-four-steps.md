---
title: Three methods, four steps
---

You have read that a step can be too long, and that the step from the end stays calm. Do not believe it because it is printed. Twelve short runs show it.

## A table with twelve places {#sec:mny-lab}

**Not yet tested by a person.** A program has made all twelve runs, and a second one in another language has made them again. No person has done the lab for us, either with the computer or on paper.

**The question.** Which of the three methods can you trust with a step of 0.001 s, and which with a step of 0.0005 s?

The third method, `middle`, is the one of Heun: a step takes the slope at its beginning, goes to the end, takes the slope there, and then starts again with the mean of both (@sec:num-heun). It is more exact than Euler. Is it also more stable? Write down your guess before you begin: ______.

::: figure fig:mny-lab-table {fig=f5-08-lab-robertson-table width=1}
The table to fill in. The right answer at 40 s is A = 0.7158271.
:::

:::: lab lab:mny-robertson (Twelve runs of one quiet reaction) {kind=data data=none}

1. Copy the table of @fig:mny-lab-table on a sheet of paper.

**With a computer.**

2. Go to the folder `examples` and start with the place that is filled: `go run ./F5/cmd/08-steps middle 0.001 40`. Compare.
3. Make the other eleven runs. Put `beginning`, `middle` or `end` in the command, and one of the four steps. Write into each place A at 40 s, or the time at which the run broke.
4. Look at the runs that broke. Write beside each of them when an amount was below zero for the first time.

**Or on paper, with a pencil.**

2. Take one decay in place of the network, and one single step from the amount 1. The new amount is $1 - z$ from the beginning, $1 - z + z^2/2$ with the mean slope, and $1/(1 + z)$ from the end. Here $z$ is $kh$.
3. Fill the twelve places for $z = 0.5$, 1, 1.5 and 3.
4. Look for the places where more is left than there was, or less than nothing.

::::

**What you should find.** With the computer:

| | 0.01 s | 0.001 s | 0.0005 s | 0.00025 s |
| :-- | --: | --: | --: | --: |
| beginning | broke at 0.04 s | broke at 9.388 s | 0.7158253 | 0.7158262 |
| middle | broke at 0.02 s | broke at 10.15 s | 0.7158271 | 0.7158271 |
| end | 0.7158620 | 0.7158306 | 0.7158288 | 0.7158279 |

On paper:

| $z$ | 0.5 | 1 | 1.5 | 3 |
| :-- | --: | --: | --: | --: |
| from the beginning | 0.500 | 0.000 | −0.500 | −2.000 |
| with the mean slope | 0.625 | 0.500 | 0.625 | 2.500 |
| from the end | 0.667 | 0.500 | 0.400 | 0.250 |
| right | 0.607 | 0.368 | 0.223 | 0.050 |

Read the rows first. The method `middle` is the most exact one by far, as long as it holds. With 0.0005 s all seven digits are right. But it breaks at nearly the same step as Euler. In the paper table you see why: for $z = 3$ it leaves 2.5 of 1. To be exact and to be stable are two different virtues.

Then read the last row from right to left. The step grows forty times, and the answer gets a little worse each time, without any noise.

And now the columns. With 0.001 s two methods break and one arrives. With 0.0005 s all three arrive, and then `end` is the worst of them. So the answer to the question is no single name. It depends on the step, and the step depends on the fastest part.

**It did not work?** If your run breaks at 9.387 or 9.389 s, nothing is wrong: the last digits of a storm depend on the machine. If a run says that it cannot find the file with the three steps, you are in the wrong folder. If `end` prints a value of A below 0.7158, you have read another row.

**Change one thing.** Run `end` with a step of 4 s. This is ten steps, and A becomes 0.7282. Then try one single step of 40 s. The program refuses, since its guesses do not settle. What could you give it as a better first guess?

::: figure fig:mny-dominoes {fig=f5-08-lab-dominoes-fast-slow width=1}
A picture for a friend. If you film this row, the fast part needs many pictures, and then for a long time all pictures look the same.
:::

## Then take the smallest step there is? {#sec:mny-smallest}

After this table you may want to be safe for ever, and to choose a step a thousand times shorter than you need.

::: misconception mis:mny-smaller (A smaller step is always better)
In the row of `beginning` the last place is better than the one before. So the best step would be the smallest one that the computer can bear. In @sec:mny-lab this was true for each row. But it is not true for ever.

::: figure fig:mny-smaller {fig=f5-08-error-smaller-is-always-better width=1}
One decay, A → B with 0.04 per second, from the beginning to 40 s. The same program ran with numbers of 7 digits and with numbers of 16.
:::

Each step rounds (@def:tst-rounding-error). With 7 digits the error falls up to about a hundred thousand steps, and then it climbs again (@fig:mny-smaller). With a hundred million steps the program says that all of A is still there. A single step then takes away less than half of the last digit, and the machine rounds it back to 1, each time. With 16 digits you do not meet this wall in our example. You meet another one before: your patience.

We read no study about this idea.
:::

So the best step is the longest one that is good enough. You now have a program that looks for it.
