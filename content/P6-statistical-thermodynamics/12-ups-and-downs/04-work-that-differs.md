---
title: Work that differs
---

A chain at rest wobbles. What happens when we *do* something to a wobbling thing, and do it fast? Then each try begins at another moment of the wobble, and each try costs another amount of work. Take the smallest thing that can show it.

## Lift the upper seat {#sec:ups-lift}

A molecule has two states, 0 and 1 $kT$. It stands in a store until it is at rest. Then you lift the upper level from 1 to 2 $kT$, so fast that the molecule has no time to jump.

What does it cost? If the molecule sits below, nothing. You lifted an empty seat. If it sits above, you lift it too, and you pay 1 $kT$. So there are only two pieces of work, 0 and 1 $kT$.

::: figure fig:ups-lift {fig=p6-12-lift-two-states width=1}
The upper level is lifted from 1 to 2 $kT$ at one stroke. Of 1000 molecules 731 sit below and cost nothing. The other 269 are lifted with their seat, and each of them costs 1 $kT$.
:::

Now ask for the free energy. $A = -kT\ln q$, before and after:
$$ \Delta A = -kT\ln\frac{1 + \mathrm{e}^{-2}}{1 + \mathrm{e}^{-1}} = -kT\ln\frac{\qty{1.1353}{}}{\qty{1.3679}{}} = \qty{0.186}{}\,kT. $$
Here $\Delta A$ is the change between two samples *at rest*. The second law asks at least this much work.

::: example ex:ups-lift-two-states (Three numbers of one lift)
The mean work is
$$ \langle w\rangle = \qty{0.7311}{}\times0 + \qty{0.2689}{}\times1 = \qty{0.269}{}\,kT. $$
It is more than $\Delta A = 0.186\,kT$. The rest, 0.083 $kT$, is wasted. It goes into the store as heat when the molecules come to rest again.

Now take the mean of something odd. Give each try the factor $\mathrm{e}^{-w/(kT)}$, and take the mean of the factors.

| Molecule sits | Share | Work | Factor $\mathrm{e}^{-w/(kT)}$ | Share times factor |
| ------------- | ----: | ----: | ----: | ----: |
| below | 0.7311 | 0 | 1 | 0.7311 |
| above | 0.2689 | 1 $kT$ | 0.3679 | 0.0989 |
| together | 1 | | | 0.8300 |

And $-\ln0.8300 = 0.186$. This is $\Delta A$, with all its digits.

*Look back.* We did the lift in the worst way, at one stroke. Not one try cost $\Delta A$. Still the free energy of the slow way is in the results. One only has to take the right mean.
:::

::: example ex:ups-lucky-pulls (Most tries are too cheap)
In this lift 731 of 1000 molecules cost nothing. Nothing is less than $\Delta A = 0.186\,kT$. So 73 % of the tries lie *below* the least work of the second law. The other 27 % pay for all of them.
:::

::: figure fig:ups-bars {fig=p6-12-work-as-bars width=1}
Left: the two pieces of work of the lift at one stroke and their shares, with the mean work and with $\Delta A$. Right: the same shares times the factor of the work. The empty part of the bar is what the factor takes away.
:::

## Why the mean of the factors is right {#sec:ups-why-right}

Was it luck with the numbers 1 and 2? No. Take any levels and lift them in any way, at one stroke.

