---
title: Down with the plate
---

A shell of a plankton cell is smaller than a grain of flour, and it weighs nearly nothing. In a hundred million years enough of them fall on one place to make a layer of white mud, hundreds of metres thick. Then the floor under it moves to the edge of a continent and dives. What does a plate take along, and how much of it comes back?

## The load {#sec:lng-load}

The floor of the oceans does not get old. Its oldest large pieces are 180 to 200 million years old, while the continents have rocks of billions of years [@wikipediaoceaniccrust2026]. The reason is that the floor goes down again. At a deep trench it bends and slides under another plate. This is called *subduction*.

A plate that dives carries carbon in three layers.

::: figure fig:lng-slab-cut-open {fig=e4-13-slab-cut-open width=1}
The upper part of a plate and its load of carbon. The ranges are computed by Kelemen and Manning from samples of many places [@kelemen2015]. The thicknesses are those of a model plate [@tian2019].
:::

The mud on top is the part that you would expect. It has shells, and it has black remains of life. But the basalt below carries more. Sea water runs through its cracks for millions of years, and calcite grows in them. The top of the mantle has a little, too. Together they make 40 to 66 million tonnes of carbon a year. Other authors come to 114 as the highest value.

That sounds like much. It is about 0.4 to 1.1 percent of what people bring into the air in one year.

## Three ends for a shell {#sec:lng-three-fates}

What happens to a shell at the trench? There are three answers, and each of them is true for a part.

::: figure fig:lng-three-fates {fig=e4-13-three-fates width=1}
Three ends for the carbon of a plate. Nobody has seen any of them below the first few kilometres.
:::

*Scraped off.* The land works like the blade of a plough. A part of the mud stays at the edge and piles up into a wedge [@wikipediasubduction2026]. It has not left the surface at all, and one day rain will dissolve it.

*Back up.* Deeper down, hot water and melt leave the plate and take carbon along. Some of it reaches a volcano and becomes gas. Some of it does not get so far. It meets cooler rock on its way, turns into carbonate again and stays stuck in the plate above. How much gets stuck is one of the open questions: Kelemen and Manning write between nothing and 47 million tonnes a year.

*On down.* The rest goes into the deep mantle. It may come up again under a ridge or an ocean island, in hundreds of millions of years, or much later.

Which share takes which way? Older reviews say that about half goes on into the deep mantle. Kelemen and Manning say that it may be next to nothing, and a model of the chemistry in a plate lets 80 to 100 percent pass beyond 200 kilometres [@tian2019]. These answers do not fit together. The authors know it, and they say how uncertain their numbers are.

## Where the stone gives up the gas {#sec:lng-turns-round}

Limestone and silica do nothing together on a beach, not in a million years. In the depth they react. You can compute why, with a table of Gibbs energies.

::: example ex:lng-the-reaction-turns-round (The reaction turns round)
*Question.* At which temperature does @eq:lng-net change its direction, if the carbon dioxide has a pressure of 1 bar?

*Work.* At 25 °C the energies of formation in kJ/mol are $-1549.0$ for the silicate, $-394.4$ for the gas, $-1128.5$ for calcite and $-856.3$ for quartz [@robie1995]. Products minus starting materials:
$$ \Delta G = (-1128.5-856.3)-(-1549.0-394.4) = \qty{-41.4}{kJ/mol} . $$
Limestone and silica win. At 500 K the same sum gives $-9.1$, and at 600 K it gives $+6.6$. On a straight line between them it is zero at 558 K, which is 285 °C. Above that the gas wins.

*Check.* Another way uses enthalpy and entropy. The reaction frees 89.8 kJ/mol of heat at 25 °C. With $\Delta G = \Delta H - T\,\Delta S$ the entropy is $(-89.8+41.4)/298 = \qty{-0.162}{kJ/(mol.K)}$, and $T = 89.8/0.162 = 553$ K. That is 5 K beside the first answer, because the entropy changes a little with the temperature.

