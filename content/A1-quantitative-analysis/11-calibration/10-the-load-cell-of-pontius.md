---
title: The Load Cell of Pontius
---

## Forty numbers and one arch {#sec:cal-cell-question}

In @sec:cal-arch you saw the arch of Pontius's load cell ready made. Now you take the line away yourself. *Can a person with a pencil and a pocket calculator find a fault that is smaller than the thickness of the line on the paper?*

The loads go up in steps of 150,000 units, so you can count them: load $k = 1$ is 150,000, load $k = 20$ is 3,000,000. Each load was put on twice [@nistloadcell2012]. The table has the mean of the two readings.

::: lab lab:cal-pontius (Take the line away) {kind=data data=pontius}

You need squared paper, a pencil, a ruler and a calculator. It takes about an hour. Nothing heavy has to be lifted.

| $k$ | mean reading $y$ | what is left, $\times 10^{-3}$ | $q$ |
| --: | --: | --: | --: |
| 1 | 0.11036 | | 57 |
| 2 | 0.21987 | | 39 |
| 3 | 0.32944 | $-1.66$ | 23 |
| 4 | 0.43892 | $-0.49$ | 9 |
| 5 | 0.54801 | $0.28$ | $-3$ |
| 6 | 0.65716 | $1.12$ | $-13$ |
| 7 | 0.76579 | $1.43$ | $-21$ |
| 8 | 0.87480 | $2.13$ | $-27$ |
| 9 | 0.98296 | $1.97$ | $-31$ |
| 10 | 1.09148 | | $-33$ |
| 11 | 1.20003 | $2.41$ | $-33$ |
| 12 | 1.30820 | $2.27$ | $-31$ |
| 13 | 1.41606 | $1.81$ | $-27$ |
| 14 | 1.52404 | $1.48$ | $-21$ |
| 15 | 1.63176 | $0.88$ | $-13$ |
| 16 | 1.73956 | $0.37$ | $-3$ |
| 17 | 1.84671 | $-0.80$ | 9 |
| 18 | 1.95418 | $-1.64$ | 23 |
| 19 | 2.06152 | $-2.62$ | 39 |
| 20 | 2.16836 | | 57 |

1. **See nothing.** Plot the points $k$ = 1, 5, 10, 15 and 20 as in @fig:cal-data-pontius and draw a line with the ruler. Which point misses the line?
2. **The best line.** The sums over the twenty rows are $\sum k = 210$, $\sum k^2 = 2870$, $\sum y = 22.86921$ and $\sum k y = 312.1563$. Find the slope and the constant:
$$ b = \frac{\sum k y - \frac{1}{20}\sum k \sum y}{\sum k^2 - \frac{1}{20}\left(\sum k\right)^2} , \qquad a = \frac{\sum y - b \sum k}{20} . $$ {#eq:cal-hand-line}
Keep all digits. You are after the third digit behind the point, and it is the difference of two numbers that are nearly equal.
3. **Take it away.** Compute the four residuals that are missing, $y - a - bk$, and plot all twenty.
4. **Is it noise?** The first load gave the two readings 0.11019 and 0.11052, the tenth 1.09146 and 1.09150, and the twentieth 2.16844 and 2.16829. Compare their differences with your arch.
5. **Take the square away.** The column $q$ is the shape of a pure arch, $q = (k - 10.5)^2 - 33.25$. It has the sum zero, and it has nothing of a line in it. How much of it is in the residuals $r$? Compute $g = \sum q r / \sum q^2$. The lower sum is 17,556, and the upper one is $-1.249$ if $r$ is in the units of $y$.
6. **What is left now?** Compute $r - g q$ for $k$ = 1, 5, 10, 15 and 20.

:::

::: figure fig:cal-data-pontius {fig=a1-11-data-lab-pontius width=1}
Your two sheets. Left, five points for the ruler. Right, the empty axes for what is left, with a scale that is 400 times as fine. The first three points of the arch are in place. Data: [@nistloadcell2012].
:::

## Compare {#sec:cal-cell-compare}

**The line.** $b = 0.1083152$ and $a = 0.006151$. One step of $k$ is 0.15 million units, so the slope is $0.1083152/0.15 = 0.72210$ for a million, as in @ex:cal-pontius.

**The four residuals** are $-4.11$, $-2.91$, $2.18$ and $-4.09$, all in thousandths. On your first sheet, with 10 cm for the whole height, the largest one is 0.2 mm. Your pencil line is wider than that. On the second sheet it is an arch that nobody can miss.

**The noise.** The pairs differ by 0.33, 0.04 and 0.15 thousandths. The arch is more than ten times as high.

**The square.** $g = -1.249/17{,}556 = -7.114 \times 10^{-5}$ for a step of $k$. In millions of units this is $-7.114 \times 10^{-5}/0.15^2 = -0.003162$, the number in front of $L^2$ in @ex:cal-pontius.

**What is left** at the five places is $-0.05$, $0.07$, $-0.17$, $-0.04$ and $-0.04$ thousandths. This is as small as the noise and has no shape. You are done, and a term with $k^3$ would only follow the noise.

The institute publishes certified values for this set, so that people can test their computer programs. A program gave us 0.00067357 for the constant, 0.732059 for a million units and $-0.00316082$ for the square, and these agree with the certified ones [@nistloadcell2012].

## Change one thing {#sec:cal-cell-change}

- Take the first seven loads only and look at the column of the residuals. Do they lie on an arch, or nearly on a line of their own? What does this say about a calibration that ends at $k = 7$? For control: they climb nearly evenly from $-4.11$ to $1.43$, so a new line through these seven takes most of it away.
- Pontius put the loads on in rising order, twice. Suppose that the cell gets warmer in each run and shows a little more and more. Could you find this in the forty points? What would you change in the plan?
