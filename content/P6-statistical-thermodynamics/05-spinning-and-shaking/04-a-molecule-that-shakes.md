---
title: A molecule that shakes
---

The third stair is the shaking. Its sum is the shortest of all, and you have it since Chapter 3.

## The ladder of a bond {#sec:stp-ladder}

A bond that shakes has levels with equal steps (@law:vib-ladder). We count from its lowest level. Then the energies are 0, $k\theta_\mathrm{v}$, $2k\theta_\mathrm{v}$ and so on, with one state each. @ex:bol-iodine filled this ladder for iodine: of a thousand molecules 643 are on the lowest rung at 25 °C (@fig:stp-iodine).

::: figure fig:stp-iodine {fig=p6-05-ladder-of-iodine width=1}
A thousand molecules on their ladders at 25 °C: iodine, chlorine and nitrogen. Each dot stands for ten molecules, and the numbers are exact to one molecule. The steps are drawn to one scale.
:::

::: law law:stp-vibration (A bond that shakes) {lean="none: the sum of a series with a fixed factor, shown in Chapter 3"}
A motion with equal steps $k\theta_\mathrm{v}$ has the sum
$$ q_\mathrm{vib} = \frac{1}{1-\mathrm{e}^{-\theta_\mathrm{v}/T}}. $$ {#eq:stp-vib}
With $x = \theta_\mathrm{v}/T$ it takes the heat
$$ C_\mathrm{vib} = R\,\frac{x^2\,\mathrm{e}^x}{(\mathrm{e}^x-1)^2}. $$ {#eq:stp-vib-heat}
:::

This is @eq:prt-ladder-heat, only for a mole and with the new name of the step. There is one curve for all bonds of the world. @fig:stp-shaking-heat shows it against $T/\theta_\mathrm{v}$.

::: figure fig:stp-shaking-heat {fig=p6-05-heat-of-shaking width=1}
The heat capacity of a ladder with equal steps. The marks are nine bonds at 25 °C. Each bond has its own place on the same curve, because each has its own $\theta_\mathrm{v}$.
:::

Three points of this curve are worth keeping in mind. At a tenth of $\theta_\mathrm{v}$ the shaking takes 0.5 % of $R$, so it sleeps. At a third it is half awake, with 0.50 $R$. At $T = \theta_\mathrm{v}$ it has 0.92 $R$, and from there on it creeps up to one $R$.

| Bond | $\theta_\mathrm{v}$ in K | 298 K | 500 K | 1000 K | 3000 K |
| -------- | ------: | ------: | ------: | ------: | ------: |
| $\ce{H2}$ | 5983 | 0.000 | 0.001 | 0.091 | 0.725 |
| $\ce{N2}$ | 3352 | 0.002 | 0.055 | 0.422 | 0.902 |
| $\ce{HI}$ | 3208 | 0.002 | 0.068 | 0.452 | 0.910 |
| $\ce{CO}$ | 3084 | 0.003 | 0.080 | 0.478 | 0.916 |
| $\ce{O2}$ | 2239 | 0.031 | 0.233 | 0.669 | 0.955 |
| $\ce{Cl2}$ | 798 | 0.568 | 0.812 | 0.949 | 0.994 |
| $\ce{I2}$ | 307 | 0.916 | 0.969 | 0.992 | 0.999 |

Table: The heat of the shaking in $R$ at four temperatures, from @eq:stp-vib-heat.

So chlorine sits between two stairs because 298 K is more than a third of 798 K, and less than the whole. And iodine is nearly at the top.

::: check chk:stp-half-awake
@fig:stp-check-half shows the heat of the shaking for iodine, chlorine and oxygen, without the names. Which curve is chlorine? At which temperature is it half awake?
:::

::: figure fig:stp-check-half {fig=p6-05-check-half-awake width=1}
The heat of the shaking for three gases against the temperature. The dashed line is one half of $R$.
:::

## Half a kT for each square {#sec:stp-squares}

Look at the stairs once more: $\tfrac32R$, then $R$, then $R$. When a motion is fully awake, its heat does not depend on the mass, on the length or on the spring. There must be a simple reason.

The energy of flying in one direction is $\tfrac12mv^2$. It is a number times the *square* of a speed. The energy of a stretched spring is a number times the square of the stretch. Now take any energy of the form $aX^2$, where $X$ can have any value, and the steps are so small that we need not see them.

::: derivation der:stp-half-kt (What a square costs) {lean="none: the area under a bell curve, shown in Chapter 4"}
1. The sum over all $X$ is proportional to the area under $\mathrm{e}^{-aX^2/(kT)}$. This is a bell.
2. The area of a bell is proportional to its width, and the width goes as $\sqrt{kT/a}$ (@eq:mon-bell). So $q = \text{number}\times\sqrt T$.
3. Then $\ln q = \tfrac12\ln T$ and a number without $T$. Its slope is $1/(2T)$.
4. The energy is $kT^2$ times the slope: $\tfrac12kT$. The number $a$ has fallen out.
:::

::: law law:stp-equipartition (Half a $kT$ for each square) {lean="none: follows from the area of a bell; the text says when it fails"}
When all steps of a motion are much smaller than $kT$, each square in its energy holds $\tfrac12kT$ in the mean, and adds $\tfrac12R$ to the heat capacity of a mole.
:::

This is the law of **equipartition**: equal parts for all squares. With it you find the top of each stair by counting. Flying has three squares, one speed for each direction. A line of atoms can turn about two axes, and this makes two squares. A shaking has two: one for the speed and one for the stretch. In all $3 + 2 + 2 = 7$ halves (@fig:stp-squares).

::: figure fig:stp-squares {fig=p6-05-half-kt-for-each-square width=1}
The squares in the energy of a molecule with two atoms. Each square is worth $\tfrac12R$, if its motion is awake.
:::

Is iodine at $\tfrac72R$? With 3.44 it nearly is. Is nitrogen? The count of squares says 3.5, and the table says 2.50. The law is wrong here by a whole $R$, and it is wrong for a reason that you know. *The law has no steps in it.* It takes the levels as a smooth floor. For the shaking of nitrogen the first step is 11 $kT$ high.

::: pitfall pit:stp-equipartition (The law with a condition)
Never use "half a $kT$ for each square" before you have looked at $\theta$. It is good for the flying, always. It is good for the turning of all gases on a warm day. For the shaking of a bond it is seldom good.
:::

## When may you forget the steps? {#sec:stp-classical}

A count without steps is called classical. @fig:stp-classical shows when it is allowed. The bars are the true sum over the ladder, and the area under the curve is the classical one. For small steps the bars fill the area. For large steps there is one bar and little else.

::: figure fig:stp-classical {fig=p6-05-classical-as-a-limit width=1}
The sum over a ladder as bars, and the area that a count without steps puts in its place. Left: $T = 5\,\theta_\mathrm{v}$. Right: $T = 0.3\,\theta_\mathrm{v}$.
:::

::: example ex:stp-classical (How wrong is the smooth floor?)
At $T = 5\,\theta_\mathrm{v}$ the area is 5.00, and the sum is $1/(1-\mathrm{e}^{-0.2}) = \qty{5.517}{}$. The mean energy is $1/(\mathrm{e}^{0.2}-1) = 4.517$ steps, and the smooth floor says 5. *Both miss by about one half.* But the heat capacity is 0.997 $R$, wrong by only 0.3 %.

*Look back.* The half step in the energy is an old friend. The ladder begins half a step above the bottom of the spring (@def:vib-zero-point-energy), and we called its first rung zero. A fixed amount does not matter to the heat capacity.
:::

So the classical count of the *heat* is good long before the count of the *states* is. For the heat to be right to 1 %, $T$ must be three times $\theta_\mathrm{v}$. For the turning it is even quicker.

## A true bond is no ladder {#sec:stp-shrinking}

The steps of a true bond get smaller on the way up (@law:vib-anharmonic). The higher rungs lie lower than on our ladder, so more molecules get there, and they hold more energy. For chlorine at 1000 K our three stairs give $C_p = 4.449\,R$, and the table has 4.503 $R$ [@janaf1998].

::: figure fig:stp-shrinking {fig=p6-05-last-steps-get-smaller width=1}
The lowest rungs of the chlorine bond. Left the ladder with equal steps, right the levels from the spectrum. At the rung ten steps up, the true level lies 0.43 of a step lower.
:::

The shrinking of the steps (@fig:stp-shrinking) makes about half of this gap of 0.054 $R$. The rest comes mostly from a bond that gets longer when the molecule turns fast or shakes. All this is one percent, and for a warm day it is much less. But when somebody shows you a heat capacity with five figures, ask what they put in.
