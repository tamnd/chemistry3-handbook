---
title: What a pair can hold
---

A shop does not sell volts by the kilogram. It sells watt-hours, and you must carry them. So the first question to a pair is: how much charge comes with one gram?

## One turn of the reaction {#sec:pwr-one-turn}

You need no measurement for this. The equation of the reaction says how many electrons go round when it runs once.

::: derivation der:pwr-charge-of-a-pair (The charge of a pair) {lean="none: a count of electrons and a sum of masses"}
*One turn.* The reaction as written moves $z$ mol of electrons through the wire. That is the charge $zF$.

*Its mass.* For one turn you need all substances on the left side. Their mass is $\sum M$, each molar mass taken as often as the equation says.

*Divide.*
$$ q = \frac{zF}{\sum M}. $$ {#eq:pwr-charge}

*Energy.* Each coulomb leaves with the voltage $E$, if the cell works slowly. So one gram gives at most
$$ w = qE = \frac{zFE}{\sum M}. $$ {#eq:pwr-energy}
:::

Two units make the numbers handy. One [ampere-hour]{.idx} is 3600 C, so $F = \qty{96485}{C/mol}$ is 26.80 Ah/mol. And one ampere-hour at one volt is one [watt-hour]{.idx}, 3600 J.

::: example ex:pwr-on-paper (Four pairs on paper)
How many watt-hours does one kilogram of each pair hold?

*Lead battery.* $\ce{Pb + PbO2 + 2H2SO4 -> 2PbSO4 + 2H2O}$ has $z = 2$ and $\sum M = \qty{642.6}{g/mol}$. The charge is $2\times26.80/642.6 = 0.0834$ Ah/g. At 2.05 V this is 171 Wh/kg.

*Zinc and manganese dioxide.* One zinc and two $\ce{MnO2}$ have 239.3 g for two electrons, so 0.224 Ah/g. At 1.5 V: 336 Wh/kg.

*A lithium-ion cell.* Half of the lithium of $\ce{LiCoO2}$ goes to the graphite and comes back. So one electron needs two $\ce{LiCoO2}$ and six carbon atoms, 267.8 g. That is 0.100 Ah/g, and at 3.7 V 370 Wh/kg.

*Hydrogen and oxygen.* Two electrons for 18.02 g of water give 2.98 Ah/g. At 1.229 V: 3657 Wh/kg.
:::

The lead cell stands at 2.05 V here and not at the 1.92 V that a table with standard states gives. Its acid is stronger than 1 mol/L.

::: figure fig:pwr-ideal-energies {fig=p7-13-ideal-energies width=1}
The four pairs of the example on two scales. Along the bottom: charge for each gram. Up the side: voltage. All pairs on one curve have the same energy for each kilogram. Computed from the formulas.
:::

Look at two of the points in @fig:pwr-ideal-energies. The lithium pair has more than twice the voltage of the zinc pair. Yet the two hold nearly the same energy, 370 and 336 Wh/kg. A high voltage with a heavy partner is worth no more than a low voltage with a light one.

## Rooms and guests {#sec:pwr-rooms}

You can use @eq:pwr-charge for one side only. This is useful when the partner may change.

::: example ex:pwr-charge (The charge of one side)
*Graphite* takes one lithium for six carbon atoms. One gram of carbon then holds $26.80/72.07 = 0.372$ Ah.

*Cobalt oxide* gives half of its lithium: $0.5\times26.80/97.87 = 0.137$ Ah for each gram.

*Lithium metal* gives all of it: $26.80/6.94 = 3.86$ Ah for each gram.

*Lead* gives two electrons: $2\times26.80/207.2 = 0.259$ Ah for each gram.
:::

Graphite carries ten times less than lithium metal. It is a hotel for the lithium, and you carry the hotel, too. Why does anybody want the hotel? @sec:pwr-no-metal has the answer. And the oxide holds even less than the graphite. For each gram of carbon that is full, the cell needs 2.7 g of oxide.

## What else is in the box {#sec:pwr-what-else}

Now to the shop. The table puts the paper beside the things that you can weigh.

| Pair | On paper, Wh/kg | In the shop, Wh/kg | What was weighed |
| --- | --- | --- | --- |
| lead | 171 | 35 to 40 | car battery [@wikipedialeadacid2026] |
| zinc, $\ce{MnO2}$ | 336 | 108 | AA cell, 2.6 Wh in 24 g [@wikipediaenergydensity2026] |
| lithium-ion | 370 | 100 to 265 | single cells [@wikipediasupercapacitor2026] |
| lithium-ion | 370 | 150 | pack of the car [@wikipediateslamodel32026] |

Table: Energy for each kilogram. The oxide in the cells of the last two rows is not always the $\ce{LiCoO2}$ of our formula.

Nobody cheated. The formula counts only what reacts, and a box needs more than that (@fig:pwr-what-else-is-in-the-box):

- *Metal* that collects the electrons on each side and brings them out.
- *Liquid* with ions, in each gap between the grains.
- *A wall* that keeps the two sides apart and lets ions pass.
- *A little too much of one side.* A lithium cell gets more graphite than it needs, so that no lithium finds a closed door.
- *A case*, and in a pack also the frame, the cooling and the electronics.

::: figure fig:pwr-what-else-is-in-the-box {fig=p7-13-what-else-is-in-the-box width=1}
One layer of a lithium-ion cell, not to scale. Only the grains with the thick border stand in the formula of the pair. All the rest is weight that you need and that gives no charge.
:::

In a lead battery the acid needs its water. Much of the lead is only a frame, and the last part of the powder is never reached. So a lead battery keeps a quarter or less of its paper value.

Can you make the layers of grains thicker, so that metal and wall count less? You can, and you gain weight and lose haste. The ions have a longer way then. The next section shows what this costs.

## Air does not count {#sec:pwr-air}

@fig:pwr-air-does-not-count shows a trick in tables of energy. Hydrogen with its oxygen has 3657 Wh/kg. Hydrogen by itself has 32,678 Wh/kg, nine times as much, because eight ninths of the mass of water are oxygen. A car on the road takes its oxygen from the air and gives the water back, so it never carries the big part. Petrol plays the same trick, and people forget to say it.

::: figure fig:pwr-air-does-not-count {fig=p7-13-air-does-not-count width=1}
What a car carries for the same charge. Left: both partners are on board, all the time. Right: one partner comes from the air, and the water goes away again. The areas show the masses for two moles of electrons. Computed.
:::

But the hydrogen needs a tank for a high pressure, and that is heavy. In the full tank of a car of 2014 only 5.7 percent of the mass was hydrogen [@wikipediahydrogenstorage2026]. So one kilogram of full tank holds $0.057\times32{,}678 = 1860$ Wh on paper. The fuel cell turns about half of it into electricity. What is left is still several times the 150 Wh/kg of a battery pack. The fuel cell, the motor and a small battery come on top.

And who weighs the car at the end of a trip? A battery weighs the same, full or empty. A tank gets lighter.

::: check chk:what-a-pair-can-hold
1. Somebody finds a pair with 4.0 V and 400 g for each mole of electrons. Another one has 1.2 V and 100 g. Which one holds more energy in a kilogram?
2. How many grams of zinc must react to give 1 Ah? And how many grams of $\ce{MnO2}$?
3. Why does a full lithium-ion battery weigh the same as an empty one, although it holds more energy?
4. A seller says: "Our cell with air has 1000 Wh/kg on paper." What do you ask first?
:::
