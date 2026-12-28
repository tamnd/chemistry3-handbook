---
title: The Line and the Lie
---

We have a law with two numbers, and we have a measured curve. A computer draws the best line in a millisecond and says $R^2 = 0.97$. *Is the law right for this solid?*

## Butane on carbon {#sec:sts-butane}

Here is a real set of data. Somebody measured how much butane one gram of a solid takes up, at many pressures and at three temperatures. The files come with an open program for such curves [@pygaps2026]. They do not say who measured, and we read only from a trade name that the solid is an active carbon.

::: figure fig:sts-butane-points {fig=p8-05-butane-points width=1}
Butane on a carbon with many small holes, at 298, 323 and 348 K. Each point is one measurement. The warmer the carbon, the less it holds.
:::

Look at the curves before you compute. They begin steep and get flatter, as the law says. They go down with the temperature, as the stay time says. But they do not get flat. At 2 bar the curve for 298 K is still climbing.

The gas does not tell us $\theta$. It tells us an *amount*, the uptake $n$ in mmol for one gram. If $n_\mathrm{m}$ is the amount that fills all seats, then $n = n_\mathrm{m}\,\theta$.

## A curve becomes a line {#sec:sts-line}

People like lines, because the eye can judge them. Take the law, turn it over and multiply by $p$:

