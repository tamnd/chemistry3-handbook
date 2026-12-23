---
title: Everyday Changes
---

## A recipe in three lines {#sec:one-recipe}

Now the number can go to work. For any event at your table, do three things.

1. *Draw the border* around everything that takes part. Usually these are two parts, the thing and its room. Name the state of each part before and after.
2. *For the thing, take a slow path* between its two states, and add up $q/T$ on it. The true path does not matter.
3. *For the room, divide the heat that it got by its temperature.* A room is so large that its temperature stays the same, so this heat goes in as if on a slow path. For the thing you may not do that.

Then add. If the sum is above zero, the event can run by itself. If it is below zero, the event runs the other way. If it is zero, the event is at rest or runs on the slowest path.

## Coffee {#sec:one-coffee}

::: example ex:one-coffee (A cup gets cold)
250 g of coffee cool from 80 °C to 20 °C in a room of 20 °C. The heat capacity of the coffee is $250\times4.18 = \qty{1045}{J/K}$.

**The coffee.** On a slow path we cool it with many baths, each a little colder than the last. @eq:one-warm-entropy adds up the steps:
$$ \Delta S_\mathrm{sys} = \qty{1045}{J/K}\times\ln\frac{\qty{293.15}{K}}{\qty{353.15}{K}} = \qty{-194.6}{J/K}. $$

**The room.** It got 62,700 J at 293.15 K:
$$ \Delta S_\mathrm{surr} = \frac{\qty{62700}{J}}{\qty{293.15}{K}} = \qty{+213.9}{J/K}. $$

Together that is $213.9 - 194.6 = \qty{+19.3}{J/K}$. The film backward would need $-19.3$ J/K, and so nobody has seen it.
:::

The heat was the same for both, one lost it and the other got it. The entropies are not the same. The coffee gave its joules away while it was warm, at 353 K, at 340 K, at 310 K, and the room took all of them at 293 K. The same heat counts more in the cold (@sec:why-cold-counts-more), so the room gains more than the coffee loses. The 19.3 J/K came from nowhere. They were not in the coffee, and they were not in the room. They were made on the way.

Is it always so? @fig:one-coffee-and-room has eight cups. A cup of iced coffee starts at 0 °C and gets warm. Now the room loses entropy and the cup gains more. The sum is above zero on both sides and touches zero at one point only: where cup and room are equally warm and nothing happens.

::: figure fig:one-coffee-and-room {fig=p3-04-coffee-and-room width=1 interactive=coffee-and-room}
250 g of coffee in a room of 20 °C, for eight temperatures at the start. (a) The entropy of the coffee and of the room. The two bars never cancel, except when nothing happens. (b) Their sum on a scale ten times finer.
:::

## Ice in warm water {#sec:one-ice}

50 g of ice of 0 °C fall into 200 g of water of 40 °C, as in the kitchen lab of Chapter 3. Melting takes in 333.6 J for each gram, in all 16.68 kJ, and both parts end at 289.188 K, or 16.0 °C. No room takes part, if the cup is good.

The ice melts at 273.15 K, and its water then warms by 16.0 K:
$$ \frac{\qty{16680}{J}}{\qty{273.15}{K}} + \qty{209}{J/K}\times\ln\frac{\qty{289.188}{K}}{\qty{273.15}{K}} = \qty{61.07}{} + \qty{11.92}{} = \qty{+72.99}{J/K}. $$
The warm water cools:
$$ \qty{836}{J/K}\times\ln\frac{\qty{289.188}{K}}{\qty{313.15}{K}} = \qty{-66.55}{J/K}. $$
Together that is +6.44 J/K. @fig:one-ice-in-water shows the three pieces on one scale.

::: figure fig:one-ice-in-water {fig=p3-04-ice-in-water width=1}
50 g of ice in 200 g of water of 40 °C. The large pieces nearly cancel, and what is left is above zero.
:::

## Water that freezes at −10 °C {#sec:one-freeze}

In volume P2 the entropy of melting at 0 °C also had to serve at −10 °C, and a sentence said that a small correction is missing. Now you can compute it.

::: example ex:one-freeze-at-minus-ten (Freezing below the freezing point)
One mole of water of −10 °C, still liquid, freezes in a freezer of −10 °C. The change is fast and cannot be turned round at this temperature. So choose another way between the same ends, a slow one with three legs: warm the water to 0 °C, freeze it there, cool the ice again. The heat capacities of the mole are 75.3 J/K as water and 37.1 J/K as ice, and the heat of melting is 6010 J.

$$ \begin{aligned} \Delta S_\mathrm{sys} &= \qty{75.3}{}\ln\frac{\qty{273.15}{}}{\qty{263.15}{}} - \frac{6010}{\qty{273.15}{}} + \qty{37.1}{}\ln\frac{\qty{263.15}{}}{\qty{273.15}{}} \\ &= \qty{2.808}{} - \qty{22.003}{} - \qty{1.384}{} = \qty{-20.58}{J/K}. \end{aligned} $$

The heat takes the same three legs: $753 - 6010 - 371 = \qty{-5628}{J}$. The freezer gets it at 263.15 K:
$$ \Delta S_\mathrm{surr} = \frac{\qty{5628}{J}}{\qty{263.15}{K}} = \qty{+21.39}{J/K}. $$
Together $21.39 - 20.58 = \qty{+0.81}{J/K}$. The water freezes by itself.
:::

