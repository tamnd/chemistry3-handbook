---
title: Where the energy goes
---

Ask a chemist how much energy a reaction needs, and you hear a temperature. "It runs at 60." That is an answer to another question. A bath of 60 °C can be a cup or a swimming pool.

## The account of one kilogram {#sec:nrj-account}

So we do with energy what Chapter 3 did with mass. We draw the dotted line round everything that belongs to the job, and we count what crosses it for one kilogram.

::: definition def:nrj-process-energy (Energy for one kilogram of product) {lean="none: a definition"}
The **energy for one kilogram of product** is all the energy that crosses the line of the process for each kilogram of dry product that leaves it. Two numbers belong to it, and they stay apart: the heat $Q$ and the electricity $W$, both in megajoules for one kilogram.
:::

What does the line go round? The flask, the pump, the filter, the still and the dryer. What is outside? For now the power station and the boiler house. They get their turn in @sec:nrj-behind-the-plug.

Here is an account for a plant that we have invented. The product stands at 10 percent in water. The mixture is kept at 50 °C for eight hours. Then the water is boiled off until half of the mass is product, and the rest goes through a dryer.

::: example ex:nrj-one-kilogram (An account with five lines)
*The question.* How much energy does one kilogram of this product take, and which machine takes most of it?

*A guess first.* The reaction needs eight hours, and the dryer runs for one. So the reaction?

*Basis.* 1 kg of product. At 10 percent this is 10 kg of mixture, with 9 kg of water.

*Warm.* From 20 to 50 °C, counted as water: $10\times 30\times 4.18$ kJ = 1.25 MJ.

*Stir.* One watt for each kilogram, for eight hours: $10\ \mathrm{W}\times 28{,}800\ \mathrm{s}$ = 0.29 MJ.

*Pump.* We put in 0.1 MJ.

*Part.* From 9 kg of water to 1 kg: 8 kg are boiled off, at 2.59 MJ each. That is 20.7 MJ.

*Dry.* The last kilogram of water: 2.59 MJ.

*Sum.* 24.9 MJ. The two lines at the end have 93 percent of it.

*Look back.* The watt for a kilogram and the energy of the pump are our round numbers. Make both of them three times as large, and the sum goes up by 0.8 MJ. The answer to the question stays.
:::

::: figure fig:nrj-where-the-heat-goes {fig=t3-06-where-the-heat-goes width=1}
The account of @ex:nrj-one-kilogram as bands. The width is the energy for one kilogram. Everything that has to do with the reaction is in the three thin ones.
:::

And the reaction itself? Many reactions give heat away. If this one gives 50 kJ for a mole and the product has 150 g/mol, one kilogram gives 0.33 MJ. That would warm the 10 kg of mixture by 8 degrees. In a plant somebody has to *cool* the vessel. So the bottom line of @fig:nrj-where-the-heat-goes is odd: the only step that makes the product needs nothing at all. What costs is to get it free of the water.

## To warm is little, to boil is much {#sec:nrj-warm-or-boil}

Where do the 2.59 MJ come from? From a kettle, at least in thought.

Take one kilogram of water at 20 °C and a kettle of 2000 watts. To bring it to 100 °C takes 334 kJ, and that is 2.8 minutes. Now let it boil until the kettle is dry. That takes 2257 kJ more [@iapws2012], and so another 19 minutes. We do this as a sum. A kettle that boils dry can melt and burn, and so nobody lets it.

::: figure fig:nrj-heat-to-warm-heat-to-boil {fig=t3-06-heat-to-warm-heat-to-boil width=1}
One kilogram of water in a kettle of 2000 watts, computed. The line climbs for less than three minutes. Then the temperature stands still for almost nineteen, and all that time the kettle takes as much as before.
:::

The flat part of @fig:nrj-heat-to-warm-heat-to-boil is nearly seven times as long as the steep one. And your thermometer sees nothing of it! It shows 100 °C at the third minute and 100 °C at the twentieth. Whoever looks for energy with a thermometer finds the small part.

Together it is $0.334 + 2.257 = 2.59$ MJ for each kilogram of water, from the tap to steam. This number is the most useful one of the chapter.

## The law of the thin soup {#sec:nrj-drying}

