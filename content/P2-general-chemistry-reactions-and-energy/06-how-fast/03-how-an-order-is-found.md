---
title: How an order is found
---

Take out the paper with your two predictions. What does twice the vitamin C do to the wait, and what does twice the iodine do?

The way to find out is old and plain: change one thing and keep the rest. The authors of 2019 mixed nine different glasses and timed each of them twice [@kerr2019, Table 1]. In five glasses only the vitamin C changes, and in five only the iodine solution. One glass belongs to both rows of @fig:fas-one-change-grid.

::: figure fig:fas-one-change-grid {fig=p2-06-one-change-grid width=1}
The mixtures of [@kerr2019] with their mean times. Each row changes one amount. The middle glass is the same in both rows. The violet bar counts all the iodine atoms of the iodine solution, because vitamin C turns its iodine into iodide at once.
:::

## Twice the vitamin C {#sec:fas-vitamin-c}

Here is the first row, with $m_0 = \qty{6.87}{mmol/L}$ of iodide in each glass. The last column is the rate of the slow step from the last section, $r = c_0/t_\mathrm{s}$.

| Vitamin C $c_0$, mmol/L | Two times, s | Mean, s | $r$, $10^{-5}$ mol/(L s) |
| --- | --- | --- | --- |
| 1.632 | 48.1 and 43.6 | 45.8 | 3.56 |
| 2.175 | 68.7 and 74.3 | 71.5 | 3.04 |
| 3.263 | 116.9 and 122.3 | 119.6 | 2.73 |
| 4.351 | 153.0 and 168.1 | 160.6 | 2.71 |
| 6.526 | 243.7 and 210.9 | 227.3 | 2.87 |

From 3.263 to 6.526 mmol/L the vitamin C doubles. The wait goes from 120 s to 227 s. That is nearly twice as long. In @fig:fas-time-against-vitamin-c the five points lie near a straight line, as @eq:fas-switching-time says. The line meets the axis of $c_0$ at $0.2 \pm 0.2$ mmol/L. This would be $b_0$, so these times show no iodine molecules at the start that we could count. That is a surprise, and the notes at the end of the chapter come back to it.

::: figure fig:fas-time-against-vitamin-c {fig=p2-06-time-against-vitamin-c width=0.8}
Twice the vitamin C, about twice the wait. Two runs of each mixture of [@kerr2019, Table 1], with the best line through all ten times. The dashed part goes on to zero: the line misses the origin by less than its error.
:::

Look at the last column of the table. The vitamin C grows four times, and the rate of the slow step stays near \qty{3e-5}{mol/(L s)}. More vitamin C makes the wait longer, but it does not make the slow step slower. This is the test that the first answer of the vote fails and the third one passes.

## Twice the iodide {#sec:fas-iodide}

Now the second row. The vitamin C is nearly the same in each glass, from 3.15 to 3.32 mmol/L.

| Iodide $m_0$, mmol/L | Mean time, s | $r$, $10^{-5}$ mol/(L s) |
| --- | --- | --- |
| 3.496 | 461.4 | 0.720 |
| 5.199 | 265.9 | 1.238 |
| 6.872 | 119.6 | 2.728 |
| 10.133 | 49.7 | 6.453 |
| 13.286 | 21.1 | 14.96 |

From 3.496 to 6.872 mmol/L the iodide doubles, or nearly so. The wait falls from 461 s to 120 s, to about a quarter. Did you write "half as long"? Most of us would. Twice the iodide makes this reaction almost four times faster. @fig:fas-time-against-iodine shows how steeply the time falls.

::: figure fig:fas-time-against-iodine {fig=p2-06-time-against-iodine width=0.8}
More iodide, a much shorter wait. Two runs of each mixture of [@kerr2019, Table 1]; the number is their mean. Is it $1/m_0$, $1/m_0^2$ or something else? The eye cannot tell.
:::

Four times is two times two. So the rate may go like the square of the iodide. Chemists write such a guess as a law with exponents.

