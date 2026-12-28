---
title: Three Ways Without a Fire
---

To melt ice you warm it. For rock most of us think of the same thing: somewhere below there must be a fire. But the mantle under a ridge gets no heat from anywhere. It even gets a little colder on its way. And there it melts. How?

## Pressure holds it solid {#sec:fdr-pressure}

A mineral needs more room as a melt than as a crystal. So pressure helps the crystal, and the melting point rises with depth. How steeply does it rise? You know the formula of Clapeyron (@eq:ice-clapeyron).

::: example ex:fdr-diopside-swells (How much does diopside swell when it melts?)
*The melting point of diopside rises by 13 °C for each 1000 bar [@morey1964]. By how much does its volume grow when it melts?*

Clapeyron's formula gives $\Delta V = \Delta H \cdot (\mathrm{d}T/\mathrm{d}p)/T$. The slope is $13/10^8 = \qty{1.3e-7}{K/Pa}$:

$$ \Delta V = \frac{\qty{137700}{J/mol} \times \qty{1.3e-7}{K/Pa}}{\qty{1668}{K}} = \qty{1.07e-5}{m^3/mol} . $$

This is 10.7 cm³ for each mole. The cold crystal has 66.1 cm³ [@robie1995], so it grows by about 16 percent.

*What does this mean?* The melt is less dense than the crystal. So it rises between the grains, as oil rises in water.

*Test it.* Ice does the opposite. It shrinks when it melts, and its line falls (@sec:ice-which-way). In a mantle of ice the deep part would melt first.
:::

The mantle as a whole has a start of melting that rises, too. Hirschmann put many experiments with dry mantle rock together and found, for the pressure $p$ in GPa,

