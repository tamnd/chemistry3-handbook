---
title: One number
---

One mole of acid and one mole of alcohol stop at 0.67 mol of ester. What if you take half a mole of alcohol, or eight? The end is different each time. Is there anything that is the same in all of them?

## Seven mixtures {#sec:far-seven-mixtures}

Berthelot and Péan de Saint-Gilles tried seven, always with one mole of acid [@nernst1904, p. 449]. For each mole of ester that forms, a mole of water forms too, a mole of acid goes, and a mole of alcohol goes. So one measured number, the ester $x$, gives the whole mixture. The table has six of the seven. In the smallest one, with 0.05 mol of alcohol, all of the alcohol was used up within the error of the measurement.

| Alcohol at the start, mol | Ester $x$ | Acid left | Alcohol left | Ester to acid | ? |
|------:|------:|------:|------:|------:|------:|
| 0.18 | 0.171 | 0.829 | 0.009 | 0.21 | 3.9 |
| 0.33 | 0.293 | 0.707 | 0.037 | 0.41 | 3.3 |
| 0.50 | 0.414 | 0.586 | 0.086 | 0.71 | 3.4 |
| 1.00 | 0.667 | 0.333 | 0.333 | 2.0 | 4.0 |
| 2.00 | 0.858 | 0.142 | 1.142 | 6.0 | 4.5 |
| 8.00 | 0.966 | 0.034 | 7.034 | 28 | 3.9 |

