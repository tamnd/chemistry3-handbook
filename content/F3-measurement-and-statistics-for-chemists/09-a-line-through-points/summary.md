---
title: Summary
---

Five cylinders with known gas gave the number for a sixth. @fig:fit-summary-map has the whole way in one picture.

::: figure fig:fit-summary-map {fig=f3-09-summary-map width=1}
The label of C05 in three steps. (a) The standards give the line. (b) What is left over tests the line and gives its scatter. (c) The line takes the reading of C05 back to a fraction, with two pieces of doubt. Data: [@possolo2015, example E18].
:::

- *The residual.* It is what the line leaves over at a point, measured upwards in the unit of $y$ (@def:fit-residual). So the quantity that you know well belongs on the $x$ axis.
- *The best line.* It makes the sum of the squared residuals smallest (@def:fit-best-line). There is exactly one, it goes through the mean point, and you can find it with a pencil (@thm:fit-line).
- *The slope and its uncertainty.* The slope is a sum of votes, and the points far from the mean have the largest ones. Its uncertainty is the scatter divided by the width of the points. Less scatter, more points or a wider range make it smaller.
- *What is left.* A bow, a fan, a rogue or an order in time shows up in the residuals, and in no other number. Draw them before you believe the line.
- *Reading back.* The doubt of an unknown has two pieces, its own reading and the line. It is smallest at the mean of the standards. Beyond the last standard nothing tests the line.
- *The number $r^2$.* It compares the line with no line at all (@def:fit-r2). It says nothing about the shape, and it grows when you make the range longer.
- *Where to put the points.* At the two ends for a good slope, but then no point can show a bow. When some points are known better than others, each gets the weight $1/u_i^2$ (@eq:fit-weights).
- *Two lies of an instrument.* A wrong step sits in the slope, and a loss at each use sits in the constant. One reading cannot tell them apart, and a line can (@lab:fit-syringe).

And the label? C05 holds 49.52 µmol of sulfur dioxide in a mole of gas. The line and the reading give this an uncertainty of 0.02. The cylinder on its shelf adds 0.19, and this is the piece that the buyer has to know.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| $d_i = y_i - (A + Bx_i)$ | @eq:fit-residual | always; it is a definition |
| $B = \frac{S_{xy}}{S_{xx}},\ A = \bar{y} - B\bar{x}$ | @eq:fit-slope | the $x_i$ are not all equal; it gives a line for any points |
| $u = \sqrt{\frac{\sum d_i^2}{N-2}}$ | @eq:fit-scatter | the points come from a line and scatter alike |
| $u_B = \frac{u}{\sqrt{S_{xx}}}$ | @eq:fit-slope-error | the same, and no error knows of another |
| $u_A^2 = u^2\left(\frac{1}{N} + \frac{\bar{x}^2}{S_{xx}}\right)$ | @eq:fit-constant-error | the same |
| $B \pm t_{95}\,u_B$ | @eq:fit-interval | the same, and errors from a bell |
| $u(x_0) = \frac{u}{B}\sqrt{\frac{1}{M} + \frac{1}{N} + \frac{(x_0-\bar{x})^2}{S_{xx}}}$ | @eq:fit-read-back | the same, the unknown scatters like the standards, and $u_B$ is small beside $B$ |
| $r^2 = 1 - \frac{\sum d_i^2}{\sum (y_i-\bar{y})^2}$ | @eq:fit-r2 | always for a best line, if the $y_i$ are not all equal |
| $w_i = \frac{1}{u_i^2}$ | @eq:fit-weights | the $u_i$ are known before you look at the line |

In all of them the $x_i$ are known much better than the $y_i$. No formula of the table can find out if its own condition holds. The graph of the residuals can.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $A$, $B$ | constant and slope of the best line; unit of $y$, and unit of $y$ over unit of $x$ | @sec:what-best-means |
| $d_i$ | residual of point $i$, unit of $y$ | @sec:what-best-means |
| $\bar{x}$, $\bar{y}$ | means of the $x_i$ and the $y_i$ | @sec:the-line-by-completing-squares |
| $X_i$ | distance of $x_i$ from the mean, unit of $x$ | @sec:the-line-by-completing-squares |
| $S_{xx}$, $S_{xy}$ | sums $\sum X_i^2$ and $\sum X_i\,y_i$ | @sec:the-line-by-completing-squares |
| $c_i$ | vote of point $i$ in the slope | @sec:how-sure-is-the-slope |
| $u$ | scatter of one point about the line, unit of $y$ | @sec:how-sure-is-the-slope |
| $u_A$, $u_B$ | standard uncertainties of $A$ and $B$ | @sec:how-sure-is-the-slope |
| $t_{95}$ | factor of Student for 95 cases in 100, no unit | @sec:how-sure-is-the-slope |
| $x_0$, $y_0$ | an unknown and its signal | @sec:reading-back |
| $M$ | number of readings of the unknown | @sec:reading-back |
| $r^2$ | coefficient of determination, no unit | @sec:what-r-squared-says |
| $w_i$ | weight of point $i$ | @sec:where-to-put-the-points |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. Why do we square the residuals, and why do we measure them straight up? (@sec:what-best-means)
2. Which point does every best line go through, and how do you see it in the formula? (@sec:the-line-by-completing-squares)
3. Why do you divide by $N - 2$, and what can three points tell you? (@sec:how-sure-is-the-slope)
4. Which four shapes do you look for in the residuals, and what does each of them tell you? (@sec:look-at-what-is-left)
5. You may take ten more readings. When do you spend them on the unknown, and when on the standards? (@sec:reading-back)
6. How do you get a bad line with $r^2 = 0.99$, and an honest one with 0.67? (@sec:what-r-squared-says)
