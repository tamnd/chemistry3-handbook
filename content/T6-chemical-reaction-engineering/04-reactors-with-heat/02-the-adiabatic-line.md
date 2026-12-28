---
title: The adiabatic line
---

A chemist wants to know how much of the CO has reacted in the middle of a bed. To find out, somebody would have to draw a sample of a hot gas and carry it to a machine. A colleague looks at the thermometer in the middle of the bed. She says: "Three quarters." How does she know?

## One map for both numbers {#sec:wrm-one-map}

Close the wall, $\dot Q = 0$. Then only two terms of @eq:wrm-temperature are left.

::: definition def:wrm-adiabatic-line (Adiabatic line) {lean="none: a definition; the equation is one line of the heat balance"}
For a mixture that keeps its heat, the points of temperature and conversion lie on a straight line, the **adiabatic line**:
$$ T = T_0 + X\,\Delta T_\mathrm{ad} . $$ {#eq:wrm-adiabatic-line}
:::

Draw it in a map (@fig:wrm-line-in-the-map). The temperature goes to the right, the conversion upwards. The line begins at the inlet, at the bottom. While the reaction runs, the point climbs along the line, up and to the right. It cannot leave the line. To be warmer without more conversion, somebody would have to heat it. To have more conversion without being warmer, somebody would have to cool it.

::: figure fig:wrm-line-in-the-map {fig=t6-04-line-in-the-map width=1}
The adiabatic line of our gas. Half of the CO is a step of 60 K to the right, wherever on the line you begin.
:::

The colleague did the sum backwards. The gas came in with 300 °C, and in the middle of the bed it had 390 °C:
$$ X = \frac{T - T_0}{\Delta T_\mathrm{ad}} = \frac{90}{120} = 0.75 . $$

::: check chk:colleague-sum
The wall of the real bed is not perfect, and a little heat gets lost. Does the colleague then say a number that is too high or too low?
:::

## What is not in the line {#sec:wrm-not-in-the-line}

Look at @eq:wrm-adiabatic-line once more, and ask what is missing. There is no rate in it. There is no volume, no time, no catalyst. *The line says where the gas can go. It does not say how fast it goes, or where it stops.* With a fast catalyst the gas runs along the line in a short bed, with a slow one it needs a long bed. It is the same line.

It does not even say which vessel it is. A batch climbs along the line in the course of time. In a tube the gas climbs along it on its way. A stirred tank jumps: the feed lies at the bottom of the line, the whole tank lies at one point higher up, and there is nothing between them.

## Other feeds {#sec:wrm-other-feeds}

::: figure fig:wrm-three-feeds {fig=t6-04-three-feeds width=1}
The same gas with three inlet temperatures. The three lines have one slope.
:::

Heat the same gas less or more before it enters. The whole line moves to the left or to the right (@fig:wrm-three-feeds). The slope stays, because the companions stay. In this map the line climbs by $1/\Delta T_\mathrm{ad}$ for each kelvin. So a strong reaction has a *flat* line. That is worth a second look, for the eye expects the opposite.

Now change the gas itself. Add steam, or nitrogen, or anything that comes along and takes its part of the heat. Each mole of CO then has more companions, and the line gets steeper.

::: figure fig:wrm-inert-gas-tilts {fig=t6-04-inert-gas-tilts width=1 interactive=wrm-inert-gas-tilts}
The same inlet with 3, 6 and 12 parts of steam for one part of CO. The other 6 parts of the gas stay as they are.
:::

::: example ex:wrm-more-steam (Twice the steam)
*The question.* Our gas has 1 part of CO, 3 parts of steam and 6 parts of other gases. Somebody doubles the steam. How large is the rise now?

*The companions.* Before, 10 parts shared the heat of one. Now there are $1 + 6 + 6 = 13$.

*The rise.* The heat is the same, and the heat capacity of a mole is nearly the same. So the rise is $120\times10/13 = \qty{92}{K}$.

*Look back.* In @fig:wrm-inert-gas-tilts it is the middle line. Steam does two things in this gas. It takes up heat. It is also a partner of the reaction, and more of a partner pushes the equilibrium to the right (@sec:far-more-of-one). Nitrogen does only the first. Both have a price: somebody has to heat them, move them and take them out again.
:::

This is also how a chemist makes a strong reaction gentle in a flask: with more solvent. The solvent does nothing for the reaction. It comes along to share the heat.

::: figure fig:wrm-check-slope {fig=t6-04-check-slope width=1}
For the questions below. Three invented mixtures.
:::

::: check chk:the-adiabatic-line
1. In @fig:wrm-check-slope the mixtures P and Q have the same amount of companions. Which one has the reaction with more heat, and how many times more?
2. What do you know about the reaction in R?
3. A bed gets our gas with 280 °C. A thermometer in it shows 352 °C. How much of the CO has reacted there?
:::
