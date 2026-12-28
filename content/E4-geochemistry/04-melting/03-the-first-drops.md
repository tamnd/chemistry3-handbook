---
title: The First Drops
---

Diopside and anorthite do not let each other in. Many minerals do. In olivine magnesium and iron share the same places, and in plagioclase calcium and aluminium take the place of sodium and silicon. Such crystals are *solid solutions* (@def:fex-solid-solution). They have no lowest point. What does their map look like?

## A loop instead of a point {#sec:fdr-loop}

One end of the plagioclases is albite, $\ce{NaAlSi3O8}$, and it melts at 1118 °C. The other end is anorthite, and in this set of measurements it melts at 1553 °C. Bowen melted powders of known recipes, held them at one temperature, and looked at which crystals had formed [@wikipediabowenseries2026]. @fig:fdr-loop has his map, as a report of 1964 prints it [@morey1964, page L89].

::: figure fig:fdr-loop {fig=e4-04-loop-of-a-solid-solution width=1}
The melting map of plagioclase, dry and at the pressure of the air. The upper line is the melt, the lower line the crystals beside it. The points are read from a printed figure, to about 5 degrees.
:::

The upper line is the liquidus and the lower one the solidus, and between them lies a loop. A horizontal line cuts it twice. The left cut is the melt and the right cut the crystal, *at the same temperature and side by side*. They never have the same recipe, except at the two ends.

And the melt always lies on the side of the end that melts lower. The atoms that leave a crystal more easily are the first to go. In plagioclase these are sodium and silicon, and in olivine it is iron. Pure magnesium olivine melts at 1890 °C and pure iron olivine at 1205 °C [@morey1964].

Now take a rock of plagioclase with 40 percent of anorthite. It starts to melt at 1230 °C. The first drop has 8 percent. At 1420 °C the last crystal goes, and it has about 75 percent. @fig:fdr-first-last shows the three side by side.

::: figure fig:fdr-first-last {fig=e4-04-first-melt-last-crystal width=1}
The first melt, the rock and the last crystal of a plagioclase with 40 percent of anorthite. All three come from the same powder.
:::

::: example ex:fdr-loop-lever (A lever in the loop)
*How much of this rock is liquid at 1350 °C?*

The horizontal line at 1350 °C cuts the loop at 23 percent (melt) and at 64 percent (crystals). The rock has 40. With @eq:fdr-lever

$$ F = \frac{40 - 64}{23 - 64} = \frac{24}{41} = \qty{0.59}{} . $$

*What does this mean?* The lever does not mind that the crystals change, too. But for the crystals it is hard work. When the rock warms from 1300 to 1350 °C, each crystal must go from 54 to 64 percent of anorthite, all the way through to its centre. For this atoms have to move through a solid. In a real rock there is often no time for it, and then the crystal shows rings, with an old recipe inside and a new one outside.

*Test it.* Anorthite in the melt: $0.59 \times 23 = 13.6$. In the crystals: $0.41 \times 64 = 26.2$. Together 39.8, and the rock has 40.
:::

## In which direction? {#sec:fdr-which-way}

We have two maps now, and one rule for both. *The first melt goes towards the side where the melting is lowest.* In a solid solution this is the end that melts lower. In a pair of minerals that do not mix, it is the lowest point.

Be careful with the second case. Our rock with 20 percent of anorthite gives a first melt with 36 percent. So the melt is richer in anorthite, the mineral that melts *higher* by itself. It would be wrong to say that "the one that melts easily goes first".

For the mantle this means the following. Its first melt takes more from the pyroxene with calcium and from the mineral with aluminium, and less from olivine. Compared with the rock it is much richer in calcium, aluminium and sodium, a little richer in silicon, and much poorer in magnesium. This is a basalt.

::: definition def:fdr-partial-melting (Partial melting) {lean="none: a definition of words, with nothing to prove"}
In **partial melting** only a part of a rock becomes liquid, and the melt is parted from the crystals that stay. The melt and the rest have different recipes, and neither has the recipe of the rock. The share $F$ says how much has melted: 0 is all solid, 1 is all liquid.
:::

