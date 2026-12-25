---
title: The dew point
---

You warmed the air, and the frame grew. Now go the other way. Take the summer air of 25 °C and 60 percent and cool it, without touching its water. The frame shrinks around the 1.90 kPa. At 20 °C it is 81 percent. At 17 °C it is 98 percent. At 16.7 °C the frame is exactly full. And one degree further?

There is no room for all of the water any more. Some of it must leave the air, and it does so on the coldest thing it meets. This is the drop on your glass (@fig:vap-cool-until-it-gives).

::: definition def:vap-dew-point (Dew point) {lean="none: a definition, with nothing to prove"}
The **dew point** $T_\mathrm{dew}$ of air is the temperature at which its water vapour would be saturated, when the air is cooled at the same whole pressure:
$$ p^*(T_\mathrm{dew}) = p_\mathrm{w} . $$ {#eq:vap-dew-point}
:::

::: figure fig:vap-cool-until-it-gives {fig=t1-06-cool-until-it-gives width=1}
The way of the summer air. Cooling goes to the left at the same pressure of the water, until the line of the table stops it. Below the dew point the state follows the line, and what is missing has become drops.
:::

To find the dew point you read the table from right to left, as you did for boiling (@sec:vap-read-both-ways). Divide nothing and look up once.

Now the two glasses. The glass with ice has a wall of 2 °C, far below 16.7 °C: it gets wet. The glass with water of the room has 24 °C: it stays dry. The answer to the question of the first page is a comparison. **A wall gets wet when it is colder than the dew point of the air.** It is not enough that it is colder than the air.

::: figure fig:vap-three-views-dew {fig=t1-06-three-views-dew width=1}
One event in three views. What you see: a wet glass. What the molecules do: at the cold wall more of them stay than leave. What the symbols say: the wall lies to the left of the dew point on the line.
:::

::: example ex:vap-dew-from-glass (A glass as a measuring instrument)
*The question.* In a room of 22 °C you cool a cup slowly with ice. At 14 °C the first mist comes on the outside. How large is the humidity of the room?

*At the wall* the water is saturated at 14 °C, so $p_\mathrm{w} = p^*(14\,°\mathrm{C}) = \qty{1.60}{kPa}$.

*In the room* the same water stands under the frame of 22 °C, which is 2.65 kPa:
$$ \varphi = \frac{\qty{1.60}{}}{\qty{2.65}{}} = \qty{0.60}{} . $$

*Look back.* You found the humidity with a cup, some ice and a thermometer, and with a table. People used this road for a long time before there were electric instruments. @sec:vap-lab-glass lets you try it.
:::

## Where it gets wet {#sec:vap-where-wet}

The same comparison explains many wet things (@fig:vap-where-it-gets-wet). A window in winter is the coldest wall of the room, so it is the first to get wet. A pipe with cold water drips in summer, although it has no leak. You come from the cold street into a warm room, and your spectacles go white. A bridge loses heat on both sides, and no warm ground lies under it, so it is wet or icy in the morning when the road beside it is still dry.

::: figure fig:vap-where-it-gets-wet {fig=t1-06-where-it-gets-wet width=1}
Four cold walls: a window, a pipe with cold water, spectacles in winter, a bridge in the morning. In each case the wall is colder than the dew point of the air beside it.
:::

In a flat the wall that matters is one you do not look at (@fig:vap-wall-with-a-cold-spot). The air of a room has 20 °C and 60 percent. Its dew point is 12.0 °C. A corner behind a cupboard has 13 °C, because the outer wall is thin there and no warm air comes by. The corner is above the dew point. It gets no drops. But the air right at its surface has the same 1.40 kPa of water under a frame of only 1.50 kPa, and that is 94 percent. It is damp there day and night, and mould does not wait for drops.

::: figure fig:vap-wall-with-a-cold-spot {fig=t1-06-wall-with-a-cold-spot width=1}
A corner of a house in winter, with temperatures that we chose. The numbers in blue are the relative humidity of the air directly at the wall. The room has 60 percent, the corner 94.
:::

So the advice of offices for health has a reason that you can now compute. The office for the environment of the United States says: keep the humidity in a home below 60 percent, and best between 30 and 50, and look at the windows, because water on them can be a sign of too much [@epamould2026]. With 45 percent in the room, the same corner has 70 percent.

## A box that takes water out of air {#sec:vap-cold-coil}

If a cold wall takes water from the air, you can do it on purpose. That is the *coil*: a bundle of cold pipes in a stream of air. Each air conditioner has one, and so has each machine that dries a cellar.

::: figure fig:vap-coil-with-streams {fig=t1-06-coil-with-streams width=1}
The coil as a box. One stream comes in, and two leave: air with less water, and liquid water. The dry air goes through and does not change.
:::

::: example ex:vap-cold-coil (How much water runs off?)
*The question.* Air of 30 °C and 70 percent goes over a coil and leaves it saturated with 10 °C. How much water runs off?

*The box and the basis:* the line goes around the coil. We count for 1 kg of *dry* air, because that goes in and comes out. Moist air would be a bad basis: it loses mass on the way.

*In:* $p_\mathrm{w} = 0.70 \times 4.25 = 2.97$ kPa, and $\omega_1 = 0.622 \times 2.97/(101.3 - 2.97) = 18.8$ g/kg.

*Out as vapour:* saturated at 10 °C, $\omega_2 = 0.622 \times 1.23/(101.3 - 1.23) = 7.6$ g/kg.

*The account of the water:* what comes in goes out, as vapour or as liquid.
$$ m_\text{liquid} = \qty{18.8}{} - \qty{7.6}{} = \qty{11.2}{g} \quad \text{for each kilogram of dry air.} $$

*In an hour:* 1000 m³ of the warm air have 1130 kg of dry air in them. So 12.6 kg of water run off, more than a bucket.

*A second way, without the ratio:* 1000 m³ at 30 °C with 2.97 kPa of water hold $n = pV/(RT) = 1180$ mol of it, and that is 21.2 kg. The 1130 kg of dry air carry 7.6 g each out of the box, 8.6 kg. The difference is again 12.6 kg.

*Look back.* The coil had to be at 10 °C or colder. With a coil of 25 °C not one drop would come, however large it is, because the dew point of this air is 23.9 °C.
:::

The air behind the coil is cold and has 100 percent. Would you call that dry? Warm it to 22 °C, and the same 7.6 g/kg are 46 percent, and everybody is content. This is how the machine works: *cool it to take the water, then warm it to use it*. How much heat that costs is a question for Chapter 8.

::: figure fig:vap-check-dew {fig=t1-06-check-dew width=1}
For question 1 below. The state of a room on the line of water, and three walls with their temperatures.
:::

::: check chk:vap-dew-point
1. Read the dew point of the room in @fig:vap-check-dew. Which of the three walls get wet?
2. A room has 22 °C and 50 percent. What is its dew point? What if it has 60 percent?
3. You warm a room without adding water. Does its dew point change?
4. A forecast says: "tonight the air cools to 8 °C, the dew point is 10 °C." What will you see on the grass in the morning?
:::
