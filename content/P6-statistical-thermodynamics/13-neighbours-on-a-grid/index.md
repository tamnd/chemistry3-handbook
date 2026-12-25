---
title: Neighbours on a Grid
---

A strong glass tube in a laboratory holds carbon dioxide under high pressure. The lower half is liquid, the upper half is vapour, and a clear line stands between them. Somebody warms the tube slowly from 30 to 32 °C. The line gets weak. At 31 °C it is gone. Nothing boiled, and no bubble rose. How can the difference between two things end at a point?

::: figure fig:nei-opening {fig=p6-13-opening-line-that-vanishes width=1}
Carbon dioxide in a closed tube at 25, 30 and 32 °C. The denser the drawing, the denser the fluid, after the measured densities. At 32 °C there is one fluid, and no line.
:::

P3 has drawn the map of this gas, and it has the name of the place: the critical point (@def:fug-critical-point). It is a sight for a laboratory with shields, and not for a kitchen. Here you ask what happens among the molecules. The answer comes from a toy: squares of paper, dark on one side and light on the other, and one rule for neighbours.

::: figure fig:nei-two-arms {fig=p6-13-two-arms-that-meet width=1}
The density of the liquid and of its vapour from $-23$ °C up to the top at 31 °C. The two arms belong to one curve. Data of [@nistgas2026].
:::

Far below the top the liquid is twenty times as dense as the vapour. Then the arms of @fig:nei-two-arms come together, slowly at first and steeply at the end. By the last page you know where such a curve comes from, and which part of it a simple theory gets wrong.

::: figure fig:nei-three-views {fig=p6-13-three-views-carbon-dioxide width=1}
Carbon dioxide in three views. Left: the tube. Middle: molecules that are near to each other or far apart. Right: a grid with full and empty places.
:::

## Goals

After this chapter you can:

- count a ring and a small grid in full, and get the share of each energy;
- play a grid with a die, and say which temperature the die has;
- say why a row has no change at one temperature, and why a sheet has one;
- read one grid as a magnet, as a liquid with its vapour, and as places on a surface;
- say what the average neighbour gets right, and what it gets wrong;
- compute how a thread winds up, and why a long thread does it more sharply.

## Are you ready?

1. A state costs $\varepsilon$ more than another one. How many molecules has it, compared with the other one?
2. What do you get when you add up all Boltzmann factors of a sample?
3. A step costs energy. When does the rule of Metropolis do it?
4. What is the same on both sides of the line in a tube with liquid and vapour?

The answers: the share is smaller by the factor $\mathrm{e}^{-\varepsilon/(kT)}$ (@law:bol-ratio). You get the [[partition-function|partition function]] $Q$ of the sample (@sec:prt-whole-sample). It does the step with the chance $\mathrm{e}^{-\Delta E/(kT)}$ (@law:rnd-metropolis). The temperature, the pressure and the chemical potential are the same, and the density is not (@sec:fug-flat-line).

## Predict

A long row of people stands in a street, a million of them. Each one wears a dark or a light coat. A person with the same coat as the neighbours has a small advantage. Can the whole row agree at some temperature above zero, if only neighbours count? Write yes or no. Then answer the same question for a square full of people, in which each one has *four* neighbours.
