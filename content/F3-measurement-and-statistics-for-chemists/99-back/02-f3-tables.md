---
title: Tables to use on the job
---

Mark this page. It has the five tables that you look up again and again, and at the end a way from your question to the right tool. A small program computed every table here. We compared at least five entries of each of the three long ones with a printed table, and the text beside it says which one.

## The shapes of not knowing

You know only that a value lies between two limits, so which standard uncertainty do you write down? It depends on the shape that you believe in. @fig:f3-shapes has the three frequent ones, and $a$ is always half of the distance between the limits.

::: figure fig:f3-shapes {fig=f3-99-shapes width=1.0}
Three shapes, and one standard uncertainty of each. The percent say how much of the shape lies within one $u$ of the middle. So a range of ± $u$ holds the value in 58 to 68 of 100 cases, and much less depends on the shape than you may fear.
:::

| What you know | Shape | $u$ | Read |
| :------------------------------ | :-------------- | :----------------- | :------------ |
| two limits and nothing else | flat | $a/\sqrt{3} = 0.58\,a$ | @sec:bud-flat |
| a display with the step $d$ | flat, $a = d/2$ | $d/\sqrt{12} = 0.29\,d$ | @sec:val-one-number-for-the-step |
| a difference of two such displays | triangle, $a = d$ | $d/\sqrt{6} = 0.41\,d$ | @sec:bud-triangle |
| two limits, and the middle is likelier | triangle | $a/\sqrt{6} = 0.41\,a$ | @sec:bud-triangle |
| it is one limit or the other | two spikes | $a$ | @sec:bud-two-spikes |
| $N$ readings of your own | a crowd | $s/\sqrt{N}$ | @sec:the-mean-of-many |
| "± $U$, $k = 2$" on a certificate | nearly a bell | $U/2$ | @sec:rep-back-to-u |

## The factor of Student for 95 percent

The range $\bar{x} \pm t_{95}\,s/\sqrt{N}$ holds the true mean in 95 of 100 cases (@law:rep-few-readings). The row is the number of free distances $\nu$. For a mean it is $N - 1$, for two groups of readings $N_1 + N_2 - 2$, and for the slope of a line $N - 2$.

| $\nu$ | $t_{95}$ | $\nu$ | $t_{95}$ | $\nu$ | $t_{95}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 12.7 | 11 | 2.20 | 21 | 2.08 |
| 2 | 4.30 | 12 | 2.18 | 22 | 2.07 |
| 3 | 3.18 | 13 | 2.16 | 23 | 2.07 |
| 4 | 2.78 | 14 | 2.14 | 24 | 2.06 |
| 5 | 2.57 | 15 | 2.13 | 25 | 2.06 |
| 6 | 2.45 | 16 | 2.12 | 26 | 2.06 |
| 7 | 2.36 | 17 | 2.11 | 27 | 2.05 |
| 8 | 2.31 | 18 | 2.10 | 28 | 2.05 |
| 9 | 2.26 | 19 | 2.09 | 29 | 2.05 |
| 10 | 2.23 | 20 | 2.09 | 30 | 2.04 |

For $\nu$ = 40 it is 2.02, for 60 it is 2.00, for 120 it is 1.98, and for a $u$ that is known it is 1.96. These numbers agree with Table A-4 of the handbook of the National Bureau of Standards [@natrella1963].

The first three rows are a warning. With two readings you pay a factor of 12.7. One more reading brings it down to 4.3, and no other hour in the laboratory is spent so well.

## How far may the farthest reading lie?

For the test of Grubbs (@sec:odd-grubbs-test): divide the distance of the farthest reading from the mean by $s$. If the number $G$ is larger than the limit, then an honest set would show it in fewer than 5 of 100 cases. The third column is the ceiling $(N-1)/\sqrt{N}$, and no reading can be farther out than that (@sec:odd-ceiling).

| $N$ | limit | ceiling | $N$ | limit | ceiling | $N$ | limit | ceiling |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 1.15 | 1.15 | 13 | 2.46 | 3.33 | 23 | 2.78 | 4.59 |
| 4 | 1.48 | 1.50 | 14 | 2.51 | 3.47 | 24 | 2.80 | 4.69 |
| 5 | 1.72 | 1.79 | 15 | 2.55 | 3.61 | 25 | 2.82 | 4.80 |
| 6 | 1.89 | 2.04 | 16 | 2.59 | 3.75 | 26 | 2.84 | 4.90 |
| 7 | 2.02 | 2.27 | 17 | 2.62 | 3.88 | 27 | 2.86 | 5.00 |
| 8 | 2.13 | 2.47 | 18 | 2.65 | 4.01 | 28 | 2.88 | 5.10 |
| 9 | 2.22 | 2.67 | 19 | 2.68 | 4.13 | 29 | 2.89 | 5.20 |
| 10 | 2.29 | 2.85 | 20 | 2.71 | 4.25 | 30 | 2.91 | 5.29 |
| 11 | 2.35 | 3.02 | 21 | 2.73 | 4.36 |  |  |  |
| 12 | 2.41 | 3.18 | 22 | 2.76 | 4.48 |  |  |  |

