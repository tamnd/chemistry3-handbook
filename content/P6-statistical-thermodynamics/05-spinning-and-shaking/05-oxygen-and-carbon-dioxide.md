---
title: Oxygen and carbon dioxide
---

Three stairs and one curve: with them you can compute the heat capacity of a gas from its light. Now we ask a heater if it is true.

## Two gases in one apparatus {#sec:stp-1952}

In 1952 Joseph Masi and Benjamin Petkof of the American National Bureau of Standards published the heat capacity of carbon dioxide at four temperatures [@masi1952]. The gas flowed at a steady speed past an electric heater. From the power, the flow and the warming they found $C_p$. They did it at three pressures and drew a line back to no pressure at all, where a gas is ideal. Before that they tested the apparatus with oxygen.

They give the doubt, too. At one pressure the error should not be more than 0.1 %, and at zero pressure not more than 0.15 %. No constant of ours comes from this apparatus. The steps are from light, and the heats are from a heater.

## Oxygen {#sec:stp-oxygen}

A molecule of oxygen flies and turns: $\tfrac32R + R$. The gas pushes the air away when it gets warmer, and that is one more $R$ (@eq:acc-cp-cv). So $C_p$ is $\tfrac72R$ and the shaking. In Chapter 3 we took the $\tfrac72R$ on trust. Now each part of it has a reason.

::: example ex:stp-oxygen (Oxygen at the melting point of ice)
At $T = \qty{273.15}{K}$ the bond has $x = 2239/273.15 = 8.197$. Then $\mathrm{e}^{-x} = 2.755\times10^{-4}$, and the shaking takes
$$ x^2\,\mathrm{e}^{-x} = \qty{67.2}{}\times\qty{2.755}{}\times10^{-4} = \qty{0.0185}{}, $$
in units of $R$. (The part below the line of @eq:stp-vib-heat is 1 to three figures.) So
$$ \frac{C_p}{R} = \qty{3.5}{} + \qty{0.0185}{} = \qty{3.5185}{}. $$

*Look back.* They measured 3.5185. Four equal digits after the point are luck. The error of the measurement is up to 0.005.
:::

| Temperature in K | 243.15 | 273.15 | 323.15 |
| -------------------------- | ------: | ------: | ------: |
| by hand, in $R$ | 3.5085 | 3.5185 | 3.5471 |
| measured, in $R$ | 3.5123 | 3.5185 | 3.5494 |

Table: The heat capacity $C_p$ of oxygen. Measured values from [@masi1952].

::: figure fig:stp-oxygen {fig=p6-05-oxygen-against-1952 width=1}
Oxygen. The line is $\tfrac72R$ and the ladder of the bond, computed from the spectrum. The points are measured [@masi1952], and their bars show 0.15 %. The scale does not begin at zero.
:::

All three agree within the doubt (@fig:stp-oxygen). And notice what is tested now. If the turning gave $\tfrac12R$ and not $R$, the line would lie far below the edge of the drawing.

## The four motions of carbon dioxide {#sec:stp-co2-motions}

Carbon dioxide has three atoms on a line. How many ways has it to shake? Count the numbers that you need to say where the atoms are. Three atoms need $3\times3 = 9$. The place of the whole molecule takes three of them, and the direction of the line takes two. So $9 - 3 - 2 = 4$ are left for the shaking.

::: law law:stp-count-motions (How many ways to shake) {lean="none: a count of coordinates"}
A molecule with $N$ atoms has $3N-5$ ways to shake when its atoms lie on a line, and $3N-6$ ways when they do not.
:::

::: figure fig:stp-co2-motions {fig=p6-05-motions-of-co2 width=1}
The four ways in which $\ce{CO2}$ shakes, with their wave numbers [@cccbdbcarbon2022]. The bend can go up and down or to the front and to the back, so it counts twice.
:::

Two of the four are stretches: both oxygens go out together, or the carbon goes to one of them. The two others are the same bend, in two directions (@fig:stp-co2-motions). The bend is soft. Its step of 667 cm⁻¹ is less than a third of the step of the fast stretch.

