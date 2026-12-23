---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up.

## First steps

::: exercise exr:war-two-constants {level=1 kind=computation}
A reaction has $k = \qty{2.0e-4}{s^{-1}}$ at 20 °C and $\qty{1.1e-3}{s^{-1}}$ at 40 °C. Compute the activation energy. Then guess the constant at 30 °C, before you compute it. Is it the mean of the two, more, or less?
:::

::: exercise exr:war-fever {level=1 kind=estimation}
A body warms from 37 to 40 °C. By which factor do its reactions get faster, if their slopes lie between 30 and 100 kJ/mol? Use the shape of @fig:war-milk-fever-oven to say first if the answer is closer to 1.1, 1.3 or 2. Why is it not enough to say "a little faster", when you think of two reactions that must keep in step?
:::

::: exercise exr:war-units {level=1 kind=computation views=true}
For $\ce{N2O5}$ the factor is $\qty{4.8e13}{s^{-1}}$. What is it per minute? What happens to $\ln A$, and what to $E_\mathrm{a}$? Then change the view and say what the new unit does to the *graph* of $\ln k$ against $1/T$. Last, say in one sentence why the molecules do not care. Which unit does $A$ have for a reaction of order two?
:::

::: exercise exr:war-oven {level=1 kind=context}
A cake needs 30 minutes at 200 °C. The crust gets brown by reactions with a slope of about 100 kJ/mol, as we assume here. How long does the crust need at 210 °C, and how long at 190? A friend uses these numbers for the *inside* of the cake too. The inside is wet. Why does the calculation fail there?
:::

## Two ideas at once

::: exercise exr:war-shelf-life {level=2 kind=context}
A maker of a vitamin tablet stores it at 40 °C, and after 90 days it has lost 5 percent of the vitamin (@fig:war-problem-shelf-life, invented). How long does the same loss take at 20 °C, if the slope is 75, 85 or 95 kJ/mol? Which measurement would make your answer sharper, and why is a second run at 40 °C the wrong one? (For a medicine in your hand, the date on the box counts, and no calculation of yours.)
:::

::: figure fig:war-problem-shelf-life {fig=p4-05-problem-shelf-life width=0.85}
For @exr:war-shelf-life. One measured time at 40 °C, and three slopes that carry it to a shelf at 20 °C.
:::

::: exercise exr:war-warder {level=2 kind=data}
Warder measured how an ester reacts with lye. These are six of the twelve constants that Arrhenius printed from him [@arrhenius1889, page 228], in Warder's unit.

| Temperature, °C | 11.0 | 19.3 | 23.6 | 30.4 | 34.0 | 37.7 |
| --- | --- | --- | --- | --- | --- | --- |
| Constant | 2.56 | 4.57 | 6.01 | 8.88 | 10.92 | 13.41 |

Fit the line. Give the slope with its uncertainty, and the constant in the middle with its uncertainty. Then forecast the constants at 12.7 and at 35.0 °C with their uncertainties. Warder has 2.87 and 11.69. Are you content with your band?
:::

::: exercise exr:war-slopes-add {level=2 kind=derivation}
Prove @eq:war-composite for $k = K^{n}k_2$. Then find the slope of these three constants, in terms of the heats $\Delta H$ of the balances and the slopes of the steps:

- *(a)* $k = K_1K_2k_3$;
- *(b)* $k = \sqrt{K}\,k_2$;
- *(c)* $k = \dfrac{k_1k_2}{k_3}$.

For which of the three can the slope be smaller than zero, although every *step* has a slope above zero?
:::

::: exercise exr:war-forty-and-ninety {level=2 kind=computation views=true}
A substance falls apart in two ways, with 40 and with 90 kJ/mol. They are equally fast at 320 K. The second way makes a brown by-product. Compute the share of the brown way and the measured slope at 300, 320 and 340 K. Draw both ways and their sum as a sketch of $\ln k$ against $1/T$. Then say in words what a factory should do that wants a white product, and what it pays for that.
:::

::: exercise exr:war-falls-when-warm {level=2 kind=data}
Read the constant of $\ce{2NO + O2}$ at 270 and at 600 K from @fig:war-below-zero, and compute the slope from the two numbers. Suppose that two molecules of $\ce{NO}$ first form a pair, and that the step of the pair with $\ce{O2}$ has a slope of $+5$ kJ/mol. How much heat must the pair give out when it forms? What happens to the number of pairs from 270 to 600 K?
:::

