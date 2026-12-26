---
title: Dirt that grows
---

On its first day an exchanger is as good as the sums say. On the second day it is a little worse. Nobody has changed anything, and no part is broken. What happened?

## A layer nobody ordered {#sec:hxr-fouling}

Water leaves scale, milk leaves protein, the sea leaves shells and slime. All of them build a layer on the wall, and heat must go through it.

::: definition def:hxr-fouling (Fouling) {lean="none: a definition"}
**Fouling** is the growth of an unwanted layer on the wall of an exchanger. Its resistance $R_\text{f} = d_\text{f}/\lambda_\text{f}$ adds to the row of the clean wall:
$$ \frac1{U_\text{dirty}} = \frac1{U_\text{clean}} + R_\text{f} . $$ {#eq:hxr-fouling}
:::

::: figure fig:hxr-scale-under-a-lens {fig=t2-07-scale-under-a-lens width=1}
A steel wall of 1 mm with half a millimetre of scale. The layer is thinner than the steel, and it holds back three and a half times as much. A drawing, with computed resistances.
:::

Scale is mostly calcite with some water in its pores. Blocks of calcite with 10 to 20 % of water in them conduct with 2.5 to 2.1 W/(m K) [@wikipediathermalconductivities2026]. We take 2.2. This is a seventh of the conductivity of the steel below it. So a layer of scale counts like a layer of steel that is seven times as thick (@fig:hxr-scale-under-a-lens).

::: example ex:hxr-scale (What does a tenth of a millimetre cost?)
Two walls of 1 mm of steel get the same layer of scale. The first has fast water on both sides, with 5000 W/(m² K). The second has water on one side and air with 50 W/(m² K) on the other. What do 0.1 mm and 0.5 mm of scale do to $U$?

*The layer.* Its resistance is $0.0001/2.2 = 0.045$ m² K/kW for 0.1 mm, and 0.227 for 0.5 mm.

*Water and water.* The clean row is 0.463 m² K/kW, so $U = 2160$ W/(m² K). With 0.1 mm the row is 0.508, and $U = 1970$. This is 9 % less. With 0.5 mm the row is 0.690, and $U = 1450$. A third is gone.

*Water and air.* The clean row is 20.26 m² K/kW. With 0.5 mm it is 20.49, and $U$ goes from 49.4 to 48.8 W/(m² K). This is 1 % less.

*Look back.* The same dirt is a disaster for one exchanger, and the other one hardly notices it. The better your exchanger is, the more it suffers from dirt. It is the rule of the largest resistance once more (@sec:hxr-money).
:::

## Milk that sticks {#sec:hxr-milk-film}

Milk brings its own layer. Above about 65 °C some of its proteins change their shape and stick to the hot steel, together with a phosphate of calcium [@tarapata2025; @tetrapakheat2026]. The hotter the wall is, the more of it sticks. So a dairy does not heat with steam at a high temperature. It heats with water that is only a few degrees hotter than the milk. A small step is good here too, and now for a second reason.

The layer grows by the hour and not by the year. A dairy cleans its plates at the end of each production run [@tetrapakheat2026]. Engineers know this, and they order more plates than the clean sum asks for. In dairies the extra area is often 70 to 80 % [@tarapata2025].

A third kind of layer is alive. In river water and sea water small living things settle on the wall, and more settle on top of them. A slimy film is mostly water, so its conductivity is near 0.6 W/(m K). A tenth of a millimetre of slime holds back as much as a third of a millimetre of scale.

## How it grows {#sec:hxr-growth}

The simplest picture is a layer that grows by the same amount each day. Then $R_\text{f}$ goes up along a straight line. $U$ does not fall along a line. It falls fast at first and then more slowly, because a thin layer hurts a clean wall most (@fig:hxr-u-falls-with-time).

::: figure fig:hxr-u-falls-with-time {fig=t2-07-u-falls-with-time width=1}
The overall coefficient of an exchanger with fast water on both sides, over 90 days with three cleanings. The layer adds 0.01 m² K/kW on each day. The rate is invented, the curve is computed.
:::

Not all layers grow like this. Some wait for a time before they start. Some grow more and more slowly and then stay as they are, because the stream takes away as much as settles [@wikipediafouling2026].

::: figure fig:hxr-sweeping-away {fig=t2-07-sweeping-away width=1}
Two ways to keep a wall clean. Fast flow pulls loose dirt off the wall. In slow corners it settles and stays. A drawing.
:::

This is the first thing you can do against fouling: let the stream run fast (@fig:hxr-sweeping-away). For water in tubes about 2 m/s is a usual aim [@wikipediafouling2026]. The price is a stronger pump, and Chapter 2 tells you how much stronger. The second thing is to put the dirty stream where a brush can reach it, inside straight tubes and not in the shell round them. The third is to keep the wall from getting too hot. The fourth is to clean.

One way of saving is not a way. If you order an exchanger far too large, the streams in it run slowly, and slow streams foul more. The extra area then invites the dirt that it was meant for.

## Choose a day {#sec:hxr-clean}

Cleaning costs money, because the plant stands still and somebody must work. Not cleaning costs money too, because the heater must give what the plates no longer give. When do you clean?

Take the simple case. A cleaning costs $K$. The cost of the lost heat grows by $c$ with each day since the last cleaning. After $t$ days the lost heat has cost $ct^2/2$, because the cost per day has gone up from 0 to $ct$. For each day of the round the mean cost is
$$ k(t) = \frac Kt + \frac{ct}2 . $$ {#eq:hxr-clean}
The first part falls when you wait, and the second one grows. The sum is smallest where the two are equal, and this is at $t = \sqrt{2K/c}$.

::: derivation der:hxr-clean (The best day) {lean="none: a short argument with one square"}
Write the sum as a square: $\dfrac Kt+\dfrac{ct}2 = \left(\sqrt{\dfrac Kt}-\sqrt{\dfrac{ct}2}\right)^2 + \sqrt{2Kc}$. The last part does not depend on $t$. The square is never negative, and it is zero for $K/t = ct/2$. So the smallest mean cost is $\sqrt{2Kc}$, and it comes at $t = \sqrt{2K/c}$.
:::

::: figure fig:hxr-day-to-clean {fig=t2-07-day-to-clean width=1}
The mean cost of one day against the days between two cleanings, for a cleaning of 400 € and a loss that grows by 10 € a day. The prices are invented, the curves are computed.
:::

With 400 € for a cleaning and a loss that grows by 10 € a day, the best round has 9 days and costs 89 € a day (@fig:hxr-day-to-clean). Look at the shape of the curve near its lowest point. With 12 days in place of 9 you pay 93 €. *The best day is not sharp.* So clean when it fits, on a day when the plant stands still in any case. But do not go far away from it. With 2 days or with 40 days you pay 210 €.

::: check chk:dirt-that-grows
1. A clean exchanger has $U = 2000$ W/(m² K). After a month it has 1600. What is the resistance of the layer? How thick is it if it is scale?
2. An exchanger for air and water and one for water and water stand in the same plant, and you can clean only one this week. Which one do you take?
3. The cost of a cleaning goes up from 400 to 1600 €. How many days do you wait now?
:::
