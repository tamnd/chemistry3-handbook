---
title: How good must it be?
---

"As good as possible" is no answer, because the price goes up without limit. The question itself tells you how good the number must be. In this section you learn to ask it.

## An error becomes a factor {#sec:pln-factor}

Say a calculation gives the Gibbs energy of a reaction, and it is wrong by $\delta$. What does this do to the equilibrium constant? You know the bridge from P3 (@sec:ext-factor): $K_p = \mathrm{e}^{-\Delta G^\circ/RT}$. Put the wrong value into it, and the error comes out as a factor of its own:
$$ K_\text{computed} = \mathrm{e}^{-(\Delta G^\circ + \delta)/RT} = K_\text{true} \times \mathrm{e}^{-\delta/RT}. $$ {#eq:pln-factor}

::: law law:pln-factor (An error in kilojoules is a factor in the constant) {lean="none: one line from the relation of Gibbs energy and constant, which has its home in P3"}
An error of size $\vert\delta\vert$ in a Gibbs energy makes the equilibrium constant wrong by the factor $f = \mathrm{e}^{\vert\delta\vert/RT}$, up or down. The factor does not depend on how large the constant is.
:::

The same holds for a rate, because the height of a pass stands in the exponent in the same way.

::: example ex:pln-ten-times (How many kilojoules make a factor of ten?)
*At 25 °C, by which factor is a constant wrong if the Gibbs energy is off by 1, 4, 5.7 or 10 kJ/mol?*

*The divisor.* $RT = \qty{8.314}{J/(mol K)} \times \qty{298.15}{K} = \qty{2.479}{kJ/mol}$.

*The factors.* For 1 kJ/mol it is $\mathrm{e}^{1/2.479} = 1.5$. For the others:

| Error in kJ/mol | 1 | 2 | 4 | 5.71 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| Factor | 1.5 | 2.2 | 5.0 | 10 | 56 | 3200 |

*The other way round.* A factor of ten is $\delta = RT \ln 10 = 2.479 \times 2.303 = \qty{5.71}{kJ/mol}$. That is the number of your third question in "Are you ready?".

*What it means.* An error of 10 kJ/mol turns a wait of one hour into more than two days, or into one minute.
:::

::: figure fig:pln-error-factor {fig=q2-01-error-becomes-a-factor width=0.95}
The factor against the error at 25 °C, with steps of ten on the vertical axis. Each further 5.7 kJ/mol costs another factor of ten.
:::

Many papers count in kilocalories. One kcal/mol is 4.184 kJ/mol, and it stands for a factor of 5.4. For a long time, "right to 1 kcal/mol" has been the aim of people who build methods, and they call it *chemical accuracy*. From here on this volume uses kJ/mol only, and "about 4 kJ/mol" is our word for a good calculation.

## When 4 is enough {#sec:pln-four-is-enough}

Is an error of 4 kJ/mol small? Ask the two questions of @sec:pln-two-runs.

::: figure fig:pln-four {fig=q2-01-when-four-is-enough width=1}
Two gaps and the same band of ±4 kJ/mol around them. The upper band lies far to one side of zero. The lower one has zero inside, so it does not even give the sign.
:::

*Ether against ethanol.* The gap is about 50 kJ/mol. With an error of 4 it lies between 46 and 54. Which one is lower? Ethanol, without any doubt. If your question was "which one", a much worse method would do, too: an error of 20 would still give the right answer.

*Bent against straight.* The gap is about 0.5 kJ/mol. With an error of 4 it lies between −3.5 and 4.5. Which one is lower? You cannot say. The same method, with the same error, is good for the first question and worthless for the second.

So "How good is this method?" has no answer by itself. A method is good enough *for a question*, and the test is one line long: **does the answer change somewhere inside the band?**

::: figure fig:pln-slide {fig=q2-01-slide-the-error width=1 interactive=slide-the-error}
A gap and its band. On a screen you make the band wider and see when it reaches zero, and what happens to the share of the upper form.
:::

## Two shapes and their shares {#sec:pln-shares}

"Which one is lower" is a question with two answers. "How much of each" has many, and it is harder to please.

::: example ex:pln-two-shapes (How much of butane is bent?)
*Butane, a gas that catches fire easily [@cameobutane2026], has one straight shape and two bent ones, which are mirror images. In O1 the bent ones lie 2.8 kJ/mol higher. In many textbooks it is 3.8. Which share is bent at 25 °C, and does the difference matter?*

*The weights.* The straight shape gets the weight 1. Each bent one gets $\mathrm{e}^{-\Delta/RT}$, and there are two of them (@eq:trn-share).

*With 2.8 kJ/mol.* $2\,\mathrm{e}^{-2.8/2.479} = 0.646$. The share is $0.646/1.646 = 39\,\%$.

*With 3.8 kJ/mol.* $2\,\mathrm{e}^{-3.8/2.479} = 0.432$. The share is $0.432/1.432 = 30\,\%$.

*Compare.* One kilojoule moves nine molecules out of a hundred into another shape. If you asked "is most of it straight?", the answer is yes both times. If you need the share for a further calculation, then 30 and 39 are two different worlds.

*And with an error of 4?* A calculation that gives 2.8 ± 4 allows everything between −1.2 and 6.8, and shares between 76 % and 11 %. That is almost no answer.
:::

::: figure fig:pln-shares {fig=q2-01-shares-of-butane width=0.95}
The bent share of butane at 25 °C against the gap. The curve is steep where the gap is near $RT$. There a small error costs most.
:::

Look at the curve of @fig:pln-shares. For a gap of 20 kJ/mol it is flat: whether the gap is 16 or 24, there is hardly any bent form. For a gap near zero it is steep. So the questions that hurt are those in which nature herself has not decided.

Now the good news, and it is the reason why calculations are useful. Many errors are not thrown like dice. If a method makes all barriers of a kind too low by 15 kJ/mol, then the *order* of five similar reactions can still be right. The error cancels once more, one floor higher. But you may count on it only if you have seen it happen, with reactions whose answer is known. That is the subject of Chapter 12.

::: check chk:pln-is-it-enough
1. @fig:pln-is-it-enough has three gaps with their bands. For which of them can you say which side is lower?
2. A reaction has $\Delta G^\circ = \qty{-80}{kJ/mol}$ at 25 °C, computed with an error of 10 kJ/mol. Does it run to the end? Does the error matter?
3. For a mixture of two mirror-image products you want to predict 95 to 5. Is an error of 4 kJ/mol good enough?
4. A friend says, "I used the best method there is, so I need no error bar." Which question do you ask him?
:::

::: figure fig:pln-is-it-enough {fig=q2-01-check-is-it-enough width=0.95}
For question 1 of @chk:pln-is-it-enough.
:::
