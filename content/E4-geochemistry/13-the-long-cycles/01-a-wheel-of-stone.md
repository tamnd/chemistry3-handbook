---
title: A wheel of stone
---

Ask somebody to draw the cycle of carbon. You get a tree, a cow, a cloud and some arrows between them. Nothing in the drawing is false. But of every 10,000 atoms of carbon it shows five or six, and it does not say so.

## Where the carbon is {#sec:lng-stores}

Carbon comes in stores. Here they are, in billion tonnes of carbon, and one billion tonnes is $\qty{1e12}{kg}$.

| Store | Carbon, billion tonnes | In which form |
| --- | --- | --- |
| limestone, chalk, marble | more than 60,000,000 | carbonate |
| old remains of life in rock | 15,000,000 | kerogen, spread in dark shale |
| sea | 38,400 | mostly as hydrogencarbonate |
| coal, oil and gas | 4130 | old remains, collected in one place |
| plants and soil | 2000 | wood, leaves, humus |
| air | 720 | carbon dioxide |
| life in water | 1 to 2 | plankton, fish and whales |

Table: The stores of carbon near the surface, from a collection of estimates [@wikipediacarboncycle2026]. The number for the air is some decades old. Today it is about 900, and that is our doing (@sec:ghg-account).

Look at the first two rows. Then look at the rest. The mantle below holds carbon as well, but nobody knows how much, and we do not count it here.

::: figure fig:lng-stores-to-scale {fig=e4-13-stores-to-scale width=1}
The same seven stores. Each line stands for ten times as much as the one before it, so one step to the right means more than all bars to the left together.
:::

A scale of powers of ten is kind to small stores, because it makes them visible. @fig:lng-where-was-your-carbon is not kind.

::: figure fig:lng-where-was-your-carbon {fig=e4-13-where-was-your-carbon width=1}
Ten thousand grains, and each stands for one ten-thousandth of the carbon. All but six of them are rock.
:::

::: example ex:lng-where-was-it (Where was it?)
*Question.* Somebody picks one atom of carbon by chance out of all the stores in the table. How likely is it in rock?

*Work.* The sum of the seven stores is 75,045,000 billion tonnes. Limestone and old remains are 75,000,000 of them. The part outside is
$$ \frac{\qty{45252}{}}{\qty{75045252}{}} = 0.00060 , $$
which is 0.06 percent. So 9994 of 10,000 atoms are in rock. The sea has five of the other six. The last one stands for coal, oil, gas, plants, soil and air together.

*Check.* The number for limestone says "more than". If there were twice as much of it, the part outside would be 0.03 percent, and the answer would be 9997. If there were only half, it would be 9990. The kind of the answer does not depend on it.

*What it means.* If the carbon of the Earth is well mixed over a hundred million years, this is also the answer for your breath. Then only one of 1800 of its atoms was outside the rock on a given day of that age. Coal, oil and gas count as rock here. The notes say how far we trust the mixing.
:::

## One atom goes round {#sec:lng-one-atom}

Now give one atom a name and follow it. Say it is Karla. In @fig:lng-way-of-one-atom you can move her step by step.

::: figure fig:lng-way-of-one-atom {fig=e4-13-way-of-one-atom interactive=lng-way-of-one-atom width=1}
One round on the slow wheel. This is one possible way with rounded times. Nobody has ever followed one atom.
:::

*Air.* Karla drifts in a molecule of carbon dioxide. *Rain.* A drop takes her in, falls on a silicate rock and eats a little of it. She is now part of a hydrogencarbonate ion. *River.* She goes down to the sea. There she waits for some hundred thousand years, because the sea is large. *Shell.* A small living thing takes her and builds her into calcite. It dies, and the shell sinks. *Sea floor.* Shell lies on shell, and the white mud becomes limestone. This limestone rides on a plate, about as fast as a fingernail grows. That is the longest wait of all. *Down.* The plate sinks under the edge of a continent. It gets hot, and limestone and silica react with each other. Karla is carbon dioxide again. *Up.* She rises with the melt and leaves through a volcano.

Two things are worth a second look. First, eight steps are named, but only two of them count. In our round of 110 million years Karla spends 99.9 percent of the time as stone, on the sea floor and in the plate. Second, this is the short way. Most limestone does not sink at all. It is pushed up onto a continent and lies there until rain dissolves it, and this can take much longer.

::: definition def:lng-rock-carbon-cycle (Rock carbon cycle) {concept=rock-carbon-cycle lean="none: a definition, with nothing to prove"}
The **rock carbon cycle** is the way of carbon from the air through weathering, rivers, shells and mud into rock, and from rock back into the air through heat in the depth. One round takes hundreds of millions of years. It holds more than 99.9 percent of the carbon near the surface of the Earth.
:::

::: figure fig:lng-two-wheels {fig=e4-13-two-wheels width=1}
Two wheels that touch. The small one is the cycle that everybody draws. It turns fast and holds little. The large one is slow and holds nearly everything.
:::

