---
title: Crowded monomers
---

Put one methyl group on the right carbon atom of styrene, and its ceiling falls from 395 to 66 °C. A table with ceiling temperatures of pure monomers says so [@wikipediaceiling2026]. One small group costs more than 300 degrees. How can it do that?

::: figure fig:cei-two-groups {fig=m1-08-two-groups-in-the-way width=1}
Styrene and α-methylstyrene, each with its repeat unit. In styrene one carbon atom of the double bond has a group and the other has none. In α-methylstyrene the same atom has two groups.
:::

## Look at the chain, not at the monomer {#sec:cei-look-at-the-chain}

The monomer has no trouble with its two groups. It is flat, or nearly so, and there is room on both sides. The trouble starts in the chain. There, each second carbon atom carries both groups, and the next carbon atom with two groups is only one $\ce{CH2}$ away. The groups of neighbours press on each other, and nothing can move aside, for the units before and behind are just as full.

::: figure fig:cei-crowd {fig=m1-08-crowd-in-the-chain width=1}
Two short chains as models. Left, one methyl group on each second carbon atom, as in polypropylene. Right, two of them, as in the polymer of 2-methylpropene. The angle at the $\ce{CH2}$ between two of these atoms is 116 degrees on the left, already more than 109, and 124 degrees on the right. Calculated with a force field, for 2,4,6-trimethylheptane and 2,2,4,4,6,6-hexamethylheptane.
:::

The model on the right shows how the chain helps itself: it opens the angle at each $\ce{CH2}$ to 124 degrees, far from the angle of 109 that such an atom likes. A bent angle is stored energy. Each unit that joins must pay this into the chain, and the heat that comes out is smaller by the same amount.

::: example ex:cei-price-of-the-crowd (What the crowd costs in 2-methylpropene)
Roberts did this sum in 1950 [@roberts1950heats, pages 222 and 228]. From the heats of formation of small molecules one can calculate how much heat 2-methylpropene *would* give off if the groups did not touch: 19.2 kcal/mol. Measured were 12.8 kcal/mol in a solution.

The difference is 6.4 kcal/mol, or 27 kJ/mol. A third of the heat is spent on the crowd.
:::

He found the same share for all three crowded monomers of his list, 2-methylpropene, α-methylstyrene and the methacrylates: they give off about two thirds of what one would expect. And he saw that two units together feel nothing yet. The crowd begins with the third [@roberts1950heats, pages 228 and 229].

## From less heat to a lower ceiling {#sec:cei-less-heat}

The entropy of growth hardly asks about the groups (@sec:cei-size-of-the-loss). So the heat decides, and with less heat the two lines of @fig:cei-two-lines-cross meet earlier.

::: law law:cei-crowd (The crowd lowers the ceiling) {lean="none: a rule from experience"}
Two groups on the *same* carbon atom of the double bond lower the ceiling temperature. The larger the groups are, the lower it lies.
:::

::: example ex:cei-three-ceilings (Three ceilings from heat and entropy)
How far do the measured heats and entropies lead to the ceilings of the table? Take @eq:cei-ceiling for the pure liquid.

| Monomer | $-\Delta H$, kJ/mol | $-\Delta S$, J/(mol K) | computed, °C | table, °C |
| ------------------------ | ------------ | ------------ | ------------ | ------------ |
| styrene | 69.9 | 103.9 | 400 | 395 |
| methyl methacrylate | 54.4 | 119.9 | 181 | 198 |
| α-methylstyrene | 36.8 | 107.0 | 71 | 66 |

The three come out within 17 degrees, from calorimeters and nothing else. Nobody had to look at a living chain. For α-methylstyrene we took the smaller of the two heats in the table of 1950, the one for the longer chains. With the other, 42.3 kJ/mol, the ceiling would be 122 °C. So this agreement is partly luck.
:::

::: figure fig:cei-seven {fig=m1-08-seven-ceilings width=1}
Seven ceilings on one line, for the pure monomers. Full marks have one group or none on each carbon atom of the double bond, open marks have two groups on one of them. From a table in an encyclopedia that follows a textbook of 1999 [@wikipediaceiling2026].
:::

In @fig:cei-seven all the open marks but one lie on the left, below 200 °C. The exception is isoprene, with 466 °C. It has a methyl group beside a double bond, so by the rule it should lie low. But isoprene does not grow like the others. It has two double bonds, and the chain opens both of them and makes a new one in the middle. The atom with the methyl group is then flat, a $\ce{CH}$ and not another full carbon atom sits next to it, and the crowd is gone.

The table has an eighth entry, and it is outside of our picture: 1100 °C for tetrafluoroethene. *Four* groups, and the highest ceiling of all. A fluorine atom is hardly larger than a hydrogen atom, so four of them make no crowd. Count the size of the groups and not only their number.

This tells us why the ceiling is not low. It does not tell us why it is so high. With an entropy between −100 and −120 J/(mol K), a ceiling of 1373 K asks for 137 to 165 kJ/mol. The guess of @ex:cei-heat-from-bonds is 83. So with four fluorine atoms the bonds cannot be worth the same as the mean bonds of our guess. We have found no measured heat that is open to read, so we give none.

## Where the rule ends {#sec:cei-where-the-rule-ends}

Can you make the crowd so large that nothing grows? Yes. By experience a monomer with a group larger than methyl beside its second group becomes hard to polymerize at all. With ethyl in place of methyl in the methacrylates, the ceiling falls by another 150 °C or so [@lohmann2024].

The rule looks at one carbon atom only. If the two groups sit on *different* atoms of the double bond, the ceiling is not the only trouble. Then the living end has a hard time to come near, and growth is slow even far below the ceiling. Slow and impossible are not the same: a slow growth needs time, or a helper. An impossible one needs another temperature or another concentration.

::: check chk:crowded-monomers
1. Why do two groups on one carbon atom hurt the chain and not the monomer?
2. @fig:cei-check-order has two pairs of monomers. Which one of each pair has the lower ceiling?
3. A monomer gives off 60 kJ/mol, and its entropy of growth in the pure liquid is −110 J/(mol K). Where is its ceiling?
4. Why is it no surprise that the entropies in @ex:cei-three-ceilings differ much less than the heats?
:::

::: figure fig:cei-check-order {fig=m1-08-check-order-by-crowd width=1}
For the check question 2. Two pairs of monomers.
:::
