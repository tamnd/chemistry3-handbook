---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up. Where nothing else is said, take 25 °C and $\const[4]{p_std}$.

## First steps

::: exercise exr:hit-one-pascal {level=1 kind=computation}
A pump leaves nitrogen at 1 Pa in a tube that is 3 cm wide. How long is the free path? Does a molecule meet more often another molecule or the wall? At which pressure are the two equally frequent?
:::

::: exercise exr:hit-sixty {level=1 kind=computation}
Compute the share of good meetings for a threshold of 60 kJ/mol. One molecule has $7.1 \times 10^9$ meetings in a second. How long does it wait for a good one? What does the wait become at 35 °C, if you take only the change of the share?
:::

::: exercise exr:hit-four-and-three {level=1 kind=computation views=true}
A box holds four molecules of gas 1 and three of gas 2. Count the pairs of one gas with the other. Now double gas 1, and then double both. Then count the pairs *inside* gas 1, before and after doubling. *Change the view:* draw the table of pairs for each case. Which formula of @law:hit-all does each table show, and where do you see the factor $\tfrac12$?
:::

::: exercise exr:hit-perfume {level=1 kind=estimation}
Somebody opens a bottle, and 0.05 g of a scent with 200 g/mol spreads over a room of 50 m³. Estimate for one molecule of the scent how often it meets another one of its kind, and how often a molecule of air. Take 1 nm² for the first and 0.8 nm² for the second. Two molecules of the scent could react with each other. Is that a danger for the smell?
:::

## Two ideas at once

::: exercise exr:hit-life-of-oh {level=2 kind=computation}
The particle HO is the cleaning agent of the air. Suppose that there is 0.5 ppm of hydrogen in the air, that is one molecule in two million. How long does an HO live until it meets *and* reacts with a hydrogen? The constant is $6.7 \times 10^{-15}\ \mathrm{cm^3}$ per molecule and second [@atkinson2004, page 1512]. How long would it live if each meeting counted? Then take 40 ppb of ozone, with $7.3 \times 10^{-14}$ (page 1521). Which partner is the greater danger?
:::

::: exercise exr:hit-two-numbers {level=2 kind=data}
For $\ce{HS + O3}$ you find two constants, $3.7 \times 10^{-12}$ at 300 K and $5.0 \times 10^{-12}\ \mathrm{cm^3}$ per molecule and second at 440 K. They are computed from the recommended law [@atkinson2004, page 1670]. The mean relative speed at 298 K is 568 m/s, and $\sigma = 0.35\ \mathrm{nm}^2$. Find the slope, the factor and $P$. Compare with the table of @lab:hit-factors-from-the-air. Is it a surprise that this pair has the largest one?
:::

::: exercise exr:hit-slope {level=2 kind=derivation}
Many tables fit constants with $k = C\,T^n\,\mathrm{e}^{-B/T}$. Show that the slope is $E_\mathrm{a} = RB + nRT$. Which $n$ does the line of the centres have? A table has $n = 2$ and $RB = 10$ kJ/mol. Compute the slope at 300 and at 1500 K. What does this do to a forecast from 300 K with a constant slope: is the real constant at 1500 K larger or smaller?
:::

::: exercise exr:hit-vacuum {level=2 kind=context}
People who study a clean piece of metal keep it in a very good vacuum. The number of molecules that hit one square metre in a second is $\frac14\bar v\,N/V$ (@eq:gas-hits has the same count for the pressure). A layer of nitrogen has about $10^{19}$ molecules on a square metre. How long does it take until the metal has seen enough hits for one layer, at 1 Pa and at $10^{-7}$ Pa? Somebody says that the good vacuum is there "so that the molecules do not collide with each other". Is this the reason?
:::

::: exercise exr:hit-above-one {level=2 kind=data views=true}
The ion $\ce{H3O+}$ and acetone have $k = 3.5 \times 10^{-9}\ \mathrm{cm^3}$ per molecule and second at 353 K, by a computation [@salthammer2023]. Their relative speed is 722 m/s. Which area must a disc have to give this constant? Give its radius and compare it with $d = 0.44$ nm of the two bodies. *Change the view:* draw three ways of a molecule that comes from the left, for balls and for an ion that pulls. How does one see in your drawing that $P > 1$ is possible?
:::