*What it means.* A gas has much entropy, and a solid has little. Where it is cool, the energy decides, and the gas goes into the stone. Where it is hot, the entropy decides, and it comes out again.
:::

One bar is the pressure of the air above us. In a plate there is more. The gas can only form a bubble if it presses as hard as the rock around it, so what counts is the pressure of carbon dioxide that the three solids can hold:
$$ p = \mathrm{e}^{\,\Delta G/RT} \ \text{bar} . $$ {#eq:lng-pressure}

::: figure fig:lng-turning-reaction {fig=e4-13-line-of-the-turning-reaction width=1}
The pressure of carbon dioxide over limestone, silica and the silicate. Above the line the gas goes into the stone, below it the stone gives up the gas. Computed from [@robie1995] with @eq:lng-pressure for an ideal gas.
:::

Read three points. At 25 °C the line is at $\qty{6e-8}{bar}$. The air has 7500 times as much carbon dioxide, so at the surface silicates turn into limestone. It takes long, but it goes in this direction. At 285 °C the line passes 1 bar. At 527 °C it is at 270 bar.

Now go down. Ten kilometres of rock press with some 2700 bar. At 527 °C the gas can only reach a tenth of it. So dry limestone with sand would still be limestone, even there. Then why does any gas come out at all? Because of water. If water flows through the rock, the carbon dioxide does not need a bubble of its own. It dissolves, the water carries it away, and the reaction goes on, as each reaction does whose product is taken away. So the question "how much carbon comes back?" becomes "how much water comes through?".

## Water goes down, too {#sec:lng-water-goes-down}

A plate that dives is wet in two ways. Water sits in pores between the grains, and water sits in minerals. Clay has it, and serpentine has it. Serpentine grows where sea water meets the olivine of the mantle:
$$ \ce{Mg3Si2O5(OH)4 -> Mg2SiO4 + MgSiO3 + 2 H2O} . $$ {#eq:lng-serpentine}
This is the way back, in the heat. One mole of serpentine weighs 277 g, and 36 g of it are water. That is 13 percent. A dry-looking green stone takes one eighth of its mass in water down with it.

::: figure fig:lng-water-goes-down {fig=e4-13-water-goes-down-too width=1}
Water on its way down. It leaves the pores first, then the clay, and serpentine holds it longest. About 100 kilometres down it reaches hot rock, and the rock melts.
:::

The pores and the clay are empty soon, still near the trench. Other minerals hold on until the plate is about 100 kilometres deep. There the water rises into the hot rock above and lowers its melting temperature (@def:fdr-partial-melting). Melt collects and rises, and at the surface stands a row of volcanoes, side by side and all at about the same distance from the trench. The row is a map of the place where the water leaves.

The temperature of the plate matters most. A young plate is warm, it gives its water early and with it more of its carbon. An old plate is cold, and it holds both. In the model, a plate of 60 million years keeps nearly all its carbon dioxide and 93 percent of its water down to 200 kilometres. A plate with much serpentine keeps less: as little as 80 percent of the carbon and 21 percent of the water, because water that comes from below washes the carbon out of the layers above it. The authors add that their numbers are likely too high, because real water flows in channels and not evenly.

::: figure fig:lng-check-plates {fig=e4-13-check-shell-in-the-slab width=1}
Three plates go down. Which of them feeds the volcano best?
:::

::: check chk:lng-down-with-the-plate
1. Fill the empty columns of @fig:lng-check-plates with "stays" or "leaves", and the last one with "much" or "little".
2. Name three things that can happen to a shell on a plate that dives.
3. Marble is limestone that was hot under pressure and did not lose its gas. Where in @fig:lng-turning-reaction was it, above the line or below? What must have been missing?
4. Use @fig:lng-turning-reaction. Some $\ce{CaSiO3}$ lies in air with 0.0004 bar of carbon dioxide at 200 °C. In which direction can the reaction go?
:::
