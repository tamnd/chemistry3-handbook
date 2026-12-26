---
title: A tree with a thousand ends
---

An animal has a store of glucose too. It is called *glycogen*, and it lies in the liver and in the muscles. A liver of 1.5 kg can hold 100 to 120 g of it [@wikipediaglycogen2026]. The links along the chains are α-1,4, as in starch. But glycogen is no long coil. It is a tree.

## Why not one long chain? {#sec:swe-why-branch}

Think of a chain of 50,000 units in one line. Enzymes that build it up or take it down work at the ends. One end is the open end, and there the store hangs on a protein. So for a single chain there is one place to work at. If a muscle needs a thousand glucose units at once, it would have to wait for one enzyme to do a thousand steps, one after the other.

Now cut the chain into 4000 pieces, and join each piece to another one from the side. The store has the same mass, and it has thousands of ends. Thousands of enzymes can work at the same time. The side joint is the α-1,6 link: the first unit of a branch sits on carbon 6 of a unit in the stem.

::: figure fig:swe-tree {fig=b1-10-glycogen-tree width=1}
The first six tiers of a tree of glycogen. Each short line is a chain of about 13 units. Every chain inside carries two branches. In the middle sits the protein with which the tree begins. The outer ends, with dots, are where glucose is added and taken away.
:::

The rule of @fig:swe-tree is simple. A mean chain has 13 units, and each chain carries two others, except the outermost ones [@liuglycogen2021]. Each new layer of chains is a *tier*. So the number of chains doubles from tier to tier: 1, 2, 4, 8 and so on.

## Count the ends {#sec:swe-count-ends}

::: example ex:swe-tree (Twelve tiers)
**How many chains, ends and glucose units has a tree with 12 tiers?** *Each chain has 13 units and carries two chains, except in the last tier.*

*The last tier.* It has $2^{11} = 2048$ chains.

*All tiers.* $1 + 2 + 4 + \dots + 2048$. Add 1 to this sum, and it folds up: $1 + 1 = 2$, $2 + 2 = 4$, up to $2048 + 2048 = 4096$. So the sum is $4096 - 1 = 4095$ chains.

*Units.* $4095 \times 13 = 53{,}235$. As a mass this is $53{,}235 \times 162.14 = 8.6$ million g/mol.

*Ends.* Every chain has one outer end, but the enzymes that shorten chains reach best the ones of the last tier. There are 2048 of them.

*Check.* A review of the measurements has about 55,000 units for the full particle, and a diameter of 42 nm [@liuglycogen2021]. Our number is 3 percent below that. The mean chain is not exactly 13 units long, so more agreement would be luck.
:::

::: figure fig:swe-ends {fig=b1-10-ends-count width=1}
What each tier adds. The dots are the outer chains, on the left scale with steps of ten. The line below shows the part of all chains that lies in the last tier. It falls to one half and stays there. So one more tier always doubles the store.
:::

Look at the lower line of @fig:swe-ends. In a big tree half of all chains lie in the outermost tier. So half of the whole store, about 26,600 units, is within 13 steps of an end. This holds for a tree with 8 tiers as it does for one with 12. In a line of 53,235 units only the last 13 would be that near.

## Why the tree stops {#sec:swe-tree-stops}

If each tier doubles the store, why not 20 tiers? Because space does not double with it. The chains grow outward, and each tier makes the radius larger by the same step. A radius of 21 nm for 12 tiers gives 1.75 nm for each. This fits our coil: 13 units of it are $13 \times 1.33 = 17$ Å long. So each tier doubles the units, and it does not double the volume.

Let us see how full the ball of 12 tiers is. It has a mass of $8.6 \times 10^6/(6.02 \times 10^{23}) = 1.4 \times 10^{-17}$ g. A ball of 42 nm has a volume of $3.9 \times 10^{-17}$ cm³. So there are 0.37 g of sugar in each cubic centimetre, on average. Most of it lies near the outside, where the chains are. A thirteenth tier would double the mass, and the ball would grow by only 27 percent in volume. That is 0.58 g on average, and more at the outside. An enzyme that must reach a chain end has no room there. A model from the measured numbers puts the limit at 12 tiers [@liuglycogen2021].

Real trees are mostly smaller. Their mean diameter is about 20 nm [@liuglycogen2021]. With our step this is a tree of about six tiers, and it can still grow. This model is a neat one, with the same length for each chain. In a real particle the chains have many lengths, and the branches are not placed so regularly.

## Sugar on the outside {#sec:swe-sugar-coat}

Not all sugars in a cell are a store. Many proteins on the outside of a cell carry short branched chains of sugar, of about ten units. In such a protein, a *glycoprotein*, the sugar can be 1 percent of the mass or 70 percent [@wikipediaglycoprotein2026]. The most common place for such a chain is the side chain of asparagine, two places before a serine or a threonine. The first unit there is a glucose with a $\ce{-NH-CO-CH3}$ group at carbon 2, linked by a β link [@wikipedianlinked2026]. All sugars on the outside of a cell together make a coat. In a blood vessel this coat was seen 50 to 100 nm thick in one kind of picture, and more than ten times as thick in another one [@wikipediaglycocalyx2026]. A soft wet coat is hard to measure.

::: figure fig:swe-coat {fig=b1-10-sugar-coat width=1}
A piece of the outside of a cell, 3 million times larger than in life. The membrane is 4 nm thick. Two proteins stand in it, and each carries short chains of sugar. One hexagon is one unit of 0.5 nm. The number and the places of the chains are invented for this page.
:::

What are they good for? They hold water, they keep other cells at a distance, and they are a sign that other molecules can hold on to. Section 1 has shown how much a single group can mean. The blood groups A and B are a case. Both have the same short chain on the red cells. At its end, A has a galactose with a $\ce{-NH-CO-CH3}$ group at carbon 2, and B has a plain galactose with OH there [@wikipediaabo2026]. That is one group on one sugar out of many. The proteins of the immune system that hold on to A do not hold on to B. Which blood is safe for a person is a matter for a hospital, and not for a drawing.

Remember the eleven ways to join two units. A chain of ten sugars of four kinds, with branches, has more forms than anyone can list. A cell can use such chains as signs, because there are so many. How it reads them is a field of research today.
