---
title: A bill nobody prints
---

Where do 14.5 MJ go in a rod that you can hold with two fingers? We follow the metal from the beginning.

## From the ore to the rod {#sec:las-from-ore}

Aluminium does not lie in the ground as a metal. It lies there as an oxide, mixed with other oxides, in a reddish earth called bauxite. In the oxide each aluminium atom is held by oxygen, and it is held hard. You know the map of oxides from Volume P3 (@def:cou-ellingham). Iron stands high on it, and carbon can take its oxygen away in a hot furnace. Aluminium stands near the bottom. There carbon is not strong enough at any heat that a furnace can stand for long, and one needs an electric current.

The Department of Energy of the United States has counted the steps for the plants of the year 2003 [@doe2007]. The count is honest in one point where many are not: it includes the heat that is lost in the power plants which make the current.

::: example ex:las-from-ore (One kilogram, step by step)
*What you know.* The report gives the energy of each step for one kilogram of aluminium: 7.90 kWh for clean oxide from the ore, 5.96 for the blocks of carbon, 46.54 for the electric cell, 1.46 for casting the block. All together, with some small steps, it is 62.2 kWh [@doe2007]. How much is this in MJ, and which step takes the largest share?

*Plan.* One kWh is 3.6 MJ. Multiply each step.

*Do.* The steps have 28.4, 21.5, 167.5 and 5.3 MJ. The sum is $62.2 \times 3.6 = 224$ MJ. The share of the cell is $46.54/62.2 = 0.75$.

*Look back.* Three quarters of the energy go into the cell. This is the place where the oxygen leaves the metal. Digging, washing and casting are small beside it.
:::

::: figure fig:las-from-ore {fig=m3-14-from-ore-to-part width=1}
The steps from the ore to a rod, with the energy of each for one kilogram of aluminium. The widths are computed from a report on plants in the United States in 2003, with the losses of the power plants [@doe2007]. The short way below starts with scrap.
:::

The carbon blocks are eaten in the cell. They carry the oxygen away:

$$ \ce{2 Al2O3 + 3 C -> 4 Al + 3 CO2} $$

So part of the bill is a chemical one, and no engineer can bargain with it. The same report says how small the bill could be at best: about 6.0 kWh for each kilogram in the cell, which is 21.6 MJ [@doe2007]. With today's cells and power plants it is almost eight times as much.

Now look at the lower way in @fig:las-from-ore. Scrap is already metal. Its oxygen was taken off years ago, and it does not come back, except in a thin skin. Somebody only has to melt it. The report gives 2.81 kWh for this, or 10 MJ. This is 4.5 percent of the long way. *The energy did not stay in the metal as heat. It stays there as a metal that is not an oxide.*

## The energy behind a kilogram {#sec:las-one-kilogram}

