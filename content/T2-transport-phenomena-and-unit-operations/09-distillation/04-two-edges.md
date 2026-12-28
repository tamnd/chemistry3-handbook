---
title: Two edges
---

You chose $R = 1.65$, or rather we did. Could you take 0.5 and save heat? Could you take 50 and save steel? There are two edges, and no money in the world gets you past them. Both can be found in five minutes, before you draw a single step.

## First edge: all comes back {#sec:dst-all-back}

Let the whole top product go back, and let the whole bottom product boil up again. Nothing comes in and nothing goes out. The tower runs in a circle.

This is useless for a customer. But it tells you something. With $R$ without limit both operating lines lie on the diagonal. The lines are as far from the curve as they can be, so the steps are as large as they can be (@fig:dst-all-comes-back). *No column with these stages can do it with fewer.*

::: figure fig:dst-all-comes-back {fig=t2-09-all-comes-back width=1}
Everything goes back, and both lines lie on the diagonal. From 95 percent down to 5 there are 6.4 steps, seven corners on paper. Computed for $\alpha = 2.5$.
:::

You know this staircase. It is the chain of boilings of Chapter 8 (@sec:eqs-chain-of-boilings). There each stage multiplied the ratio of A to B by $\alpha$. So you can count without drawing.

::: theorem thm:dst-fenske (The fewest stages) {lean="none: a product of factors in a model of a column"}
In a column in which everything goes back and in which $\alpha$ is the same on all floors, the number of stages from $x_\mathrm{B}$ to $x_\mathrm{D}$ is
$$ N_\mathrm{min} = \frac{1}{\ln\alpha}\,\ln\!\left(\frac{x_\mathrm{D}}{1 - x_\mathrm{D}}\cdot\frac{1 - x_\mathrm{B}}{x_\mathrm{B}}\right) . $$ {#eq:dst-fenske}
The boiler is one of them. This is the *formula of Fenske*.
:::

::: derivation der:dst-fenske (Multiply all the way up) {for=thm:dst-fenske lean="none: a product of factors in a model of a column"}
1. Call $r = x/(1 - x)$ the ratio of A to B. On a stage the ratio in the vapour is $\alpha$ times the ratio in the liquid.
2. Everything goes back. So through each cut between two floors as much of A falls as climbs, and the same holds for B. The vapour that climbs has the same ratio as the liquid that falls past it.
3. Begin in the boiler with $r_\mathrm{B}$. Its vapour has $\alpha\,r_\mathrm{B}$. The liquid that comes down to it has this ratio, too. This liquid left the next floor, and the vapour of that floor has $\alpha^2 r_\mathrm{B}$.
4. After $N$ stages, the boiler among them, the vapour has $\alpha^N r_\mathrm{B}$. It becomes the liquid at the top: $r_\mathrm{D} = \alpha^N r_\mathrm{B}$.
5. Take logarithms: $N\ln\alpha = \ln(r_\mathrm{D}/r_\mathrm{B})$.
:::

Merrell Fenske published it in 1932, in a paper on gasoline [@fenske1932]. The formula does not know the feed. It knows only the two ends.

::: figure fig:dst-each-stage-times-alpha {fig=t2-09-each-stage-times-alpha width=1}
The same column on an axis of ratios. Each mark upward is a factor of ten. Now all steps have the same length, and 6.4 of them fit between the two products.
:::

@fig:dst-each-stage-times-alpha shows why a logarithm comes in. On an axis of shares the steps are small, large, small. On an axis of ratios they are all alike. Counting stages is measuring a length with a step of $\ln\alpha$.

## Second edge: the lines touch {#sec:dst-least-reflux}

Now go the other way. Send back less and less. The upper line turns down around $x_\mathrm{D}$ and gets flatter. The meeting point climbs along the feed line, toward the curve. At last it lies *on* the curve (@fig:dst-lines-touch).

::: figure fig:dst-lines-touch {fig=t2-09-lines-touch width=1}
At $R = 1.10$ the lines meet on the curve. The steps crowd into the corner and never pass it. Computed for our column.
:::

What do the steps do there? Each one gets smaller than the one before, by nearly the same factor each time. At $R = 1.10$ they come as near to 0.500 as you like, and never beyond. This place is called the *pinch*. On its two sides the floors hold liquids that are nearly alike, and they do nearly nothing.

::: theorem thm:dst-minimum-reflux (The least reflux) {lean="none: geometry of a model of a column"}
Let $\alpha$ be the same everywhere, and let the feed line meet the curve at $(x_\mathrm{p}, y_\mathrm{p})$. Then a column needs a reflux ratio above
$$ R_\mathrm{min} = \frac{x_\mathrm{D} - y_\mathrm{p}}{y_\mathrm{p} - x_\mathrm{p}} . $$ {#eq:dst-rmin}
At this **minimum reflux** the number of stages has no limit. For a feed of boiling liquid it is
$$ R_\mathrm{min} = \frac{1}{\alpha - 1}\left[\frac{x_\mathrm{D}}{x_\mathrm{F}} - \alpha\,\frac{1 - x_\mathrm{D}}{1 - x_\mathrm{F}}\right] . $$ {#eq:dst-rmin-liquid}
:::

::: derivation der:dst-minimum-reflux (A line that just touches) {for=thm:dst-minimum-reflux lean="none: geometry of a model of a column"}
1. To step from the curve to a line and back, the line must lie under the curve. For constant $\alpha$ the curve has no dent. So it is enough to look at the place where the two lines meet.
2. This place lies on the feed line (@thm:dst-feed-line). It must stay below the point $(x_\mathrm{p}, y_\mathrm{p})$ where the feed line meets the curve.
3. In the limit the upper line goes through $(x_\mathrm{D}, x_\mathrm{D})$ and $(x_\mathrm{p}, y_\mathrm{p})$. Its slope is $(x_\mathrm{D} - y_\mathrm{p})/(x_\mathrm{D} - x_\mathrm{p})$, and this must be $R/(R + 1)$.
4. If $R/(R + 1) = a/b$, then $R = a/(b - a)$. Here $b - a = y_\mathrm{p} - x_\mathrm{p}$. That is the first formula.
5. For boiling liquid $x_\mathrm{p} = x_\mathrm{F}$. With $s = 1 + (\alpha - 1)\,x_\mathrm{F}$ the curve gives $y_\mathrm{p} = \alpha x_\mathrm{F}/s$ and $y_\mathrm{p} - x_\mathrm{p} = (\alpha - 1)\,x_\mathrm{F}(1 - x_\mathrm{F})/s$.
6. So $R_\mathrm{min} = \dfrac{x_\mathrm{D}\,s - \alpha x_\mathrm{F}}{(\alpha - 1)\,x_\mathrm{F}(1 - x_\mathrm{F})}$. Write $s = (1 - x_\mathrm{F}) + \alpha x_\mathrm{F}$. Then the top is $x_\mathrm{D}(1 - x_\mathrm{F}) - \alpha x_\mathrm{F}(1 - x_\mathrm{D})$. Divide by $x_\mathrm{F}(1 - x_\mathrm{F})$, and you have the second formula.
:::

A formula of this kind for many substances at once carries the name of A. J. V. Underwood [@underwood1949]. For two substances and a constant $\alpha$ the ruler is enough.

*Is it true for every curve?* No. If a curve has a dent, the upper line can touch it at the dent, far from the feed. Then the pinch sits there, and @eq:dst-rmin gives a reflux that is too small. With a measured curve you must lay the ruler against the drawing.

::: example ex:dst-edges (Both edges of our column)
$\alpha = 2.5$, $x_\mathrm{D} = 0.95$, $x_\mathrm{B} = 0.05$, and the feed is boiling liquid with $x_\mathrm{F} = 0.50$.

*Fewest stages.* The ratio at the top is $0.95/0.05 = 19$. At the bottom it is $1/19$. So $19\times19 = 361$, and
$$ N_\mathrm{min} = \frac{\ln 361}{\ln \qty{2.5}{}} = \frac{\qty{5.889}{}}{\qty{0.916}{}} = \qty{6.43}{} . $$

*Least reflux.* $R_\mathrm{min} = \dfrac{1}{1.5}\left[\dfrac{0.95}{0.50} - 2.5\cdot\dfrac{0.05}{0.50}\right] = \dfrac{1.90 - 0.25}{1.5} = 1.10$.

*Look back.* With the drawing: the curve has $y = 0.714$ over $x = 0.50$. Then $(0.95 - 0.714)/(0.714 - 0.50) = 0.236/0.214 = 1.10$. So our $R = 1.65$ is one and a half times the least one, and 11.7 stages are a little less than twice the fewest.
:::

## Between the edges {#sec:dst-between}

::: example ex:dst-more-reflux (More reflux, fewer stages)
A computer steps our column down for nine reflux ratios. The last column is the number of stages times $R + 1$. It says roughly how much steel you need: the height goes with the stages, and the area goes with the vapour.

| $R$ | stages | feed on stage | $N\,(R + 1)$ |
| ---: | ---: | ---: | ---: |
| 1.10 | no limit | | no limit |
| 1.15 | 20.2 | 11 | 43.5 |
| 1.32 | 14.7 | 7 | 34.1 |
| 1.50 | 12.7 | 6 | 31.8 |
| 1.65 | 11.7 | 6 | 30.9 |
| 2 | 10.4 | 5 | 31.2 |
| 3 | 8.8 | 5 | 35.3 |
| 5 | 7.8 | 4 | 46.7 |
| 10 | 7.1 | 4 | 77.8 |
| all back | 6.4 | | no limit |

*Look back.* From 1.15 to 1.65 you save eight stages. From 5 to 10 you save not even one, and you boil nearly twice as much.
:::

::: figure fig:dst-steps-against-reflux {fig=t2-09-steps-against-reflux width=1}
The number of stages against the reflux ratio, with the points of @ex:dst-more-reflux. The left edge is a wall. The lower edge is a floor that the curve comes near and never reaches.
:::

The curve in @fig:dst-steps-against-reflux has a knee. Left of it the tower gets high for a little less heat. Right of it the heat goes up for hardly any floors. Designers sit in the knee.

## The third nine {#sec:dst-nines}

Now the question from the beginning. The customer wants 99.9 percent and no longer 95, and the other end as clean as this one.

::: example ex:dst-purer (What each nine costs)
The feed is half and half and boils, and $\alpha = 2.5$. In each row $R$ is one and a half times the least reflux.

| top and bottom, percent | fewest stages | $R_\mathrm{min}$ | $R$ | stages |
| --- | ---: | ---: | ---: | ---: |
| 90 and 10 | 4.8 | 0.87 | 1.30 | 9.1 |
| 95 and 5 | 6.4 | 1.10 | 1.65 | 11.7 |
| 99 and 1 | 10.0 | 1.29 | 1.93 | 17.6 |
| 99.9 and 0.1 | 15.1 | 1.33 | 1.99 | 25.8 |
| 99.99 and 0.01 | 20.1 | 1.33 | 2.00 | 34.0 |

*Look back.* From 95 to 99.9 percent the number of stages goes from 11.7 to 25.8. So the tower must be *about twice as high*. The heat goes with $R + 1$, from 2.65 to 2.99, and that is only 13 percent more.
:::

::: figure fig:dst-purity-and-steps {fig=t2-09-purity-and-steps width=1}
Stages for products with one, two, three and four nines at both ends. Each nine costs about eight stages at one and a half times the least reflux, and five stages at the edge.
:::

Each new nine divides the dirt by ten at both ends. So the ratio of ratios grows by a factor of 100, and the fewest stages grow by $\ln 100/\ln 2.5 = 5.0$. Each nine has the same price, however many you have. A new nine is no harder than the last one. But 100 percent has infinitely many nines, and *no tower reaches it*.

This is the surprise of the logarithm. If you said "fifty times as high", you thought of the dirt: from 5 percent to 0.1 percent is a factor of 50. If you said "5 percent higher", you thought of the purity. The tower counts the *digits*.

## Two that are nearly alike {#sec:dst-close}

What if the two substances hardly differ? Then $\ln\alpha$ is small, and it stands in the denominator.

::: example ex:dst-close-pair (Five pairs)
The purities are 95 and 5 percent, and the feed is boiling liquid, half and half. In the last two columns $R$ is one and a half times the least one. The heat is that for one mole of feed, with 32 kJ/mol for the heat of boiling.

| $\alpha$ | fewest stages | $R_\mathrm{min}$ | stages | heat in kJ |
| ---: | ---: | ---: | ---: | ---: |
| 1.05 | 121 | 36 | 196 | 880 |
| 1.2 | 32 | 8.9 | 53 | 230 |
| 1.5 | 14.5 | 3.5 | 25 | 100 |
| 2.5 | 6.4 | 1.10 | 11.7 | 42 |
| 5 | 3.7 | 0.35 | 7.2 | 24 |

*Look back.* The first row costs twenty times the heat of the fourth. A tower with 200 stages is not impossible. But before you build one, look for another property in which the two differ more: their size, their charge, or how they form crystals.
:::

::: figure fig:dst-close-pairs {fig=t2-09-close-pairs width=1}
The fewest stages against $\alpha$ for products of 95 and 5 percent. At $\alpha = 1$ stands a wall: there the vapour is no richer than the liquid.
:::

## What the feed brings along {#sec:dst-feed-edge}

::: example ex:dst-feed-state (Three states of one feed)
Our column again. The feed is boiling liquid, or half vapour, or all vapour. What is the least reflux?

*Boiling liquid.* $x_\mathrm{p} = 0.500$ and $y_\mathrm{p} = 0.714$, so $R_\mathrm{min} = 1.10$.

*Half vapour.* The feed line is $y = 1 - x$. It meets the curve at $x_\mathrm{p} = 0.387$ and $y_\mathrm{p} = 0.613$. So $R_\mathrm{min} = (0.950 - 0.613)/(0.613 - 0.387) = 1.50$.

*All vapour.* The feed line is $y = 0.50$. It meets the curve at $x_\mathrm{p} = 0.286$. So $R_\mathrm{min} = 0.450/0.214 = 2.10$.

*Look back.* The more vapour the feed brings, the more must come back from the top. But the boiler needs less heat. At the least reflux it must make 1.05, 0.75 and 0.55 mol of vapour for each mole of feed. The rest of the heat came in with the feed, and somebody has paid for that, too.
:::

::: check chk:two-edges
1. A pair has $\alpha = 3$. How many stages are the least for 90 and 10 percent?
2. A column runs with 15 stages and $R = 2$, and the product is not pure enough. Name two things that you can change, and what each of them costs.
3. A seller says: "Our tower has so many trays that it needs only half of the least reflux." What do you answer?
4. The product shall go from 99.9 to 99.99 percent at the top, and the bottom stays as it is. How many more stages are needed at the first edge, with $\alpha = 2.5$?
:::
