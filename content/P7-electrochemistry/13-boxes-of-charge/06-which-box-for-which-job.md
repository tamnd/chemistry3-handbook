---
title: Which box for which job?
---

There is no best battery. There is a job, and there are boxes, and each box is good at something else. Two numbers sort most of them.

## Energy against power {#sec:pwr-energy-and-power}

The first number is energy for each kilogram: how long can it work? The second one is power for each kilogram: how fast can it give? @fig:pwr-boxes-on-one-graph has both. Such a map is called a [Ragone plot]{.idx}.

::: figure fig:pwr-boxes-on-one-graph {fig=p7-13-boxes-on-one-graph width=1}
Boxes on one map. Both axes go in steps of ten. Each box is a band, because each kind is built in many ways. The slanted lines are times: a box on such a line is empty after this time at its power. Bands from public pages [@wikipediasupercapacitor2026; @wikipedialeadacid2026; @wikipedialfp2026].
:::

Divide the energy by the power and you get a time. A lithium cell with 150 Wh/kg that works at 300 W/kg is empty after half an hour. A capacitor with 2 Wh/kg at 5000 W/kg is empty after 1.4 s.

Why does nothing stand in the upper right corner? You have met the reasons. A box with much energy has thick layers, and thick layers are a long way. A box with much power has thin layers, and then metal and wall weigh more than the grains. A capacitor uses only the skin of its carbon, and the skin holds little. A maker can move a cell along this trade, and new materials move the whole band. Nobody gets both ends for nothing.

A fuel cell fits badly on this map, and this is its charm. Its power sits in the stack, and its energy sits in the tank. If you want to work twice as long, you need a larger tank and no larger stack. In a battery the two always grow together.

## The number that decides {#sec:pwr-number-that-decides}

For each job ask first which of the two numbers runs out.

::: example ex:pwr-start (Starting a motor)
A motor needs 150 A at 10 V for two seconds, so 1.5 kW. How heavy is a box that can do it?

*By energy.* $1500\times2/3600 = 0.83\text{ Wh}$. A lead battery with 35 Wh/kg would need 24 g.

*By power.* A lead battery gives 180 W/kg, so it needs $1500/180 = \qty{8.3}{kg}$.

*Power decides,* by a factor of 350. The battery in the car is heavy because of the two seconds, and it starts the motor many times on one charge.

*A capacitor.* By energy, with 2 Wh/kg: 0.42 kg. By power, with 5000 W/kg: 0.30 kg. Here both numbers are nearly in balance.
:::

::: example ex:pwr-day (A day on the road)
A car goes 300 km with 16 kWh for 100 km. How heavy is the battery?

*By energy.* 48 kWh with 150 Wh/kg: 320 kg.

*By power.* A strong push of 100 kW with 300 W/kg: 333 kg.

*Both numbers are alike.* With a smaller battery the car would go less far and also push less.
:::

| Job | What decides | A good box | What you pay |
| --- | --- | --- | --- |
| a torch that lies in a drawer for years | it must keep its charge | zinc with $\ce{MnO2}$ | it works once |
| start of a motor | power for seconds | lead | weight |
| a bus that brakes and starts | power, a million times | capacitor | energy for a minute only |
| telephone, car | energy and power | lithium-ion | care, and years |
| one night for a street | energy, many cycles | lithium-ion, iron phosphate | price |
| a dark month | energy without end | hydrogen in a tank | two thirds of the electricity (@sec:cor-there-and-back) |

Table: Jobs and boxes. The table compares weight and use. Price, place and raw materials can turn a choice round.

## One cell, one volume {#sec:pwr-map}

You have reached the last box. Now look back, for the whole volume is inside a single cell (@fig:pwr-map-of-the-volume).

::: figure fig:pwr-map-of-the-volume {fig=p7-13-map-of-the-volume width=1}
A cell at work, and the chapters of this volume at the places that they explain.
:::

The ions carry the current, each with its own share (Chapter 1). The voltage sits in steps at the borders, and only a whole cell shows it (Chapter 2). The ions keep a cloud around them (Chapter 3), and at the metal they pack into a layer (Chapter 4). At rest the amounts set the volts (Chapter 5), and their change with warmth is an entropy (Chapter 6). Then the current flows. The step has its price (Chapter 7), the wall chooses who may pass (Chapter 8), and the partners need time for the way (Chapter 9). A voltage that runs up and down, and a small wave, ask the cell which part is slow (Chapters 10 and 11). When two reactions share one metal, it rusts (Chapter 12).

One question is left, and it is the oldest one: what is the voltage of *one* electrode? The next chapter asks it.

::: check chk:which-box-for-which-job
1. A box has 40 Wh/kg and 2000 W/kg. How long does it last at full power?
2. Why does a doubled tank double the range of a car with a fuel cell, but not its power?
3. A watch needs 2 µW. How long would the 2.6 Wh of an AA cell last on paper? Which of the numbers of this section is then without meaning, and what will end the cell?
4. Somebody wants to brake a train with a lead battery. Which number is the trouble?
:::
