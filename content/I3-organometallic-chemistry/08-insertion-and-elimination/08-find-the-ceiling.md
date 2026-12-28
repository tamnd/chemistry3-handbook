---
title: Find the Ceiling
---

Six runs, two unknown numbers, and an axis on which you can fool yourself. You need a sheet of squared paper, a ruler and a pencil, or a program that draws.

## The question {#sec:mig-runs-question}

*How fast does the methyl group walk, if you can measure only the whole reaction?*

Nobody has measured these runs. They are *computed* from the law of Section 3 with constants that we chose, and each value has an error by chance, about 3 percent in size. We do it so because we found no free set of measured rates that shows both ends (@rem:mig-no-measured-set). The advantage is that at the end you can look up the truth. With real runs you never can.

| Run | [L] in mol/L | $k_\mathrm{obs}$ in 10⁻⁴ s⁻¹ |
| ---: | ---: | ---: |
| 1 | 0.05 | 1.96 |
| 2 | 0.10 | 3.51 |
| 3 | 0.20 | 4.83 |
| 4 | 0.40 | 6.77 |
| 5 | 0.80 | 7.67 |
| 6 | 1.60 | 8.71 |

Table: Six computed runs. L is in large excess in each of them.

::: lab lab:mig-two-limits (Six runs and a ceiling) {kind=data data=two-limits}

1. *Guess.* Draw $k_\mathrm{obs}$ against [L] and lay a smooth curve through the points with your hand. Where do you think the ceiling is? Write the number down.
2. *Little L.* Divide $k_\mathrm{obs}$ by [L] for each run. If the law were a straight line from zero, all six would be the same. Are they?
3. *Turn over.* Compute 1/[L] and $1/k_\mathrm{obs}$. Draw them, and lay a straight line through the six points with a ruler.
4. *Read.* The line cuts the vertical axis at $1/k_1$. Compute $k_1$. The slope is $(k_{-1}/k_2)/k_1$. Compute $k_{-1}/k_2$.
5. *Say it in words.* For run 1 and for run 6: which share of the molecules that have walked goes on, and which turns back? Which step decides?
6. *Doubt.* Change the value of run 1 to 1.76, that is 10 percent less. Draw the line again. How far does $k_1$ move? Then do the same with run 6 only.

:::

## Compare {#sec:mig-runs-compare}

The ratio $k_\mathrm{obs}/[\mathrm{L}]$ falls from 39 to 5. So even run 2 does not lie on the straight part. At the start it should be $k_1k_2/k_{-1} = 50$, and no run reaches it.

For step 3 you have

| 1/[L] in L/mol | 20 | 10 | 5 | 2.5 | 1.25 | 0.625 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1/k_\mathrm{obs}$ in 10⁴ s | 0.510 | 0.285 | 0.207 | 0.148 | 0.130 | 0.115 |

The line of least squares cuts the axis at 0.1003 and has the slope 0.02015. This gives $k_1 = 9.97 \times 10^{-4}$ s⁻¹ and $k_{-1}/k_2 = 0.0201/0.1003 = 0.201$ mol/L. We had put in 10.0 and 0.20. With a ruler you may be off by 5 percent, and that is good work.

Your guess from step 1 was probably too low. The hand draws the ceiling a little above the last point, and at the last point the curve has 89 percent of it. A ceiling is not what you measure at the end. It is what you compute.

For run 1 the share that goes on is $0.05/(0.20 + 0.05) = 20$ percent, and four of five turn back. For run 6 it is $1.6/1.8 = 89$ percent.

And the doubt? With 1.76 in run 1 the ceiling jumps from 9.97 to 10.9, by 10 percent. With run 6 lowered by 10 percent it goes only to 9.6. But run 6 is the one that lies near the ceiling! The turned-over axis has given the most power to the point that knows least about it. This is what it does each time, because $1/x$ blows up small numbers together with their errors.

There is a kinder way. Draw $[\mathrm{L}]/k_\mathrm{obs}$ against [L]. This is a line too, and its slope is $1/k_1$. With the same six runs it gives 9.7. With the spoiled run 1 it gives 9.8, so it hardly moves. In this set the first way happens to come nearer to the truth, and the second one is the one to trust. Do you see why both can be right?

## Change one thing {#sec:mig-runs-change}

You may do one more run, and only one. At which concentration would you do it, if you want to know $k_1$? And at which, if you want to know $k_{-1}/k_2$? Take the law, change the two constants by 5 percent one after the other, and look at which [L] the value of $k_\mathrm{obs}$ changes most.
