---
title: A Balance in an Oven
---

## A line that does nothing {#sec:lok-does-nothing}

The third letter looks like a joke. Somebody put a few milligrams of the plate on a tiny balance, heated it slowly up to 1000 °C, and wrote down the mass all the way. It did not change.

Do not throw this letter away. "Nothing happened" is an answer, and it crosses out a crowd. The plate holds no water and no hydroxide. It is no carbonate. It has no plastic in it and no glue. All of these would have lost something before 1000 °C.

::: definition def:lok-thermogravimetry (Thermogravimetry) {concept=thermogravimetry lean="none: a name for a method, with nothing to prove"}
**Thermogravimetry** is the measurement of the mass of a sample while its temperature is changed slowly in a known gas. The result is a curve of the mass against the temperature. A step in the curve tells how much left or came in, and between which temperatures.
:::

In the same drawer, behind the plate, lay a paper bag with a white powder. Nobody had asked about it. It goes onto the balance as well, and here is its curve.

::: figure fig:lok-mass {fig=m3-03-mass-goes-down width=1}
The mass of the plate and of the powder while they get hot. A model: the heights of the steps are computed from formulas, and their places are chosen near the range that one study found for aluminium hydroxide, 243 to 359 °C [@yang2025]. The two rings are where you read the curve.
:::

A third of the powder is gone! It left in two steps that run into each other, and above 400 °C nothing more happened. The X-ray lines of the elements show aluminium and oxygen, as in the plate. What was in the bag?

## From the step to the formula {#sec:lok-step-to-formula}

What leaves is a gas. For a hydroxide it is water:

$$\ce{2 Al(OH)3 -> Al2O3 + 3 H2O}$$ {#eq:lok-hydroxide}

$$\ce{2 AlO(OH) -> Al2O3 + H2O}$$ {#eq:lok-oxide-hydroxide}

The balance does not know this. It gives one number, the share $x$ of the mass that is lost. You bring the idea, and the number tests it.

::: figure fig:lok-step-formula {fig=m3-03-step-to-formula width=1}
From the step to the formula. The bar on the left is 100 g of the powder. The balance divides it into what left and what stayed, and the molar masses turn both parts into a count.
:::

::: example ex:lok-lost-water (What was in the bag?)
*The powder lost 34.6 percent of its mass. What stayed is $\ce{Al2O3}$, and what left is water. How many molecules of water belong to one $\ce{Al2O3}$?*

*Work it out.* Take 100 g of the powder. 65.4 g stayed, and 34.6 g left.

$$\frac{\qty{65.4}{}}{\qty{101.96}{}} = \qty{0.6414}{} \qquad\qquad \frac{\qty{34.6}{}}{\qty{18.015}{}} = \qty{1.921}{}$$

The quotient is $1.921/0.6414 = 2.99$. So there are 3 water for one $\ce{Al2O3}$. Put the atoms together: $\ce{Al2O3} + 3\,\ce{H2O}$ has the atoms of $2\,\ce{Al(OH)3}$. It is aluminium hydroxide.

*The other way round, for* $\ce{AlO(OH)}$: two of them weigh 119.98 and lose one water, 18.015. That is $18.015/119.98 = 15.0$ percent.

*Look back.* The number of water molecules must come out near a whole number, and 2.99 does. Had it been 2.4, the powder would be a mixture, or wet, or something else. And notice that no molecule of water sits in the crystal of $\ce{Al(OH)3}$. It has OH⁻ ions, and the water is made when it falls apart.
:::

Read the curve once more. There are two steps, and the authors who measured such a powder give a reason: between them stands $\ce{AlO(OH)}$ [@yang2025]. The first step would then be 23.1 percent, and the rest 11.5 percent of the mass at the start. In the figure the first is the larger one, and the curve has a bend where 77 percent are left.

One hint is worth more than a formula here. *Divide by the right mass.* $\ce{AlO(OH)}$ loses 15.0 percent of *its own* mass. Counted on the powder that you started with, the same step is 11.5 percent. Both are right.

## The second curve {#sec:lok-second-curve}

A balance sees only what leaves. Quartz changes its crystal at 573 °C, and not one gram leaves (@sec:flp-turn). To see that, the oven needs a second ear. It compares how much heat the sample takes and how much an empty pan beside it takes. You can read more about this method in A3 (@def:pik-calorimetry).

::: figure fig:lok-two-curves {fig=m3-03-two-curves-one-oven width=1}
Mass above, heat below, for one heating. On the left aluminium hydroxide: the mass falls and heat goes in, at the same place. On the right quartz: heat goes in at 573 °C [@wikipediaquartzinversion2026], and the mass does not know it. A model; the sizes of the hills are chosen.
:::

Two curves, four cases. Both move: something leaves, and the rest is a new solid. Only the heat moves: the solid changed in itself, or it melted. Only the mass moves, a little and at low temperature: perhaps a film of water dried off. Nothing moves: you have learnt what did not happen.

## What the step does not say {#sec:lok-step-silent}

A step has no label. A loss of 15 percent fits $\ce{AlO(OH)}$. It also fits a mixture of a third calcium carbonate with two thirds of a sand that does nothing, for the carbonate loses 44.0 percent as carbon dioxide, and $0.342 \times 44.0 = 15.0$. The balance cannot tell water from carbon dioxide. Some laboratories lead the gas on to a second instrument that can.

And the temperature of a step is no constant of nature like a melting point. It moves by tens of degrees when you heat faster, take larger grains, or let another gas stream over the sample. So use the *height* of a step for the formula, and its *place* only as a hint.

::: figure fig:lok-check-step {fig=m3-03-check-read-the-step width=1}
For @chk:lok-step. Two white powders on the balance. A model from formulas; the places of the steps are chosen.
:::

::: check chk:lok-step
Both powders in @fig:lok-check-step hold aluminium and oxygen.

1. Read the loss of each to the nearest percent.
2. Which one is $\ce{AlO(OH)}$, and which one $\ce{Al(OH)3}$?
3. A third powder with the same elements loses 30 percent in the same range. Name two explanations.
4. A sample loses 2 percent before 120 °C and then nothing. What do you suspect first?
:::