## A rock in the freezer {#sec:fdr-salt-ice}

You can watch this at home, with a rock that melts at 0 °C. Water with a little salt freezes to a block. Ice is one of its minerals. The salt has no place in it (@sec:osm-how-much-ice), so it sits in tiny pockets and channels of strong brine between the crystals. Now let the block thaw. What runs out first?

::: figure fig:fdr-salt-ice {fig=e4-04-salt-leaves-first width=1}
A block of frozen salt water with food colour, on a filter. The first drops are dark and salty, the last ones pale. The ice that stays has lost its colour.
:::

::: example ex:fdr-salt-ice (Salt in the first tenth)
*A cup holds 5 g of salt in 245 g of water. It freezes, and then it slowly thaws. How strong is the melt when a tenth of the block is liquid?*

The block has $5/250 = 2$ percent of salt. The ice holds none. So all 5 g are in the melt, and the melt weighs 25 g:

$$ w_\text{melt} = \frac{5}{25} = 20\ \text{percent} . $$

It is ten times the strength of the cup. When a fifth is liquid, it is 10 percent, and at a half 4 percent. In general $w_\text{melt} = w_\text{rock}/F$. This is @eq:fdr-lever with $w_\text{cryst} = 0$.

*What does this mean?* If you take the melt away after the first tenth, you have a small cup of strong brine and a large block of nearly pure ice.

*Test it.* A brine with 20 percent freezes at about −17 °C [@hall1928]. So in a freezer at −18 °C this block is *still not solid*. The lever says that 9.5 percent of it are liquid. The dark drops are there before you begin to thaw.
:::

## Drop by drop {#sec:fdr-drop-by-drop}

In the example the melt stayed with the ice. In the mantle, and in your filter, it runs away. This makes a difference. If the first tenth leaves with all of the salt, the second tenth has none.

Real drops are not that clean. Some brine clings to the ice, as water clings to a comb. Say that in each step 25 g of melt run off and $h$ grams stay behind, clinging, and that they mix with the new melt. Then each tenth carries away the part $25/(25+h)$ of the salt that is still there. @fig:fdr-tenths shows what comes out.

::: figure fig:fdr-tenths {fig=e4-04-first-tenth-second-tenth width=1 interactive=first-tenth-second-tenth}
Salt in each tenth of the melt, computed for 25 g of brine that cling to the ice. The dashed line is the whole cup. On the web you choose how much clings, and you can write your own row beside it.
:::

With 25 g clinging, the tenths have 10, 5, 2.5 and 1.25 percent. The first one is five times as strong as the cup, and from the fourth on the melt is purer than the cup. With nothing clinging it is 20, 0, 0, 0. The truth lies somewhere between, and in @lab:fdr-first-drops you can find out where, with colour and a teaspoon.

Now change the words. For *salt* say uranium, barium or cerium. For *ice* say olivine and pyroxene. These atoms are too large or carry too much charge, and no crystal of the mantle wants them. So they go with the first drops, up into the crust, and the mantle that stays behind is poor in them. This is a large part of the reason why the crust has 34 times as much uranium, for each part of aluminium, as the material of the Earth (@sec:gds-kept-and-lost). Chapter 5 makes it into a tool.

::: check chk:fdr-richer-or-poorer
@fig:fdr-check-direction lists four solids that begin to melt.

1. Say for each whether the first drop is richer or poorer in the named substance than the solid.
2. For which of them is the answer *neither*?
3. In one of them the first drop is richer in the substance that melts higher by itself. How can this be?

::: figure fig:fdr-check-direction {fig=e4-04-check-richer-or-poorer width=1}
Four solids and one substance in each of them, for the check.
:::
:::

You can now say what is in the first melt. *But who heats the mantle? There is no fire down there.*
