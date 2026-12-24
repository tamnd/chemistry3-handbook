---
title: The tables of 1907
---

**A lab on paper.** You need the tables of this chapter and a spreadsheet, or a calculator and some patience. A program typed the numbers from pictures of the printed pages. A second typing, also by a program, agrees with it. No person has compared them with the paper yet.

## The question

You know the wheel now. Bodenstein and Lind did not. How far do their numbers go without it? Which part of the law do they force on you, and which part did somebody have to guess?

::: lab lab:whl-the-tables-of-1907 (From a table to a wheel) {kind=data data=bodenstein-lind-1907}

Do not make this substance. Bromine and hydrogen bromide burn the skin and the lungs, and hydrogen burns in air. All the work here is with numbers.

**The starts.** All runs are at 301.3 °C. The columns $a$ and $b$ are hydrogen and bromine at the start, in moles in 22.42 L. After the time $t$ the part $x$ of each has reacted.

| Series | $a$ | $b$ | $t$, min | $x$ |
| --- | --- | --- | --- | --- |
| 1 | 0.5637 | 0.2947 | 14.5 | 0.0669 |
| 2 | 0.2881 | 0.1517 | 19.5 | 0.0322 |
| 3 | 0.3103 | 0.5064 | 15 | 0.0492 |
| 4 | 0.1552 | 0.2554 | 15 | 0.0190 |
| 11 | 0.9000 | 0.9000 | 25 | 0.2728 |
| 12 | 0.6750 | 0.6750 | 15 | 0.1228 |
| 13 | 0.4500 | 0.4500 | 15 | 0.0670 |
| 14 | 0.2400 | 0.2400 | 20 | 0.0352 |

**Two whole series.** Series 1 has little bromine and series 3 has much.

| Series 1: $t$, min | $x$ | Series 3: $t$, min | $x$ |
| --- | --- | --- | --- |
| 14.5 | 0.0669 | 15 | 0.0492 |
| 24.5 | 0.0985 | 35 | 0.1031 |
| 34.5 | 0.1262 | 55 | 0.1406 |
| 49.5 | 0.1644 | 80 | 0.1752 |
| 79.5 | 0.2093 | 102 | 0.1963 |
| 99.5 | 0.2306 | 125 | 0.2179 |
| 124.5 | 0.2502 | 155 | 0.2360 |
| 149.5 | 0.2619 | 196 | 0.2533 |

**Four temperatures.** The constant of the paper is 0.0856 at 301.3 °C, 0.0159 at 277.5 °C, 0.00260 at 251.4 °C and 0.000324 at 225.7 °C. Divide by 5 to get ours.

**Your work.**

1. **The two orders.** For each start take the mean rate $x/t$, and the mean amounts $a - x/2$ and $b - x/2$. Series 1 and 4 have nearly the same bromine. What do they say about hydrogen? Then divide each rate by its hydrogen and find the order in bromine from all eight.
2. **The brake.** Look again at the five runs with bromide at the start (@ex:whl-brake). Which two runs tell you how far you may trust a difference?
3. **Who loosens it?** In series 1 and in series 3 take the slope of the last piece, between the last two readings. Divide it by $k(a-x)(b-x)^{1/2}$ with $k$ = 0.0171 and the mean $x$ of the piece. How much bromide is there in each case, and how much of the free speed is left?
4. **The law from the wheel.** Close the book, write down the five steps, and derive the law. Compare with @fig:whl-lines.
5. **The eight points.** Let the law go forward from $x = 0$ in steps of half a minute, with the formula below. How far are you from the readings of series 1? Do it once more without the brake.
6. **The heat in the constant.** Plot $\ln k$ against $1/T$ for the four temperatures and get $E_\mathrm{a}$. Which sum of heights is it?
7. **The limits.** Write two sentences. What do these numbers show, and what do they not show?

:::

## The formula for the steps {#sec:whl-step-formula}

