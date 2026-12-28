---
title: Out of a Melt
---

A chamber full of melt cools for thousands of years. You know from Chapter 4 what happens then: crystals leave, and the rest changes with each of them (@def:fdr-crystal-fractionation). So a melt sorts its elements by itself. It can make an ore in three ways: with what goes *first*, with what goes *aside*, and with what stays until the *last*.

## First: a floor of black crystals {#sec:vei-first}

Chromium is an element that a crystal takes early and eagerly. The mineral is *chromite*, $\ce{FeCr2O4}$, black and heavy. In some old chambers it lies in layers, one above the other, black between grey, as if somebody had poured them (@fig:vei-chromite). The grains touch each other like stones in a wall, with later minerals in the gaps [@cox1986]. This is what crystals look like that gathered on a floor while there was still melt around them.

::: figure fig:vei-chromite {fig=e4-12-layers-of-chromite width=1}
Layers of chromite at the bottom of a chamber. Left, the chamber with its melt. Right, a piece of the floor through a lens: black grains side by side, and light minerals in the gaps.
:::

How rich is such a layer? A typical good ore of chromite has 44 percent of $\ce{Cr2O3}$ [@cox1986]. That is 30 percent of chromium, 3000 times the crust with its 100 ppm. And the melt made it in *one* step. This is worth a thought. If a metal is a main part of a mineral, then the mineral is an ore as soon as its grains lie together. No second carrier is needed.

But one layer costs a lot of melt. To make 1 t of ore, the crystals must gather the chromium of 3000 t of a rock with 100 ppm. Whether the grains sank through all this melt or grew where they lie is still discussed. The balance is the same in both cases.

## Aside: drops that catch nickel {#sec:vei-drops}

Oil and water do not mix, and melted rock and melted sulfide do not, either. If a melt has more sulfur than it can hold, drops of iron sulfide appear in it. They are heavier than the melt, and they sink.

On their way down they fish. Chapter 2 has the reason: nickel and copper gain by changing from oxygen to sulfur, while magnesium does not (@sec:gds-seven-trades). Platinum does so even more strongly. @fig:vei-drops shows it with dots.

::: figure fig:vei-drops {fig=e4-12-sulfide-drops width=1}
Drops of sulfide sink through a melt and collect nickel. The melt above gets poorer, and at the bottom lies a layer of ore: solid sulfide below, then grains in a net of sulfide, then single drops.
:::

How much can a drop catch? Two numbers decide. $D$ is the partition coefficient: how many times more of the metal a drop holds than the melt beside it, if they have had time. And $Q$ is how many grams of melt each gram of drops has met. At the start all the metal is in the melt, with the share $w_0$. At the end the balance for 1 g of drops and $Q$ g of melt is

