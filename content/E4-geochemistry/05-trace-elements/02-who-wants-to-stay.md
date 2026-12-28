---
title: Who wants to stay?
---

A crystal and a melt touch. An ion arrives at the border and has the choice. In the melt there is room for everybody. In the crystal there are seats, and each has a size and a charge. What decides?

## One mineral, one number {#sec:ppm-one-mineral}

The number is the partition coefficient, crystal over melt. In this volume it has the sign $D$, and the mineral stands beside it as an index: $D_\mathrm{ol}$ for olivine. The word *want* in the title is only a picture. An ion wants nothing. In a crystal seat of the wrong size the bonds are stretched or squeezed, and this costs energy.

People measure $D$ in two ways. They let a melt and its crystals stand in a furnace until nothing changes, cool them quickly and measure both. Or they take a lava that has frozen around its first crystals. Joseph Arth collected such pairs for basalts and similar rocks in 1976 [@arth1976]. We use his means.

| | Olivine | Orthopyroxene | Diopside | Plagioclase | Garnet |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Cerium | 0.0069 | 0.024 | 0.070 | 0.12 | 0.028 |
| Neodymium | 0.0066 | 0.033 | 0.12 | 0.081 | 0.068 |
| Samarium | 0.0066 | 0.054 | 0.18 | 0.067 | 0.29 |
| Europium | 0.0068 | 0.054 | 0.18 | 0.34 | 0.49 |
| Gadolinium | 0.0077 | 0.091 | 0.19 | 0.063 | 0.97 |
| Ytterbium | 0.014 | 0.34 | 0.16 | 0.067 | 11.5 |
| Lutetium | 0.016 | 0.42 | 0.13 | 0.060 | 11.9 |
| Strontium | 0.014 | 0.017 | 0.12 | 1.83 | 0.012 |

Table: Partition coefficients, crystal over melt, means from [@arth1976]. Orthopyroxene is the pyroxene without calcium, diopside is one with calcium, and plagioclase is the feldspar with calcium and sodium.

Read it along the rows and down the columns. Olivine has only small numbers. Its seats fit magnesium, and all guests of this table are much larger. Strontium has the charge of calcium and is not much larger, so plagioclase takes it up: 1.83 times as much as the melt. And at the lower end of the garnet column stand two numbers that are larger than all others. Keep them in mind for @sec:ppm-garnet.

::: figure fig:ppm-crystal-over-melt {fig=e4-05-crystal-over-melt width=1}
Cerium, europium and ytterbium in four minerals. The square is the mean, and the bar goes from the lowest to the highest measured pair. Data from [@arth1976].
:::

The bars of @fig:ppm-crystal-over-melt are long. For ytterbium in plagioclase the highest pair is 50 times the lowest. A coefficient depends on the temperature, on the pressure and on the recipe of crystal and melt. So a mean is a first guide and no constant of nature. We come back to this when we judge our model (@sec:ppm-what-it-does-not-say).

::: definition def:ppm-incompatible-element (Incompatible element) {concept=incompatible-element lean="none: a definition, with nothing to prove"}
An **incompatible element** is a trace element that the crystals of a rock take up less than the melt does, so $D < 1$. When $D$ is far below 1, nearly all of it goes into the first melt. An element with $D > 1$ is a *compatible* one. The word always belongs to an element *and* a set of minerals.
:::

Barium and rubidium are incompatible in mantle rock, and so is cerium. Uranium and thorium belong to them as well: no common mantle crystal keeps them. The opposite case is nickel. It has the charge of magnesium and nearly its size, so olivine takes it gladly.

## A whole rock {#sec:ppm-whole-rock}

A rock has several minerals, and each has its own number. What does the whole rock do? Take one gram of crystals, with the shares $x_1$, $x_2$, $x_3$ by mass. The first mineral holds $x_1 C_1$ of the trace, and $C_1 = D_1 C$, where $C$ is the content of the melt. Add up:
$$ C_\mathrm{s} = x_1D_1C + x_2D_2C + x_3D_3C . $$
Divide by $C$. The ratio of all crystals to the melt is
$$ D = x_1D_1 + x_2D_2 + x_3D_3 . $$ {#eq:ppm-bulk}
This is the *bulk* coefficient. It is a mean of the minerals, and each counts with its share.

::: example ex:ppm-bulk-d (Our mantle rock)
*Question.* The upper mantle is mostly olivine and pyroxene. Our model rock, the one of @sec:fdr-peridotite, has 57 percent olivine, 28 percent orthopyroxene and 15 percent diopside. What is $D$ for cerium and for ytterbium?

*Work.*
$$ D_\mathrm{Ce} = \qty{0.57}{}\times\qty{0.0069}{} + \qty{0.28}{}\times\qty{0.024}{} + \qty{0.15}{}\times\qty{0.070}{} = \qty{0.021}{} , $$
$$ D_\mathrm{Yb} = \qty{0.57}{}\times\qty{0.014}{} + \qty{0.28}{}\times\qty{0.34}{} + \qty{0.15}{}\times\qty{0.16}{} = \qty{0.127}{} . $$

*Check.* A mean must lie between the smallest and the largest value: 0.021 lies between 0.0069 and 0.070, and 0.127 between 0.014 and 0.34.

*What it means.* Both elements are incompatible. But the rock holds ytterbium six times as strongly as cerium. This difference is the whole secret of the opening question.
:::

::: figure fig:ppm-weights {fig=e4-05-weights-of-the-minerals width=1}
What each mineral adds to $D$ of ytterbium. More than half of the rock is olivine, and it adds only 6 percent of the coefficient. Computed with @eq:ppm-bulk.
:::

Look at @fig:ppm-weights. The mineral with the largest share does not decide. Three quarters of $D$ come from the orthopyroxene, which is little more than a quarter of the rock. So a rare mineral can rule a trace. With a few percent of garnet you will see this in its strongest form.

The same table gives $D$ of the other rare earths in our rock. You will need them again and again:

| | Ce | Nd | Sm | Eu | Gd | Yb | Lu |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $D$ | 0.021 | 0.031 | 0.046 | 0.046 | 0.058 | 0.127 | 0.146 |

Table: Bulk coefficients of the model rock with 57 percent olivine, 28 percent orthopyroxene and 15 percent diopside, computed from [@arth1976].

::: figure fig:ppm-check-stays {fig=e4-05-check-who-stays width=1}
Strontium in two rocks. Will it stay or go? Compute both $D$ with the table of @sec:ppm-one-mineral.
:::

::: check chk:ppm-who-wants-to-stay
1. Compute the two values that are missing in @fig:ppm-check-stays. In which rock is strontium incompatible?
2. The word *incompatible* stands beside the name of an element in many tables, without a mineral. What is missing?
3. Give two reasons, from size and charge, why cerium finds no good seat in olivine.
4. A rock has 1 percent of a mineral with $D_\mathrm{m} = 20$, and the other 99 percent have $D_\mathrm{m} = 0.01$. How large is $D$ of the rock? Which mineral decides?
:::
