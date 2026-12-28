---
title: A Map for Waters
---

## Two charges, two fates {#sec:rbd-two-charges}

Iron in the ground is mostly one of two ions. $\ce{Fe^2+}$ goes into water. $\ce{Fe^3+}$ takes hold of oxide ions and falls out as a solid, unless the water is a strong acid. So one electron decides whether an atom of iron travels or stays.

::: figure fig:rbd-three-views {fig=e4-10-three-views-red-skin width=1}
A red grain in three views: what you see, what the ions do, and how a chemist writes it. The skin is drawn far too thick.
:::

The electron does not vanish. For four iron ions there is one molecule of $\ce{O2}$ that takes four electrons:
$$ \ce{4Fe^2+(aq) + O2(g) + 4H2O(l) -> 2Fe2O3(s) + 8H+(aq)}. $$ {#eq:rbd-red}
Look at the right side. Rust from dissolved iron also makes acid. We need that in @sec:rbd-yellow-stone.

Where does each ion last? You drew the map for it in Volume P7 (@def:pou-map). There the point on the map was a piece of iron pipe. Here it is a water, with whatever is dissolved in it. The pH says how many hydrogen ions there are. The potential $E$ says how strongly the water pulls electrons out of things. A high $E$ means that something in it takes electrons, and most often this is oxygen.

::: figure fig:rbd-map-with-stones {fig=e4-10-map-with-stones width=1}
The map of iron at 25 °C for $10^{-6}$ mol/L of dissolved iron, computed from [@wagman1968] as in Volume P7, and a stone for each field. The metal needs a potential below the line of hydrogen, so it is missing in most stones. Green ring: here iron as $\ce{Fe^2+}$ sits in green minerals or in clear water.
:::

This map knows only iron and water. Give it sulfur, and a field of $\ce{FeS2}$ opens in the lower part. Give it carbonate, and a field of $\ce{FeCO3}$ opens at higher pH [@hem1985]. A map shows the countries that its maker put in.

## Where iron stops dissolving {#sec:rbd-iron-stops}

One border of the map does most of the work in this chapter, the one between dissolved iron and the red solid:
$$ \ce{Fe2O3(s) + 6H+(aq) + 2e- -> 2Fe^2+(aq) + 3H2O(l)}. $$
Two electrons cross and six hydrogen ions take part, so the line leans steeply. You derived such a line in @ex:pou-leaning-line. For any amount of dissolved iron it is
$$ E = \qty{0.658}{} - \qty{0.1775}{}\,\mathrm{pH} - \qty{0.0592}{}\,\log\,[\ce{Fe^2+}], $$ {#eq:rbd-iron-line}
in volts at 25 °C, with the concentration in mol/L. Above the line the red solid is stable. Below it, iron goes into the water.

::: example ex:rbd-iron-stops (Clear or red?)
Water at pH 7 holds $10^{-6}$ mol/L of iron. That is 56 µg in a litre. At which potential does the iron fall out?

*The line.* $E = 0.658 - 0.1775 \times 7 + 0.0592 \times 6 = \qty{-0.23}{V}$.

*What air can do.* Water in balance with air sits near the upper line of water, at +0.81 V for pH 7 (@law:pou-water-lines). This is more than a volt above the border. So in water with air the red solid wins by far.

*How far down can it go?* The line of hydrogen lies at −0.41 V. Between −0.41 and −0.23 V there is a strip in which water lasts and this much iron stays dissolved. Only water without oxygen gets there.

*The black neighbour.* On the map a wedge of magnetite begins at pH 6.75. At pH 7 it takes the top of the strip down by 0.01 V, to −0.24 V. We leave it out here.
:::

(The numbers are those of Volume P7. A newer table gives $\ce{Fe^2+}$ another energy [@robie1995], and with it the border lies at −0.13 V. The second digit of such a map is a matter of the table.)

How much iron may a water hold? Turn the equation round:
$$ \log\,[\ce{Fe^2+}] = \frac{\qty{0.658}{} - \qty{0.1775}{}\,\mathrm{pH} - E}{\qty{0.0592}{}}. $$ {#eq:rbd-how-much}
For each 0.0592 V that you go down, the water holds ten times more. For each step of the pH to the left it holds a thousand times more.

::: figure fig:rbd-how-much-iron {fig=e4-10-how-much-iron-may-dissolve width=1 interactive=how-much-iron-may-dissolve}
The iron that a water may hold, at three pH values. Right of its ring each line belongs to $\ce{Fe2O3}$ and falls by one power of ten for 0.0592 V. Left of the ring magnetite is the stable solid, and the line climbs more slowly. The dashed line at the left end of each stands where water gives hydrogen. Computed from @eq:rbd-iron-line and, for magnetite, from [@wagman1968].
:::

## Five waters {#sec:rbd-five-waters}

Now put real waters on the map.

::: figure fig:rbd-waters-on-the-map {fig=e4-10-waters-on-the-map width=1}
Places of five waters. The box of the ground water has the limits that Hem gives for water with much dissolved iron [@hem1985]. The box of the Río Tinto has measured potentials, with the mean pH [@amils2014]. Rain and sea are open rings: we computed them for water in balance with air. The black mud is only a direction, for our source gives no numbers. The dashed line is the border for fresh brown mud, computed from [@hem1985] and [@wagman1968].
:::

*Rain and sea* touch the air. They sit high up, one at pH 5.6 and one near pH 8.1. Iron cannot stay in them.

*Ground water* is another story. Rain sinks into the soil, and on its way small living things use up its oxygen. After that the potential falls. John Hem read water analyses for the United States for many years. He writes that water of pH 6 to 8 can then hold up to 50 mg of iron in a litre, and that 1 to 10 mg are common [@hem1985].

Here is his answer to your prediction. Such water, he says, is clear when it comes from the well, soon becomes cloudy, and then turns brown from the iron that falls out. So C is right. Oxygen comes in at the top of the glass, the water climbs on the map, and it crosses the border. There is no clear red liquid, because $\ce{Fe^3+}$ does not stay in water of pH 7.

*Black mud* at the bottom of a lake lies low on the map. Leaves and algae sink there and rot, and what rots takes oxygen. Hem reports many milligrams of dissolved iron in a litre for such water.

*The Río Tinto* in Spain is the odd one. Its water has a mean pH of 2.3, and its potential lies between +0.28 and +0.65 V [@amils2014]. So far to the left even $\ce{Fe^3+}$ stays in the water: next to fresh brown mud, up to about 45 mg of it in a litre by the same two tables. The river is red. @sec:rbd-yellow-stone asks where the acid comes from.

## What the map keeps to itself {#sec:rbd-map-silent}

Look at the box of the ground water again. Part of it lies above the border for $\ce{Fe2O3}$, and yet the water there is full of iron. Is the map wrong?

It is right about the end, and it says nothing about the time. Good crystals of $\ce{Fe2O3}$ grow slowly in cold water. What falls out first is a loose brown mud with much water in it, about $\ce{Fe(OH)3}$. It has a higher energy than the crystal, so it dissolves more easily. Its border lies 0.34 V higher (the dashed line), and that is the border which a well obeys.

Two more warnings come from Hem. A water can have two pairs of substances that do not agree on a potential, because their reactions are too slow. Then the meter shows a number, and it is not the potential of anything. And the potential says how strongly a water pulls electrons. It does not say how many it can take. A glass of water with a trace of oxygen stands high on the map, and one spoon of mud can bring it down.

::: figure fig:rbd-check-clear-or-red {fig=e4-10-check-clear-or-red width=1}
For the check below. Three points on the map of iron.
:::

::: check chk:rbd-clear-or-red
@fig:rbd-check-clear-or-red shows three waters: A (pH 5, 0.0 V), B (pH 7.5, +0.30 V) and C (pH 9.5, −0.42 V).

1. Which form of iron is stable in each? Which colour would you see?
2. Air comes to water A, and its pH stays the same. At which potential does it cross a border?
3. Leaves sink into water B and rot. What happens to a red stone in it, and at which potential does it begin?
:::
