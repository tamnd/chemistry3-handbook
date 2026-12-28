---
title: Small crystals melt early
---

Water in a glass freezes at 0 °C. Water in a hole that is 3 nm wide is still liquid at −40 °C. It is the same water. What does the hole do to it?

## The same bill once more {#sec:crv-same-bill}

A crystal has an edge as well. Where ice meets water, each square metre costs $\gamma_\mathrm{sl}$, with s for solid and l for liquid. So a small crystal has more Gibbs energy than a large one, by the same rule as a small drop. For a round crystal with the radius $r$ in its own melt it is $2\gamma_\mathrm{sl}V_\mathrm{m}/r$ for each mole.

What does this do to the melting point? At the normal melting point $T_\mathrm{m}$ the solid and the liquid have the same Gibbs energy. Below it the solid is lower. P3 Chapter 6 gives the gap for one mole: it is the heat of melting $\Delta H$ times the share by which we are below, $\Delta H\,(T_\mathrm{m}-T)/T_\mathrm{m}$. Near $T_\mathrm{m}$ this gap is small. So a small extra price is enough to eat it up. The small crystal melts at the temperature where the gap just pays for its edge:

$$ \Delta H\,\frac{T_\mathrm{m}-T}{T_\mathrm{m}} = \frac{2\gamma_\mathrm{sl}V_\mathrm{m}}{r}. $$ {#eq:crv-melting-bill}

::: theorem thm:crv-gibbs-thomson (Melting point of a small crystal) {lean="none: a balance of two Gibbs energies; the heat of melting is taken as fixed"}
A round crystal with the radius $r$ in its melt melts below the normal melting point by
$$ T_\mathrm{m}-T = \frac{2\gamma_\mathrm{sl}V_\mathrm{m}T_\mathrm{m}}{\Delta H\,r}. $$ {#eq:crv-gibbs-thomson}
This is the **Gibbs-Thomson effect**. The heat of melting $\Delta H$ is taken as the same at both temperatures.
:::

The shift goes with $1/r$, as the pressure in a drop does. And it is large when the heat of melting is small, because then the gap opens slowly.

## Ice in a hole {#sec:crv-ice-in-a-hole}

It is hard to hold a single crystal of ice of 3 nm in water and to watch it. It is easy to give the ice a mould. Chemists can make silica that is full of straight holes, all with the same width of a few nanometres. Fill them with water, cool, and warm up slowly. A group did this with holes from 2.5 to 4.4 nm. A calorimeter felt the heat that the ice took up when it melted [@jahnert2008].

::: figure fig:crv-melting-against-size {fig=p8-02-melting-against-size width=1}
Melting of ice in straight holes of silica. The points were measured. The dashed line has only numbers of ice and water in it. The thick line leaves out a layer of 0.60 nm at the wall that never freezes. Data from [@jahnert2008].
:::

::: example ex:crv-ice-in-a-hole (A hole of 3.91 nm)
Ice and water have an edge of 31.7 mJ/m² [@jahnert2008]. The melting point is 273.15 K, the heat of melting 6.01 kJ/mol, and the molar volume 18.02 cm³/mol. At which temperature does the ice in a hole with a width of 3.91 nm melt?

*The constant.* $\dfrac{2\gamma_\mathrm{sl}V_\mathrm{m}T_\mathrm{m}}{\Delta H} = \dfrac{2\times0.0317\times1.802\times10^{-5}\times273.15}{6010} = \qty{5.19e-8}{K.m}$, or 51.9 K nm.

*First try.* The hole has a radius of 1.955 nm. The shift is $51.9/1.955 = \qty{26.5}{K}$, so the ice should melt at 246.6 K.

*Measured.* It melts at 233.3 K, 39.9 K below the normal point. The first try is off by a third.

*Second try.* The molecules at the wall hold on to the silica and do not join the crystal. If this layer is 0.60 nm thick, the crystal has only $1.955 - 0.60 = \qty{1.355}{nm}$. Now the shift is $51.9/1.355 = \qty{38.3}{K}$, and the ice melts at 234.9 K. This is 1.6 K from the measurement.
:::

The layer at the wall is not a trick to make the numbers fit. A layer of two molecules has the same thickness in all four holes of @fig:crv-melting-against-size, and one thickness brings all four points near the line. In holes of 2.5 nm the calorimeter found no melting point at all. There is hardly room left for a crystal, and the water gets stiff step by step and not at one temperature.

::: figure fig:crv-ice-in-a-hole {fig=p8-02-ice-in-a-hole width=1}
A narrow hole cut along its length. The water at the wall stays liquid. The ice in the middle is a rod with a round end, and its radius decides when it melts.
:::

The size of the shift is easy to remember. For ice it is about 50 K divided by the radius in nanometres. A radius of 5 nm gives some ten kelvin, and a radius of 50 nm gives one. Soil, rock, cement and cloth have holes of this size. So on a day with −2 °C a part of the water in the ground is still liquid. It can move, and it feeds the ice in the wide places. T2 and the later chapters of this volume meet such water again.

Metals do the same. In the 1970s Buffat and Borel found that small grains of gold melt far below the melting point of a large piece, because so many of their atoms are at the surface [@front2022]. The $1/r$ law describes this as long as the grain has some thousand atoms. For a heap of fifty atoms a radius and a surface tension have little meaning, and each heap has its own melting point.

## The wet face of ice {#sec:crv-wet-face}

::: figure fig:crv-ice-with-a-wet-face {fig=p8-02-ice-with-a-wet-face width=1}
The first layers of ice against air, below 0 °C. The molecules at the top have left their places and move like those of a liquid. Drawn by hand, not computed.
:::

There is an ice crystal with no curve and still with a melted part: any piece of ice in air. Ask what is cheaper at its top. A dry face of ice against air has one edge. A wet face has two, ice against water and water against air. If the two together cost less than the one, ice covers itself with water below its melting point. The layer stays thin, because each further layer of water has to pay the gap of @eq:crv-melting-bill.

Michael Faraday proposed such a layer in the nineteenth century. Today light can look at the top layers only, and it shows that the first layer of ice has lost its order far below 0 °C. A second one follows near −16 °C. How thick the wet layer is at −2 °C is still a matter of dispute. Measurements of different kinds gave from 2 nm to more than 45 nm [@sanchez2017ice].

This thin layer is a part of the answer to an old question. Ice is slippery, and the weight of a skater is not the reason. P3 Chapter 9 has done that sum: the pressure under a skate lowers the melting point by less than a tenth of a degree. Ice does not need the skater to have a wet face.

::: check chk:crv-gibbs-thomson
1. The radius of a crystal gets half as large. What happens to the shift of its melting point?
2. In the holes the first try gave a shift that was too small. Say in one sentence why the true crystal is smaller than the hole.
3. A crystal of a salt sits in its own solution, not in its melt. Would you expect that a small crystal dissolves better or worse than a large one?
4. A damp stone wall is at −3 °C. In which holes is the water liquid, in the wide ones or in the narrow ones? Where is the border?
:::
