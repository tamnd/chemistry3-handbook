---
title: Steam carries heat
---

A kettle boils and goes on boiling, because somebody has forgotten it. A thermometer in the water would read 100 °C, a minute later 100 °C, and ten minutes later still 100 °C. All this time the kettle takes 2.2 kW from the wall. Where do they go?

## Two times on one clock {#sec:enf-two-times}

::: example ex:enf-kettle (Warm it, and then boil it away)
*The question* is the one from *Predict*. 1 kg of water has 15 °C. The kettle gives 2.2 kW, and we act as if all of it went into the water. How long until it boils, and how long until all of it is steam?

*Line and basis.* The line goes round the water. The basis is the 1 kg.

*Warm it.* From the table below, the enthalpy goes from 63.0 to 419.1 kJ/kg:
$$ \qty{419.1}{kJ} - \qty{63.0}{kJ} = \qty{356.1}{kJ} , \qquad \frac{\qty{356.1}{kJ}}{\qty{2.2}{kW}} = \qty{162}{s} . $$

*Boil it away.* The table says 2256.5 kJ for one kilogram:
$$ \frac{\qty{2256.5}{kJ}}{\qty{2.2}{kW}} = \qty{1026}{s} . $$

*Answer.* Less than 3 minutes for the first part, and 17 minutes for the second one. The second one takes 6.3 times as long.
:::

Was your guess larger or smaller? Most of the energy goes into the part in which the thermometer does nothing. What does the energy do there? The molecules in the liquid hold on to each other. To become steam, each one has to be pulled away from its neighbours. That takes energy, but it does not make the molecules faster. So the thermometer has nothing to report.

::: definition def:enf-latent-heat (Latent heat) {lean="none: it names a measured heat"}
Heat that turns one phase into another one at the same temperature and the same pressure is called **latent heat**. For boiling it is the enthalpy of 1 kg of steam minus the enthalpy of 1 kg of the liquid.
:::

"Latent" means hidden. The heat is hidden from the thermometer, and not from the account.

::: figure fig:enf-heating-curve-in-kilojoules {fig=t1-08-heating-curve-in-kilojoules width=1}
One kilogram on its way from ice of 0 °C to steam of 100 °C, at the pressure of the air. The axis has kilojoules on it and not minutes. The flat steps are the latent heats, and three quarters of the whole way is the last one.
:::

In @fig:enf-heating-curve-in-kilojoules the melting takes 333.5 kJ [@osborne1939], the warming 419 kJ and the boiling 2257 kJ. Read the picture from right to left as well. A kilogram of steam that turns back into water gives the 2257 kJ back, to the last one. This is what people use it for.

## A table that somebody has made for you {#sec:enf-steam-table}

You do not have to measure water again. People have done this for more than a century, and since then the results stand in long formulas that everybody uses. This is a small part of what the formulas give, from our own program of the formulas of 1997 [@iapws2012]. The numbers are *computed*, and no one has measured them for this book.

| $T$, °C | Pressure of the steam, kPa | $h$ of the liquid | Latent heat | $h$ of the steam |
| ---: | ---: | ---: | ---: | ---: |
| 15 | 1.7 | 63.0 | 2465.4 | 2528.4 |
| 20 | 2.3 | 83.9 | 2453.5 | 2537.5 |
| 40 | 7.4 | 167.5 | 2406.0 | 2573.5 |
| 60 | 19.9 | 251.2 | 2357.7 | 2608.8 |
| 80 | 47.4 | 334.9 | 2308.1 | 2643.0 |
| 100 | 101.4 | 419.1 | 2256.5 | 2675.6 |
| 120 | 198.7 | 503.8 | 2202.1 | 2705.9 |
| 150 | 476.1 | 632.3 | 2113.7 | 2745.9 |
| 180 | 1003 | 763.2 | 2014.0 | 2777.2 |

The three columns on the right are in kJ/kg. The second column is the one that you know from Chapter 6: at this pressure water boils at this temperature. What do you see when you go down the table?

::: figure fig:enf-table-of-steam-as-a-picture {fig=t1-08-table-of-steam-as-a-picture width=1}
The table as a picture. The liquid climbs steadily. The steam hardly climbs at all. The gap between the two lines is the latent heat, and it gets smaller.
:::

