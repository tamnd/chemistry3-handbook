---
title: Out of the fire
---

One chemical reaction was known long before anybody wrote [@wikipediacalciumoxide2026]. People laid limestone on a fire, waited for days, and took out a white lump that was lighter and looked nearly the same. With water the lump fell to a powder and gave off heat. Mixed with sand and spread on a wall, it became stone again. Lime was used for building more than 9000 years ago [@wikipediaalkalineearthmetal2026]. What happened in the fire?

## A stone in three steps {#sec:ear-three-steps}

@fig:ear-lime-cycle follows one stone round.

::: figure fig:ear-lime-cycle {fig=i1-06-lime-cycle width=1}
From limestone to lime, to slaked lime and back. At each arrow stand the heat of the step and what comes in or goes out.
:::

The three steps are these, with their heats at 25 °C from [@wagman1982]:
$$ \ce{CaCO3(s) -> CaO(s) + CO2(g)}, \qquad \Delta H = \qty{+178.3}{kJ/mol}, $$ {#eq:ear-burn}
$$ \ce{CaO(s) + H2O(l) -> Ca(OH)2(s)}, \qquad \Delta H = \qty{-65.2}{kJ/mol}, $$ {#eq:ear-slake}
$$ \ce{Ca(OH)2(s) + CO2(g) -> CaCO3(s) + H2O(l)}, \qquad \Delta H = \qty{-113.2}{kJ/mol}. $$ {#eq:ear-harden}

Add the left sides and the right sides. Everything cancels, and nothing is left. The heats must cancel too, and they do, apart from 0.1 that comes from rounding. What the fire put in comes out again: a good third with the water and the rest in the wall.

The names are old. $\ce{CaO}$ is lime, or quicklime, and $\ce{Ca(OH)2}$ is slaked lime. Quicklime is no thing for a kitchen. It takes the water out of skin and eyes and heats up as it does so, and slaked lime is strongly alkaline. So you follow this stone on paper.

::: misconception mis:ear-lime-burns (Burning lime is not burning)
"Lime is what you get when limestone burns." The old word for the work is even *lime burning*. But burning means that a substance joins with oxygen. @fig:ear-lime-burns shows the test, and it is a scale. Magnesium that burns becomes heavier. Limestone becomes lighter by 44 percent, because a gas leaves it. The fire in @sec:ear-three-steps gives only heat, and the oxygen of the air does nothing to the stone. We know of no study that counts how many people think otherwise.
:::

::: figure fig:ear-lime-burns {fig=i1-06-misconception-lime-burns width=1}
Left, the wrong picture: oxygen goes into the stone. Right, what the scale says: carbon dioxide goes out of it.
:::

## Where the gas wins {#sec:ear-gas-wins}

Burning lime costs 178.3 kJ/mol. The reaction goes uphill, and it runs all the same if it is hot enough. The reason is the gas. A mole of carbon dioxide set free is a large gain in entropy, and heat makes this gain count more.

::: derivation der:ear-lime-temperature (At which temperature does the stone give way?) {lean="none: a computation that takes the heat and the entropy as constant"}
A reaction can run when its Gibbs energy is negative. With $\Delta H$ and $\Delta S$ taken from 25 °C and held constant,
$$ \Delta G = \Delta H - T\,\Delta S. $$

The entropies of $\ce{CaO}$, $\ce{CO2}$ and $\ce{CaCO3}$ are 39.75, 213.74 and 92.9 J/(mol K). So
$$ \Delta S = \qty{39.75}{} + \qty{213.74}{} - \qty{92.9}{} = \qty{+160.6}{J/(mol.K)}. $$
Nearly all of it is the gas. The two solids almost cancel.

$\Delta G$ is zero when both terms are equal:
$$ T = \frac{\Delta H}{\Delta S} = \frac{\qty{178300}{J/mol}}{\qty{160.6}{J/(mol.K)}} = \qty{1110}{K}, $$
that is 837 °C. At this temperature the gas over the stone has a pressure of 1 bar.
:::

Measured is about 900 °C [@wikipedialimekiln2026]. Our line is 60 degrees too low, since the heat of a reaction is not the same at 25 °C and in a kiln. For one line on a sheet of paper this is a good result.

Now do the same for the other three metals. @fig:ear-gas-wins has the four lines.

::: figure fig:ear-gas-wins {fig=i1-06-where-the-gas-wins width=1 interactive=lime-kiln-slider}
$\Delta G$ of the four carbonates over the temperature. Where a line crosses zero, the carbon dioxide has 1 bar. The slopes are nearly the same, because each reaction sets free one mole of the same gas. On the website you choose the metal and the pressure. Computed from [@wagman1982].
:::

The lines are nearly parallel. The gas is the same in all four, and so the entropy is too. They only start at different heights. Magnesium carbonate gives way at 575 K, calcium carbonate at 1110, strontium carbonate at 1372 and barium carbonate at 1565 K.

Must a kiln have 1 bar of gas over the stone? No. When a draught carries the carbon dioxide away, its pressure stays low, and the stone gives way earlier. At 0.1 bar the line for calcium says 992 K. That is why the old kilns had an opening at the foot and a fire that drew air through the heap (@fig:ear-stone-burner). In a tight pot the gas would wait over the stone and go back in when it cools.

::: figure fig:ear-stone-burner {fig=i1-06-stone-burner-of-old width=0.62}
An old lime kiln. Layers of limestone and fuel went in, and lime came out at the foot. Photograph: see the list of pictures.
:::

In open air there is so little carbon dioxide that the line crosses at 792 K, and limestone could fall apart at 520 °C. It would take ages. The Gibbs energy says what can happen, and it does not say when.

## Why the small ion lets go {#sec:ear-small-pulls}

Magnesium carbonate falls apart a thousand degrees earlier than barium carbonate. Why? You have the tool for this already. Look at what the reaction does to the anion. Before it there is a carbonate ion, which is large. After it there is an oxide ion, which is small. And small likes small.

::: example ex:ear-oxide-in-the-row (One more row in the table)
By how much less does the crystal of the *oxide* pay when you go from magnesium to barium? Go by way of the free ions. First the carbonate crystal comes apart. Then the free carbonate ion splits into an oxide ion and $\ce{CO2}$, and this step does not know the metal. Then the oxide crystal forms.

The heat of the whole reaction rises from 100.6 to 269.3 kJ/mol, by 168.7. The first step becomes cheaper by 567.6, the 568 of @ex:ear-two-roads. The second stays the same. So the third must bring less, by
$$ \qty{567.6}{} + \qty{168.7}{} = \qty{736.3}{kJ/mol}. $$

Put it under the other anions: sulfate 500, carbonate 568, fluoride 604, hydroxide 668, oxide 736. The oxide loses most.
:::

So a small metal ion gains most when the carbonate turns into an oxide, and magnesium has the best reason to do it. The rule of @mod:ear-size-match says it in one phrase, and it was made for water. It serves in the fire as well.

There is a second way to say it, and many books use it. @fig:ear-small-pulls shows a small ion that sits close to the carbonate ion and pulls the electrons of one oxygen towards itself. The bond from this oxygen to the carbon gets weaker. A barium ion has the same charge, but it stands farther off and pulls less.

::: figure fig:ear-small-pulls {fig=i1-06-small-cation-pulls width=1}
A magnesium ion and a barium ion beside a carbonate ion, with their sizes to scale. The shift of the electrons is a sketch and not a measured cloud.
:::

Which way is right? Both point in the same direction. The first can be computed from the tables, so we lean on it. The second gives you a picture of what one ion does, and it has no number.

## Carbon dioxide twice {#sec:ear-cement}

Cement is made from limestone and clay in a kiln, at a heat that drives off all carbon dioxide first. In 2024 the world made about 4000 million tonnes of it [@usgscement2025]. That is about half a tonne for each person on Earth, every year.

::: example ex:ear-tonne-of-lime (The gas that is in the stone)
How much carbon dioxide leaves for one tonne of lime? One mole of $\ce{CaO}$ is 56.08 g, and one mole of $\ce{CO2}$ is 44.01 g. So
$$ \qty{1000}{kg} \times \frac{\qty{44.01}{}}{\qty{56.08}{}} = \qty{785}{kg}. $$
This comes out of the stone. It comes even if the kiln is heated by the sun, and the fuel adds more.
:::

@fig:ear-cement has both parts for the cement of the world. It gives up to 8 percent of the carbon dioxide that people make. Half of it is from the stone, and 40 percent is from the fuel [@wikipediaconcreteimpact2026].

::: figure fig:ear-cement {fig=i1-06-cement-and-carbon width=1}
Where the carbon dioxide of the cement industry comes from, in percent. Rounded shares: [@wikipediaconcreteimpact2026].
:::

Better kilns and clean electricity can shrink the second part. The first part is written in @eq:ear-burn. To get rid of it you must catch the gas, use less cement, or make a binder with less calcium from limestone in it. All three are tried.

## Two white walls {#sec:ear-two-walls}

Old mortar was slaked lime with sand and water. The mason laid it between the bricks, and then the air did the work (@fig:ear-mortar). Carbon dioxide goes in through the pores, and stone comes back by @eq:ear-harden. Each tonne of lime takes its 785 kg of gas back.

::: figure fig:ear-mortar {fig=i1-06-mortar-takes-it-back width=1}
A joint of lime mortar in three stages. The stone grows from the outside to the inside, because the gas comes from outside.
:::

It has two weak sides. It is slow, because air has to creep in, and it cannot harden under water [@wikipedialimemortar2026]. Cement hardens with water, without waiting for a gas. That is why it took the place of lime. Old concrete takes back some carbon dioxide too, over many years, and only a part of what was lost.

The other white wall is plaster, and it plays a different game. @fig:ear-gypsum has it in three views.

::: figure fig:ear-gypsum {fig=i1-06-three-views-gypsum width=1}
Gypsum as you see it, as its particles lie, and as a formula. Sheets of water stand between layers of calcium and sulfate ions.
:::

Gypsum is $\ce{CaSO4.2H2O}$. Heat it to between 120 and 180 °C, and it loses three quarters of its water [@wikipediaplaster2026]. This is far below the fire of a lime kiln, because no strong bond has to break. Stir the powder with water, and the crystal takes the water back:
$$ \ce{CaSO4.1/2H2O(s) + 3/2H2O(l) -> CaSO4.2H2O(s)}. $$
The first formula means one water for two calcium sulfates. New crystals grow into each other, and after about 45 minutes the paste is hard. The sulfate stays whole on the way there and back. So no carbon dioxide leaves, and none is needed.

::: figure fig:ear-check-order {fig=i1-06-check-order-of-carbonates width=0.9}
For the check: four lines without names, for the carbonates of four metals.
:::

::: check chk:out-of-the-fire
1. Which line in @fig:ear-check-order belongs to which metal? Say how you know.
2. A kiln stands in a closed room, and the fan breaks down. Why does the stone stop giving off gas, although it is as hot as before?
3. A factory heats its kiln with solar power only and writes "cement without carbon dioxide" on its bags. What do you answer?
4. Lithium is the smallest ion of group 1. Would you expect its carbonate to fall apart earlier or later than that of sodium?
:::

You have followed calcium through a fire and into a wall. Hens do the same work at 40 °C and without a kiln, and so do you.
