---
title: A molecule that turns
---

We begin with carbon monoxide. Its two ends are different, and this saves us a complication for the next section.

## The levels, once more {#sec:stp-levels}

Q1 found the levels of a molecule that turns (@law:vib-rotor). The level $J$ has the energy $J(J+1)\,k\theta_\mathrm{r}$, and it holds $2J+1$ states. For CO they lie at 0, 5.5, 16.6 and 33.2 K, with 1, 3, 5 and 7 states (@fig:stp-co-levels).

::: figure fig:stp-co-levels {fig=p6-05-co-levels-with-numbers width=1}
The first six levels of a CO molecule that turns, in kelvin. Each short line is one state. The higher the level, the more states it has, and the farther away is the next one.
:::

The sum has one term for each level. The number of states stands in front of the Boltzmann factor:
$$ q_\mathrm{rot} = \sum_{J=0}^{\infty}(2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T}. $$ {#eq:stp-rot-sum}

## Seven terms on one page {#sec:stp-seven-terms}

**Count it first.** In a cold cloud at 10 K seven terms are enough.

::: example ex:stp-co-cold (Carbon monoxide at 10 K)
Here $\theta_\mathrm{r}/T = 0.2766$. The level $J = 1$ has the factor $\mathrm{e}^{-2\times0.2766} = 0.5751$ and three states, so its term is 1.7253. The level $J = 2$ has $5\times\mathrm{e}^{-6\times0.2766} = 0.9511$. And so on:
$$ q_\mathrm{rot} = 1 + \qty{1.7253}{} + \qty{0.9511}{} + \qty{0.2533}{} + \qty{0.0356}{} + \qty{0.0027}{} + \qty{0.0001}{} = \qty{3.9681}{}. $$
The share of a level is its term divided by the sum. $J = 1$ holds $1.7253/3.9681 = 43.5$ %, and $J = 0$ holds only 25.2 %.

*Look back.* A molecule of the cold cloud has about four states open to it. Is $J = 0$ the most common level? No. It has the most common *state*, but the level above it has three states.
:::

::: figure fig:stp-co-terms {fig=p6-05-co-term-by-term width=1}
The sum of CO at 10 K, line by line: the number of states, the energy, the factor, the term, and the share of the molecules. The bars at the right show the terms.
:::

## Every state loses, and a level wins {#sec:stp-two-tendencies}

This is worth a second look, because a wrong picture lies close by. Two things happen when you go up. Each single state gets emptier, always. But there are more of them on each level. @fig:stp-two-tendencies shows both in one picture for CO at 100 K.

::: figure fig:stp-two-tendencies {fig=p6-05-two-tendencies width=1}
Carbon monoxide at 100 K. Each thin bar is one state, and its height is the Boltzmann factor. The bars get lower from level to level, and the groups get wider. The number over a group is its share of the molecules.
:::

The bars fall from group to group, and still the group of $J = 4$ has the largest area. It holds 14.2 % of the molecules, and $J = 0$ holds 2.7 %. Q1 found the place of the top and its height with a derivative (@exr:vib-hill). In our letters it says:

::: law law:stp-common-j (The most common turn) {lean="none: the top of a curve, found in Q1 with a derivative; the levels are whole numbers, so it is a guide"}
In a warm gas of turning molecules the level with the most molecules lies near
$$ J_\mathrm{top} = \sqrt{\frac{T}{2\theta_\mathrm{r}}} - \frac12, $$ {#eq:stp-common-j}
and it holds about the share $\sqrt{2\theta_\mathrm{r}/(\mathrm{e}\,T)}$ of them.
:::

For CO at 100 K this is 3.75, and at 298 K it is 6.84. The top is flat. At 298 K the levels 6, 7 and 8 hold 8.14, 8.25 and 8.06 %. So never ask for *the* turn of a molecule. Ask how many levels share the crowd.

::: figure fig:stp-co-below {fig=p6-05-co-three-temperatures width=1}
The share of the CO molecules that turn with $J$ or less, at 10, 100 and 300 K. The dashed line marks one half of the molecules.
:::

@fig:stp-co-below asks the question in this way. At 10 K two levels hold more than half of all molecules. At 100 K it takes five levels, and at 300 K nine.

## From the sum to a short formula {#sec:stp-short}

At 298.15 K you need about forty terms. A program added them, and it found 108.125. But look at the terms: they rise and fall so gently that they fill an area. We met this in @sec:mon-sum-area. Here the area is even simpler.

::: derivation der:stp-rotation (The area under the terms) {lean="none: a sum replaced by an area; the numbers after it test the result"}
1. Draw each term of @eq:stp-rot-sum as a bar with the width 1, and replace the bars by the area under the curve:
$$ q_\mathrm{rot} \approx \int_0^\infty (2J+1)\,\mathrm{e}^{-J(J+1)\theta_\mathrm{r}/T}\,\mathrm{d}J. $$
2. Call $y = J(J+1) = J^2 + J$. Its slope is $2J+1$. So $(2J+1)\,\mathrm{d}J$ is just $\mathrm{d}y$. *The growing number of states and the growing distance of the levels cancel each other.*
3. What is left is a plain falling curve:
$$ q_\mathrm{rot} \approx \int_0^\infty \mathrm{e}^{-y\,\theta_\mathrm{r}/T}\,\mathrm{d}y = \frac{T}{\theta_\mathrm{r}}. $$ {#eq:stp-rot-short}
:::

There is a picture in step 2. Up to the level $J$ a molecule has $1 + 3 + 5 + \dots + (2J+1) = (J+1)^2$ states. Their energy grows with $J^2$, too. So the states of a turning molecule are spread evenly over the energy: one state for each $k\theta_\mathrm{r}$. And how many of them are open? As many as there are $\theta_\mathrm{r}$ in $T$.

::: example ex:stp-co (Carbon monoxide on a warm day)
The short formula gives
$$ \frac{T}{\theta_\mathrm{r}} = \frac{\qty{298.15}{K}}{\qty{2.766}{K}} = \qty{107.79}{}, $$
and the full sum is 108.125. The short formula is 0.3 % low. The shares of the first ten levels from the full sum are

| $J$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| ------ | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| share in % | 0.92 | 2.72 | 4.37 | 5.79 | 6.91 | 7.70 | 8.14 | 8.25 | 8.06 | 7.62 |

Table: The shares of the levels of CO at 298.15 K. The other 39.5 % turn faster.

*Look back.* A hundred states of turning are open to each molecule. That is the reason for all the lines in the spectrum of warm CO.
:::

The sum is larger than the area by about one third of a state, at each temperature that is not too low. At 100 K the two are 36.49 and 36.15. At 10 K they are 3.97 and 3.62, and there one third matters.

::: figure fig:stp-short-formula {fig=p6-05-sum-against-short-formula width=1}
The full sum and the short formula against $T/\theta_\mathrm{r}$. Left: from 0 to 3, where the short formula goes wrong. Right: the error of the short formula in percent, up to 100.
:::

::: pitfall pit:stp-cold-formula (Half a state)
The short formula has no idea of a lowest level. At $T = 0.2\,\theta_\mathrm{r}$ it says that 0.2 states are open. But a molecule is always in *some* state, so $q$ is never smaller than 1. Use the short formula when $T$ is at least ten times $\theta_\mathrm{r}$. Then it is at most 3.3 % too low. Below that add the terms. In the cold there are only a few.
:::

## What the turning costs {#sec:stp-turning-heat}

The energy is $kT^2$ times the slope of $\ln q$. With $q = T/\theta_\mathrm{r}$ the logarithm is $\ln T$ and a number, and the slope is $1/T$. So the energy of the turning is $kT$ for each molecule, and the heat capacity is $R$ for a mole. *This is the second stair.* It has the same height for each molecule of two atoms, because $\theta_\mathrm{r}$ falls out.

::: law law:stp-rotation (A line that turns) {lean="none: the area of the sum over the levels, tested in the text against the full sum"}
Take a molecule whose atoms lie on a line and whose two ends are different. Its turning has the temperature $\theta_\mathrm{r}$. For $T$ much larger than $\theta_\mathrm{r}$
$$ q_\mathrm{rot} = \frac{T}{\theta_\mathrm{r}}, \qquad U_\mathrm{rot} = NkT, \qquad C_\mathrm{rot} = R. $$ {#eq:stp-rotation}
:::

And how does the turning wake up? For this we need the full sum again. @fig:stp-turning-heat has a surprise.

::: figure fig:stp-turning-heat {fig=p6-05-heat-of-turning width=1}
The heat capacity of a turning line, from the full sum. It wakes up between 0.2 and 0.6 $\theta_\mathrm{r}$. Then it goes *over* one $R$ and comes back from above.
:::

At $T = 0.2\,\theta_\mathrm{r}$ the turning takes 0.014 $R$, at $0.5\,\theta_\mathrm{r}$ it takes 0.79 $R$, and at $0.81\,\theta_\mathrm{r}$ it has 1.10 $R$. Why more than its full share? The first level has three states, and all three open at nearly the same temperature. This makes a small hump, as in @eq:prt-hump. The next level is far away, and in this gap the hump falls again. From $2\theta_\mathrm{r}$ on you see nearly nothing of it.

Where would you look for this hump? For nitrogen it lies at 2.3 K, and there is no gas left. You need light atoms, and for HD it lies at 52 K. Hydrogen should have it at 69 K. But the heat of hydrogen goes up slowly there and has no hump. The reason is so strange that it fills Chapter 6.

::: figure fig:stp-heat-the-rotor {fig=p6-05-heat-the-rotor width=1 interactive=heat-the-rotor}
The terms of the sum at $T = 5\,\theta_\mathrm{r}$, and the short formula. In the moving figure you choose the temperature. Watch how the bars move out, and when the short formula becomes good.
:::

::: check chk:stp-hi
@fig:stp-check-j shows the shares of four molecules at 300 K: HI, CO, $\ce{Cl2}$ and HD. All four are drawn as if their ends were different. Which one is HI? Use $\theta_\mathrm{r}$ = 9.25 K, and find the top before you look.
:::

::: figure fig:stp-check-j {fig=p6-05-check-most-common-j width=1}
The shares of the levels of four molecules at 300 K, without their names.
:::
