---
title: A row of tanks as a ruler
---

A shoe shop measures your foot, and out comes one number: 41. No foot is a number, and two feet of size 41 can differ in many ways. But the number helps the shop, and the shoe fits most of the time. Engineers do the same with the curve of a vessel. Their number is $N$, and it counts tanks.

## From the spread to the number {#sec:mdl-from-spread-to-n}

Think of $N$ equal tanks in a row, all with the same volume, and together with the mean $\bar t$. With one tank the curve falls from the start. With more tanks the hill gets narrower and moves towards the mean (@fig:mdl-spread-to-tanks). So each width belongs to one value of $N$.

::: figure fig:mdl-spread-to-tanks {fig=t6-08-spread-to-tanks width=1}
One, two, four and ten tanks, all with the same mean. The more tanks, the narrower the crowd.
:::

::: derivation der:mdl-tanks-from-spread (The number of tanks from the spread) {lean="none: a sum of squares of spreads, the text says each step"}
1. One of the $N$ tanks has the mean $\bar t/N$. For a stirred tank the standard deviation is equal to the mean (@der:rtd-tank-curve), so $\sigma_1^2 = \bar t^{\,2}/N^2$.
2. The stirrer of the second tank does not know how long a molecule was in the first. The times in the tanks do not depend on each other. For such times the *squares* of the spreads add up, as for errors that have nothing to do with each other.
3. All $N$ tanks together have $\sigma^2 = N\cdot\bar t^{\,2}/N^2 = \bar t^{\,2}/N$. So
$$ N = \frac{\bar t^{\,2}}{\sigma^2} . $$ {#eq:mdl-n}
:::

Now turn it round. *Measure* $\bar t$ and $\sigma$, and compute $N$. The result says: as far as the width goes, your vessel is like $N$ tanks in a row. For the row the conversion of a first-order reaction is known. Each tank leaves the share $1/(1+k\bar t/N)$ of the A that comes to it. So
$$ X = 1-\left(1+\frac{k\bar t}{N}\right)^{-N} . $$ {#eq:mdl-row}

::: example ex:mdl-three-tanks-and-a-bit (The invented pulse as a row of tanks)
*What we know.* $\bar t = \qty{3.35}{min}$ and $\sigma^2 = \qty{3.38}{min^2}$ from @ex:rtd-a-table-by-hand. Again $k = \qty{0.6}{min^{-1}}$.

*The number.* $N = 3.35^2/3.38 = 3.3$.

*The conversion.* $k\bar t/N = 2.01/3.3 = 0.609$, and $X = 1-1.609^{-3.3} = 0.792$.

*Look back.* The sum over the ten bags gave 0.788. Two numbers, the mean and the spread, have replaced a whole curve, and the result has moved by 0.004. This is why $N$ is so popular.
:::

::: figure fig:mdl-fit-the-row {fig=t6-08-fit-the-row width=1 interactive=mdl-fit-the-row}
The ten points of the invented pulse, and the row of 3.3 tanks that has the same mean and the same spread. It meets the points well, but not each of them.
:::

## Three point three tanks {#sec:mdl-not-whole}

What are 3.3 tanks? Nobody can build them. In this model $N$ is a measure of width, as the size of a shoe is a measure of length, and it need not be whole. In @eq:mdl-row you can put 3.3 as well as 3.

::: figure fig:mdl-half-a-tank {fig=t6-08-half-a-tank width=1}
A row of 1.6 tanks lies between one tank and two. It starts at zero and climbs steeply.
:::

The curve of the row can be drawn for such numbers too. For whole $N$ its formula is
$$ E(t) = \frac{N}{\bar t}\cdot\frac{(Nt/\bar t\,)^{N-1}}{(N-1)!}\;\mathrm{e}^{-Nt/\bar t} . $$ {#eq:mdl-row-e}
In between, a smooth function takes the place of the factorial, the gamma function, $\Gamma(N)$ for $(N-1)!$. Table programs have it. @fig:mdl-half-a-tank was drawn with it.

What if $N$ comes out below one? One perfect tank is the broadest crowd that good stirring gives. A vessel with $N = 0.8$ is broader than that. No row of tanks can do it. So the model tells you in its own way that it does not fit: look for a short cut, or for a corner that gives its water back late (@sec:rtd-short-cut).

## A row that was built {#sec:mdl-row-that-was-built}

In Sheffield the same three people who recorded the four pulses of Chapter 7 also put three of their vessels in a row [@bangert2026; @bangertdata2026]. The salt went into the first one. Behind each vessel stood a probe. So for once somebody can look and say how many tanks it *should* be: one, two and three.

::: figure fig:mdl-sheffield-row {fig=t6-08-sheffield-row width=1}
Three probes, one pulse. Behind each vessel the hill comes later and is wider and lower. The squares of the widths grow from vessel to vessel.
:::

::: example ex:mdl-three-in-a-row (How many tanks are three tanks?)
*What we know.* Three vessels, each with 973 mL, and a flow of 0.175 L/min by the meter. The space time is 334 seconds for each.

*What the probes say.* We computed the mean and the spread from all 372 readings of each probe. We did it twice. The first time we used the line of the authors, which calls 0.767 mS/cm clear water. The second time we took the first reading of each probe in clear water as its zero.

| Behind vessel | $\bar t$, $N$ with the line of the authors | $\bar t$, $N$ with the own zero |
| :-- | :-- | :-- |
| 1 | 225 s, 3.7 | 264 s, 1.8 |
| 2 | 515 s, 4.7 | 563 s, 3.5 |
| 3 | 835 s, 8.2 | 885 s, 6.4 |

*What is odd here?* One vessel cannot be more than one well-stirred tank and give 3.7. Yet nothing was moved between the two columns but the zero. The first zero lies too high, and it cuts off the thin tail. We know this trap from @sec:rtd-tail: a crowd without its tail looks narrow, and a narrow crowd looks like many tanks.

*With the own zero* each vessel adds about the same to the square of the spread: 38 000, 52 000 and 33 000 s². So the rule of @der:mdl-tanks-from-spread holds roughly. The vessels count for about 1.8, 3.5 and 6.4 tanks, twice as many as there are.

*Look back.* We expected 1, 2 and 3. Is each of these vessels better than an ideal tank? In all three records between 29 and 54 percent of the salt is missing. What is missing cannot be in the width. So we do not say that they are. We say that $N$ from an incomplete record is too large, and that nobody can tell by how much.
:::

The lesson goes further than Sheffield. $N$ hangs on the tail, for in $\sigma^2$ each time is squared. The other zero moved the first mean by a sixth, and it cut the first $N$ in half. When a report says "3.7 tanks", ask what it took as zero.

::: figure fig:mdl-check-n-below-one {fig=t6-08-check-n-below-one width=1}
For the second question below. The curve of a vessel, and beside it one ideal tank with the same mean.
:::

::: check chk:a-row-of-tanks
1. A curve has $\bar t = \qty{20}{min}$ and $\sigma = \qty{10}{min}$. Which row of tanks looks like it? How much reacts with $k\bar t = 2$?
2. The vessel in @fig:mdl-check-n-below-one gives $N = 0.7$. What do you tell the person who wants to buy a stronger stirrer because "we have less than one tank"?
3. You have two equal tanks and want the curve of ten. Can you get it with pipes and pumps?
:::
