---
title: The chocolate once more
---

**A lab on paper.** You need a spreadsheet and 62 numbers from the net. No person has tested this page yet. We computed the numbers under "Compare" with a program.

## The question

In @sec:man-the-guess we left out the laboratory D019, and we promised that you would take care of it. It reported 0.00, 0.06 and 0.06 mg/kg of cadmium in the chocolate. May you leave it out? And how much of the story of the trial hangs on this one row?

Write down a guess: with D019, the scatter between laboratories will be ______ times as large as without it.

::: lab lab:man-chocolate (The chocolate once more) {kind=data data=nist-cadmium-2020}

**Get the numbers.** They are in Table 2-2 of the report of NIST on this trial [@barber2020], and in a small table of this book, `data/F3/nist-cadmium-2020/extract/cadmium.csv`. Each row is one laboratory with up to three results, for the chocolate and for a second sample, a peanut butter. A cell like `<0.010` says that the laboratory could not see so little. If your computer writes decimals with a comma, change the points into commas first.

**Your work.**

1. **Look.** Make a list of all results for the chocolate, and draw how often each comes, in steps of 0.005 mg/kg. Where would you say the middle is?
2. **The split.** Compute $s_\mathrm{r}$, $s_\mathrm{L}$ and $s_\mathrm{R}$ for the 20 laboratories without D019. For D024, with two results, one degree of freedom counts in place of two.
3. **With D019.** Do the same for all 21. Which of the two parts grows more?
4. **Look for a cause.** Read the row of D019 again, and count the digits. What could a 0.00 mean? Then look at the row of the same laboratory in the peanut butter.
5. **Two ways to a middle.** Compute the mean and the median of the laboratories, with D019 and without it.
6. **The rule.** What does the rule of Horwitz give for this amount?
7. **The certificate.** NIST certifies 0.0734 ± 0.0077 mg/kg, a range for 95 percent. Does the mean of the 20 pass @eq:man-known-bottle?
8. **Fewer digits.** Round all results of the 20 laboratories to two decimals, as D019 did. Compute the split again.

:::

## Compare

Do your own work first.

- **Look.** Most results lie between 0.065 and 0.075 (@fig:man-data-histogram). The 0.00 stands far off on its own.

::: figure fig:man-data-histogram {fig=f3-11-data-histogram-cadmium width=0.95}
All 62 results for the cadmium in the chocolate, in steps of 0.005 mg/kg. The three of D019 are red-brown. The band is the certified value with its range for 95 percent. Data: [@barber2020, Table 2-2].
:::

- **The split, and the middle.** The table has the numbers in mg/kg. If your last digit differs by one, you have counted the two results of D024 in another way, and that does no harm.

| | $s_\mathrm{r}$ | $s_\mathrm{L}$ | $s_\mathrm{R}$ | $s_\mathrm{R}$ in percent | Mean | Median |
| --------------------- | ------ | ------ | ------ | ---- | ------ | ------ |
| 20 laboratories, without D019 | 0.0032 | 0.0047 | 0.0056 | 8.0 | 0.0704 | 0.0703 |
| all 21 | 0.0082 | 0.0067 | 0.0106 | 15 | 0.0690 | 0.0701 |
| all 21, without the one 0.00 | 0.0031 | 0.0051 | 0.0060 | 8.5 | 0.0700 | 0.0701 |

One result of 62 makes $s_\mathrm{R}$ nearly twice as large. The part *inside* grows most, by a factor of 2.6, because the 0.00 stands beside two results of 0.06 in the same row. The median moves by 0.0002 and the mean by 0.0014.

- **A cause.** D019 writes two decimals. A real zero is impossible, because the chocolate has cadmium in it and the same laboratory found it twice. The cell can be a portion that got lost, an empty cell that a program turned into zero, or a result below what the instrument sees. In the peanut butter the row of D019 is 0.05, 0.0003 and 0.001, again one result like the others and two near zero. So something happened more than once, and it happened to single portions. The report marks D019 as a possible outlier in both samples and gives no cause. We do not know it.
- **The decision.** @fig:man-data-choice has the three ways. We leave the 0.00 out, because a zero cannot be the cadmium of this chocolate, and we say so. If you leave out the whole row, you get nearly the same. If you keep everything, take the median.

::: figure fig:man-data-choice {fig=f3-11-data-choice width=1}
One row, three decisions. Each bar has the mean of the laboratories in the middle and reaches one $s_\mathrm{R}$ to each side. The small line is the median. Computed from [@barber2020, Table 2-2].
:::

- **The rule.** For 0.07 mg/kg it gives 24 percent. The trial has a third of this, and even with D019 it stays below.
- **The certificate.** The 20 means scatter by 0.0050, so their mean has the uncertainty $0.0050/\sqrt{20} = 0.0011$. The certificate has $u_0 = 0.0039$ mg/kg. The distance is 0.0030, and the limit is $2\sqrt{0.0011^2+0.0039^2} = 0.0080$. The mean passes.
- **Fewer digits.** With two decimals the split gives $s_\mathrm{r} = 0.0041$ and $s_\mathrm{L} = 0.0044$ mg/kg. The scatter between the laboratories hardly changes. But the repeats seem to scatter more, because rounding to steps of 0.01 adds an error of up to 0.005 to each. At the same time ten laboratories now have three equal results. Their $s$ is zero, and this zero is not real either.

## If you want to go on

Do the peanut butter in the same way. Two laboratories, D002 and D036, report only that they could not see the cadmium. What do you do with a "<0.010" in a mean? And what may the other one mean by "<0.000"? Without these two and without D019 there are 19 laboratories, and their scatter $s_\mathrm{R}$ is 9.6 percent of 0.054 mg/kg. With D019 it is 21 percent. Which of the three decisions would you take here?
