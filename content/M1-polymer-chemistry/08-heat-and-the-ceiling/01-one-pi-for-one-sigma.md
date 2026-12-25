---
title: One pi for one sigma
---

A tank of styrene that turns into polystyrene gets hot. Nobody has put this heat in. It comes from the growth itself: each unit that joins a chain gives off a little of it, and in a tank there are more units than anybody can count.

You can see where it comes from when you compare the bonds before and after. The monomer has a double bond between two carbon atoms, a sigma bond and a pi bond. In the chain the pi bond is gone, and the two carbon atoms are joined only by the sigma bond. In its place there is a new sigma bond, to the next unit.

::: figure fig:cei-three-views {fig=m1-08-three-views-acrylic width=1}
Acrylic glass in three views. You see a clear block. You imagine a chain with two groups on each second carbon atom. You write the repeat unit between brackets. The balls of the chain stand for units and not for atoms.
:::

## Two bonds and a guess {#sec:cei-two-bonds}

So growth is a trade: one pi bond for one sigma bond. Which of the two is worth more?

The energy of a bond, taken as a mean over many molecules, is 83 kcal/mol for $\ce{C-C}$ and 146 kcal/mol for $\ce{C=C}$ [@bondenergies2026]. In our unit these are 347 and 611 kJ/mol. A double bond is therefore *less* than two single ones. The second half of it, the pi bond, is worth only $611 - 347 = 264$ kJ/mol, and the new single bond is worth 347.

::: figure fig:cei-pi-becomes-sigma {fig=m1-08-pi-becomes-sigma width=1}
The trade in energies. To open one pi bond costs 264 kJ/mol, and one new sigma bond gives 347 kJ/mol back. Computed from mean bond energies.
:::

::: example ex:cei-heat-from-bonds (The heat of growth from two numbers)
How much heat does a mole of double bonds give off when it becomes a chain?

One $\ce{C=C}$ disappears and two $\ce{C-C}$ take its place: the one that is left between the two atoms, and the one to the neighbour. So
$$ \Delta H \approx E(\ce{C=C}) - 2E(\ce{C-C}) = 611 - 2 \times 347 = \qty{-83}{kJ/mol}. $$ {#eq:cei-heat-from-bonds}
The minus sign says that the heat goes out. No other bond has changed its kind, so nothing else enters the sum.

With kilocalories you get $146 - 166 = -20$ kcal/mol, or $-84$ kJ/mol. The two differ only in the rounding.
:::

This is a rough guess, and it knows nothing about the monomer. For ethene, for styrene and for acrylic glass it gives the same 83 kJ/mol. You will see that this is wrong, and the way in which it is wrong is the most useful part of it.

## What the instrument says {#sec:cei-what-the-instrument-says}

In 1950 Donald Roberts at the National Bureau of Standards in Washington put the published heats together in one table [@roberts1950heats]. Some of them came from a calorimeter in which the monomer turned into polymer. Others came from the heats of combustion of the monomer and of the polymer: burn both, and the difference is the heat of the step between them. This is the law of Hess at work (@law:hea-hess in P3).

::: figure fig:cei-heats {fig=m1-08-heats-of-eight-monomers width=1}
The heat that eight monomers give off when they join a chain, for one mole of units. Measured, from the table of 1950 [@roberts1950heats, pages 222 to 224]. The dashed line is the guess of @ex:cei-heat-from-bonds. The two marks of α-methylstyrene belong to short chains with means of 15 and of 7.5 units. The value for propene was taken at −74.5 °C.
:::

Look at the lower end first. Styrene gives 69.9 kJ/mol and methyl methacrylate gives 54.4. The guess from two bonds says 83. For α-methylstyrene hardly half of the guess is left. All these monomers open the same pi bond and close the same sigma bond. So the missing heat is not in these two bonds, and we have to look for it at the groups beside them. @sec:crowded-monomers does this.

The monomers stand here only as numbers in a table. Several of them are poisons, and only a plant works with them. The finished plastic is another substance.

::: figure fig:cei-estimate-and-measure {fig=m1-08-estimate-and-measure width=1}
Guess and measurement side by side. The last column is the heat that the guess promises and that does not come. The values are measured [@roberts1950heats], the differences are computed.
:::

For ethene the state matters. When the gas becomes the solid polymer, 106.3 kJ/mol come out [@roberts1950heats, page 222]. This is more than the guess. But a part of this heat has nothing to do with bonds: a gas that becomes a solid gives off heat too. If both are taken as gases, the same table has 93.3 kJ/mol, from a calculation. The mean energies of @eq:cei-heat-from-bonds were made for gases, and against this number the guess is 10 kJ/mol too low.

::: pitfall pit:cei-per-mole-of-what (Per mole of what?)
A heat of growth is counted for one mole of *units*, not for one mole of chains. A chain with 1000 units has given off its heat 1000 times. For one mole of such chains the heat would be 70,000 kJ, and nobody writes it like this. When you compare two papers, look also at the states, as "liquid to solid" and "gas to gas" are different numbers.
:::

## A warning in numbers {#sec:cei-a-warning}

What does 70 kJ/mol mean in a tank? A growth that gets warm goes faster, a growth that goes faster gives more heat in a second, and so it can run away. Plants fear this. The next number is a warning. It is a computed end without boiling, without cooling and without loss, and it is not something that anybody lets happen.

::: example ex:cei-heat-without-cooling (If no heat could leave)
Pure liquid styrene at 25 °C turns wholly into polystyrene, and all the heat stays inside. How hot does it get?

The heat is 69.9 kJ for one mole of units. It must warm the polymer that has formed. How much polystyrene takes up has been measured and put into a table: from 25 °C to 327 °C one mole of units takes up $81.1 - 19.4 = 61.7$ kJ [@gaur1982styrene, page 323]. So at 327 °C there are still 8 kJ left over.

The liquid would get hotter by more than 300 K. Long before this the monomer boils, and its vapour burns.
:::

That is why no plant lets a large mass of pure monomer grow without a way out for the heat. They let it grow in small drops with water around them, or in a thin film, or they feed the monomer slowly, so that there is never much of it at one time. Each of these is a way to keep heat and surface together. No one of them is a thing for a kitchen or a school.

::: figure fig:cei-hazard {fig=m1-08-heat-of-growth-is-a-hazard width=1}
Why cooling is a race. Heat is made everywhere in the mass, and it can leave only through the wall. When the vessel gets twice as wide, it holds eight times as much heat, and its wall is only four times as large. Computed for a cube.
:::

On 31 January 2006 a plant in Morganton, North Carolina, lost this race. It made additives for paint from acrylic monomers, and on this day it wanted a slightly larger batch than its recipe gave. The heat came out more than twice as fast as usual, and this was faster than the condenser could carry it away. Vapour of the solvent left the reactor and exploded. One worker died and 14 were injured. The investigators found that basic safeguards against such a runaway were missing [@csb2007].

::: check chk:one-pi-for-one-sigma
1. A pi bond becomes a sigma bond. Which one is worth more, and what happens to the difference?
2. Look at @fig:cei-check-which-gives-more. Which of the two monomers gives off more heat for one mole of units, and why does the guess of @ex:cei-heat-from-bonds not help you?
3. A chain has grown from 500 to 1000 units. How many times has the heat of one step come out?
4. Why does a large tank get hotter than a small bottle with the same liquid?
:::

::: figure fig:cei-check-which-gives-more {fig=m1-08-check-which-gives-more width=1}
For the check question 2. Two monomers. They differ in one methyl group.
:::
