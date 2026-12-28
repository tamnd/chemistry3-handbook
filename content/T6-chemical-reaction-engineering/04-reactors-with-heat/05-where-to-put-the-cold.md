---
title: Where to put the cold
---

The gas behind the bed has 415 °C, and 4.3 percent of the CO is left. The equilibrium allows no more, at this temperature. So somebody must take heat away. But where? In front of the bed the cold makes the reaction sleep. Behind the bed it comes too late. Inside the bed there are grains, and no room for a cooler. Look at @fig:wrm-four-ways-to-cool and choose, before you read on.

::: figure fig:wrm-four-ways-to-cool {fig=t6-04-four-ways-to-cool width=1}
Four places for the cold. Grey balls are the grains, blue is the cold side, red is hot gas. Not to scale, and not a plan of a real plant.
:::

## One: a cooler between two beds {#sec:wrm-cooler-between}

Cut the bed in two and put an exchanger in the gap. In the map this is a step to the left (@fig:wrm-two-beds). The gas loses heat and keeps its conversion, for there are no grains in the exchanger, and without grains nothing reacts. Then it stands far below the curve again, and a second line can begin.

::: figure fig:wrm-two-beds {fig=t6-04-two-beds width=1}
Line, step back, line. The second line is short, because only little CO is left to warm the gas.
:::

::: example ex:wrm-two-beds (The second bed)
*The question.* Behind the first bed the gas has 415 °C and $X = 0.957$. A cooler brings it to 200 °C. Where does a second bed end?

*The second line.* It has the same slope and another starting point: $T = 200 + 120\,(X - 0.957)$.

*The crossing.* If the last CO reacted to the end, the gas would warm by $120\times0.043 = 5$ K. So the bed ends close to 205 °C, and there the curve says 0.998. Check it: $200 + 120\times0.041 = 204.9$.

*The result.* 205 °C and $X = 0.998$. The CO that is left falls from 4.3 to 0.2 percent of what came.

*How much heat did the cooler take?* For one mole of gas it is $33\times215 = \qty{7.1}{kJ}$. That is more than the 3.7 kJ that the first bed made. The feed brought the rest with it.

*Look back.* The first bed did nearly all the work, and the second one did the important rest. Of the CO behind the first bed, only about a twentieth is left. And the heat of the cooler is not lost: it can make steam.
:::

Must the second gas be so cold? And would a third bed help? Try it in @fig:wrm-beds-and-coolers. Three beds that all begin at 300 °C end at 0.988. Two beds end at 0.998 when the second one begins at 200 °C. *One deep step of cooling did more than a whole bed more.* The limit of the last bed is set by the temperature at its outlet, not by the number of beds before it.

::: figure fig:wrm-beds-and-coolers {fig=t6-04-beds-and-coolers width=1 interactive=wrm-beds-and-coolers}
The top of the map for two ways to go on. Left: three beds, each fed at 300 °C. Right: two beds, the second one fed at 200 °C.
:::

The weak side of this way: the heat is taken in steps. Inside each bed the gas still warms itself without a brake.

## Two: a wall that cools all the way {#sec:wrm-cooled-wall}

A brake over the whole length would be better. So put the grains into a tube, and let something cool flow around the tube. Now $\dot Q$ is not zero any more, and the gas leaves the adiabatic line. Where does it go? Let us follow an invented liquid of first order. It enters with 350 K, the wall has 350 K all the way, and without the wall the liquid would get 100 K warmer.

::: figure fig:wrm-cooled-tube-profile {fig=t6-04-cooled-tube-profile width=1}
The temperature along a cooled tube. At each place heat is made in the liquid and lost to the wall. On the hill the two are equal.
:::

The liquid does not stay at 350 K (@fig:wrm-cooled-tube-profile). It climbs to 360.6 K within the first quarter of the tube, and then it comes down slowly. The reason is an account with two sides. *Heat made* depends on how much A there is, and most of it is at the inlet. *Heat taken* depends on how much warmer than the wall the liquid is, and at the inlet it is not warmer at all. So the liquid must first get warm before the wall can help. At the top of the hill both sides are equal. Behind it A gets rare, and the wall wins.

Cool harder, and the hill gets lower. The conversion at the outlet falls, too:

<!-- chb:allow H003 the four rows are one series, computed with the model of the figure -->
| strength of the cooling | top of the hill | conversion at the outlet |
| --- | --- | --- |
| 12 | 363.7 K | 0.83 |
| 14 (the figure) | 360.6 K | 0.79 |
| 17 | 357.9 K | 0.76 |
| 20 | 356.3 K | 0.74 |