$$ t_\text{start} = \qty{1120.7}{} + \qty{132.9}{}\,p - \qty{5.10}{}\,p^2 \quad\text{in °C} . $$ {#eq:fdr-start-of-the-mantle}

It holds up to 10 GPa, and the measurements scatter considerably about it [@hirschmann2000]. A depth is a pressure first: with 3300 kg/m³ for the rock above, 31 km make 1 GPa. So mantle rock begins to melt at 1121 °C at the surface, at 1322 °C in 50 km and at 1497 °C in 100 km.

## Rising is enough {#sec:fdr-rising}

Now let a piece of mantle rise. It is so large that no heat gets in or out on the way. As the pressure falls, it expands a little and cools a little, by about half a degree for each kilometre [@wikipediageothermal2026]. But its start of melting falls much faster, by three to four degrees for each kilometre. @fig:fdr-pressure shows the race.

::: figure fig:fdr-pressure {fig=e4-04-pressure-holds-it-solid width=1 interactive=pressure-holds-it-solid}
The start of melting of a dry mantle rock against the depth, and the way of a rock that rises. Where the two lines cross, melting begins. The rock that we chose would arrive with 1350 °C if it did not melt. On the web you choose how hot it is.
:::

Follow the rock with 1350 °C. In 100 km it has 1400 °C, and it would need 1497 to melt. It is solid, by a hundred degrees. In 67 km it has 1383 °C, and *so has the line*. The first film of melt appears. From here on it melts more with each kilometre. Nobody has heated it. The pressure that held it solid is gone.

::: definition def:fdr-decompression-melting (Decompression melting) {lean="none: a definition of words, with nothing to prove"}
In **decompression melting** a hot rock melts because the pressure on it falls and with it the start of melting. No heat is added.
:::

*Where does the heat for the melting come from, then?* From the rock itself. Melting takes heat, and the rock gets colder by it. For 7 percent of melt these are about 37 degrees, as you compute in @exr:fdr-heat-for-seven. This is why a rising rock melts only a little. It pays for each drop with its own warmth.

## How thick is the crust? {#sec:fdr-column}

::: example ex:fdr-a-crust-from-a-column (A crust from a column)
*The crust of the oceans is between 5 and 10 km thick [@wikipediaearthstructure2026]. Take 7 km. How much mantle had to melt for it, if 7 percent of it becomes liquid?*

Think of a column of mantle. All of its melt goes up and lies on top. If we leave out the small change of density,

$$ \text{column} = \frac{\text{crust}}{F} = \frac{\qty{7}{km}}{\qty{0.07}{}} = \qty{100}{km} . $$

*What does this mean?* The melt of a hundred kilometres makes seven. Below a ridge the rock is drained for a hundred kilometres down.

*Test it.* The rock of @fig:fdr-pressure begins to melt at 67 km, and a hotter one with 1450 °C at 101 km. So a column of this height is possible, but the melting cannot be the same everywhere in it. Near the bottom it has only begun, and near the top it is far along. The 7 percent are a mean. Where they come from, two elements in ppm will tell you in Chapter 5.
:::

## Water, the key {#sec:fdr-water}

Around the Pacific stand long rows of volcanoes, and below them a cold plate sinks into the mantle. Nothing rises there, the pressure on the plate grows, and it is cold. By all we have said nothing should melt.

But the plate has lain under the sea. Its minerals hold water. On the way down they get warmer and give it off, and the water goes up into the hot mantle above the plate. And with water the mantle melts at a lower temperature [@wikipediapartialmelting2026].

You know the reason from the ice on the road, and it is simple: water goes into the melt, and hardly into the crystals. So it thins the melt, and the melt becomes the better place. Water does more than that. In a melt of silicates the tetrahedra hang together by bridges of oxygen, and water opens them:

$$ \ce{Si-O-Si + H2O -> Si-OH + HO-Si} . $$

::: figure fig:fdr-water {fig=e4-04-water-as-a-key width=1}
Two tetrahedra with a common corner, and a molecule of water. After it there are two tetrahedra with a corner each. The drawing leaves out the other neighbours.
:::

One gram of water is many moles, because its molecule is so light. So a little of it goes a long way. How many degrees it makes depends on the amount, and we have opened no measurement of it. Therefore you find no number here.

## And heat, sometimes {#sec:fdr-heat}

There is a third way, and it is the one that everybody thinks of first. A melt from the mantle can get stuck in the crust. It gives off its heat there, and the rock around it melts, too. This happens under continents, and Yellowstone is counted here [@wikipediapartialmelting2026]. But stone conducts heat badly, and there are few strong sources. So this way is the rarest of the three.

And the volcanoes in the middle of a plate, far from every ridge and every trench? One calls them *hot spots*. There rock rises that is hotter than the mantle around it. It melts by falling pressure, like the rock at a ridge, but it begins deeper and melts more. @fig:fdr-places has all places side by side.

::: figure fig:fdr-places {fig=e4-04-three-places width=1}
A ridge, a hot spot and a row of volcanoes above a sinking plate. Below each of them stands what makes the rock melt there.
:::

## A straight line goes wrong {#sec:fdr-straight-line}

Go down into a mine and it gets warmer, by 25 to 30 °C for each kilometre [@wikipediageothermal2026]. So why not draw this line on, to 100 km? You get 2510 °C. This is a thousand degrees above the start of melting. Even at 53 km the rock would begin to melt (@fig:fdr-straight).

::: figure fig:fdr-straight {fig=e4-04-a-straight-line-goes-wrong width=1}
A straight line of 25 °C for each kilometre, from 10 °C at the surface. It crosses the start of melting at 53 km. The real temperature bends away before that.
:::

But the S waves go through at 100 km and at 1000 km. *So the line must bend.* In the crust heat is conducted, and this needs a steep slope. In the mantle the flowing rock carries the heat along, and there half a degree for each kilometre is enough. A measured slope is true where it was measured.

::: check chk:fdr-which-volcano
@fig:fdr-check-volcano describes three volcanoes.

1. Which way of melting belongs to each of them?
2. Under which of them would you expect water in the melt?
3. Somebody says: "Under all three there must be a fire." What do you answer?

::: figure fig:fdr-check-volcano {fig=e4-04-check-which-volcano width=1}
Three invented volcanoes and what is around them, for the check.
:::
:::

Now the melt is there, and it rises and cools. *What happens to it on the way?*