$$ Q\,w_0 = w_\text{drop} + Q\,\frac{w_\text{drop}}{D} , \qquad\text{so}\qquad \frac{w_\text{drop}}{w_0} = \frac{Q\,D}{Q + D} . $$ {#eq:vei-drops}

::: example ex:vei-nickel-drops (Greed and reach)
*By how many times do the drops concentrate nickel, and by how many platinum, if each gram of them meets 1000 g of melt?*

Take $D = 300$ for nickel and $D = \qty{100000}{}$ for platinum. Both are round numbers of ours and give only the size.

$$ \text{nickel:}\quad \frac{1000 \times 300}{1000 + 300} = 230 , \qquad \text{platinum:}\quad \frac{1000 \times \qty{100000}{}}{1000 + \qty{100000}{}} = 990 . $$

*What does this mean?* The drop is greedy for platinum, 100,000 times. Yet it gets only 990 times as much, because it has met only 1000 g of melt. It took nearly all there was. *The smaller of the two numbers decides*: either the greed or the reach.

*Test it.* Let $D$ grow without end. Then the formula gives $Q$: a drop cannot hold more than all the metal of the melt that it met. Let $Q$ grow without end, and it gives $D$. Both are as they should be.
:::

It is the rock that was searched, once more (@sec:vei-rock-behind). Now you also see why the drops must be few and must move. A thousand small drops that sink through a flowing lava meet more melt than one puddle that rests.

Such ores lie at the bottom of old lava flows. At the floor is solid sulfide. Above it, crystals lie in a net of sulfide, and higher up there are single drops [@cox1986]. The typical grade is 1.5 percent of nickel, 200 times the crust. You can read from this order which way was down.

## Last: the water of a granite {#sec:vei-last-water}

What does a melt do with an element that fits into no crystal? It keeps it. Tin, tungsten and lithium are such elements in many granites, and so is water. While quartz and feldspar grow, all of them collect in the rest.

You know the rule for the simplest case. When only the share $F$ of the melt is left, and the crystals took nothing, the rest holds $1/F$ times as much. When the crystals take a little, with the partition coefficient $D$ between crystal and melt, and then leave, the rest holds

$$ \frac{w}{w_0} = F^{\,D-1} . $$ {#eq:vei-last-water}

With $D = 0$ this is $1/F$ again. With $D = 1$ nothing changes. With a $D$ larger than 1 the element is gone soon, like the chromium of the layers above.

::: figure fig:vei-last {fig=e4-12-last-water-of-a-granite width=1 interactive=last-water-of-a-granite}
What is in the rest of the melt, compared with the start. Blue: no crystal takes the element, $D = 0$. Grey: the crystals take a little, $D = 0.5$. Orange: they take much, $D = 5$. On the web you slide the share that is still melt.
:::

::: example ex:vei-tin-alone (Is the last melt enough?)
*A granite melt starts with the 2 ppm of tin of the average crust. No crystal takes tin. How rich is the last hundredth of the melt?*

$1/0.01 = 100$, and so there are 200 ppm, or 0.02 percent.

*What does this mean?* The typical ore of a tin vein has 1.27 percent. That is more than sixty times as much. The melt has done the first part of the way, and somebody else must do the rest.

*Test it.* Could the melt go further? For 6350 times, only one part in 6350 of the melt could be left, and it would have to run together from the whole granite. Nobody expects that of a stiff melt between crystals.
:::

The somebody is water. A melt deep in the crust can hold a few percent of it. The crystals take nearly none. So the rest gets wetter and wetter, until it can hold no more, and then water leaves the melt as a phase of its own. It is hot, it carries salt, and it takes with it whatever likes it better than the melt.

Two things can happen then. If the wet rest freezes in place, it makes a *pegmatite*, a granite with giant crystals. Crystals of feldspar, mica and spodumene, the mineral of lithium, have been found in it that are more than 10 m long [@wikipediapegmatite2026]. Or the water goes through cracks into the rock above, and there it leaves tin and tungsten in veins of quartz. The tin veins sit in and above the top of the granite body, and around them follow veins with copper, zinc and lead [@cox1986]. Where hot water from a granite meets limestone, the two react, and the calcium of the stone catches the tungsten as $\ce{CaWO4}$. This is the tungsten ore of our table, 3500 times the crust.

So the last part of a melt is the first part of the next section. The melt hands its load to the water.

::: check chk:vei-first-or-last
A granite melt cools slowly. @fig:vei-check-first has four elements and what we know about them. The numbers $D$ are round and only for this check.

1. Which of them leaves with the first crystals, and which stays until the end?
2. Sulfide drops appear early. Which element do they take?
3. Compute $w/w_0$ for lithium and for chromium when a tenth of the melt is left.
4. You find a rock with giant crystals, and the element in it is chromium. Is something wrong?

::: figure fig:vei-check-first {fig=e4-12-check-first-or-last width=1}
Four elements for the check.
:::
:::

A melt needs no road. Water does, and it goes far. *But why should water, which hardly dissolves a copper coin, carry copper for kilometres?*
