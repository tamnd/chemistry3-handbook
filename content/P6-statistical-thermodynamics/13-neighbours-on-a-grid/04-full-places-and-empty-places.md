---
title: Full places and empty places
---

Until now a square was dark or light, and this meant nothing. Now give the colours a meaning. The count stays, and it tells a new story.

## One grid with two legends {#sec:nei-two-legends}

Read dark as "here is a molecule" and light as "this place is empty". Nothing else changes.

::: figure fig:nei-two-legends {fig=p6-13-up-down-full-empty width=1}
One grid with two legends. Left: marks up and down, as in a magnet. Right: full and empty places, as in a fluid.
:::

::: definition def:nei-lattice-gas (A gas on a grid)
A **lattice gas** is a grid in which each place holds one molecule or none. Two molecules on neighbouring places pull at each other and have an energy below zero. All other pairs have no energy.
:::

Is this the same as the price of @def:nei-grid-energy? There an equal pair has $-\varepsilon_\mathrm{n}$ and an unequal pair $+\varepsilon_\mathrm{n}$. A pair of two *empty* places is equal, too, and gets $-\varepsilon_\mathrm{n}$, although nothing is there. But the numbers can be sorted in another way. Give each full place the number 1 and each empty place 0.

| Pair | On the grid of marks | As a pull, and a price for each full place |
| ------------- | ---------: | -------------------------------------- |
| empty, empty | $-\varepsilon_\mathrm{n}$ | $-\varepsilon_\mathrm{n}$ |
| full, empty | $+\varepsilon_\mathrm{n}$ | $-\varepsilon_\mathrm{n} + 2\varepsilon_\mathrm{n}$ |
| full, full | $-\varepsilon_\mathrm{n}$ | $-\varepsilon_\mathrm{n} + 2\varepsilon_\mathrm{n} + 2\varepsilon_\mathrm{n} - 4\varepsilon_\mathrm{n}$ |

Table: The same three energies in two accounts. In the last column each full place pays $2\varepsilon_\mathrm{n}$, and two full neighbours get $4\varepsilon_\mathrm{n}$ back.

The first number stands in all three rows, so it does not matter. What is left is a pull of $4\varepsilon_\mathrm{n}$ between two full neighbours, and a price of $2\varepsilon_\mathrm{n}$ for each full place in each of its four pairs, so $8\varepsilon_\mathrm{n}$ in all. This price is what the molecule gives up when it comes out of the store, a large vessel of gas. When the store is denser, the price is lower. At the price of $8\varepsilon_\mathrm{n}$ the full sheet and the empty sheet have the same energy, and neither of the two wins.

## Liquid and vapour {#sec:nei-liquid-vapour}

You know such a balance. When liquid and vapour stand together in a tube, no side wins (@sec:fug-flat-line). So a grid with the same energy for full and empty is a picture of the boiling line.

::: figure fig:nei-liquid-vapour {fig=p6-13-grid-as-liquid-and-vapour width=1}
A large grid at $kT = 2.0\,\varepsilon_\mathrm{n}$, read twice. Left: dark is full. Most places are full, and there are holes, as in a liquid. Right: the light squares of the left picture are now the full ones, drawn brown. Few places are full, one by one or in small drops, as in a vapour.
:::