::: definition def:las-embodied (Embodied energy) {concept=embodied-energy lean="none: a definition of a counted quantity, with nothing to prove"}
The **embodied energy** $H_\mathrm{m}$ of a material is the energy from fuels and power that is spent until one kilogram of it is ready, from the ground to the gate of the factory. We give it in MJ/kg. The energy behind a part of the mass $m$ is
$$ Q_\mathrm{make} = m\,H_\mathrm{m} . $$ {#eq:las-bill}
:::

The name is a little misleading. Most of this energy can never be taken out of the rod again (@mis:las-still-inside). It is like the hours that a teacher has put into you. They are gone, and still they are behind everything that you can do.

::: figure fig:las-energy-of-a-kilogram {fig=m3-14-energy-of-a-kilogram width=1}
The energy behind one kilogram of eleven materials, on a scale with powers of ten. The dots are for the materials as they are sold or made new, computed or counted in the sources [@wikipediaembodiedenergy2026; @nuss2014; @eslamifarsani2026; @epawarmconstruction2023].
:::

@fig:las-energy-of-a-kilogram runs from bricks with 6 MJ/kg to titanium with 703. Look at the order and ask your chemistry about it.

- *Brick and glass* come from earth and sand. They have their oxygen already and keep it. One only pays for the heat.
- *Steel* must lose its oxygen, but carbon can do this.
- *Aluminium, magnesium and titanium* hold their oxygen or chlorine so hard that current or another costly metal must take it away.
- *Plastic* is made of oil. Here the counting gets tricky. Does the oil *inside* the plastic belong to the bill, though nobody burned it?
- *Wood* grew in the sun, and the sun sends no bill. What stands in the number is sawing, drying and driving.

So the list is not a list of good and bad materials. It is, for a large part, a list of how hard an atom is to free.

## How far can you trust such a number? {#sec:las-trust}

You can measure a density at home with a kitchen scale. Nobody can measure an embodied energy. Somebody *counts* it, and each count has rules. @fig:las-how-far-to-trust shows what comes out for new aluminium when four groups count.

::: figure fig:las-how-far-to-trust {fig=m3-14-how-far-to-trust width=1}
One name and four numbers, all in MJ for one kilogram of aluminium. The bar shows the range that one of the sources gives itself. The dot at 155 is for metal that has a third of scrap in it [@wikipediaembodiedenergy2026; @epawarmpackaging2023; @nuss2014; @doe2007].
:::

Before you trust one, ask three questions.

1. *Where does the counting stop?* At the block of metal, or at the finished tube? With the lost heat of the power plants, or without? The highest number counts it [@doe2007]. In the lowest one two thirds of the power come from falling water, and falling water has almost no such loss [@epawarmpackaging2023].
2. *What is in the mix?* The 155 MJ/kg in our bill belong to aluminium with a third of recycled metal in it [@wikipediaembodiedenergy2026]. All new metal has more in the same count.
3. *Which year and which country?* In 1948 a typical cell took about 19 kWh for one kilogram. In 1999 it was about 13 [@doe2007].

The number for scrap has its doubt too. The study of 63 metals has 8.3 MJ/kg for aluminium from clean cuttings of factories and 23.8 for aluminium from old things [@nuss2014]. So scrap is not one thing. Ask which scrap.

The answers move the result by a factor of almost two. And still the numbers are of use. The factor between aluminium and steel is larger than the doubt, and so is the one between steel and wood. *A number with a doubt of 50 percent can decide between things that differ by a factor of ten.* It cannot decide between things that differ by ten percent, and somebody who tries this fools himself or you.

::: pitfall pit:las-two-lists (Two lists in one sum)
Do not take the aluminium from one list and the plastic from another. For PVC one source has 77.2 MJ/kg and another 36.6 [@wikipediaembodiedenergy2026; @epawarmpackaging2023]. The plastic is the same, so the rules must differ. One reason may be the oil inside it. In the pages that we read neither of the two says so. When you compare, take all numbers from one source, or say in the same breath that you did not.
:::

We keep this rule where we can. The poles are computed with one list, steel, aluminium and timber as they are sold. New metal against scrap comes from another list, the one of the Environmental Protection Agency of the United States, because it has both, counted by the same people: 134.6 MJ/kg for a new block of aluminium and 5.5 for one from scrap [@epawarmpackaging2023]. For structural steel it is 29.2 and 15.4 [@epawarmconstruction2023]. Why does scrap help steel so much less? It has the same reason as before. Iron gives its oxygen away for less, so there is less to save.

::: check chk:las-bill
1. @fig:las-check-cup shows the bill of a cup of stainless steel. We invented the cup and two of the lines. Which line is missing? Estimate it: 0.3 L of water is warmed by 30 K for each wash, once a day for ten years.
2. A paper cup has 10 g. Take 43 MJ/kg for the paper. After how many uses is the *making* of the steel cup paid?
3. A friend says: "Glass has 15 MJ/kg and aluminium 155, so a glass bottle has less energy behind it than a can." What do you ask him?
:::

::: figure fig:las-check-cup {fig=m3-14-check-bill-of-a-cup width=1}
The bill of an invented cup with a mass of 200 g. The line for the metal is computed with 56.7 MJ/kg for stainless steel [@wikipediaembodiedenergy2026], and the two other numbers are invented. One line is missing.
:::
