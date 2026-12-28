---
title: One number for diamond
---

The rule of 1819 needs all shakes awake. So ask the question of Chapter 5 again: *is the first step small against $kT$?*

## Springs that cannot start {#sec:qui-cannot-start}

A shake is a ladder with equal steps (@law:vib-ladder). Say that each atom of a crystal hangs in three equal springs, and that all atoms have the same springs. Then the whole crystal has one kind of step. We write it as a temperature, $\theta_\mathrm{E}$, with $\varepsilon = k\theta_\mathrm{E}$. The E stands for Einstein.

Now look at two ladders beside $kT$ at 25 °C.

::: figure fig:qui-cannot-start {fig=p6-08-springs-that-cannot-start width=1}
The ladder of one spring in lead and in diamond, drawn to one scale. The oblique field is as high as $kT$ at 25 °C. The numbers say how many of a thousand springs stand on each level.
:::

The step of lead is about 50 K. At 298 K its springs are spread over many levels. Only 154 of a thousand are on the lowest one. If you warm the crystal a little, each spring climbs a little.

The step of diamond is about 1300 K, and that is more than four times $kT$. Of a thousand springs 987 are on the lowest level, 13 on the first and none higher. The store cannot pay the first step for them, except with a rare large payment. So nearly all springs of a diamond stand still *on their ladder*. When you warm the stone by one degree, only a few more get their first packet.

Look at what we did not say. We did not say that the atoms are frozen, or stiff with cold. Your hand is as warm as the stone. The atoms of the diamond are not slow because somebody holds them. They are missing a *step that fits*. A stair with steps of one metre is no help for somebody who can lift the foot by twenty centimetres.

