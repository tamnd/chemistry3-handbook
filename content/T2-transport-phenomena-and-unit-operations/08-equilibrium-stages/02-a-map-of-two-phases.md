---
title: A map of two phases
---

To compute a stage you need to know what liquid and vapour agree on. For two liquids whose molecules are alike you can find it from two numbers in a table. Let us do it for benzene and toluene. These two boil here only on paper. Benzene burns easily, it can cause cancer, and over a long time it raises the risk of leukemia [@pubchem2026; @ncibenzene2024]. Nobody works with it at home or at school, and nobody boils any liquid that burns in a kitchen.

## Two pressures that add up {#sec:eqs-two-pressures}

Each of the two liquids has its own vapour pressure, and it rises with the temperature. At 92.1 °C pure benzene has 1.446 bar and pure toluene 0.580 bar. We computed both from the constants of a public collection [@nistbenzene2026; @nisttoluene2026].

Mix them half and half. The molecules are alike, so Raoult's law is a good model (@law:mix-raoult). Each liquid gives half of its own pressure: 0.723 bar and 0.290 bar. The sum is 1.013 bar. That is the pressure of the air at sea level, and so the mixture boils (@fig:eqs-two-pressures-add).

::: figure fig:eqs-two-pressures-add {fig=t2-08-two-pressures-add width=1}
The pressures over a mixture of benzene and toluene at 92.1 °C, from Raoult's law. The two thin lines add up to the thick one. At half and half the sum is 1.013 bar. Computed.
:::

Now look at the *vapour*. It has 0.723 bar of benzene in 1.013 bar in total. So its mole fraction of benzene is $y = 0.723/1.013 = 0.714$. The liquid has 0.500. That is the whole secret of distillation: the vapour is richer than the liquid, because one of the two leaves more often.

::: example ex:eqs-real-pair (One temperature, one pair)
At which temperature does the mixture with $x = 0.300$ boil at 1.013 bar, and what is its vapour?

Guess 98 °C. The pressures are then 1.704 bar and 0.698 bar, and $0.300\times1.704 + 0.700\times0.698 = 1.000$ bar. That is too little, so the temperature must be a bit higher. At 98.5 °C they are 1.728 bar and 0.709 bar, and the sum is 1.014 bar. It fits. The vapour has
$$ y = \frac{\qty{0.300}{}\times\qty{1.728}{bar}}{\qty{1.014}{bar}} = \qty{0.511}{} . $$

*Look back.* The mixture does not boil at 80 °C, where benzene boils, and it does not boil at 111 °C, where toluene does. It boils between the two. And its temperature climbs while it boils, because it loses more benzene than toluene.
:::

## The lens {#sec:eqs-lens}

Do this for every mixture from no benzene to pure benzene. For each temperature between 80.1 and 110.6 °C you get two points: the liquid and its vapour. Together they make a lens (@fig:eqs-boiling-lens). Volume T1 drew such a lens with the pressure upward (@sec:fls-lens). Here the pressure is fixed and the temperature stands upward, because a column works at one pressure.

::: figure fig:eqs-boiling-lens {fig=t2-08-boiling-lens width=1}
Benzene and toluene at 1.013 bar. Below the lens all is liquid, above it all is vapour. Between the two lines both are there, and a horizontal line joins the two that agree. Computed from the vapour pressures of the pure liquids.
:::

Read it from left to right along one horizontal line. At 92.1 °C the line meets the liquid at 0.50 and the vapour at 0.71. Nothing in between exists as one phase. If you heat a mixture of 0.60 to this temperature, it splits into these two.

## From the lens to a square {#sec:eqs-square}

For a chain of stages the temperature is not what we ask for. We ask: *if this is the liquid, what is its vapour?* So take each horizontal line of the lens and make one point of it. The liquid goes to the right and the vapour upward (@fig:eqs-lens-to-diagram).