The two wheels touch at two places only. Rain on silicate rock takes carbon from the small wheel to the large one. Volcanoes bring it back. Both flows are tiny when you compare them with what plants take up and give back in a year. But plants give back nearly all, year after year. So in the long run the two tiny flows decide how much is on the small wheel.

## The sum of the wheel {#sec:lng-sum}

All eight steps fit into one line. Take the simplest silicate with calcium, $\ce{CaSiO3}$, as a stand-in for all the feldspars and pyroxenes. Then rain, river and shell do this together:
$$ \ce{CaSiO3 + CO2 <=> CaCO3 + SiO2} . $$ {#eq:lng-net}
From left to right, a silicate and a gas become limestone and silica. This happens at the surface, in cool water, and takes gas out of the air. From right to left, limestone and silica become a silicate and a gas. This happens in the hot depth. The wheel is one reaction that runs forward at the top and backward at the bottom [@wikipediacarbonatesilicate2026].

This is the same equation as @eq:wea-net in Chapter 9, with a simpler mineral and without the clay. In @sec:lng-turns-round you compute at which temperature it turns round.

## How long? {#sec:lng-how-long}

A store that is fed and emptied at the same speed keeps its size. The mean time that an atom stays is the store $m$ over the flow $F$, as you know from @eq:wdg-residence:
$$ t = \frac{m}{F} . $$ {#eq:lng-time}
The same fraction answers a second question. If the flow into a store stops, and the flow out goes on as before, the store is empty after the time $t$.

::: example ex:lng-air-and-sea-run-dry (Air and sea run dry)
*Question.* The volcanoes stop, and the rocks go on weathering at the old speed. When have air and sea lost their carbon?

*Work.* Air and sea hold $720 + 38400 = 39120$ billion tonnes. We take both, because the sea refills the air. Before the volcanoes stopped, the rocks took away what the volcanoes gave. How much is that? One careful count of the strongest volcanoes gives 38.7 million tonnes of carbon dioxide a year [@aiuppa2019]. Of this, 27.3 percent is carbon, so 10.6 million tonnes, or 0.0106 billion. Then
$$ t = \frac{\qty{39120}{}}{\qty{0.0106}{}\ \text{per year}} = 3.7\ \text{million years} . $$

*Check.* Other authors count more. The highest of the older estimates is 540 million tonnes of carbon dioxide a year, and it gives 265,000 years. A model of the climate needs 0.074 billion tonnes of carbon a year [@kaufhold2025], and it gives 530,000 years.

*What it means.* The answer to the question at the beginning of the chapter is "after more than a hundred thousand years", with each of the numbers. Whether it is a quarter of a million years or four million, we cannot say so far. You will see why in @sec:lng-one-number. And for the Earth, this is short: it has lived through more than a thousand such times. So the volcanoes cannot have been silent for long.
:::

This example has a fault, and we made it on purpose. The rocks would *not* go on at the old speed. With less carbon dioxide the Earth gets colder, and the weathering slows down. You will put this in, in @sec:lng-push.

::: example ex:lng-one-turn (One turn)
*Question.* How long does an atom need on average for one round of the slow wheel?

*Work.* Nearly all the time is spent in rock, so the store is 75 million billion tonnes. Estimates for the slow flow lie between 0.01 and 0.1 billion tonnes of carbon a year [@wikipediacarboncycle2026]. With the upper one
$$ t = \frac{\qty{75000000}{}}{\qty{0.1}{}\ \text{per year}} = 750\ \text{million years} . $$

*Check.* With 0.01 the time is 7.5 billion years, which is longer than the Earth has existed. So either the flow is nearer to 0.1, or a large part of the rock has never made a round.

*What it means.* An atom on the slow wheel has made perhaps six rounds since the Earth was born, and the wheel is in no hurry. An average hides a lot: limestone on the sea floor goes down after a hundred million years, and limestone in the middle of an old continent can stay for a billion or more.
:::

::: misconception mis:lng-leaves-and-breath (Carbon moves only between air and living things)
*"Plants take carbon dioxide in, animals breathe it out, and so the carbon cycle is closed."* Each half of this is true. But the ring has two leaks, one into stone and one out of it (@fig:lng-only-leaves). In a year you cannot see them. In a million years they decide everything, and @sec:lng-one-atom shows their way.
:::

::: figure fig:lng-only-leaves {fig=e4-13-error-only-leaves-and-breath width=1}
Left, the ring that most people draw. Right, the same ring with the rock under it.
:::

::: figure fig:lng-check-which-store {fig=e4-13-check-which-store width=1}
Four atoms of carbon. Where do they live, and on which wheel?
:::

::: check chk:lng-a-wheel-of-stone
1. Fill the empty columns of @fig:lng-check-which-store.
2. How many times as much carbon does the sea have as the air? Use the table.
3. All plants of the Earth stop growing tomorrow. Why does this change the air within years, while silent volcanoes would not be noticed for thousands of years?
4. Somebody says: "One round takes 750 million years, so each atom comes out of a volcano exactly every 750 million years." What is wrong with this sentence?
:::