::: law law:qui-einstein (One step for all atoms) {lean="none: the ladder of Chapter 3, taken three times for each atom"}
If each atom of a crystal shakes in three springs with the same step $k\theta_\mathrm{E}$, one mole of atoms has the heat capacity
$$ C_V = 3R\,\frac{x^2\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2}, \qquad x = \frac{\theta_\mathrm{E}}{T}. $$ {#eq:qui-einstein}
:::

There is nothing new in it. It is @eq:stp-vib-heat, three times. This is the **Einstein model** of a solid. For small $x$ it gives $3R$, the rule of 1819. For large $x$ it goes to zero.

## Twelve points {#sec:qui-twelve-points}

Heinrich Friedrich Weber had measured the heat of diamond from −51 °C to 985 °C. One number has to do for all of his points.

::: example ex:qui-diamond (Four of the twelve)
Take $\theta_\mathrm{E}$ = 1300 K. At 306.4 K
$$ x = \frac{\qty{1300}{K}}{\qty{306.4}{K}} = \qty{4.243}{}, \qquad \mathrm{e}^x = \qty{69.6}{}, $$
$$ C_V = \qty{24.94}{J/(mol.K)}\times\frac{\qty{4.243}{}^2\times\qty{69.6}{}}{\qty{68.6}{}^2} = \qty{6.64}{J/(mol.K)}. $$
Weber measured 6.62. Do three more in the same way:

| $T$ in K | $x$ | from one step, J/(K mol) | measured, J/(K mol) |
| ----: | ----: | -------------: | -------------: |
| 222.4 | 5.845 | 2.48 | 3.19 |
| 306.4 | 4.243 | 6.64 | 6.62 |
| 520.0 | 2.500 | 15.19 | 15.19 |
| 1258.0 | 1.033 | 22.84 | 23.04 |

*Look back.* One number, and the heat goes up by a factor of seven, in the paper as in the stone. Three of the four fit within 1 %. The coldest one does not: it is 0.7 J/(K mol) too low. Do not forget this one.
:::

::: figure fig:qui-twelve-points {fig=p6-08-twelve-points-one-number width=1}
Dots: the twelve heats of diamond, measured by Weber [@einstein1907]. Curve: one step of 1300 K for all atoms. The broken line is $3R$.
:::

In @fig:qui-move-step you find the number yourself. If the step is too low, the curve rises too early. If it is too high, the curve comes too late. The best place on these points is at 1296 K, and there the curve misses them by 0.5 J/(K mol) in the mean.

::: figure fig:qui-move-step {fig=p6-08-move-the-step width=1 interactive=move-the-step}
Three curves with 900, 1300 and 1800 K over the twelve points. In the moving figure you slide the step, and a number tells how far the curve misses the points.
:::

## What does 1300 K mean? {#sec:qui-what-it-means}

It is not a temperature of anything. It is the height of a step, measured with $k$ as the ruler. You can also write it as light. A packet of light with the same energy has the wavelength 11 µm. That is infrared.

::: example ex:qui-einsteins-own-number (The number of the author)
He took the line at 331.3 K. Its heat is 7.69 J/(K mol), and this is 0.308 of $3R$. From the curve he found the step, and he printed it as a wavelength: 11.0 µm. As a temperature this is
$$ \theta_\mathrm{E} = \frac{hc}{k\lambda} = \frac{\qty{0.014388}{m.K}}{\qty{11.0e-6}{m}} = \qty{1308}{K}. $$

*Look back.* The best fit to all twelve points is 1296 K. So the line that he chose was a good one. For the last column of @fig:qui-opening he used the constants of his time. With them the same 11.0 µm are 1325 K. If you divide the first column by the last one, you get this number twelve times. Or do you?
:::

The wavelength was the bold part. If the atoms of a crystal shake with one step, then infrared light of this step should shake them. For salts the light had been measured before: rock salt takes up light at 51.2 µm and potassium chloride at 61.2 µm [@einstein1907]. The numbers for heat and for light come out at the same end of the scale (@fig:qui-colours). A problem computes a heat from such a colour. For diamond itself the test does not work like this. Light can only pull on charges, and two equal atoms have none (@sec:ifr-silent).

::: figure fig:qui-colours {fig=p6-08-colour-of-the-step width=1}
The scale of light from 0.3 to 300 µm. Marks above: the light that crystals take up, from the table of 1907. Marks below: the steps that fit the heats of diamond, silicon, copper and lead.
:::

What makes a step high? The ladder of a spring says it (@law:vib-ladder): the step goes with $\sqrt{k_\mathrm{f}/m}$. A stiff spring makes it high, and a heavy atom makes it low (@fig:qui-stiff-light).

::: figure fig:qui-stiff-light {fig=p6-08-stiff-and-light width=1}
Two ways to a high step: a stiff spring or a light atom. Diamond has both, and lead has neither.
:::

Compare diamond with lead. The steps are 1300 K and 50 K, a factor of 26. A lead atom has 17.3 times the mass of a carbon atom, and the root of it is only 4.15. The rest is the spring: it must be $(26/4.15)^2$, or about 39 times as stiff. So the heat of a stone tells you how hard its atoms hold each other. This is why the four solids below the line of @fig:qui-ten-solids are the light and hard ones.

## One curve for all {#sec:qui-one-curve}

In @eq:qui-einstein only the quotient $T/\theta_\mathrm{E}$ appears. So each solid has the same curve, stretched by its own number. Take the heat of eleven solids at 100, 200 and 298 K. Give each solid one number, and draw all of them against $T/\theta_\mathrm{E}$.

::: figure fig:qui-one-curve {fig=p6-08-one-curve-for-all width=1}
The heats of eleven solids [@janaf1998] over the temperature divided by the step of each solid. The step comes from the heat at 100 K. So the points at 100 K lie on the curve by our choice, and the open question is about the other twenty-two.
:::

The points of silicon at 298 K and of aluminium at 200 K are neighbours in @fig:qui-one-curve. On one perfect curve, one solid at one temperature is the same as another solid at another temperature. Diamond at 1000 K does what copper does at 180 K. Physicists speak of corresponding states.

Now look for the points that miss. Of the twenty-two, sixteen lie within 0.06 of the curve, in parts of $3R$. Lead and iron at 298 K lie higher, by 0.08 and 0.09. Silicon and beryllium at 200 K lie lower, by 0.088 and 0.063. Boron misses most: it is too low by 0.15 at 200 K and by 0.19 at 298 K. At 100 K only the cheapest shakes of boron are awake. The step that they give is too low for all the others.

So one number for each solid does much, and it does not do everything. @sec:qui-too-quiet goes on with this in the cold.

::: check chk:qui-lead-or-diamond
@fig:qui-check-curves has four curves without names. They belong to lead, copper, silicon and diamond. *(a)* Which is which? *(b)* A fifth solid takes half of $3R$ at 100 K. How large is its step?
:::

::: figure fig:qui-check-curves {fig=p6-08-check-lead-or-diamond width=1}
Four solids, computed with one step each. The names are missing.
:::
