---
title: Two Minerals Melt Early
---

A real rock has four minerals and a dozen elements. That is too much for a first map. So we take two minerals that never share a crystal, grind them, mix them and heat the powder. They are *diopside*, $\ce{CaMgSi2O6}$, for the pyroxenes, and *anorthite*, $\ce{CaAl2Si2O8}$, for the plagioclases. Together they make something close to a basalt.

## Two lines that meet {#sec:fdr-two-lines}

Pure diopside melts at 1395 °C and pure anorthite at 1557 °C [@robie1995]. Now think of a melt that has both in it, and let one crystal of diopside swim in it.

In the melt the pieces of diopside are thinned by those of anorthite. In the crystal nothing is thinned, because anorthite does not fit in. A thinned substance has a lower chemical potential (@eq:mix-ideal-mu). So the melt has become the better place for diopside, and at 1395 °C the crystal dissolves. You must cool the melt before the crystal can stay. It is the same argument as for ice in salt water, and it gives the same formula (@eq:osm-freezing-exact). If the melt is an ideal mixture, the activity is the mole fraction $x$:

$$ \ln x = -\frac{\Delta H}{R}\left(\frac{1}{T} - \frac{1}{T_\mathrm{m}}\right) . $$ {#eq:fdr-ideal-liquidus}

Here $\Delta H$ is the heat of fusion of the mineral, $T_\mathrm{m}$ its melting point, and $T$ the temperature at which its crystals stand beside a melt with the share $x$ of it. Both temperatures are in kelvin.

The formula holds for the diopside, and it holds for the anorthite, too. So there are two lines. One comes down from the left, one from the right, and somewhere they meet (@fig:fdr-lines).

::: figure fig:fdr-lines {fig=e4-04-two-lines-that-meet width=1}
The melting map of diopside and anorthite, computed with @eq:fdr-ideal-liquidus as a model. The recipe is in percent of anorthite by mass. The cross is the lowest point that was measured.
:::

::: example ex:fdr-lowest-point (The lowest point)
*At which temperature do the two lines meet?*

Diopside: 137.7 kJ/mol and 1668 K. Anorthite: 133.0 kJ/mol and 1830 K [@robie1995]. At the point where they meet, both crystals stand beside the same melt. So both shares hold for it, and together they must be 1. Try 1600 K:

$$ x_\text{di} = \exp\left[-\frac{\qty{137700}{}}{\qty{8.314}{}}\left(\frac{1}{1600}-\frac{1}{1668}\right)\right] = \qty{0.656}{} , \qquad x_\text{an} = \qty{0.285}{} . $$

The sum is 0.941, which is too small. At 1620 K it is 1.067, too large. In between, at 1610 K, it is 1. This is *1337 °C*, and the melt has 30 percent of anorthite by moles, or 36 percent by mass.

*What does this mean?* The mixture begins to melt 58 degrees below the melting point of diopside, and 220 degrees below that of anorthite.

*Test it.* Bowen measured this point in 1915. He found 1270 °C and 42 percent [@morey1964, page L140]. So our model has the right shape, and it is 67 degrees too high. A melt of silicates is no ideal mixture. The two help each other more than mere thinning would do.
:::

Look at your prediction. *Below both.* Neither powder can melt at this temperature by itself. Where they touch, they melt together.

## A start and an end {#sec:fdr-start-and-end}

Take a rock with 20 percent of anorthite and heat it slowly. @fig:fdr-slices shows four thin slices of it.

::: figure fig:fdr-slices {fig=e4-04-thin-section-row width=1}
Four slices of a rock with 20 percent of anorthite, drawn as a microscope would show them. Below the start all is crystal. At the start the anorthite goes, and it takes much of the diopside with it. Then the last diopside gets smaller. Above the end all is melt.
:::

At 1337 °C the first melt appears at the corners where the two minerals meet. Its recipe is that of the lowest point, 36 percent of anorthite, and *it has nothing to do with the recipe of the rock*. Now heat goes in, and the temperature stays, as in melting ice. Only the amount of melt grows, until the last anorthite is gone.

Then the temperature can rise again. Diopside goes on dissolving and thins the melt, along the line on the left. At 1366 °C the last crystal is gone, and the melt has the recipe of the rock.

::: definition def:fdr-solidus-and-liquidus (Solidus and liquidus) {lean="none: a definition of words, with nothing to prove"}
The **solidus and liquidus** of a rock are the start and the end of its melting. The *solidus* is the temperature at which its first melt appears when it is heated. Below it nothing is liquid. The *liquidus* is the temperature at which its last crystal melts. Above it nothing is solid. In a map of temperature against recipe, both are lines. A pure substance has one melting point, and there the two are the same.
:::

In our map the solidus is flat: *all* rocks of these two minerals start at 1337 °C, whatever their recipe. The liquidus is the pair of falling lines. It ends at 1366 °C for a rock with 20 percent of anorthite and at 1436 °C for one with 60.

So the question "At which temperature does this rock melt?" has no answer. It has a start and an end.

## The lever {#sec:fdr-lever}

Between start and end there is melt *and* crystal. How much of each? You need no new physics for this. You need only count.

Say $w$ is the share of anorthite, by mass. The rock has $w_\text{rock}$, the melt $w_\text{melt}$, the crystals $w_\text{cryst}$, and $F$ is the share of the rock that is liquid. The anorthite of the rock is somewhere, in the melt or in the crystals:

$$ w_\text{rock} = F\,w_\text{melt} + (1-F)\,w_\text{cryst} , \qquad\text{so}\qquad F = \frac{w_\text{rock}-w_\text{cryst}}{w_\text{melt}-w_\text{cryst}} . $$ {#eq:fdr-lever}

On the map this is a horizontal line at your temperature. It goes from the crystals to the melt, and the rock is the pivot in between. *The share of melt is the arm on the side of the crystals, divided by the whole length.* This is the lever of the brine (@eq:osm-lever), and there the ice was the crystal, with no salt.

::: example ex:fdr-lever (Half melted in one step)
*How much of the rock with 20 percent of anorthite is liquid when the last anorthite crystal has gone, at 1337 °C?*

The crystals that are left are pure diopside, so $w_\text{cryst} = 0$. The melt has 35.8 percent:

$$ F = \frac{20 - 0}{\qty{35.8}{} - 0} = \qty{0.56}{} . $$

More than half of this rock melts at one temperature. The other half needs 29 degrees more.

*Test it.* 100 g of rock have 20 g of anorthite. The melt weighs 56 g, and 35.8 percent of it are 20 g. All the anorthite is in the melt, as it must be.
:::

@fig:fdr-lever-moves lets you do the same at any temperature, and @fig:fdr-numbers has five of them.

::: figure fig:fdr-lever-moves {fig=e4-04-lever-on-a-line width=1 interactive=lever-on-a-line}
The lever at 1350 °C for the rock with 20 percent of anorthite. On the web you slide the temperature and choose the rock, and you watch the arms, the share of melt and its recipe.
:::

::: figure fig:fdr-numbers {fig=e4-04-melt-by-numbers width=1}
One rock at five temperatures, computed with the model. The more it melts, the poorer in anorthite the melt becomes.
:::

Read the table twice. The first time go down the column of $F$: the rock melts more and more. The second time go down the column of the recipe: from 36 percent it falls to 20. *One rock can give many melts.* Which one you get depends on when you stop.

## Two rocks, one first melt {#sec:fdr-same-first-melt}

Take a second rock, with 70 percent of anorthite. It starts at 1337 °C as well, and its first melt has 36 percent of anorthite, too. From the first drop you could not tell the two rocks apart. They differ in how much of this melt they give: 56 percent in one case, 47 in the other. And the crystals that stay are diopside in one and anorthite in the other.

Keep this for the mantle. The lowest point sets the recipe of the first melt, and it does not ask *how much* of each mineral there is. It asks only *which* minerals are there. So two places in the mantle with a different share of olivine can give nearly the same basalt.

::: check chk:fdr-use-the-lever
@fig:fdr-check-lever has the same map and a new rock, with 60 percent of anorthite, at 1400 °C.

1. Which crystals are there beside the melt?
2. Read the recipe of the melt, and compute the share of melt.
3. The rock is cooled to 1300 °C. What is there now?
4. At which temperature has the last crystal gone when you heat it, and where was the start?

::: figure fig:fdr-check-lever {fig=e4-04-check-use-the-lever width=1}
The map with the new rock, for the check.
:::
:::

In this map the first melt has one recipe, that of a single point. *But the plagioclase of a real rock is itself a mixture, and so is its olivine. What is the first drop then?*
