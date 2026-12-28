---
title: Four streams, one puzzle
---

A plant has two streams that must be cooled and two that must be warmed. It buys heat for the one pair and cold for the other. Which stream should warm which?

## The table {#sec:hxr-table}

Here is an invented plant. For each stream you know where it starts and where it must end. The column $C$ is the heat flow of one degree.

| Stream | From in °C | To in °C | $C$ in kW/K | Heat in kW |
| --- | ---: | ---: | ---: | ---: |
| H1, hot | 180 | 60 | 3.0 | gives 360 |
| H2, hot | 150 | 30 | 1.5 | gives 180 |
| C1, cold | 20 | 135 | 2.0 | needs 230 |
| C2, cold | 80 | 140 | 4.0 | needs 240 |

::: figure fig:hxr-four-streams {fig=t2-07-four-streams width=1}
The four streams on one scale of temperature. The arrows that point down have heat to give, and the arrows that point up need it. The width of an arrow stands for $C$.
:::

Without an exchanger the plant buys 470 kW of heat and 540 kW of cold. The hot streams have 540 kW to give, and the cold ones need 470. So on paper there is more than enough, and the plant should buy no heat at all. But heat only runs downhill, and it needs a step. We demand that the step is nowhere less than 20 K.

You could begin to try pairs: H1 with C2, H2 with C1, and so on. There are many ways, and you never know whether a better one is left. It is wiser to ask first what the best can be. For this you do not need any pair.

## Add the hot ones {#sec:hxr-curves}

Put all hot streams together into one. Ask how much heat this common stream gives at each temperature. Between 180 and 150 °C only H1 is there, and it gives 3 kW for each degree. Between 150 and 60 °C both are there, and they give 4.5 kW for each degree. Below 60 °C only H2 is left.

::: figure fig:hxr-add-the-hot-ones {fig=t2-07-add-the-hot-ones width=1}
From two hot streams to one hot curve. Between two temperatures the heats add, and the slopes change where a stream begins or ends. Computed from the table.
:::

Draw the temperature against the heat, and you get one bent curve (@fig:hxr-add-the-hot-ones). Do the same with the cold streams. Now you have one hot curve and one cold curve, and the whole plant looks like a single exchanger.

The cold curve can slide. Moving it to the right or to the left changes no temperature. It only says at which place along the wall each kilowatt of heat goes over. Slide it towards the hot curve. The part where the two lie above each other becomes longer, and there heat goes from stream to stream. The part that sticks out on the right needs heat from outside. The part on the left must be cooled from outside.

::: figure fig:hxr-slide-to-the-pinch {fig=t2-07-hxr-slide-to-the-pinch width=1 interactive=hxr-slide-to-the-pinch}
The two curves of the plant. They cannot come closer than the smallest step that you allow. Where they touch this limit is the pinch. On screen the slider changes the smallest step. Computed.
:::

You can slide until the curves come within 20 K of each other. This happens at one place, and it stops you there (@fig:hxr-slide-to-the-pinch).

::: definition def:hxr-pinch (Pinch) {lean="none: a definition"}
The *pinch* of a set of streams is the place where the hot curve and the cold curve come closest, when they have been moved together up to the smallest step that is allowed.
:::

In our plant the pinch is at 100 °C on the hot side and 80 °C on the cold side. On the right 35 kW stick out. This is the least heat that the plant must buy. On the left it is 105 kW of cold.

## The least heat, with a table only {#sec:hxr-pinch}

You do not need the drawing for these numbers. A table does it.

::: example ex:hxr-four-streams (What must this plant buy?)
Find the least heat and the least cold for the four streams, with a smallest step of 20 K.

*Make the step disappear.* Add 20 K to all temperatures of the cold streams. C1 goes from 40 to 155 °C, and C2 from 100 to 160 °C. Now heat may go from hot to cold whenever the numbers are equal or better.

*Cut the scale.* Cut it wherever a stream begins or ends. In each piece, add the $C$ of the hot streams and take away the $C$ of the cold ones. This tells how much heat is left over there.