::: figure fig:eqs-lens-to-diagram {fig=t2-08-lens-to-diagram width=1 interactive=eqs-lens-to-diagram}
One horizontal line in the lens is one point in the square. Its left end is $x$, its right end is $y$. On screen you slide the temperature, and the point runs along the curve.
:::

The square is called the **vapour-liquid diagram**. Its two axes run from 0 to 1. The diagonal is the place where vapour and liquid would be the same. The curve lies above it, and the distance between the two is what one boiling can give you. At both ends the distance is zero: a pure liquid has a pure vapour.

The square has lost the temperature. That is no accident, and you can always get it back from the lens.

## One number for the curve {#sec:eqs-one-number}

::: definition def:eqs-relative-volatility (Relative volatility) {lean="none: a definition"}
The **relative volatility** $\alpha$ of A against B compares two ratios, the one in the vapour and the one in the liquid:
$$ \alpha = \frac{y/(1 - y)}{x/(1 - x)} . $$ {#eq:eqs-alpha}
It says how many times richer in A the vapour is, *counted as a ratio of A to B*.
:::

If Raoult's law holds, then the ratio in the vapour is $x\,p_\mathrm{A}^*$ to $(1 - x)\,p_\mathrm{B}^*$. The $x$ cancels, and $\alpha = p_\mathrm{A}^*/p_\mathrm{B}^*$. So two vapour pressures give the number. At 92.1 °C it is 1.446/0.580 = 2.49. Sydney Young measured this pair, and in 1903 he gave the factor 2.5 [@young1903, p. 150].

Solve @eq:eqs-alpha for $y$, and you have the curve:
$$ y = \frac{\alpha\,x}{1 + (\alpha - 1)\,x} . $$ {#eq:eqs-curve}

One number, and the whole curve stands there (@fig:eqs-fan-of-alpha). With $\alpha = 1$ it is the diagonal, and boiling does nothing. With $\alpha = 1.05$ you can hardly see that it has left the diagonal. With $\alpha = 10$ one boiling of half and half gives 91 percent.

::: figure fig:eqs-fan-of-alpha {fig=t2-08-fan-of-alpha width=1}
Five pairs of liquids that are nothing but a number. The larger $\alpha$, the farther the curve from the diagonal. Computed from @eq:eqs-curve.
:::

*Is $\alpha$ a constant?* Only nearly. The two vapour pressures do not rise at the same rate. For benzene and toluene the ratio is 2.60 at 80 °C and 2.35 at 111 °C. For this pair we take 2.5 everywhere, and it is a *model* that is good to six percent. For other pairs it is no use at all. @fig:eqs-alpha-of-real-pairs has two that were measured in 1900 [@zawidzki1900]. For two liquids that are nearly twins, $\alpha$ stays near 1.3. For carbon disulfide and acetone it falls from 5 to below 1. Where it is 1, vapour and liquid are the same, and boiling can do nothing more (@sec:mix-azeotrope).

::: figure fig:eqs-alpha-of-real-pairs {fig=t2-08-alpha-of-real-pairs width=1}
The relative volatility of three pairs. Benzene and toluene at 1.013 bar are computed from the pure pressures. The two others are from the tables of Zawidzki, measured at one temperature. One pair of points for each row, without the last five percent at each end.
:::

::: figure fig:eqs-check-read-the-map {fig=t2-08-check-read-the-map width=1}
For the questions. A curve with $\alpha = 4$ and three points.
:::

::: check chk:a-map-of-two-phases
1. Each point in @fig:eqs-check-read-the-map is a liquid and a vapour that touch. Which pair could leave a stage? In which of the two others does A go from the liquid to the vapour?
2. Read $y$ for $x = 0.2$ from the curve, and check it with @eq:eqs-curve.
3. For a pair $\alpha = 2.5$. The liquid has nine molecules of B for one of A. What is the ratio in the vapour?
4. Where in the square is the vapour of a *pure* liquid? What does one more boiling do for you there?
:::
