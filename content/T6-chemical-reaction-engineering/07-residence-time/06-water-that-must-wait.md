---
title: Water that must wait
---

Most vessels in this volume are judged by their mean. There is one that every town has, and there the mean is of no use to anybody. In it clean water waits with a little chlorine before it goes to the houses. The chlorine needs time to stop the germs (@sec:tap-four-ways). So the town asks: *did the water wait for long enough?* Not on average. Each litre goes to somebody's kitchen.

## The first tenth {#sec:rtd-first-tenth}

A tank holds 200 m³, and 50 m³ run through it in an hour. The space time is four hours. That sounds like plenty. But if the inlet lies opposite the outlet and nothing stands in between, some of the water is across in a few minutes (@fig:rtd-tank-of-drinking-water). A germ in *this* water has met the chlorine for a few minutes, and it does not help that other litres stand in the corners since yesterday.

::: figure fig:rtd-tank-of-drinking-water {fig=t6-07-tank-of-drinking-water width=1}
Two basins of one size, seen from above. In the empty one a part of the water runs straight across. In the other one five walls send all of it on a long way.
:::

One would like to know the time of the fastest molecule. This cannot be measured, since there is always a faster one. So the authority for the environment in the United States chose a time that can be read off a curve: the time $t_{10}$ at which the first tenth has left [@epadisinfection2020]. Nine tenths of the water stay for longer than this. With our curve it is the place where $F(t)$ reaches 0.1 (@fig:rtd-first-tenth).

::: figure fig:rtd-first-tenth {fig=t6-07-first-tenth width=1}
The time at which one tenth has left. In one stirred tank it comes after a tenth of the space time, in eighteen tanks in a row after seven tenths.
:::

::: example ex:rtd-first-tenth (How long does the first tenth stay?)
*What we know.* 200 m³, 50 m³ in an hour, so $\tau = \qty{4}{h}$.

*One stirred tank.* We need $1-\mathrm{e}^{-t/\tau} = 0.1$. So $t = -\tau\ln 0.9 = 0.105\,\tau$. This is 25 minutes.

*Two tanks in a row, each with half of the volume.* For two tanks $F(t) = 1-(1+x)\,\mathrm{e}^{-x}$ with $x = 2t/\tau$. There is no formula for the $x$ at which this is 0.1, so try some. At $x = 0.5$ we get 0.090, at 0.55 we get 0.106, and at 0.53 we get 0.099. So $x$ is about 0.532 and $t = 0.27\,\tau$, or 64 minutes.

*Three tanks* give $0.37\,\tau$ and *ten tanks* $0.62\,\tau$ in the same way, 88 minutes and two and a half hours.

*Look back.* The volume is the same each time, and so is the mean. One wall across the middle makes the shortest waiting time two and a half times as long. Each further wall adds less than the one before.
:::

## A wall in the right place {#sec:rtd-walls}

A wall that guides the flow is called a *baffle*. It costs a little concrete. The authority has put basins in five classes and gives each one a number, the baffling factor. Multiply the space time by it, and you have an estimate of $t_{10}$ [@epadisinfection2020].

| What is in the basin | Factor | $t_{10}$ in our tank |
| :-- | --: | --: |
| no walls, or a stirrer | 0.1 | 24 min |
| more than one inlet, no walls inside | 0.3 | 1.2 h |
| a wall at the inlet or outlet and some inside | 0.5 | 2 h |
| a wall with holes at the inlet, a winding way inside, a weir at the outlet | 0.7 | 2.8 h |
| a long pipe | 1.0 | 4 h |

::: figure fig:rtd-baffle-factors {fig=t6-07-baffle-factors width=1}
The five classes, for a space time of four hours. Between the first and the fourth the basin has not become larger by a litre.
:::

Compare this with our row of tanks. The factor 0.1 is one stirred tank. The factor 0.3 is a little more than two tanks in a row, 0.5 is five or six, and 0.7 is about eighteen. The numbers of the authority are rounded and come from tests in many basins. The report itself calls them rough estimates. A works that wants to know it better must do a test with a tracer, at more than one flow. And it does not use the mean flow of the day. It uses the hour with the most water, and the lowest level in the basin, because then the water waits the least.

Turn the sum round, and you see what a wall is worth. Say that the first tenth must stay for two hours, at 50 m³/h. Without walls the basin needs $2\times50/0.1 = \qty{1000}{m^3}$. With good walls 143 m³ will do. Who saves on the walls builds seven basins.

## And the last tenth? {#sec:rtd-last-tenth}

The slow part of the crowd is not harmless either. Chlorine is used up on the way, and it forms other substances with the brown matter of the river (@sec:tap-two-dangers). Water that has stood in a corner for days has little chlorine left. So the two ends of the curve pull the engineer in two directions: not too short for the germs, and not too long for the chlorine. In between there is only one good answer, and it is a *narrow* curve. A long winding channel does both.

It is the same wish in many places. A baker does not want half of the biscuits to leave the oven raw and the other half black. In a machine that melts plastic, grains that stay too long turn brown. *Give everybody the same time* is a sentence that you can say of each tube.

How many germs come through a wide curve, and how many through a narrow one of the same mean? For this you need the curve and the law of the reaction together. That is the subject of the next chapter.

> **Where this ends.** This section is about basins of a water works, which people watch by day and night. It does not tell you how to treat water at home, and no lab of this chapter does. What a works does with chlorine is the subject of volume E2 (@sec:tap-four-ways).

::: check chk:water-that-must-wait
1. A basin has 300 m³ and gets 100 m³/h. A winding way inside gives it the factor 0.7. How long does the first tenth stay? And how long without any walls?
2. In summer the town needs twice as much water. What happens to $t_{10}$ in the same basin?
3. Why does the works use the lowest level of the basin for its sum, and not the mean level?
:::