Do it again for 0 °C and for +10 °C. @fig:one-freeze-below-zero has the results. At 0 °C the sum is zero. Water and ice can stand side by side, and a tiny change of the bath decides which one grows: this is a reversible change, and it is found in nature. At +10 °C the sum is −0.80, so the film runs the other way, and ice melts.

::: figure fig:one-freeze-below-zero {fig=p3-04-freeze-below-zero width=1}
One mole of water freezes in a bath of −10, 0 and +10 °C. The two large bars change little, and their sum changes its sign at 0 °C.
:::

The water itself loses entropy each time. In a crystal each molecule has its place, and there are fewer ways. Is this a hole in the law? @fig:one-tidy-crystal-warm-room has the answer. The law speaks of everything inside the border that takes part. The heat of the freezing goes into the freezer and opens more ways there than the crystal has closed.

::: figure fig:one-tidy-crystal-warm-room {fig=p3-04-tidy-crystal-warm-room width=1}
Molecules of water before and after freezing, as a model. Fewer ways inside the crystal, more ways outside it, where the heat has gone.
:::

## Twice the room {#sec:one-double-the-room}

In volume P2 a gas streamed into an empty flask of the same size, and a count gave $R\ln2$. That count and the heat of an engine come from different worlds. Do they meet? @fig:one-two-halves-of-a-box has the answer.

::: example ex:one-double-the-room (One gas, two roads to one number)
One mole of a thin gas at 25 °C gets twice the volume.

**By heat.** The fast event has no heat. So take the slow path between the same ends: the sand of @sec:one-sand, grain by grain. The gas takes in 1718 J from the bath at 298.15 K, and
$$ \Delta S = \frac{\qty{1718}{J}}{\qty{298.15}{K}} = \qty{5.76}{J/K}. $$

**By counting.** Each molecule has two halves where it had one, so the number of ways grows by the factor $2^N$ for $N$ molecules, and for one mole
$$ \Delta S = k_\mathrm{B}\ln 2^{N} = nR\ln 2 = \qty{8.314}{J/K}\times\qty{0.6931}{} = \qty{5.76}{J/K}. $$
:::

::: figure fig:one-two-halves-of-a-box {fig=p3-04-two-halves-of-a-box width=1}
A gas gets twice the room. The thermometer and the count find the same number, and neither knows of the other.
:::

One of the two roads used a thermometer, a pressure gauge and a bath. It did not need to know that a gas is made of molecules. The other one used nothing but the number of molecules and the number 2. This is one of the best reasons to trust both.

## What the entropy costs {#sec:one-lost-work}

19.3 J/K for a cup of coffee: is this much? Ask an engineer. Let small perfect engines work between the coffee and the room while the coffee cools. At the end coffee and room have the same temperatures as before, but some work is done. On a slowest path the sum of the entropies would be zero, so the room may get only so much heat that it gains 194.6 J/K and not 213.9. The heat that it does *not* get is the work:

$$ w_\mathrm{lost} = T_\mathrm{room}\,\Delta S_\mathrm{total} = \qty{293.15}{K}\times\qty{19.3}{J/K} = \qty{5660}{J}. $$ {#eq:one-lost-work}

This is about 9 % of the heat of the coffee. Nobody took it, and the chance is gone. So the new entropy has a price tag: times the temperature of the room, it is the work that somebody could have had. For the jump of the piston in @sec:one-sand it is the same. The gas gains $\const[4]{R}\times\ln2 = 5.763$ J/K, and the bath loses $1240/298.15 = 4.159$ J/K. The rest is 1.604 J/K, and $298.15\times1.604 = 478$ J is the light area of @fig:one-the-lost-area. Thomson called this the dissipation of energy [@thomson1882, p. 514]. The energy is all there, but it has moved to a place where nobody can use it.

## And life? {#sec:one-life}

A plant builds sugar, wood and leaves out of gas and water. Inside the plant order grows and entropy falls. Does life break the law? Draw the border around everything that takes part, as in @fig:one-life-is-no-exception: the plant, the air, and the surface of the sun, which has about 5800 K [@nasasunfact2024]. When 1000 J leave the sun as light, its surface loses $1000/5800 = \qty{0.17}{J/K}$. When these 1000 J end as heat in air of 300 K, the air gains $1000/300 = \qty{3.33}{J/K}$. Between the two lies a wide space, and a plant that uses a little of it to build a leaf pays its bill many times over. @exr:one-plant has numbers.

::: figure fig:one-life-is-no-exception {fig=p3-04-life-is-no-exception width=1}
A plant with the sun and the air inside one border. The sun loses little entropy with each joule, because it is hot. The air gains much, because it is cool.
:::

::: check chk:one-everyday
@fig:one-check-sum-for-both has four events. Two entries are missing.

1. Fill in the two empty places.
2. Which event is at rest, and which one runs the other way?
3. In the example of the coffee, why may we divide by one temperature for the room and not for the coffee?
4. The coffee cools in a thermos flask in twelve hours, from 80 °C to 20 °C again. Is $\Delta S_\mathrm{total}$ smaller than in the open cup?
:::

::: figure fig:one-check-sum-for-both {fig=p3-04-check-sum-for-both width=1}
Four events with the entropy of the system and of the room, in J/K, for the check above.
:::