Three things catch the eye in @fig:enf-table-of-steam-as-a-picture. The liquid goes up by about 4.2 kJ/kg for each degree. The steam goes up only a little: a kilogram of steam of 180 °C has hardly more in it than one of 100 °C. And so the gap has to shrink. Hotter water is easier to turn into steam, because its molecules hold on to each other less.

The steam in this table is called *dry*: all of it is steam, and there is no drop in it. It is also called *saturated*, because it stands at the edge. Take away the smallest amount of heat, and a drop appears.

## Why plants send steam round {#sec:enf-why-steam}

In a sugar mill, a paper mill or a hospital, steam runs through many pipes. Why steam? Why not hot water, or hot air?

::: figure fig:enf-steam-meets-cold-pipe {fig=t1-08-steam-meets-cold-pipe width=1}
Steam at a cold wall. The molecules come from all sides and stay. Each one gives away what it needed to get free. A film of water runs down.
:::

::: figure fig:enf-why-steam {fig=t1-08-why-steam width=1}
What one kilogram gives away. Steam of 100 °C that becomes water of 100 °C, water that cools from 100 to 60 °C, and air that cools from 100 to 60 °C.
:::

@fig:enf-why-steam has the first reason. One kilogram of steam gives 2257 kJ when it turns into water. One kilogram of hot water that cools by 40 K gives 168 kJ, and one kilogram of air gives 40 kJ. For the same heat you need 13 times as much water, and 56 times as much air.

The second reason is hidden in the word *latent*. Steam gives its heat away without getting colder. The first metre of a pipe is as hot as the last one. And the third reason is the second column of the table: who sets the pressure sets the temperature. A valve and a gauge are enough to have 120 °C everywhere.

How much steam does the shower of @ex:enf-shower need, if steam of 100 °C warms it? It takes 14.5 kJ in each second. So
$$ \frac{\qty{14.5}{kJ/s}}{\qty{2257}{kJ/kg}} = \qty{0.0064}{kg/s} , $$
which is 23 kg in an hour. That is the whole art of sizing a flow of steam: heat divided by latent heat.

::: example ex:enf-steam-into-water (Steam straight into the water)
*The question.* In some plants steam is blown directly into a tank of water. How much steam of 100 °C warms 1 kg of water from 20 to 60 °C?

*First book.* $m$ kilograms of steam and 1 kg of water go in. $1 + m$ kilograms of water of 60 °C come out. So the steam does *not* vanish, it becomes a part of the water.

*Second book.* With the table:
$$ \qty{2675.6}{} \, m + \qty{83.9}{} \times 1 = \qty{251.2}{} \, (1 + m) . $$
From this
$$ m = \frac{\qty{251.2}{} - \qty{83.9}{}}{\qty{2675.6}{} - \qty{251.2}{}} = \frac{\qty{167.3}{}}{\qty{2424.4}{}} = \qty{0.0690}{kg} . $$

*Check.* The steam gives its latent heat, $0.0690 \times 2256.5 = 155.7$ kJ, and as hot water it cools from 100 to 60 °C, $0.0690 \times 167.9 = 11.6$ kJ. Together 167.3 kJ. The water needs $251.2 - 83.9 = 167.3$ kJ. It agrees.

*Answer.* 69 g for one litre.
:::

::: figure fig:enf-check-steam-or-water {fig=t1-08-check-steam-or-water width=1}
Check question. One gram of steam and one gram of water, both of 100 °C, cool down on something of 37 °C. Which one hands over more heat, and how many times more?
:::

The question of @fig:enf-check-steam-or-water is a serious one. It is the reason why burns by steam go deep. Nobody tries this out. If it happens to somebody, the burn is held under cool running water at once, for 20 minutes, without ice and without cream [@nhsburns2026]. A large burn, a deep one, or one on the face needs the emergency number.

::: check chk:enf-steam
1. Answer the question of @fig:enf-check-steam-or-water with the table. At 37 °C the liquid has 155 kJ/kg.
2. A friend says: "While the water boils, it takes up no energy, because it does not get hotter." What do you answer, and which number do you show?
3. Steam of 120 °C warms a box. Water of 120 °C leaves the pipe. How much heat does one kilogram of steam give? How much more would it give if the water left with 60 °C?
4. In which row of the table does water boil at half the pressure of the air? Read it from the numbers, between two rows.
:::
