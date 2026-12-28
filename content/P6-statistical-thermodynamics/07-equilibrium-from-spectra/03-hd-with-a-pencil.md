---
title: HD with a pencil
---

Now the milestone. You compute $K$ of $\ce{H2 + D2 <=> 2 HD}$ at 298.15 K, from three masses and three spectra. The number has four parts, and each part is one motion or one step. Take them one by one.

## Flying: only the masses {#sec:keq-flying}

Two molecules on the left, two on the right: the room for each molecule drops out. In $\Lambda$ all is the same for the three gases but the mass, and $1/\Lambda^3$ grows as $m^{3/2}$ (@def:mon-wavelength).

::: law law:keq-mass-factor (The part of the masses) {lean="none: a ratio of three thermal wavelengths in which all but the masses cancels"}
When the number of molecules does not change, flying gives the factor $\prod_i m_i^{3\nu_i/2}$. For $\ce{H2 + D2 <=> 2 HD}$ this is
$$ \left(\frac{m_\mathrm{HD}^2}{m_\mathrm{H_2}\,m_\mathrm{D_2}}\right)^{3/2} = \left(\frac{\qty{3.0219}{}^2}{\qty{2.0157}{}\times\qty{4.0282}{}}\right)^{3/2} = \qty{1.193}{}. $$ {#eq:keq-mass-factor}
:::

This helps $\ce{HD}$ a little. With whole numbers for the masses you see why: $3\times3$ is more than $2\times4$. Two equal masses have a larger product than two unequal ones with the same sum.

## The floors: a bond is never at rest {#sec:keq-floors}

The three molecules have the same electrons and the same two charges. So they have the same well (@fig:keq-zero-points). But a light pair shakes faster than a heavy one, and it sits higher above the bottom.

::: figure fig:keq-zero-points {fig=p6-07-zero-points-of-three width=1}
One well for three molecules. The lowest level of each stands above the bottom of the well: 2170 cm⁻¹ for $\ce{H2}$, 1884 for $\ce{HD}$ and 1542 for $\ce{D2}$. From the constants of the spectra [@huberherzberg2026].
:::

$\ce{HD}$ lies between the other two. If it lay just in the middle, the floors would cancel. It lies a little higher than the middle:
$$ 2\times\qty{1883.66}{} - \qty{2170.27}{} - \qty{1542.30}{} = \qty{54.75}{cm^{-1}}, $$
and this is $\Delta E_0 = \qty{655}{J/mol}$ (@fig:keq-floor-of-hd). At 298.15 K the price costs the factor
$$ \mathrm{e}^{-655/(\qty{8.3145}{}\times\qty{298.15}{})} = \qty{0.768}{}. $$ {#eq:keq-floor-hd}

::: figure fig:keq-floor-of-hd {fig=p6-07-floor-of-hd width=1}
The step from floor to floor, drawn large. Two molecules of $\ce{HD}$ stand 54.8 cm⁻¹ higher than one $\ce{H2}$ and one $\ce{D2}$.
:::

655 J/mol is not much. It is a six-hundredth part of the energy that breaks the bond. Yet it takes nearly a quarter of $K$ away. All this comes from the fact that no bond can ever be still. Without the zero-point energy $K$ would be 4.25 at room temperature, a little above the 4 of the cards.

## Turning: three sums {#sec:keq-turning}

For the turning you need three sums, term by term (@fig:keq-terms). $\ce{HD}$ has unequal ends, and all turns are allowed. $\ce{H2}$ has the weights 1/4 and 3/4 for even and odd $J$, and $\ce{D2}$ has 6/9 and 3/9 (@law:oph-weights). The weights are divided by the number of all spin states, so that they belong to one molecule with the spins left out.

::: figure fig:keq-terms {fig=p6-07-hd-term-by-term width=1}
The terms of the three sums of turning at 298.15 K. The size of each bar is its term. The short formula of Chapter 5 would give 4.640, 1.747 and 3.465.
:::

The sums are 4.988, 1.922 and 3.636. So turning gives
$$ \frac{\qty{4.988}{}^2}{\qty{1.922}{}\times\qty{3.636}{}} = \qty{3.560}{}. $$ {#eq:keq-turning}
You may ask where the 4 of the cards is. It is here: each molecule with equal ends has only half of the turns, and there are two of them. With the short formulas the ratio would be $4\times0.889$, and the 0.889 comes from the masses at the ends of the bars.

::: example ex:keq-hd-parts (The four parts at 298.15 K)
Shaking first, because it is short. The first step of $\ce{D2}$ is the lowest of the three, 4305 K. The sum is $1 + \mathrm{e}^{-4305/298.15}$, and this is 1 to six digits. For the other two it is the same with more zeros. So shaking gives 1.000. Now multiply:
$$ K = \qty{1.193}{}\times\qty{3.560}{}\times\qty{1.000}{}\times\qty{0.768}{} = \qty{3.26}{}. $$
And the experiment? Near this temperature, at 296.8 K, 3.28 was measured (@fig:keq-old-points).

*Look back.* Nothing in the 3.26 was fitted. The three masses come from a mass spectrometer, and the constants of the shaking and the turning come from light. The 3.28 comes from a gas mixture. This time it is a test: the two roads have no number in common.
:::

::: figure fig:keq-four-parts {fig=p6-07-four-parts-of-hd width=1}
The four parts as steps on a line on which equal steps are equal factors. Mass and turning go up to 4.25, and the floor brings the constant down to 3.26.
:::

## Cold and hot {#sec:keq-cold-and-hot}

A program can do the same at each temperature. @fig:keq-curve has the line and the points.

::: figure fig:keq-curve {fig=p6-07-hd-climbs-to-four width=1}
The constant of $\ce{H2 + D2 <=> 2 HD}$ from 50 to 2000 K. Line: our sums, from the masses and the spectra. Dots: measured, read from Figure 5 of [@woolley1948].
:::

| $T$ in K | 50 | 83 | 100 | 195 | 298.15 | 383 | 1000 | 2000 |
| --------------- | -----: | -----: | -----: | -----: | -----: | -----: | -----: | -----: |
| mass × turning | 6.458 | 5.344 | 4.965 | 4.305 | 4.247 | 4.244 | 4.243 | 4.243 |
| shaking | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 0.995 | 0.978 |
| floor | 0.207 | 0.387 | 0.455 | 0.668 | 0.768 | 0.814 | 0.924 | 0.961 |
| $K$ | 1.34 | 2.07 | 2.26 | 2.87 | 3.26 | 3.45 | 3.90 | 3.99 |

Table: The parts of $K$. The table and @fig:keq-which-part show who works where.

::: figure fig:keq-which-part {fig=p6-07-which-part-is-cold width=1}
The logarithm of $K$ and of its parts against $1/T$. The hot end is on the left. The floor is a straight line down. Mass and turning go up in the cold and bend the sum.
:::

Two things pull against each other in the cold. The floor takes more and more away. The turning gives something back: when the steps of $\ce{H2}$ get too high for $kT$, its sum falls faster than that of $\ce{HD}$. But the floor wins, and at 0 K there would be no $\ce{HD}$ left at all.

Now you can check the prediction from the first page. Let the share of $\ce{HD}$ be $x$, and share the rest equally. Then $K = x^2/(\tfrac{1-x}{2})^2$, and
$$ x = \frac{\sqrt K}{2 + \sqrt K}. $$ {#eq:keq-share-hd}
At 83 K $K = 2.07$ gives $x = 0.418$. The cards have 0.500. So of 200 molecules 84 are $\ce{HD}$, and not 100. At 2000 K it is 0.4995, and no chemist could tell the gas from the cards.

::: figure fig:keq-scatter {fig=p6-07-points-and-their-scatter width=1}
Each measured point against the line, in percent. The mean distance is 4 %. Two points at 670 K lie 11 % off, one to each side.
:::

Is the agreement good? @fig:keq-scatter looks closer. Of the 17 points 9 lie within 3 % of the line. The largest misfits are at the ends, in the cold and at 670 K, where the points also disagree with each other. The line needs no help from them. The authors of the review came to a similar view: they trusted the curve from the spectra more than the points [@woolley1948].

## Why four, in the end {#sec:keq-hot}

::: law law:keq-hot-limit (The hot limit of an exchange) {lean="none: the masses and the constants of a spring cancel; the problems have the algebra"}
Two pairs of atoms exchange partners, and the bonds stay the same. When $kT$ is large against all steps, only the symmetry numbers $s_i$ are left:
$$ K = \prod_i s_i^{-\nu_i}. $$ {#eq:keq-hot-limit}
For $\ce{H2 + D2 <=> 2 HD}$ this is $2\times2/(1\times1) = 4$.
:::

In the heat a molecule is a pair of balls on a spring, and the laws of Newton are good enough. Then the mass of an atom says how it moves, but not *where* it is found. So the masses drop out of the count, and what remains is a count of letters. That is why the cards were right about the hot gas. @exr:keq-four does the algebra.

::: example ex:keq-hd-hot (At 1000 and 2000 K)
At 2000 K mass and turning give 4.243, the floor gives 0.961, and shaking 0.978, because now a few molecules shake, and more $\ce{D2}$ than $\ce{HD}$. The product is 3.99. At 1000 K it is $4.243\times0.995\times0.924 = 3.90$. A true bond also shrinks its steps when it shakes. With this the program finds 3.985 at 2000 K.

*Look back.* Each part taken by itself is wrong. Mass and turning are above 4, and the other two are below 1. The 4 comes from all of them together.
:::

::: example ex:keq-short-formula-too-far (A short formula, taken too far)
Somebody wants to save work. "In the heat the floor costs nothing, and for the turning I take $T/\theta_\mathrm{r}$." With $\theta_\mathrm{r}$ from @sec:stp-theta he finds
$$ \qty{1.193}{}\times4\times\frac{\qty{85.35}{}\times\qty{43.03}{}}{\qty{64.26}{}^2} = \qty{4.24}{}, $$
at each temperature, and he wonders why it is not 4. He forgot the shaking. "Hot" means $kT$ above *all* steps, also those of 5000 K. Then each sum of shaking is $T/\theta_\mathrm{v}$, and the three together give the missing 0.943. As long as the bonds sleep, the floor is there. When they wake up, their sums take its place.
:::

::: check chk:keq-other-isotopes
@fig:keq-others has three exchanges: $\ce{H2 + D2}$, then $\ce{^14N2 + ^15N2}$, then $\ce{^35Cl2 + ^37Cl2}$. All three make molecules with unequal ends. Which $K$ is nearest to 4 on a warm day, and which is farthest from it?
:::

::: figure fig:keq-others {fig=p6-07-check-other-isotopes width=1}
Three pairs of nuclei that change partners. The size of the balls follows the mass.
:::