::: exercise exr:hit-high-air {level=2 kind=estimation}
@fig:hit-high-air shows the free path in the air up to 30 km. Read it at 30 km. The mean speed there is 407 m/s. Estimate the meetings of one molecule per second, and the number of molecules per millilitre. How many times fewer are *all* meetings in a millilitre than on the ground? It is also cold there, $-47$ °C. What does this do to the share of $\ce{NO + O3}$, with 9.7 kJ/mol? Which of the two effects is the larger one?
:::

::: figure fig:hit-high-air {fig=p4-07-problem-high-in-the-air width=0.85}
For @exr:hit-high-air. The free path of a molecule of air at four heights, from the model of a mean day [@noaa1976, Tables I and II].
:::

::: exercise exr:hit-two-masses {level=2 kind=derivation}
An atom of hydrogen, or one of its heavy sister deuterium, meets $\ce{Br2}$. The clouds of electrons are the same, so take the same $\sigma$, $E_0$ and $P$. Find the ratio of the two constants. Then show in general: for a very light partner and a heavy one, the ratio is $\sqrt{m_2/m_1}$ of the two light masses. For which pair of partners does it not matter at all that one of them gets a heavier isotope?
:::

## An evening's work

::: exercise exr:hit-line-of-centres {level=3 kind=derivation}
Go through @der:hit-line-of-centres in another order.

1. Show that the share of the meetings with a *total* energy above $E_0$ is $(1 + y_0)\,\mathrm{e}^{-y_0}$, with $y_0 = E_0/RT$.
2. Compute the mean chance of such a meeting to be good.
3. Show that the energy along the line, over all meetings, has the density $\mathrm{e}^{-y}$. (Use that $b^2/d^2$ takes every value from 0 to 1 equally often. Why?)
4. What is the mean energy along the line, and which part of the mean total energy is this?
:::

::: exercise exr:hit-jump {level=3 kind=derivation}
Suppose that the aim does not matter: each meeting with a total energy above $E_0$ reacts, so that the cross section jumps from zero to $\pi d^2$ at the threshold. Find $k$ and the slope $E_\mathrm{a}$ of this model. Is the slope larger or smaller than $E_0$, for 50 kJ/mol at 25 °C? You have measured $E_\mathrm{a}$ to 1 kJ/mol. Can you tell from it which model is right? What else would tell you?
:::

::: exercise exr:hit-wall {level=3 kind=derivation}
A gas falls apart only on the wall of its vessel. A hit counts if the energy of the motion *straight toward the wall* is at least $E_0$, and then with the chance $P$.

1. The part $v_x$ of the velocity toward the wall has the density $\mathrm{e}^{-mv_x^2/(2k_\mathrm{B}T)}$, up to a constant, and fast molecules hit more often. Show that the share of good hits is $\mathrm{e}^{-E_0/RT}$.
2. Show that the gas disappears with order one and $k = \frac14\,\bar v\,\frac{S}{V}\,P\,\mathrm{e}^{-E_0/RT}$, where $S$ is the area of the wall and $V$ the volume of the vessel.
3. Ozone has $\bar v = 363$ m/s. In a round flask of one litre, one hit in $10^5$ counts. How long is the mean life of a molecule?
4. How would you find out with a second flask if a decay happens on the wall?
:::

::: exercise exr:hit-one-is-wrong {level=3 kind=data}
Here are five pairs of neutral gases, with invented constants for $k = A\,\mathrm{e}^{-B/T}$ near 298 K. One line cannot be right.

| Pair | Masses, g/mol | $A$, $\mathrm{cm^3/s}$ | $B$, K |
| --- | --- | --- | --- |
| a | 16 and 30 | $3.0 \times 10^{-12}$ | 1500 |
| b | 17 and 44 | $6.0 \times 10^{-12}$ | 2100 |
| c | 35.5 and 30 | $5.7 \times 10^{-9}$ | 2600 |
| d | 14 and 32 | $2.4 \times 10^{-10}$ | 3300 |
| e | 1 and 71 | $1.4 \times 10^{-10}$ | 600 |

Find it with $\sigma = 0.35\ \mathrm{nm}^2$. The constant at 298 K that belongs to this line was measured with care, and it is right. Which of the two printed numbers would you doubt, in which direction, and by how much at least? Why is it no use to look at $k$ at 298 K?
:::