For three readings the limit and the ceiling agree to two decimals. So the test can say hardly anything there. The limits are for both sides, high and low. A table for one side has smaller numbers, and you may use it only if you chose the side before you saw the data. Our numbers agree with Table I of a report by Grubbs, in the column that leaves 2.5 percent on each side [@grubbs1974].

## Under the bell

For a value that follows the bell (@mod:sca-bell) and lies $z$ standard deviations from the middle:

| $z$ | inside ± $z$, percent | outside, percent | outside: one in |
| ---: | ---: | ---: | ---: |
| 0.5 | 38.3 | 61.7 | 1.6 |
| 1 | 68.3 | 31.7 | 3.2 |
| 1.5 | 86.6 | 13.4 | 7.5 |
| 1.96 | 95.0 | 5.0 | 20 |
| 2 | 95.45 | 4.55 | 22 |
| 2.5 | 98.76 | 1.24 | 81 |
| 3 | 99.73 | 0.27 | 370 |
| 3.5 | 99.953 | 0.047 | 2149 |
| 4 | 99.9937 | 0.0063 | 15,787 |

Up to $z = 3$ these shares agree with Table A-1 of the same handbook [@natrella1963]. The printed table ends at 3.49, so the last two rows are only computed. The last rows are a promise of the model and not of your balance. Real crowds have more far readings than the bell, because now and then something goes wrong.

## The symbols of the volume

| Symbol | Meaning | First in |
| :----------- | :--------------------------------------------- | :------- |
| $x$, $x_i$ | a reading; reading number $i$ | Chapter 1 |
| $d$ | step of a scale | Chapter 1 |
| $u$, $u(x)$ | standard uncertainty | Chapter 1 |
| $N$ | number of readings or of points | Chapter 3 |
| $\bar{x}$ | mean of the readings | Chapter 3 |
| $s$ | standard deviation of the readings | Chapter 3 |
| $b$ | bias | Chapter 4 |
| $a$ | half of the distance between two limits | Chapter 5 |
| $u(x)/x$ | relative standard uncertainty | Chapter 6 |
| $k$ | coverage factor | Chapter 7 |
| $U = k\,u$ | expanded uncertainty | Chapter 7 |
| $\nu$ | degrees of freedom, the number of free distances | Chapter 7 |
| $t_{95}(\nu)$ | factor of Student for 95 percent | Chapter 7 |
| $t$ | a gap divided by its uncertainty | Chapter 8 |
| $P$ | chance of a gap this large or larger, if there is no real difference | Chapter 8 |
| $A$, $B$ | constant and slope of the line $y = A + Bx$ | Chapter 9 |
| $d_i$ | residual of point $i$ | Chapter 9 |
| $r^2$ | coefficient of determination | Chapter 9 |
| MAD | median absolute deviation | Chapter 10 |
| $G$ | distance of the farthest reading, in units of $s$ | Chapter 10 |
| $s_\mathrm{r}$, $s_\mathrm{L}$, $s_\mathrm{R}$ | scatter within a laboratory, between laboratories, both together | Chapter 11 |
| $z$ | score of a laboratory | Chapter 11 |
| $\chi^2$ | sum of the squares of the distances, in units of $u$ | Chapter 11 |
| $R_\mathrm{B}$ | Birge ratio | Chapter 11 |
| $\delta$ | isotope delta | Chapter 12 |
| $A_\mathrm{r}$, $A_\mathrm{r}^\circ$ | atomic weight in one sample; standard atomic weight | Chapter 12 |
| $a_\mathrm{Si}$ | edge of the cell of silicon | Chapter 13 |

## From the question to the tool

Do not begin with the name of a test. Begin with what you want to know, and follow the line in @fig:f3-which-test.

::: figure fig:f3-which-test {fig=f3-99-which-test width=1.0}
Eight questions, the tool for each one, and the chapter that explains it. The first question comes before all the others.
:::

If your question is not among the eight, write it down as a sentence with a question mark. Often it turns out to be two of them, one after the other.