::: figure fig:stp-co2-shakes {fig=p6-05-co2-shakes width=1 interactive=co2-shakes}
The positions of the three atoms in one swing, for each motion. In the moving figure you choose the motion and the temperature, and you read how much heat it takes.
:::

## One column with a pencil {#sec:stp-co2-hand}

::: example ex:stp-carbon-dioxide (Carbon dioxide at the melting point of ice)
The three steps are 959.7 K (two times), 1917.9 K and 3379.7 K. With $T = \qty{273.15}{K}$ the bend has $x = 3.513$ and $\mathrm{e}^x = 33.56$. So one bend takes
$$ \frac{x^2\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2} = \frac{\qty{12.34}{}\times\qty{33.56}{}}{\qty{32.56}{}^2} = \qty{0.3907}{}. $$
In the same way the slow stretch with $x = 7.02$ takes 0.0441, and the fast one with $x = 12.4$ takes 0.00065. The flying, the turning and the pushing give $\tfrac72$. Together
$$ \frac{C_p}{R} = \qty{3.5}{} + 2\times\qty{0.3907}{} + \qty{0.0441}{} + \qty{0.00065}{} = \qty{4.326}{}. $$

*Look back.* They measured 4.324. The two bends carry 95 % of all the heat of the shaking. Without the stretches we would have 4.281, and this misses by 1 %.
:::

| Temperature in K | 243.15 | 273.15 | 323.15 | 363.15 |
| ------------------------------ | ------: | ------: | ------: | ------: |
| the two bends | 0.626 | 0.781 | 1.006 | 1.152 |
| the slow stretch, 1333 cm⁻¹ | 0.023 | 0.044 | 0.094 | 0.143 |
| the fast stretch, 2349 cm⁻¹ | 0.000 | 0.001 | 0.003 | 0.008 |
| by hand, with $\tfrac72$ | 4.149 | 4.326 | 4.603 | 4.803 |
| measured | 4.148 | 4.324 | 4.604 | 4.804 |

Table: The heat capacity $C_p$ of carbon dioxide in units of $R$. Measured values from [@masi1952].

::: figure fig:stp-co2-parts {fig=p6-05-co2-in-parts width=1}
The parts of $C_p$ of carbon dioxide, on top of each other, from 200 to 400 K. The flying, the turning and the pushing do not change. All that grows is the shaking, and nearly all of that is the bend.
:::

## How good is it? {#sec:stp-misfit}

@fig:stp-co2-1952 puts the points on the line. You cannot see the difference. So look at the difference itself in @fig:stp-misfit.

::: figure fig:stp-co2-1952 {fig=p6-05-co2-against-1952 width=1}
Carbon dioxide. The line is computed from three wave numbers, and the points are measured [@masi1952]. Nothing was fitted.
:::

::: figure fig:stp-misfit {fig=p6-05-size-of-the-misfit width=1}
Computed less measured, in percent, for both gases. The grey band is the doubt that the authors give.
:::

All seven numbers lie in the band of 0.15 %. The four of carbon dioxide miss by 0.05 % at most. Is the count then right to 0.05 %? No. We left out that the bond stretches when the molecule turns, and that the steps shrink. We also left out that the motions of $\ce{CO2}$ disturb each other a little. In the paper two other people computed the same heats from the spectrum in more detail. At 90 °C one of them has 4.800 and the other 4.799 [@masi1952], and we have 4.803. So our own errors are about 0.1 %. *That we lie nearer to the heater than they do is luck.*

**Is this a test?** Yes, and a good one. The levels came from light, the Boltzmann factor came from counting, and the heat came from a heater. A wrong factor in the ladder would show at once. A turning with three axes in place of two would show, too.

::: check chk:stp-which-motion
@fig:stp-check-motion shows how much heat the bend, the slow stretch and the fast stretch take from 0 to 2000 K, without their names. Which curve is which? Which curve stands for two motions?
:::

::: figure fig:stp-check-motion {fig=p6-05-check-which-motion width=1}
The heat of the motions of $\ce{CO2}$ against the temperature, in $R$.
:::
