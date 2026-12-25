---
title: The same in grams
---

You count chains. A balance does not. A buyer pays for grams, and a thread is made of grams. So who owns the mass?

## Weigh each length {#sec:flr-weigh-each-length}

A chain with 40 units has 40 times the mass of a single one. So each share of the count must be multiplied by its length.

::: derivation der:flr-mass-share (The share of the mass in chains of x units) {lean="none: a product and a division"}
*Units.* Take 1000 chains. Of these, $1000\,N_x$ have $x$ units, and together they hold $1000\,x\,N_x$ units.

*All units.* The mean is $1/(1-p)$ units for each chain, so 1000 chains hold $1000/(1-p)$ units.

*Share.* Divide the first by the second. The 1000 goes away:
$$ w_x = (1-p)\,x\,N_x = x\,p^{\,x-1}(1-p)^2. $$ {#eq:flr-mass}
:::

We let all units have the same mass and forget the water at the two ends of each chain. For a chain of 50 units this is an error of less than half a percent.

| Units $x$ | Share of the chains | $x$ times the share | Share of the mass |
| --- | --- | --- | --- |
| 1 | 0.500 | 0.500 | 0.250 |
| 2 | 0.250 | 0.500 | 0.250 |
| 3 | 0.125 | 0.375 | 0.188 |
| 4 | 0.063 | 0.250 | 0.125 |
| 5 | 0.031 | 0.156 | 0.078 |
| 6 and more | 0.031 | 0.219 | 0.109 |
| all | 1 | 2 | 1 |

Table: From number to mass at $p = 0.5$. The third column adds up to the mean, 2 units.

::: definition def:flr-flory-distribution (Flory distribution) {lean="none: a definition"}
A sample has a **Flory distribution** when one number $p$ holds for chains of all lengths. Chains of $x$ units are then the share $N_x = p^{x-1}(1-p)$ of all chains. They hold the share $w_x = x\,p^{x-1}(1-p)^2$ of the mass.
:::

One number, $p$, fixes both curves. @fig:flr-number-above-mass shows them one above the other for $p = 0.98$.

::: figure fig:flr-number-above-mass {fig=m1-05-number-above-mass width=1}
One sample, 98 percent, counted in two ways. Above: share of the chains. Below: share of the mass. The dashed line is the number average, 50 units. Computed.
:::

The upper curve starts at its top and falls. The lower one starts near zero, rises to a top and falls slowly. Nothing has changed in the flask between the two pictures. Only the question has changed: *how many chains?* or *how many grams?*

## Where the top is {#sec:flr-where-the-top-is}

Which length owns the most mass? Compare a length with the next one. From @eq:flr-mass,
$$ \frac{w_{x+1}}{w_x} = p\,\frac{x+1}{x}. $$ {#eq:flr-neighbours}

The first factor makes the share smaller and is always the same. The second one makes it larger, and it fades as $x$ grows. As long as the product is larger than 1, the curve rises. It is 1 when $x = p/(1-p)$, and this is $X_\mathrm{n} - 1$.

::: law law:flr-top-of-the-mass (Top of the mass) {lean="none: follows from the ratio of two neighbours"}
In a Flory distribution the most mass is in chains near the number average $X_\mathrm{n}$. The two lengths $X_\mathrm{n} - 1$ and $X_\mathrm{n}$ hold equal shares, and these are the largest.
:::

::: example ex:flr-top (Three tops)
For 90, 98 and 99.5 percent the mean lengths are 10, 50 and 200 units. So the tops lie at 9 and 10 units, at 49 and 50, and at 199 and 200.

*How high?* At the top the shares are 3.87, 0.743 and 0.184 percent. The longer the chains, the flatter the hill, because the same mass is spread over more lengths.
:::

::: figure fig:flr-mass-share-three-conversions {fig=m1-05-mass-share-three-conversions width=1 interactive=flory-slider}
The share of the mass for 90, 98 and 99.5 percent. Each area is 1. Computed.
:::

These three hills are the picture to keep from this chapter. The conversion goes from 90 to 99.5 percent, a small step for the chemist of small molecules. The mass moves to chains that are twenty times longer.

## Who owns the sample? {#sec:flr-who-owns}

::: example ex:flr-longer-than-the-mean (Longer than the mean)
At $p = 0.98$ the mean is 50 units. Which share of the chains is longer than that?

*Chains.* By @eq:flr-longer the share is $0.98^{50} = 0.364$, about one third.

*Mass.* Add @eq:flr-mass from 51 units on. A program gives 0.728, nearly three quarters.

*Say it.* One third of the chains owns three quarters of the mass. The other two thirds share the last quarter.
:::

::: figure fig:flr-longer-than-the-mean {fig=m1-05-longer-than-the-mean width=1}
The part beyond the mean, in both pictures: 36 percent of the area above and 73 percent below. Computed.
:::

Here is another way to see it. Take one gram of this sample, and sort it by length, the shortest chains first. Cut the gram into ten equal parts. How many of the chains are in each part?

::: figure fig:flr-one-gram-by-length {fig=m1-05-one-gram-by-length width=1}
One gram, sorted by length and cut into ten parts of 0.1 g. Under each part stands its share of the chains. Computed for 98 percent.
:::

The first tenth of the gram holds 41 percent of all chains, and the longest of them has 26 units. The last tenth holds only 2 percent of the chains, each one with more than 193 units. A few long chains weigh as much as a crowd of short ones.

This has a use. If you want to know how many ends a sample has, or how hard its solution presses on a membrane, look at the *number* of chains. If you want to know how a melt flows, the long ones matter, and they stand in the mass. No single number of a sample can answer both questions.

::: figure fig:flr-check-where-is-the-mass {fig=m1-05-check-where-is-the-mass width=1}
Three samples, U, V and W. The share of the mass against the length.
:::

::: check chk:flr-the-same-in-grams
1. Read the number averages of the samples in @fig:flr-check-where-is-the-mass from the tops. What are the conversions?
2. At which length are the share of the chains and the share of the mass equal? Look at the first part of @eq:flr-mass.
3. A friend washes all chains with 10 units or fewer out of a sample at $p = 0.98$. She has lost 2 percent of the mass. How many percent of the chains?
4. "Half of the ends have reacted, so half of the monomer is left." Correct the sentence with the table of this section.
:::