None of the amounts is the same from row to row. The ratio of ester to acid goes from 0.21 to 28. But look at the last column. It stays near 4. It is this quotient:
<!-- chb:allow U003 the 1 is one mole of acid -->
$$ \frac{n(\ce{CH3COOC2H5})\, n(\ce{H2O})}{n(\ce{CH3COOH})\, n(\ce{C2H5OH})} = \frac{x \cdot x}{(1 - x)(n_0 - x)}, $$ {#eq:far-ester-quotient}
ester times water over acid times alcohol. Here $n_0$ is the number of moles of alcohol at the start. For $n_0 = 2$ this is $0.858^2/(0.142 \times 1.142) = 4.5$.

Is 3.3 the same as 4.5? The numbers of 1862 are not that good. For $n_0 = 0.33$ a quotient of 4 needs $x = 0.298$, and they found 0.293. An error of one part in sixty in the ester makes 3.3 out of 4. In @fig:far-same-k-many-mixtures you see it the other way round. The curve is computed with the one number 4, and all seven points lie on it as well as one can draw them.

::: figure fig:far-same-k-many-mixtures {fig=p2-05-same-k-many-mixtures width=0.8}
Ester at the end, for one mole of acid and different amounts of alcohol. The points were measured in 1862, and the curve is computed with $K = 4$.
:::

Why this quotient? Look back at the two rates of @sec:far-rates-meet. The forward rate goes with acid times alcohol, and the backward rate with ester times water. Where the rates are equal, one product is a fixed number of times the other. The ester falls apart four times as slowly, so its product must be four times as large.

## What the 2 in the equation does {#sec:far-power}

For the brown gas there is one kind of molecule on each side, but the equation has a 2. Try the simple ratio first. The brothers Natanson measured the gas at 49.7 °C at five pressures. The gas gets lighter for its volume when pairs split, so its weight tells how many have. From their numbers [@nernst1904, p. 440] follow the pressures that each gas has for itself, its [partial pressure]{.idx} $p(\ce{N2O4})$ and $p(\ce{NO2})$. The last two columns are computed before rounding:

| $p(\ce{N2O4})$, bar | $p(\ce{NO2})$, bar | $p(\ce{NO2})/p(\ce{N2O4})$ | square of $p(\ce{NO2})$ over $p(\ce{N2O4})$ |
|--------:|--------:|------------:|--------------------:|
| 0.0013 | 0.0344 | 26.6 | 0.91 |
| 0.0147 | 0.1102 | 7.5 | 0.82 |
| 0.0447 | 0.1989 | 4.5 | 0.89 |
| 0.0791 | 0.2694 | 3.4 | 0.92 |
| 0.2254 | 0.4383 | 1.9 | 0.85 |

The simple ratio falls from 27 to 2. The last column stays near 0.88, while the total pressure grows from 0.036 to 0.66 bar. In the fourth row it is $0.2694^2/0.0791 = 0.92$. So the 2 of the equation comes back as a power, and @fig:far-why-the-square shows what it does.

::: figure fig:far-why-the-square {fig=p2-05-why-the-square width=0.8}
The two last columns of the table. The scale goes in factors of ten. Without the square the points fall by a factor of fourteen. With it they stay on one level.
:::

You can see where the square comes from. A pair splits without help, so with twice as many pairs twice as many split. To join, two single molecules must meet. Put twice as many into the box. There are twice as many, and each meets twice as many others, so they join four times as often. The way back goes with the square.

::: law law:far-mass-action (The law of mass action) {evidence=lab:far-one-constant lean="none: an empirical law"}
At equilibrium at one temperature, the mixtures of the reaction $a\,\mathrm{A} + b\,\mathrm{B} \rightleftharpoons c\,\mathrm{C} + d\,\mathrm{D}$ all have the same value of
<!-- chb:allow U004 a, b, c and d are the coefficients of the equation -->
$$ K = \frac{[\ce{C}]^c\,[\ce{D}]^d}{[\ce{A}]^a\,[\ce{B}]^b}. $$
Here $[\ce{A}]$ is the concentration of A divided by 1 mol/L. For a gas one takes its partial pressure divided by 1 bar.
:::

The products stand above, the reactants below, and each coefficient becomes a power. $K$ is the **equilibrium constant** of the reaction. Because each concentration is divided by 1 mol/L and each pressure by 1 bar, $K$ is a pure number. A large $K$ means a mixture with much product, and a small one means a mixture with little. For the ester $K = 4$. For the brown gas $K = 0.88$ at 49.7 °C, and at 25 °C it is 0.148. So say the temperature when you give a $K$.

The two rates explain the law for a reaction that goes in one step, as the brown gas does. Most reactions take several steps, and then a rate need not follow the coefficients, as Chapter 6 shows. The law of mass action still holds. Its real reason does not ask for the steps, and it comes in @sec:far-equation.

## What stays out of the quotient {#sec:far-left-out}

Close a jar with a little water in it, at 25 °C. Water goes into the air above it until as much comes back as leaves. Then the vapour has a pressure of 3.17 kPa [@iapws1992]. Now take a jar that is more than half full, as in @fig:far-water-in-two-jars. Has it more vapour? No, it has 3.17 kPa too. More water sends out more molecules only if it has a larger surface, and a larger surface also catches more. The amount of liquid has no say.

::: figure fig:far-water-in-two-jars {fig=p2-05-water-in-two-jars width=0.8}
Two closed jars at 25 °C, one with little water and one with much. In each unit of space above the water there are as many molecules in both. The number of molecules is drawn, not computed.
:::

So for $\ce{H2O(l) <=> H2O(g)}$ the constant is
$$ K = \frac{p(\ce{H2O})}{\qty{1}{bar}} = \qty{0.0317}{}, $$ {#eq:far-vapour}
and the liquid does not appear. A pure liquid has only one concentration at 25 °C, about 55 mol/L for water, whether you have a drop or a lake. What never changes is already inside $K$. The same holds for a pure solid. For limestone in a closed oven, $\ce{CaCO3(s) <=> CaO(s) + CO2(g)}$, the constant is the pressure of the carbon dioxide in bar and nothing else. A bigger stone does not give more pressure.

In a dilute solution the water is nearly pure, so it stays out as well. Chapter 8 does this for acids. But look back at the ester. There water is no background. It is made in the reaction, there is about as much of it as of the others, and its amount changes. So it stays in the quotient, and @eq:far-ester-quotient has it.

::: pitfall pit:far-k-has-an-equation (A K without its equation)
"The $K$ of the brown gas is 0.148." For which equation? For $\ce{N2O4 <=> 2NO2}$ at 25 °C it is. Turn the equation round to $\ce{2NO2 <=> N2O4}$, and above becomes below: $K = 1/0.148 = 6.8$. Write it for half as much, $\ce{1/2 N2O4 <=> NO2}$, and each power is halved: $K = \sqrt{0.148} = 0.38$. All three describe the same tube, and @fig:far-three-constants has them on one line. So write the equation next to each $K$, and when you add two equations, multiply their constants.
:::

::: figure fig:far-three-constants {fig=p2-05-three-constants width=1}
One tube at 25 °C and three ways to write its equation. The scale goes in factors of ten. The equation that is turned round lies as far to the right of 1 as the first one lies to the left.
:::

## Which way will it go? {#sec:far-which-way}

You can put any mixture into the formula, also one that has not settled. Then the result is not $K$, and we give it another name.

::: definition def:far-quotient (Reaction quotient) {lean="none: a definition, with nothing to prove"}
The [reaction quotient]{.idx} $Q_\mathrm{r}$ is computed like $K$, with the concentrations or pressures that the mixture has now.
:::

@fig:far-q-against-k compares three mixtures of the brown gas with $K$. If $Q_\mathrm{r}$ is too small, there is too little product. The forward reaction is the faster one, product forms, and $Q_\mathrm{r}$ grows until it is $K$. If $Q_\mathrm{r}$ is too large, there is too much product, and the reaction runs back. When $Q_\mathrm{r} = K$ nothing changes.

::: figure fig:far-q-against-k {fig=p2-05-q-against-k width=1}
Three mixtures of $\ce{N2O4}$ and $\ce{NO2}$ at 25 °C and 1 bar. The dot is the quotient now, and the arrow shows where it goes.
:::

::: example ex:far-which-way (Two mixtures of brown gas)
A tube at 25 °C has 0.90 bar of $\ce{N2O4}$ and 0.10 bar of $\ce{NO2}$. Its quotient is $Q_\mathrm{r} = 0.10^2/0.90 = 0.011$. This is less than 0.148, so pairs split and the gas gets darker.

With 0.10 bar of $\ce{N2O4}$ and 0.90 bar of $\ce{NO2}$ we have $Q_\mathrm{r} = 0.90^2/0.10 = 8.1$. This is more than 0.148, so molecules join and the gas gets paler.
:::

Notice what the comparison does not tell. It gives the direction, and not the speed. Acid and alcohol with $Q_\mathrm{r} = 0$ are as far from their end as a mixture can be, and they need months.

The law has limits. It counts each molecule as if the others did not disturb it. In a gas at 100 bar or in sea water the molecules and ions are so close that they do, and the quotient at equilibrium drifts. In this chapter you will see such a drift in measured numbers of ammonia. Volume P3 puts a corrected concentration in place of the plain one, and then the law holds again.

::: check chk:one-number
1. Write $K$ for $\ce{N2(g) + 3H2(g) <=> 2NH3(g)}$ and for $\ce{C(s) + CO2(g) <=> 2CO(g)}$.
2. You mix 1.0 mol each of acid, alcohol, ester and water. $K$ is 4. Does the ester get more or less?
3. For $\ce{H2 + I2 <=> 2HI}$ at 700 K $K$ is 55. What is $K$ for $\ce{2HI <=> H2 + I2}$ at 700 K?
4. A closed jar at 25 °C has water in it and air with 2.0 kPa of water vapour. Which way does the balance go, and where does it end?
:::