::: law law:fas-rate-law (The rate law) {evidence=lab:fas-clock lean="none: an empirical law"}
At a constant temperature, and over a range of concentrations, the rate of many reactions of A and B is
$$ r = k\,[\mathrm{A}]^a\,[\mathrm{B}]^b. $$ {#eq:fas-rate-law}
Such an equation is a **rate law**. The number $k$ is the **rate constant**. It does not depend on the concentrations. It depends on the temperature.
:::

::: definition def:fas-order (Order)
In @eq:fas-rate-law the exponent $a$ is the order in A and $b$ is the order in B. The sum $a + b$ is the overall **order of reaction**.
:::

A reaction of order one in A goes twice as fast with twice the A. With order two it goes four times as fast. With order zero it does not notice A at all, as the slow step does not notice the vitamin C.

The unit of $k$ follows from the order, because $r$ must come out in mol/(L s). For the overall order one it is 1/s. For the overall order two it is L/(mol s).

::: pitfall pit:fas-order-from-the-equation (An order is not a coefficient)
You cannot read an order from the balanced equation. Nitrogen dioxide and fluorine react as $\ce{2NO2 + F2 -> 2NO2F}$. Two molecules of $\ce{NO2}$ stand in the equation, but the measured order in $\ce{NO2}$ is one [@perrine1953]. Only an experiment gives an order.
:::

## The order is a slope {#sec:fas-order-is-a-slope}

Two glasses give one number, and we have five. A logarithm lets us use all of them. Write the law of the slow step as $r = k_\mathrm{s}\,m_0^n$, with the order $n$ in iodide that we look for. Take the logarithm of both sides:
$$ \ln r = \ln k_\mathrm{s} + n \ln m_0. $$ {#eq:fas-log-law}

This is a straight line. On the horizontal axis stands $\ln m_0$, on the vertical axis $\ln r$, and the slope is the order. (A logarithm takes a pure number, so we first divide each value by its unit. Another unit moves the line and leaves its slope.)

@fig:fas-log-log-iodine shows the points of all nine glasses. Its vertical axis has $t_\mathrm{s}/c_0$, which is $1/r$. So the line falls, and its slope is $-n$. The points do not lie on one line, because each time has its error. Which line do you draw?

::: figure fig:fas-log-log-iodine {fig=p2-06-log-log-iodine width=0.8}
The same fall on logarithmic axes, with all nine mixtures of [@kerr2019]. Each time is divided by its vitamin C, so that all nine can stand on one line. Twice the iodide makes the wait 4.9 times shorter. Below: how far each point lies above or below the line. The bars are the standard errors of the two runs.
:::

The usual choice is the line of [least squares]{.idx}. For each point take the vertical distance to the line, square it, and add up. The best line has the smallest sum. The next box finds this line, and it also says how much its slope can be off.

::: derivation der:fas-slope-error (The slope of the best line, and its error) {lean="none: a method of statistics, outside the Lean part of this chapter"}
There are $N$ points $(x_i, y_i)$ with the means $\bar{x}$ and $\bar{y}$. Measure each $x$ from the mean: $X_i = x_i - \bar{x}$, so that $\sum X_i = 0$. A line with the slope $B$ is $y = A + B X$. The sum of the squares is
$$ \sum (y_i - A - B X_i)^2 = \sum (y_i - A)^2 - 2B \sum X_i y_i + B^2 \sum X_i^2, $$
because the term $2AB \sum X_i$ is zero. So $A$ and $B$ do not disturb each other. The first sum is smallest for $A = \bar{y}$. The rest is a parabola in $B$, and its lowest point is
$$ B = \frac{\sum X_i\,y_i}{S_{xx}}, \qquad S_{xx} = \sum X_i^2. $$ {#eq:fas-slope}

Now the error. Let the $x_i$ be exact, and let each $y_i$ have its own random error with the same standard deviation $u$. An error $e_i$ in $y_i$ moves $B$ by $X_i e_i/S_{xx}$. Errors that do not depend on each other add as squares, so the standard deviation of $B$ is
$$ u_B = \sqrt{\sum \frac{X_i^2\,u^2}{S_{xx}^2}} = \frac{u}{\sqrt{S_{xx}}}. $$ {#eq:fas-slope-error}

We do not know $u$, but the points show it by their distances $d_i$ from the line. Two numbers of the line were fitted to the points. So we divide by $N - 2$ and not by $N$: $u = \sqrt{\sum d_i^2/(N-2)}$.
:::

::: example ex:fas-order-iodine (The order in iodide)
Take $x = \ln m_0$ with $m_0$ in mmol/L, and $y = \ln r$ with $r$ in $10^{-5}$ mol/(L s).

| $x$ | 1.252 | 1.648 | 1.927 | 2.316 | 2.587 |
| --- | --- | --- | --- | --- | --- |
| $y$ | $-0.329$ | 0.214 | 1.004 | 1.865 | 2.706 |

The mean of $x$ is 1.946. The sums are $S_{xx} = 1.118$ and $\sum X_i\,y_i = 2.569$, so
$$ n = \frac{\qty{2.569}{}}{\qty{1.118}{}} = \qty{2.30}{}. $$
The distances from the line are 0.17, $-0.19$, $-0.05$, $-0.08$ and 0.14. With $N = 5$ they give $u = 0.18$, and $u_B = 0.18/\sqrt{1.118} = 0.17$.

The order in iodide is $2.30 \pm 0.17$. All nine glasses together give $2.30 \pm 0.14$.
:::

## How sure are we of "two"? {#sec:fas-how-sure}

The authors of 2019 write the slow step with order two. We found 2.3. Who is right?

@fig:fas-orders-overlaid puts the orders one, two and three beside the points. Order one is far away: 1.3 from our slope, and that is more than seven times the error. Order three is four times the error away. Order two is about two errors away. With so few points, chance can do that. So two is the whole number that fits, and the data do not prove it.

::: figure fig:fas-orders-overlaid {fig=p2-06-orders-overlaid width=0.8}
Five mixtures of [@kerr2019] with the vitamin C nearly the same. Both axes are logarithmic, so an order is a slope. Order 2 is the nearest whole order, but the points do not lie on its line: a line through them has the slope 2.3.
:::

There is a reason for doubt that no error bar shows. Take the first and the middle glass, and the order comes out as 2.0. Take the middle and the last glass, and it is 2.6. Perhaps something else changes with the iodine solution, or the last glass is so fast that the 5 s of stirring count. These times cannot tell us. New glasses can, and @lab:fas-clock is planned for this question.

## What hides in the constant {#sec:fas-peroxide-hides}

Where is the peroxide? The slow step uses it, and our law for $r$ does not have it. The reason is that every glass had the same amount, and far too much of it. @fig:fas-peroxide-hides shows a glass of the home lab: the wait uses 3 percent of the peroxide. What does not change cannot show its order.

::: figure fig:fas-peroxide-hides {fig=p2-06-peroxide-hides width=1}
The glass of the home lab with the most vitamin C, by calculation. Of its 6.8 mmol/L of vitamin C, the iodine of the tincture takes 1.6 at once, before the clock starts. The iodine that the peroxide makes takes the other 5.2. That is only 3 percent of the peroxide, so the peroxide seems to play no part.
:::

Suppose that the full law is $r = k\,[\ce{I-}]^n\,[\ce{H2O2}]^p$. When the peroxide keeps its value, $k\,[\ce{H2O2}]^p$ is one constant number. Call it $k_\mathrm{s}$, and only $r = k_\mathrm{s}\,[\ce{I-}]^n$ is left. Such a $k_\mathrm{s}$ is a [pseudo rate constant]{.idx}. It is handy: too much of one substance lets you study the other one. But it is a constant only for this amount of peroxide, and for this acid.

In 2025 one of the authors and two colleagues looked again, with less and with more peroxide [@alsaleh2025]. They take the slow step apart. An iodide ion first meets a peroxide molecule, and hypoiodous acid forms, $\ce{HOI}$. Then the $\ce{HOI}$ meets a second iodide ion and gives iodine. With a moderate amount of peroxide the first meeting is the slow one, and it needs one iodide ion and one peroxide molecule. So the law has the order one in both. Only with a great deal of peroxide, they say, does the order in iodide become two and the peroxide drop out of the law, because then the $\ce{HOI}$ often goes back. You will see in @sec:fas-back-to-the-glass how one mechanism can do both. An order belongs to a reaction *under certain conditions*.

Does this make peace between the two papers? Not yet. The law of 2025 with its order one also fits the glasses with much peroxide of the second paper, and @fig:fas-two-papers shows that those are mixtures like the ones of 2019. For the same glass the two laws with their constants give times a factor of three apart.

::: figure fig:fas-two-papers {fig=p2-06-two-papers width=1}
The recipes of [@kerr2019], of [@alsaleh2025] and of the home lab on one map. Each violet bar is a range that the paper of 2025 measured. The orders are those in iodide: the papers cover some of the same mixtures and fit them with different orders. The amount of iodide counts all the iodine atoms.
:::

This is not a mistake of the book. Two careful papers timed one kitchen clock and fitted two laws. Your glasses can take part. Halve the peroxide: with the law of 2019 as it stands, the wait stays the same, and with the law of 2025 it doubles.

## Say it before you mix it {#sec:fas-foretell}

A law is good for more than a look back. Put $r = k_\mathrm{s}\,m_0^2$, the law of 2019, into @eq:fas-switching-time:
$$ t_\mathrm{s} = \frac{c_0 - b_0}{k_\mathrm{s}\,m_0^2}. $$ {#eq:fas-clock-law}

::: example ex:fas-k-from-the-clock (A glass that nobody has mixed)
First the constant. The third mixture has $c_0 = \qty{3.263e-3}{mol/L}$, $m_0 = \qty{6.872e-3}{mol/L}$ and $t_\mathrm{s} = \qty{119.6}{s}$. With $b_0 = 0$,
$$ k_\mathrm{s} = \frac{c_0}{t_\mathrm{s}\,m_0^2} = \qty{0.578}{L/(mol s)}. $$
The authors use more of their glasses and get \qty{0.57}{L/(mol s)}.

Now a new glass, with \qty{4.0e-3}{mol/L} of vitamin C and \qty{6.0e-3}{mol/L} of iodide. The law says that it turns blue after
$$ \frac{\qty{4.0e-3}{mol/L}}{\qty{0.57}{L/(mol s)} \times (\qty{6.0e-3}{mol/L})^2} = \qty{195}{s}. $$
How far can this be off? The points scatter by 18 percent around their line, so expect a time between 160 and 230 s. The line with the slope 2.3 gives 191 s, nearly the same.
:::

The two laws agree here because the new glass lies between the measured ones. Go outside and they part. For \qty{1.0}{mmol/L} of iodide the order two gives about 2 hours and the slope 2.3 more than 3 hours. A fitted law speaks for the range of its points, and not for more.

Turn the dials of @fig:fas-clock-dials and watch the switch move.

::: figure fig:fas-clock-dials {fig=p2-06-clock-dials width=1 interactive=clock-dials}
The third mixture of 2019 [@kerr2019], computed. The model gives 121 s; the mean of the measured times is 120 s. Half the vitamin C halves the time, half the iodide makes it four times as long. In the moving figure a third dial changes the temperature, with an assumed strength.
:::

One thing must not change while you compare glasses: the temperature. The 2019 authors filled their glasses with warm tap water of 40 °C. They do not give the temperature of the runs. So their $k_\mathrm{s}$ belongs to a temperature that we do not know, and in your cooler kitchen the wait will be longer.

::: check chk:how-an-order-is-found
1. You take three times as much A, and the reaction goes nine times as fast. Which order in A is this? And which order is it when nothing changes?
2. Glasses with more iodide were also warmer. What is wrong with the slope that you get?
3. Which of the three lines of @fig:fas-orders-overlaid is less steep than the points, and what order would it stand for? Which one is steeper?
4. A rate law is $r = k\,[\mathrm{A}]\,[\mathrm{B}]^2$. What is the overall order, and what is the unit of $k$?
:::

The clock gives you one time for each glass, so you need many glasses for one order. The pressure gauge of 1921 gave a whole curve in one run. Can a single curve show the order?