::: exercise exr:war-one-digit {level=2 kind=estimation}
A reaction of order one has $k = \qty{1.0e-3}{s^{-1}}$ at 300 K and a slope of $85 \pm 2$ kJ/mol. Estimate $A$. How many digits may you give? A colleague wants to compute $k$ near 300 K from your $E_\mathrm{a}$ and $A$ to 5 percent. How many digits must you *print* so that this works? Why is there no contradiction?
:::

::: exercise exr:war-cook-book {level=2 kind=context}
A cook book for the mountains says: potatoes in boiling water need 24 minutes at the sea, where water boils at 100 °C. At 2000 metres it boils at 93 °C, and they need 40 minutes. In a pressure cooker at 120 °C they need 6. Find the slope from each pair of the three. Do the numbers agree with one line? Then say how long they would need in water of 80 °C, and what a cook would say to that. What is it that you measured, a reaction or a potato?
:::

::: exercise exr:war-which-one-is-dead {level=2 kind=context}
Two cups of the enzyme of @fig:war-enzyme work at exactly the same speed. One stands at 35 °C and the other at 44.5. From the speed you cannot tell which cup is in trouble. Plan one more measurement that tells you which one is dying. What do you expect to see if the unfolded enzyme folds back, and what if it does not?
:::

## An evening's work

::: exercise exr:war-mean-of-reacting {level=3 kind=derivation}
In @sec:war-two-means every molecule above $E_0$ reacted equally well. Let now the richer ones react better: $\kappa(E) = a\,(E - E_0)$ for $E > E_0$, and zero below. The energies have the density $\frac{1}{RT}\mathrm{e}^{-E/(RT)}$.

1. Compute $k$.
2. Compute the mean energy of the molecules that react.
3. Show that @law:war-tolman holds, by computing $E_\mathrm{a}$ from your $k$ with @eq:war-measured-slope.
4. Which slope would you measure at 300 K for $E_0$ = 50 kJ/mol?
:::

::: exercise exr:war-sum-bends-up {level=3 kind=derivation}
Any number of ways run side by side, $k = \sum_j k_j$, and each has a constant slope $E_j$. Show that
$$ RT^2\,\frac{\mathrm{d}E_\mathrm{a}}{\mathrm{d}T} = \sum_j w_j\,(E_j - E_\mathrm{a})^2. $$
So the measured slope can never fall when it gets warmer. What does a line tell you, then, that gets flatter toward the warm end? And what would you need to see before you believe it?
:::

::: exercise exr:war-bent-table {level=3 kind=data}
Here is a set of constants, computed for two ways side by side and rounded.

| Temperature, °C | 0 | 20 | 40 | 60 | 80 | 100 | 120 | 140 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $k$, per second | $4.49 \times 10^{-6}$ | $1.50 \times 10^{-5}$ | $4.39 \times 10^{-5}$ | $1.24 \times 10^{-4}$ | $4.04 \times 10^{-4}$ | $1.70 \times 10^{-3}$ | $8.26 \times 10^{-3}$ | $3.89 \times 10^{-2}$ |

Find the slopes of the two ways, and the temperature at which they are equally fast. Which of the eight numbers would you most like to have with one more digit?
:::

::: exercise exr:war-far-outside {level=3 kind=data}
Use the line of 1921 (@ex:war-n2o5 and @ex:war-forecast-zero). Forecast the half-life of $\ce{N2O5}$ at $-20$ °C and at 100 °C, each with its band. The first is a question for somebody who stores a gas, and the second for somebody who builds an instrument. For each of the two: what could make the forecast wrong by *more* than its band? What would you measure next? (On paper only. Do not make or store this substance.)
:::

::: exercise exr:war-six-temperatures {level=3 kind=context}
You may measure a constant six times, between 20 and 60 °C. Each value has a scatter of 5 percent. Compute the uncertainty of the slope for these plans: *(a)* 20, 28, 36, 44, 52, 60 °C; *(b)* three times 20 and three times 60 °C; *(c)* 20, 40 and 60 °C, two times each; *(d)* 35, 37, 39, 41, 43 and 45 °C, "because the bath is so steady there". Which plan is best for the slope? Which one would you choose, and what do you pay for your choice?
:::