::: derivation der:ups-sudden (A lift at one stroke) {lean="none: one line of algebra; the sum of the old factors cancels"}
1. The molecule sits in the state $i$ with the share $\mathrm{e}^{-\varepsilon_i/(kT)}/q$. The state goes from $\varepsilon_i$ to $\varepsilon_i'$. The work is $w = \varepsilon_i' - \varepsilon_i$.
2. Multiply the share and the factor of the work. The old energy goes out:
$$ \frac{\mathrm{e}^{-\varepsilon_i/(kT)}}{q}\;\mathrm{e}^{-(\varepsilon_i' - \varepsilon_i)/(kT)} = \frac{\mathrm{e}^{-\varepsilon_i'/(kT)}}{q}. $$
3. Add over all states. Above the line stands now the *new* sum:
$$ \bigl\langle\mathrm{e}^{-w/(kT)}\bigr\rangle = \frac{q'}{q} = \mathrm{e}^{-\Delta A/(kT)}. $$
:::

The factor of the work turns the old shares into the new ones. That is the whole trick. Christopher Jarzynski showed in 1997 that it works for *each* speed: at one stroke, in steps with a rest between them, or in one long drag through water [@jarzynski1997]. We have proved the first case. @exr:ups-two-strokes does the second one.

::: law law:ups-jarzynski (The equality of Jarzynski) {lean="none: proved here for a lift at one stroke and for steps with rests; the general case is cited"}
A sample is at rest with a store of the temperature $T$. Then somebody changes it from A to B, always by the same plan, and measures the work $w$. For the mean over a great number of tries
$$ \bigl\langle\mathrm{e}^{-w/(kT)}\bigr\rangle = \mathrm{e}^{-\Delta A/(kT)}. $$ {#eq:ups-jarzynski}
$\Delta A$ belongs to A and B at rest. The sample need not be at rest at the end.
:::

This is the **Jarzynski equality**. Its one condition stands in the first sentence. Each try must begin with a sample *at rest*, with the shares of Boltzmann. Let the molecules start with equal numbers on both levels. The mean of the factors is then 0.684, and it gives 0.38 $kT$, which is wrong.

## What is left of the second law {#sec:ups-second-law}

Is the old law wrong, then? It is in the new one. A curve helps. For each number $u$ the factor $\mathrm{e}^{-u}$ lies above the straight line $1 - u$, or on it.

::: law law:ups-second-law-mean (The second law for the mean) {lean="none: the exponential lies above its tangent"}
In the same case
$$ \langle w\rangle \ge \Delta A. $$ {#eq:ups-second-law-mean}
:::

::: derivation der:ups-second-law (From the factor to the mean) {lean="none: the exponential lies above its tangent"}
1. Write $u = (w - \Delta A)/(kT)$. Then @eq:ups-jarzynski says $\langle\mathrm{e}^{-u}\rangle = 1$.
2. Each factor is at least $1 - u$. So their mean is too: $1 \ge 1 - \langle u\rangle$.
3. This is $\langle u\rangle \ge 0$, and so $\langle w\rangle \ge \Delta A$.
:::

So the second law speaks about the *mean*, and a single try may be cheaper. How much cheaper? The equality sets a price on luck. If a share $s$ of the tries costs less than $\Delta A$ by $z\,kT$ or more, each of them has a factor of at least $\mathrm{e}^{z}$ on the left side after dividing. Together they bring at least $s\,\mathrm{e}^{z}$, and the whole mean is only 1. So
$$ s \le \mathrm{e}^{-z}. $$ {#eq:ups-price-of-luck}
Three $kT$ of luck come at most once in 20 tries, ten $kT$ at most once in 22,000. A whole joule is $2\times10^{20}\,kT$. For a thing that you can see, the number of zeros has no name. There the second law holds for each single try.

::: figure fig:ups-slow-fast {fig=p6-12-slow-and-fast-lift width=1}
The mean work of the same lift, done in 1, 2, 4, 10 or 100 equal strokes with a rest after each one. The line is $\Delta A$.
:::

And how do you waste less? Lift slowly. In @fig:ups-slow-fast the lift is cut into strokes, and the molecules come to rest after each one. One stroke wastes 0.083 $kT$, two waste 0.039, ten waste 0.008. A lift without any waste takes forever.

## A bell of work {#sec:ups-bell}

Larger things have more than two pieces of work. Often the bars of the work make a bell. Then the mean of the factors can be done once for all.

::: law law:ups-bell (Waste of a bell) {lean="none: one integral with a bell curve"}
If the work has the shape of a bell with the mean $\langle w\rangle$ and the spread $\sigma$, then
$$ \Delta A = \langle w\rangle - \frac{\sigma^2}{2kT}. $$ {#eq:ups-bell}
:::

::: derivation der:ups-bell (The bell moves) {lean="none: completing a square"}
1. Measure all energies in $kT$. The bell is $\mathrm{e}^{-(w - \langle w\rangle)^2/(2\sigma^2)}$, and we multiply it by $\mathrm{e}^{-w}$.
2. Put both exponents together and complete the square:
$$ -\frac{(w - \langle w\rangle)^2}{2\sigma^2} - w = -\frac{(w - \langle w\rangle + \sigma^2)^2}{2\sigma^2} - \langle w\rangle + \frac{\sigma^2}{2}. $$
3. The first part is the *same bell*, moved down by $\sigma^2$, and its area is the same. The rest is the mean of the factors, $\mathrm{e}^{-\langle w\rangle + \sigma^2/2}$.
:::

::: example ex:ups-waste (Spread and waste)
A bell of work has a spread of 1, 2 or 3 $kT$. The waste $\sigma^2/(2kT)$ is
$$ \tfrac12\times1 = \qty{0.5}{}, \qquad \tfrac12\times4 = \qty{2}{}, \qquad \tfrac12\times9 = \qty{4.5}{} $$
in units of $kT$.

*Look back.* A machine whose work wobbles by 3 $kT$ *must* waste 4.5 $kT$ in the mean. Wobble and waste belong together, as wobble and heat capacity do.
:::

Step 2 has a warning in it. The bell with the factor lies $\sigma^2$ below the mean. The waste is only half of that. So the tries that decide about the mean of the factors lie as far *below* $\Delta A$ as the mean lies above it. For a spread of 3 $kT$ they lie 9 $kT$ below the mean, and that is three spreads. Such a try comes about once in 700.

::: figure fig:ups-rare {fig=p6-12-rare-pulls-count-most width=1}
The bell of the work with a spread of 3 $kT$, and the same bell times the factor. The second curve was made as high as the first one. Its top lies as far to the left of $\Delta A$ as the mean lies to the right.
:::

::: figure fig:ups-sliders {fig=p6-12-fast-or-slow-sliders width=1 interactive=fast-or-slow-sliders}
The bell of the work for a spread of 1, 2 and 3 $kT$, with $\Delta A$ in one place. In the moving figure you choose the spread and the number of tries, and see what the mean of the factors gives.
:::

::: figure fig:ups-check-pull {fig=p6-12-check-one-pull width=1}
A page of a notebook. The work of eight tries, in $kT$, and a line at $\Delta A$ = 20 $kT$. The numbers are invented.
:::

::: check chk:ups-one-pull
A friend shows you the page of @fig:ups-check-pull and says: "Try 5 took 18.6. That is less than 20, so either try 5 is wrong or the second law is." *(a)* What do you answer? *(b)* How often may a try lie 1.4 $kT$ or more below $\Delta A$, at the most? *(c)* The mean of the eight is 21.6. What would you say if it were 18.6?
:::