The law in the units of the table, with $x$ in place of the three concentrations, is
$$ \frac{\mathrm{d}x}{\mathrm{d}t} = \frac{k\,(a - x)(b - x)^{1/2}}{1 + \dfrac{x}{5(b - x)}}, \qquad k = \frac{\qty{0.0856}{}}{5} = \qty{0.0171}{}. $$ {#eq:whl-in-x}
There is a 5 and no 10, because each $x$ gives *two* molecules of bromide. For a small step $h$ in time, the new $x$ is the old $x$ plus $h$ times the right side. In a spreadsheet this is one line, copied 299 times.

Try the first line. With series 1 the right side at $x = 0$ is $0.0171 \times 0.5637 \times \sqrt{0.2947}$ = 0.00524 per minute. So after half a minute $x$ = 0.0026.

## Compare

Do your own work first. These are our numbers.

- **The two orders.** The mean rate is 0.00461 per minute in series 1 and 0.00127 in series 4, and the hydrogen is 0.530 and 0.146. The rate for each unit of hydrogen is 0.0087 in both. So the order in hydrogen is one. In bromine the eight starts give a slope of 0.49.
- **The brake.** Runs 1 and 2 differ by 0.0003. The smallest change that the bromide makes is 0.013, forty times as much.
- **Who loosens it?** At the end of series 1 the bromide is 0.51 units, and 45 percent of the free speed is left. At the end of series 3 the bromide is nearly the same, 0.49, and 73 percent is left. So the amount of bromide does not decide. The bromine that is left is 0.039 in the first case and 0.262 in the second. *Much bromine, weak brake.*
- **The eight points.** In steps of half a minute you get 0.0657, 0.1008, 0.1297, 0.1640, 0.2103, 0.2303, 0.2478 and 0.2597. The largest distance from the readings is 0.0035. With finer steps it is 0.0030. Without the brake the last point is 0.289 (@fig:whl-data-lab-series).
- **The heat in the constant.** 175 kJ/mol, with an uncertainty of 2 from the scatter of the line. It is half of the bond of bromine and the barrier of the first half of the turn (@ex:whl-the-constant-175).

::: figure fig:whl-data-lab-series {fig=p4-10-data-lab-series width=1}
Two series with their laws. Left, series 1 with little bromine: the dashed line without the brake runs away from the points. Right, series 3 with much bromine: the two lines stay closer. Points: [@bodenstein1907], Table 8.
:::

::: pitfall pit:whl-table-that-fits-less (A table that fits less well)
Put the five runs of @fig:whl-opening into the law. Both gases start at 0.450 in the units of the paper, and the bromide of the last three is 0.920, 1.250 and 1.692. Take the $k$ that gives 0.1192 without bromide, and read the column of the paper as molecules. The law then gives 0.1016, 0.0966 and 0.0906 for the last three, and the paper has 0.1068, 0.0916 and 0.0806. Read as pairs it gives 0.0888, 0.0815 and 0.0736. *Neither reading fits.* The page does not say which one is meant, and it gives no temperature for these runs. So use this table for the direction only. If you had seen only the good series, you would think that the law is better than it is.
:::

There is one more place where the paper does not agree with itself. For series 14 one table prints 0.2250 for both gases and another prints 0.2400. With 0.2400 the constants of the paper come out as they are printed, and with 0.2250 they do not. So we took 0.2400. You can only find such a slip when somebody prints the readings and not only the result.

**What the data rule out.** A rate that goes with $[\mathrm{H_2}][\mathrm{Br_2}]$. The best constant leaves a typical distance of 0.021 over all 64 readings, eight times that of the law. A brake that counts the bromide against the *hydrogen* leaves 0.006, twice that of the law.

**What they cannot tell.** The steps. The two authors looked for the reason of the brake, and they say openly that they did not find it. The wheel came in 1919, from other people. And even now the numbers of this page cannot shut out another list of steps with the same law. For that somebody had to change the question and take a lamp (@sec:whl-the-test).
