---
title: The best road
---

Imagine that you may choose the temperature at every place of the bed, as you like. No line binds you. The gas comes in fresh. Where do you begin, and where do you go: from cold to hot, as the bed does it by itself? Or the other way?

## A temperature for each conversion {#sec:wrm-best-temperature}

Stop the gas at one conversion, say 0.95, and ask how fast it goes on at each temperature. At 200 °C it hardly moves. At 434 °C it stands on the curve and does not move at all. Somewhere between them the rate is highest, and with our model this happens at 394 °C. Do the same for each conversion and join the points. The result is the green line in @fig:wrm-best-road. In Volume T4 you met it for ammonia (@def:hab-best-line), and the derivation stands there (@der:hab-best-temperature).

::: figure fig:wrm-best-road {fig=t6-04-best-road width=1}
The best temperature for each conversion. The green line runs below the curve of equilibrium and falls with it.
:::

<!-- chb:allow H003 one series, read from the green line and the dark curve of the figure -->
| conversion | best temperature | equilibrium at |
| --- | --- | --- |
| 0.90 | 487 °C | 540 °C |
| 0.94 | 415 °C | 458 °C |
| 0.95 | 394 °C | 434 °C |
| 0.99 | 262 °C | 288 °C |
| 0.995 | 223 °C | 245 °C |

The green line answers the question. *Begin hot, and get cooler as you go.* At the start the equilibrium is far away, and only the speed counts. Towards the end the limit is close, and each degree less makes room. For small conversions the green line is no help: at 0.70 it asks for more than 800 °C, and no catalyst for the shift works there. So at the start you go as hot as the catalyst allows.

The bed does the opposite. It begins cold and ends hot, and it crosses the green line only once. So no single bed that keeps its heat is close to the best road. The cooled tube with its hill is a little better. A row of beds with coolers steps across the green line again and again, like stairs beside a ramp.

How close to the curve is the green line? There is a neat answer. For our model the rate forward is, everywhere on the green line, 1.49 times the rate back. The number is $119/80$, the two activation energies divided: 80 for the way forward and $80 + 39$ for the way back. A problem of this chapter shows why.

## The price of the last percent {#sec:wrm-last-percent}

Now look at the amount of catalyst. The first bed of our example brings the gas from 0 to 0.95 with 0.76 parts. How much does the way from 0.95 to 0.99 need?

::: example ex:wrm-last-percent (Four steps that cost more than ninety-five)
*The question.* A second bed takes the gas from 0.95 to 0.99, with the same grains. Compare an inlet of 200, 250 and 275 °C.

*The sum.* The amount is the area under $1/r$ along the line of the second bed. A computer adds the strips.

*The result.* 82 parts from 200 °C, 15 parts from 250 °C and 10 parts from 275 °C.

*Look back.* The second bed brings four percent of the CO and needs 13 to more than 100 times the grains of the first one. It has two enemies at once. Little CO is left, and the gas must be cool. Yet the coolest inlet has the best limit, and the bed from 275 °C cannot pass 0.991.
:::

A wish follows from this: *grains that are awake at a lower temperature*. For the shift such a catalyst is known. The hot bed has grains with iron oxide, at about 310 to 450 °C. The cool bed has grains with copper, at about 200 to 250 °C [@wikipediawatergasshift2026]. Why not use the copper from the start? The first bed gets too hot for it (@sec:rfm-hot-or-cool). Each catalyst gets the place that it can bear.

::: figure fig:wrm-hot-then-cool {fig=t6-04-hot-then-cool width=1}
The two beds of a hydrogen plant as a picture. The bars show the CO that is left. The third one is hard to see, and that is its point.
:::

So two beds at two temperatures do more than one bed, for three reasons that you can now name. The hot bed is *fast* where the limit is far away. The cool bed has a *high limit* where little is left to do. And between them the cooler takes out heat that is hot enough to make steam.

## When the reaction takes heat {#sec:wrm-takes-heat}

What if the reaction takes heat instead of giving it? Then every sentence of this chapter turns round, and that is a good test of it. The sign of $\Delta T_\mathrm{ad}$ is minus. The line leans to the *left*. The curve of equilibrium climbs to the *right*, for warmth now helps the forward way (@fig:wrm-reaction-that-takes-heat).

::: figure fig:wrm-reaction-that-takes-heat {fig=t6-04-reaction-that-takes-heat width=1}
An invented reaction that takes 120 kJ/mol. If all of A reacted, the gas would get 600 K colder. It never comes that far.
:::

The gas cools itself. It gets slower, and its limit comes down. Both effects pull in one direction, so there is no question of taste: *hot is good twice*. The gas from 620 °C ends its first bed at 416 °C with only 0.34. A fire heats it again, and the second bed brings it to 0.59, the third to 0.77. In place of coolers there are now fires between the beds. Or the grains sit in tubes, and the tubes hang in a fire. That is how a plant makes hydrogen from methane and steam (@sec:rfm-tubes).

The other help is one that you know. More steam in the gas brings more companions, and the fall gets smaller. Here steam is the friend that brings heat along.

Such a reaction has one advantage. It cannot heat itself out of hand, for each step of it makes the gas colder. A reaction that gives heat has no such brake of its own, and two chapters of this volume are about that.

## Back to the first question {#sec:wrm-back}

A reaction that gives heat warms its own vessel. Does it help, or does it stop the reaction? It helps at the beginning: warmth lifts the rate, and a bed fed at 300 °C needs no fire. It stops at the end: the line meets the curve. The art lies in the order. Let the reaction warm itself while the way is still long. Take the heat away when the end is near.

::: check chk:the-best-road
1. A gas stands at 0.95 and 415 °C. In which direction does the rate rise, warmer or cooler?
2. Somebody makes the first bed twice as large, and gives the second bed no more grains. Why does this hardly help?
3. Which of the four ways to cool comes closest to the green line, if you could build it as you like?
:::