Below the change the sheet has two answers. It can be nearly full, or nearly empty. The share of full places is
$$ \frac{1+m}{2}\ \text{in the liquid} \qquad\text{and}\qquad \frac{1-m}{2}\ \text{in the vapour.} $$ {#eq:nei-densities}
At $kT = 2.0\,\varepsilon_\mathrm{n}$ this is 0.956 and 0.044. The liquid is about 22 times as dense as the vapour. For carbon dioxide this is so at 250 K. When the grid gets warmer, more holes come into the liquid and more drops into the vapour. At the change both have one half, and nothing is left to tell them apart. That is how the line in the tube goes away. No molecule changes. The two crowds become alike.

And above the change? There is one fluid. You can make it denser or thinner little by little, and it never boils.

How good is this picture? It gets the main thing right: two arms that meet in a point. It gets other things wrong. Real molecules fly, and they do not sit on places. In the tube there are more than four neighbours, and there is space above and below. And look at the middle of the two densities. On the grid it is one half at each temperature. For carbon dioxide it falls from 0.59 g/cm³ at 220 K to 0.47 g/cm³ at the top [@nistgas2026]. Why this happens is a problem for you (@exr:nei-boiling-line).

## Places on a surface {#sec:nei-surface}

A gas above a solid sends molecules to its surface. Some stay, and each takes one place. Here the grid is no toy. A flat crystal face has places in rows.

Take the smallest case, a ring of four places, and count in full. Give a full place the factor $x$. It contains the pull of the surface and the density of the gas, and it grows in step with the pressure: twice the pressure, twice $x$. Give each pair of *full neighbours* one more factor $b$, the bonus. When full neighbours pull at each other, $b$ is larger than 1. When there is no pull, $b = 1$.

::: figure fig:nei-places {fig=p6-13-places-on-a-surface width=1}
All ways to fill a ring of four places. The columns have 0, 1, 2, 3 and 4 full places, with 1, 4, 4 + 2, 4 and 1 ways. A short thick line marks a pair of full neighbours.
:::

::: example ex:nei-surface-of-four (Filling with a bonus)
*Count.* No place full: 1 way. One full: 4 ways. Two full: 4 ways with neighbours and 2 ways across the ring. Three full: 4 ways, each with two pairs. Four full: 1 way with four pairs. So
$$ q = 1 + 4x + (4b+2)\,x^2 + 4b^2x^3 + b^4x^4. $$ {#eq:nei-surface}

*Half full.* At $x = 1/b$ the first and the last term are equal, and the second and the fourth one, too. So half of the places are full there.

*Four times the pressure.* Go from half of this $x$ to twice of it. The share $\theta$ of full places goes

| Bonus $b$ | from | to |
| ---: | ---: | ---: |
| 1 | 33 % | 67 % |
| 3 | 24 % | 76 % |
| 9 | 15 % | 85 % |

*Look back.* With a bonus the surface fills over a smaller range of pressure. At half filling and $b = 9$ the ring is empty in 30 % of the cases and full in 30 %. "Half full" then means: often all or nothing.
:::

::: figure fig:nei-fill {fig=p6-13-fill-the-surface width=1 interactive=p6-13-fill-the-surface}
The share of rings with 0, 1, 2, 3 and 4 full places, at half filling, for a bonus of 1, 3 and 9. In the moving figure you set the pressure and the bonus.
:::

When one full place makes it easier to fill the next one, we speak of **cooperativity**. B1 has met it in the blood, where four places take up oxygen (@def:hbn-cooperative-binding). There it was a measured number, and here you see what can stand behind it: a price between neighbours.

::: figure fig:nei-s-shaped {fig=p6-13-s-shaped-filling width=1}
The share of full places on the ring of four against the pressure, for a bonus of 1, 3 and 9. The pressure is measured from the one that fills half, and its scale goes in powers of ten.
:::

How large is such a bonus as an energy? A pull $\varepsilon$ gives $b = \mathrm{e}^{\varepsilon/(kT)}$. At 25 °C a bonus of 9 is $2.479\,\ln9 = 5.4$ kJ/mol. That is little beside a chemical bond, and enough to be seen.

A ring of four has no jump, and even a ring of a million has none. It is a row (@sec:nei-long-row). A large *surface* with a pull between its places has one. Below its $T_\mathrm{c}$ it goes at one pressure from nearly empty to nearly full. This is the change of the last section in its third dress.

::: check chk:nei-bonus-or-price
@fig:nei-check-bonus shows how three rings of four fill. In one, full neighbours pull at each other. In one, they push each other away. In the third they know nothing of each other.

1. Which curve is which?
2. The curve for the push has a flat part in the middle. Which ways does the ring have there?
:::

::: figure fig:nei-check-bonus {fig=p6-13-check-bonus-or-price width=0.9}
For @chk:nei-bonus-or-price. Three rings of four places that fill with growing pressure.
:::
