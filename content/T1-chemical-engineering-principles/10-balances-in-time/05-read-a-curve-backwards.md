---
title: Read a curve backwards
---

Until now you knew the flows and drew the content. A detective has it the other way round. She has only the content, a curve on a piece of paper, and she wants to know what flowed. Can that work?

## The slope is a flow {#sec:tim-slope}

Read @eq:tim-content from right to left. The slope of the content *is* the difference of the flows. So whoever has written down a level has written down a flow meter, too. There only has to be one flow that you know, for example zero.

::: figure fig:tim-slope-tells-the-flow {fig=t1-10-slope-tells-the-flow width=1}
The content of a water tank on a roof during one day. Where the curve goes down steeply, people take showers. Where it goes up, the pump runs.
:::

In @fig:tim-slope-tells-the-flow the tank loses 300 L between 7 and 8 o'clock. The pump was off. So the house took 300 L in this hour. Between 13 and 15 o'clock the tank gains 800 L, so 400 L in each hour. Is this the flow of the pump? No. It is the pump *minus* what the house took at the same time. You always get the difference only. For one of the two flows you need something else that you know.

::: example ex:tim-find-the-leak (A house that drinks at night)
From one o'clock to five in the morning everybody is asleep. The water meter of the house shows 24 L more at the end than at the beginning. *Is something wrong?*

*The flow:* $24/4 = 6$ L/h. It is small. In a glass it would be a thin stream: $6000/3600 = 1.7$ mL in each second.

*In a day:* $6 \times 24 = 144$ L, more than many a person uses.

*In a year:* $0.144 \times 365 = 53$ m³. This is a room of 20 m² filled up to the ceiling with drinking water.

*What does the account say?* The flow into the house is not zero at a time at which every flow that we know is zero. So there is one that we do not know. It may be a toilet that runs, or a pipe in the ground. The account does not say *where*. It says *that*.
:::

Water works look for leaks in whole streets like this. At three in the morning a town should be nearly quiet.

::: figure fig:tim-find-the-leak {fig=t1-10-find-the-leak width=1}
The water meter of a house during a night. In a tight house the line is flat between one and five.
:::

## A curve that comes to rest tells you two things {#sec:tim-two-things}

Take a room again, with people in it. The carbon dioxide rises and then goes to its end. From such a curve you can read two numbers and not only one:

- *The mean time* from the way there, or from the way back when the people have gone. It tells you the fresh air: $\dot V = V/\tau$.
- *The end* from the height. Together with the fresh air it tells you how much the people put in.

::: figure fig:tim-classroom {fig=t1-10-classroom width=1}
Our model of a classroom with 180 m³ and 25 pupils. Closed windows, and then open windows. The dashed line shows where the closed room would go.
:::

::: example ex:tim-classroom (A lesson behind closed windows)
Twenty-five pupils together breathe out 0.45 m³ of carbon dioxide in an hour, by the same round number as in @ex:tim-room. The room has 180 m³. With closed windows only 40 m³ of fresh air come in through the gaps in an hour. *How bad does the air get in a lesson of 45 minutes?*

*At first* nothing leaves that counts. The slope is $0.45/180 = 0.0025$ in an hour. That is 2500 ppm per hour.

*The end:* $0.45/40 = 0.011$, so 11,000 ppm more than outside. And the mean time is $180/40 = 4.5$ h.

*After 45 minutes* the room is far away from its end:
$$ \qty{11250}{} \times \left(1 - \mathrm{e}^{-\qty{0.75}{}/\qty{4.5}{}}\right) = 1730 $$
ppm more than outside, so 2150 ppm. The lesson ends long before the curve does. With the slope of the beginning you would have found $0.75 \times 2500 = 1875$ ppm. That is not bad for a sum in your head.

*Then somebody opens all windows* and 900 m³ come in each hour. The mean time is $180/900 = 0.2$ h, or 12 minutes. The new end lies only 500 ppm above outside, with the whole class in the room.
:::

Why do people measure just the carbon dioxide? In such rooms it is far below what harms you. But it is a *counter*. Where the carbon dioxide of the breath stays, much else from the breath stays, too: water, smell and fine drops that can carry viruses. It is the dye in our tank (@sec:tim-mean-time). It shows how much old air is in the room, and it costs nothing, because people bring it along.

## What the curve cannot say {#sec:tim-cannot-say}

Two boxes with different insides can draw the same curve. A room of 50 m³ with 25 m³/h of fresh air and a room of 200 m³ with 100 m³/h have the same mean time. The way back looks *the same* in both. From the curve you get a quotient. If you want the flow, you need the volume from somewhere else, for example from a tape measure.

And be careful with the wish to see a curve where there is only noise. Three points always lie on some $\mathrm{e}$-function, more or less. So test it on logarithmic paper (@fig:tim-straight-on-log-paper), subtract the value outside first, and ask what else may have changed: a door, a wind, a person who came back. In @lab:tim-room you do this with a real office, and it will not let you off easily.

::: figure fig:tim-check-backwards {fig=t1-10-check-backwards width=1}
Check question. A bedroom of 30 m³ with two people asleep, in two nights. In one of them the window was closed, in the other one it stood ajar. Which curve is which, and how much fresh air came in each time?
:::

::: check chk:tim-backwards
1. Answer the question of @fig:tim-check-backwards.
2. A rain barrel has an area of 0.30 m². In a shower its level rises by 4 cm in 10 minutes. How large is the flow from the roof?
3. The carbon dioxide in an empty room falls from 1420 to 920 ppm in one hour. Outside there are 420 ppm. The room has 70 m³. How much fresh air comes in in an hour?
4. In the figure of the tank on the roof, the curve is flat from 9 to 11 o'clock. Does this prove that nobody used water?
:::
