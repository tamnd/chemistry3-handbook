---
title: What r squared says
---

Ask a spreadsheet to draw a line through your points, and it offers to write a number beside it. For the clock, with the rounded numbers, this is $r^2 = 0.989$. For the gas standards it is 0.999985. The number looks like a mark, and a mark near 1 looks like a pass. Laboratory reports often give it and nothing else. What does it measure?

## Line or no line {#sec:fit-line-or-none}

Suppose that you know the five times of the clock, but not how much vitamin C was in the glass. Someone asks how long the next run will take. The best that you can say is the mean, 125 s. You will often be wrong by a minute or more: the squares of the distances from the mean add up to 20,775.

Now you are told the vitamin C, and you use the line. The squares that are left add up to 223. The line has taken away nearly everything (@fig:fit-total-and-rest).

::: figure fig:fit-total-and-rest {fig=f3-09-total-and-rest width=1}
The same five points twice. Left: their distances from the mean of the $y$. Right: their distances from the best line. Data: [@kerr2019, Table 1], rounded.
:::

::: definition def:fit-r2 (Coefficient of determination) {lean="none: a definition, with nothing to prove"}
The **coefficient of determination** of a best line is the part of the total sum of squares that the line takes away:
$$ r^2 = 1 - \frac{\sum d_i^2}{\sum (y_i - \bar{y})^2}. $$ {#eq:fit-r2}
:::

For the clock this gives $1 - 223/20775 = 0.989$. The number is never below zero and never above one, and the reason stands in the square that we completed.

::: derivation der:fit-r2 (The total is the line plus the rest)
1. In @der:fit-line put $C = \bar{y}$ and leave the slope free. The sum of squares for the slope $b$ is $S_{xx}(b - B)^2$ plus a number without $b$. At $b = B$ the first part is zero, so this number is the smallest sum, $\sum d_i^2$.
2. A line with the slope zero at the height $\bar{y}$ is no line at all: it says "the mean" for each $x$. Put in $b = 0$:
$$ \sum (y_i - \bar{y})^2 = S_{xx} B^2 + \sum d_i^2. $$ {#eq:fit-total}
3. Both parts are zero or positive. So the rest is never larger than the total, and $r^2$ lies between 0 and 1.
:::

For the clock, $S_{xx}B^2 = S_{xy}^2/S_{xx} = 14{,}237.2^2/9862.8 = 20{,}552$, and $20{,}552 + 223 = 20{,}775$.

::: lean der:fit-r2
**A computer checked this.** Lean checked @eq:fit-total for any number of points, and that $r^2$ lies between 0 and 1. The $x$ must not all be equal, and the $y$ must not all be equal, because then $r^2$ would be a division by zero. Nothing else about the points went in. So the proof is as true for a curve as for a line, and it cannot tell you which of the two you have.
:::

The letter $r$ itself, without the square, is the [correlation coefficient]{.idx}. It has the sign of the slope. For points on a line it does not tell you more than $r^2$ and the slope together.

So $r^2$ compares your line with *no line*. That is all. A value near 1 says that the line foretells the $y$ much better than their mean does. It does not say that a line is right, because it never compares the line with a curve.

## A bad line with a good number {#sec:fit-good-r-bad-line}

You can make one yourself in two minutes. Write the numbers from 10 to 20 in a spreadsheet, and beside them their squares: 100, 121, 144, up to 400. Everybody knows that squares do not lie on a line. @fig:fit-good-r-bad-line has them. Ask the sheet for the line. It gives $y = 30x - 215$, and $r^2 = 0.991$. That is higher than the 0.989 of the clock.

::: figure fig:fit-good-r-bad-line {fig=f3-09-good-r-bad-line width=1}
The squares of the numbers from 10 to 20. Left: a line fits them with $r^2 = 0.991$. Right: the residuals. There is no scatter in these numbers, only a bow.
:::

The picture shows why this can be. Over this range the curve climbs by 300 and bends by 25. The total counts the climb, and beside the climb the bend is small. But the line is wrong at both ends by 15, and at $x = 9$ it says 55 in place of 81.

Chemistry has many such curves. The silver electrode of @fig:fit-line-to-residual has $r^2 = 0.992$, and its line is wrong by a hundred times the uncertainty of a point. The number cannot see it. The residuals show it at once.

The other way round it is no better. The first set of Anscombe is an honest line with honest scatter, and it has $r^2 = 0.67$. All four of his sets have 0.67. The number is the same for the line, the curve, the rogue and the lone far point.

## The same work, another number {#sec:fit-other-range}

There is one more weakness. Take one method, one line and one scatter, and measure once over a long range and once over a short one, as in @fig:fit-same-line-other-range.

::: figure fig:fit-same-line-other-range {fig=f3-09-same-line-other-range width=1}
Simulated. Both graphs have the same eleven errors, and both have a scatter $u$ of 0.60 about their line. Left: $x$ from 0 to 10. Right: $x$ from 4 to 6.
:::

The readings on the right are not worse than those on the left. Each point misses its line by the same amount. But $r^2$ falls from 0.97 to 0.64, since the line now has less to climb. In @eq:fit-total the first part has shrunk with $S_{xx}$, and the second is the same. So you can raise your $r^2$ without any better work: add one sample that is far away.

The slope from the short range is less sure, by a factor of five. The honest number for this is $u_B$, 0.29 against 0.06. It tells you how much worse, and in the unit of the slope.

And with two points $r^2$ is always 1. The line goes through both, nothing is left over, and you know nothing.

## What to write in its place {#sec:fit-what-to-write}

| You want to say | Write |
| --- | --- |
| how sure the slope is | $B \pm u_B$, and the number of points |
| how well a point follows the line | the scatter $u$, in the unit of $y$ |
| that a line is the right shape | show the residuals |
| how good an unknown is | $x_0 \pm u(x_0)$ |

Is $r^2$ of any use, then? Yes, a small one. If it is much lower than last week with the same standards, something has gone wrong. When you read a report that gives $r^2$ and nothing else, ask for the graph.

::: check chk:what-r-squared-says
1. The total sum of squares is 50 and the rest is 2. What is $r^2$? What is it if you give all $y$ in another unit, so that each number is 1000 times as large?
2. Two students calibrate the same instrument. Anna uses standards from 0 to 100 mg/L and gets $r^2 = 0.9995$. Binh uses standards from 0 to 10 mg/L and gets 0.998. Whose readings scatter less? What do you ask before you answer?
3. Points lie exactly on a level line. What does @eq:fit-r2 say, and why?
4. Use @eq:fit-total to show that a steeper slope with the same scatter and the same $x$ has a larger $r^2$.
:::

One thing in this section was good news. The slope from the long range was five times as sure, with the same number of readings. So before you take the first reading, you can decide how good your slope will be.