| Piece in °C | Hot minus cold in kW/K | Left over in kW | Sum from the top in kW |
| --- | ---: | ---: | ---: |
| 180 to 160 | 3 | 60 | 60 |
| 160 to 155 | 3 − 4 = −1 | −5 | 55 |
| 155 to 150 | 3 − 6 = −3 | −15 | 40 |
| 150 to 100 | 4.5 − 6 = −1.5 | −75 | **−35** |
| 100 to 60 | 4.5 − 2 = 2.5 | 100 | 65 |
| 60 to 40 | 1.5 − 2 = −0.5 | −10 | 55 |
| 40 to 30 | 1.5 | 15 | 70 |

*Read it.* What is left over in one piece falls down to the next one. A sum of −35 would mean that heat runs uphill, and it does not. So 35 kW must come in at the top. Then all sums go up by 35. The lowest is 0, and at the bottom 105 kW come out.

*Look back.* The plant must buy 35 kW of heat and 105 kW of cold, and it began with 470 and 540. The zero stands at 100 °C, and there is the pinch. The difference between cold and heat is 70 kW, before and after. It is what the hot streams have more than the cold ones need.
:::

The step decides the bill. With 10 K in place of 20 this plant buys no heat at all. With 30 K it buys 80 kW, and with 40 K it buys 125 kW. A smaller step needs a larger wall. So it is the question of @sec:hxr-last-kelvin again, for a whole plant.

## Do not cross {#sec:hxr-across}

The sum over the pinch is zero. So nothing goes through this temperature from above to below. The plant is cut into two halves. The upper half only needs heat, and the lower half only has heat to give away.

::: figure fig:hxr-heat-across-the-pinch {fig=t2-07-heat-across-the-pinch width=1}
Left: the plant at its best, with nothing across the pinch. Right: somebody lets 10 kW through. Then the upper half must buy 10 kW more, and the lower half must cool away 10 kW more. You pay twice.
:::

Let 10 kW go from a hot stream above the pinch to a cold stream below it. The upper half misses them, so the heater must give 10 kW more. The lower half has them, and it had too much before. So the cooler must take 10 kW more (@fig:hxr-heat-across-the-pinch). *Each kilowatt across the pinch is paid twice.* From this follow three rules:

- Do not let heat go across the pinch from one stream to another.
- Do not put a heater below the pinch.
- Do not put a cooler above it.

The rules turn a large puzzle into two small ones. Begin at the pinch, where the steps are smallest and you have the least choice, and work away from it.

::: figure fig:hxr-network-of-three {fig=t2-07-network-of-three width=1}
A flow sheet for the four streams with three exchangers, one heater and one cooler. The line of the pinch cuts it into two halves. It buys the 35 kW of the table and no more.
:::

Above the pinch H1 warms the whole of C2, and H2 warms C1 up to 117.5 °C. The heater does the rest of C1. Below the pinch H1 warms C1, and H2 goes to the cooler (@fig:hxr-network-of-three). Check it with a pencil. All steps are 20 K or more.

Leave out one of the exchangers, the one from H2 to C1, and the plant buys 110 kW in place of 35. But it also has one machine less to buy and to clean. The best plant on paper is a limit and not an order.

## A thought from the time of dear oil {#sec:hxr-history}

::: figure fig:hxr-history-pinch {fig=t2-07-history-pinch width=1}
How the idea came into the plants, as the page on pinch analysis tells it. The dates are from there [@wikipediapinch2026].
:::

A thesis of 1971 by Edward Hohmann had already shown that the least heat can be found before the network. In 1977 Bodo Linnhoff worked on his doctorate in Leeds with John Flower, and found that a plant is cut in two at one temperature. Oil was dear then, and a large chemical company tried the idea on its plants [@wikipediapinch2026]. A paper of 1983 has the name of the method in its title [@linnhoffhindmarsh1983]. We could open its title page only.

A small step also has a price, and the same page names it. If the two curves come close along a great part of the wall, the plant needs a great deal of steel. Volume T8 plans whole plants, and there you meet networks again.

::: check chk:four-streams-one-puzzle
1. In the plant of the table a fifth stream appears, a hot one from 60 to 50 °C with 5 kW/K. Does it lower the bill for heat at a smallest step of 20 K? Why?
2. Somebody cools a stream of 160 °C with cooling water, in a plant with its pinch at 100 °C. What do you ask?
3. Without any exchanger the plant buys 470 kW of heat and 540 kW of cold. At the best it buys 35 and 105. Why are both differences 435 kW?
:::