::: derivation der:sts-line (The line of Langmuir) {lean="none: the law turned over"}
$$ n = n_\mathrm{m}\,\frac{Kp}{1+Kp} \quad\Rightarrow\quad \frac{p}{n} = \frac{1}{n_\mathrm{m}K} + \frac{p}{n_\mathrm{m}}. $$ {#eq:sts-line}
So $p/n$ against $p$ is a straight line. Its slope is $1/n_\mathrm{m}$, and the slope divided by the cut is $K$.
:::

::: example ex:sts-butane (Two numbers from a line)
*Question.* What do the points of butane give for $n_\mathrm{m}$ and $K$?

*Plan.* Take all points above 0.05 bar, because the file itself has a remark about errors at low pressure. Put a line through $p/n$ against $p$.

*Work.* At 298 K the slope is 0.0585 g/mmol and the cut is 0.0216 bar g/mmol. So
$$ n_\mathrm{m} = \frac{1}{\qty{0.0585}{}} = \qty{17.1}{}\ \mathrm{mmol/g}, \qquad K = \frac{\qty{0.0585}{}}{\qty{0.0216}{}} = \qty{2.71}{}\ \text{per bar}. $$

| Temperature, K | $n_\mathrm{m}$, mmol/g | $K$, per bar | $R^2$ |
| ---: | ---: | ---: | ---: |
| 298 | 17.1 | 2.71 | 0.972 |
| 323 | 12.7 | 2.68 | 0.977 |
| 348 | 9.8 | 2.19 | 0.980 |

*Check.* The largest measured uptake at 298 K is 16.2 mmol/g. The fit says that this is 95 percent of all seats. But with its own $K$ the share at this pressure, 2.2 bar, is $5.97/6.97 = 86$ percent. The two do not agree.

*What it means.* The lines look good, and the story does not fit. Read on.
:::

::: figure fig:sts-butane-line {fig=p8-05-butane-as-a-line width=1}
The same points as $p/n$ against $p$. The lines go through the clouds, and each $R^2$ is 0.97 or more. Look at the ends of each line.
:::

## Three witnesses against the line {#sec:sts-three-witnesses}

*The first witness is the table.* A seat is a place on the solid. If the carbon has 17.1 mmol of seats in one gram at 298 K, it has them at 348 K too. It does not lose half of its seats when it gets 50 K warmer. But $n_\mathrm{m}$ falls from 17.1 to 9.8. So $n_\mathrm{m}$ is not the number of seats here.

*The second witness is what is left over.* Subtract the fit from each point and draw the rest (@fig:sts-left-over).

::: figure fig:sts-left-over {fig=p8-05-butane-left-over width=1}
Measured minus fit, for 298 K. The rest is up at the left, down in the middle and up at the right, like a smile. Errors of a balance do not smile.
:::

If the law were right, only the small errors of the measurement would be left. They would lie above and below zero with no order. Here they have an order. The solid holds *more* than the law at low pressure, *less* in the middle and more again at the end. At 0.055 bar the rest is 2 mmol/g, and the solid holds only 4 there. The law misses half of it.

*The third witness is the window.* Take only a part of the points and fit again:

| Points used, bar | $n_\mathrm{m}$ at 298 K, mmol/g |
| :--- | ---: |
| 0.05 to 0.5 | 10.3 |
| 0.05 to 2.2 | 17.1 |
| 0.5 to 2.2 | 20.9 |

A constant of nature does not care which points you take. This one doubles.

## Why did $R^2$ not warn us? {#sec:sts-r-squared}

$R^2$ asks one question only: how much of the up and down of the points does the line follow? If the points go up a lot, a line follows most of it, also when it is wrong in the detail. And in our plot there is a trap. The pressure stands on *both* axes. When $p$ goes from 0.05 to 2.2 bar, $p/n$ must go up, whatever $n$ does in detail. Every curve that gets flatter gives something like a line.

*A high $R^2$ tells you that something goes up with something. It does not tell you that your law is the reason.* So look at the rest each time. It takes a minute, and it is the cheapest test there is.

The law was no waste of time. It told us what to expect from a solid with equal seats. The carbon is different from this in a definite way: too much at low pressure, and no end at high pressure. That is the mark of the second assumption. *These seats are not alike.* We follow this trace in @sec:sts-strong-first.

At 298 K there is a second suspect for the end of the curve. From the boiling point and the heat of vaporization of butane (@sec:sts-same-amount) we compute a vapour pressure of about 2.4 bar at this temperature. So the last points lie just below the pressure at which butane becomes a liquid, and molecules may begin to sit on molecules. At 348 K the vapour pressure is more than 8 bar, far away from the points. Yet the rest smiles there too. So the first suspect stays, and at 298 K the second one may help him.

## Where the line does work {#sec:sts-methane}

Take another solid and another gas. MOF-5 is a crystal of metal oxide corners and organic rods, with wide holes. The same program has data for methane on it at about room temperature, up to 150 bar [@pygaps2026].

::: example ex:sts-methane (The straight beginning)
*Question.* Methane on MOF-5 takes 0.438 mmol/g at 1 bar and 4.39 mmol/g at 10 bar. How full is the solid?

*Plan.* Compare the ratio of the uptakes with the ratio of the pressures.

*Work.* The pressure grows by a factor of 10, and the uptake by $4.39/0.438 = 10.0$. So we are on the straight beginning, where $\theta \approx Kp$ and $n \approx n_\mathrm{m}K\,p$. The slope is $n_\mathrm{m}K = 0.44$ mmol/g for each bar.

*Check.* At 100 bar the straight line would give 44 mmol/g. The data give 20.0. There the bend is strong.

*What it means.* From the first ten bar you know the *product* $n_\mathrm{m}K$ and neither of the two. Nobody can say from a straight beginning how many seats there are. A curve must bend before it tells you where it ends.
:::

One doubt belongs to this set. Its pressures are round numbers, and its uptakes have twelve digits. No instrument gives such a table. We think that a program computed the points or read them from a curve, and the file does not say it. They are good for practice, and they are no proof of a law.

::: check chk:sts-line
1. A plot of $p/n$ against $p$ has the slope 0.25 g/mmol and the cut 0.50 bar g/mmol. What are $n_\mathrm{m}$ and $K$?
2. Two fits of the same data have $R^2 = 0.995$ and $R^2 = 0.98$. In the first one the rest looks like a smile, in the second one it jumps with no order. Which law do you trust more?
3. Why does the uptake at 1 bar and 2 bar of methane on MOF-5 say nothing about $n_\mathrm{m}$?
:::