The strength is a pure number. It divides two heats, both for one degree: the heat that the whole wall carries away, and the heat that the flow of liquid takes up.

A wall is far from the middle of a wide tube. That is why such a reactor has many narrow tubes side by side.

The weak side is the hill, and it is touchy. With 20 percent more A in the feed, the hill of our model is not 20 percent higher. It grows from 10.6 to 16.8 K. With 40 percent more it is 38 K. Chapter 6 asks why, and how one stays far away from this. Chapter 11 has the hill in a bed of grains, where engineers call it a hot spot.

## Three: cold feed between the beds {#sec:wrm-cold-feed}

Exchangers cost money. Is there something cold in the plant already? The feed. Keep a part of it back, do not heat it, and mix it into the hot gas behind the first bed. The mixture is cool at once, and nobody needs a wall.

::: figure fig:wrm-cold-shot {fig=t6-04-cold-shot width=1}
Cold feed between two beds. The blue arrow goes to the left and *down*.
:::

::: example ex:wrm-cold-feed (What the cold gas costs)
*The question.* The feed is at hand with 100 °C. A part of it is heated to 300 °C and goes through a first bed. Behind the bed the rest is mixed in, so that the mixture has 250 °C. How large is the first part, and how far is the mixture?

*The balance of heat.* All of the gas has nearly the same heat capacity. Let the share $w$ go through the first bed. Then $415\,w + 100\,(1 - w) = 250$. This gives $w = 150/315 = 0.476$.

*The balance of CO.* The cold part has not reacted at all. So $X = 0.476\times0.957 + 0.524\times0 = 0.456$.

*The second bed.* It starts at 250 °C and 0.456. Its line meets the curve at 314 °C and 0.986.

*Look back.* That is better than one bed from 300 °C (0.957), and worse than two beds with a deep cooler (0.998). The second bed must also bring more than half of the gas nearly the whole way.
:::

Look at the thin dashed line in the figure. The line of the second bed, drawn backwards, starts at 195 °C and $X = 0$. That is the temperature of the whole feed when both parts are mixed at the start. So the limit is that of a single bed fed at 195 °C. The trick has not moved the limit further than this. What did it bring? A bed fed at 195 °C sleeps. This one is awake.

The weak side: the point goes *down* in the map. Conversion that was made is thinned out again.

## Four: the feed takes the heat {#sec:wrm-feed-takes-heat}

The gas behind the bed is too hot, and the gas in front of it is too cold. One exchanger settles both. The cold feed flows on one side of a wall, the hot gas on the other. In Volume T2 you computed such a wall (@eq:hxr-overall). In our bed the gas warms itself by 115 K, so it can hand on a good part of this to the feed.

The heat of the reaction now pays for the start of the reaction, and the bed needs no fuel once it runs. It is the road of the heat that Section 4.4 promised: the gas goes forward, and the heat runs back to the inlet.

The weak side sits in the words *once it runs*. The bed is warm because the feed is warm, and the feed is warm because the bed is warm. At the first start neither is. Somebody has to light it from outside. And when the feed gets too cold for a while, the ring breaks: a colder bed gives less heat, so the feed gets colder still, and the bed goes out. You know this kind of ring from flames (@sec:enr-feeds-itself). Chapter 5 says when it holds.

## The four side by side {#sec:wrm-side-by-side}

| way | what it does in the map | good side | weak side |
| --- | --- | --- | --- |
| cooler between beds | step to the left | goes as deep as you like, the heat is of use | each bed still warms itself without a brake |
| cooled wall | bends the line all the way | no place goes the whole way up | a hill near the inlet, many narrow tubes |
| cold feed between | step to the left and down | no exchanger | conversion gets thinned |
| feed takes the heat | the inlet moves to the right | the heat pays for the start of the reaction | must be lit, and can go out |

There is no winner. A gas with much CO asks for coolers between the beds. A strong reaction asks for a wall close to every grain. In Volume T4 the converters for ammonia use the first way, some of them the third, and the fourth on top (@sec:hab-beds). The plant for sulfuric acid uses the first (@sec:cnt-beds-and-coolers).

::: check chk:where-to-put-the-cold
1. Which of the four ways changes the conversion at the moment of the cooling? Why do the others not?
2. In the cooled tube, somebody lets a feed with twice as much A come in. Does the hill get higher or lower?
3. A plant uses the fourth way. After a week without work all of it is cold. What happens when the cold feed is let in again?
:::