How much water has to go? That depends on one thing only: on how strong the solution was.

::: theorem thm:nrj-drying (Heat for drying) {lean="none: a balance of mass times a measured heat"}
A mixture contains the share $w$ of product, by mass, and the rest is water of 20 °C. If all of the water leaves as steam of 100 °C and nothing of the heat is used again, one kilogram of product takes
$$ Q_\mathrm{dry} = \frac{1-w}{w}\times \qty{2.59}{MJ/kg} . $$ {#eq:nrj-drying}
The heat that warms the product is not counted.
:::

*Why?* One kilogram of product comes with $1/w$ kilograms of mixture. Take the product away, and $1/w - 1 = (1-w)/w$ kilograms of water are left. Each of them takes 2.59 MJ.

What goes in is a share and a heat. What comes out is a first number for a simple dryer. A real one also heats air and walls. T2 went through such a machine and found 4.3 MJ for each kilogram of water (@ex:scd-heat-account).

| Strength | Water with 1 kg | Heat to dry it, MJ |
| ---: | ---: | ---: |
| 2 % | 49 kg | 127 |
| 5 % | 19 kg | 49 |
| 10 % | 9 kg | 23.3 |
| 20 % | 4 kg | 10.4 |
| 50 % | 1 kg | 2.6 |

::: figure fig:nrj-drying-against-strength {fig=t3-06-drying-against-strength width=1}
The law as a curve, computed. On the left it goes up like a wall. The first percents are worth more than all the others.
:::

Go along the curve of @fig:nrj-drying-against-strength from the right to the left. From 50 to 20 percent hardly anything happens. Below 5 percent each step costs more than the whole way before. Twice the strength means less than half the heat, at every point of the curve.

So the word "mild" in the title of the paper told you nothing. The number behind "in water" would have told you nearly everything.

## Four ways to cut the longest band {#sec:nrj-longest-band}

You have found the longest band. How do you make it shorter? In this order:

1. *Put in less water.* It is the first idea and the cheapest one. From 10 to 20 percent saves 13 MJ, and no machine has to be bought.
2. *Let the product fall out.* If it forms crystals, a filter takes the water away as a liquid. A press needs 500 J to push out a litre, and to boil the litre away takes 5000 times as much (@ex:scd-one-litre). Only what sticks to the crystals has to be dried. In @ex:nrj-one-kilogram that would be one kilogram of water in place of nine.
3. *Use the steam again.* The steam of one pan can boil a second pan (@sec:enf-second-pan). With five pans a sugar mill pays 0.45 MJ for a kilogram of water (@sec:scd-the-bill).
4. *Do not dry it at all.* Does the next step need a powder? If it begins with "dissolve in water", somebody dries for the bag and not for the chemistry.

Notice what is not in the list: a better catalyst, a lower temperature in the flask, a new way to stir. They are good for other things.

The second line has a small trap. A product that falls out of water often keeps a part of itself in the water. Then you save heat and lose mass, and the [[e-factor>]] has to be asked as well (@def:cta-e-factor).

## What the account still leaves out {#sec:nrj-left-out}

Our five lines are the lines of the machines that touch the product. A plant has more.

A group in the Netherlands computed the energy for one kilogram of each of six medicines, scaled up from the numbers of a laboratory. For four of them the heat stayed below 310 MJ, and for two it was more than 1400 MJ [@ansar2025]. All of this is modelled and not measured. The largest differences between the six came from the helpers: cooling, vacuum, and cleaning the air of the building. After the raw materials, the air of the building was the second-largest part of the climate footprint [@ansar2025].

Nobody sees this in a flask. But it belongs to the kilogram, because without the product nobody would blow that air.

::: figure fig:nrj-check-largest-band {fig=t3-06-check-largest-band width=1}
For question 2. Three invented accounts. The bands are the energy for one kilogram of product, all to one scale.
:::

::: check chk:where-the-energy-goes
1. A solution of 4 percent is boiled down to dryness. How much water leaves for one kilogram, and how much heat does it take?
2. Look at @fig:nrj-check-largest-band. Which band would you attack first in each plant? Which plant would you visit first?
3. A leaflet says: "Our process runs at 25 °C and so it needs almost no energy." Write one question that would settle this.
:::
