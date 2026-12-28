---
title: How long is the tube?
---

How long must the tube of a cracker be? That sounds like a question for an engineer with a large computer. You can answer it with a pencil, five numbers and one logarithm. The five numbers are *not measured*. They come from the model of @eq:crk-model-rate, and the gas speed below is invented. So the answer has the right size, and nobody may build from it.

::: lab lab:crk-how-long (How long is the tube?) {kind=activity materials=none}

**Before you start.** You need squared paper, a ruler, a pencil and a calculator with $\ln$. It takes about half an hour. Guess first: how long is a tube in which 60 percent of the ethane breaks at 850 °C? As long as a finger, a car, a train? My guess: ______.

| Temperature in °C | 700 | 750 | 800 | 850 | 900 |
| --- | ---: | ---: | ---: | ---: | ---: |
| $k$ in s⁻¹ | 0.113 | 0.585 | 2.59 | 10.1 | 34.9 |

1. For each column compute $T$ in kelvin, $1000/T$ and $\ln k$.
2. Draw $\ln k$ upward against $1000/T$. Lay a straight line through the five points.
3. Read the slope from two points that lie far apart. Times $-R$ it is the hill $E_\mathrm{a}$, as in Volume P2 (@sec:fas-arrhenius-line).
4. Which time does the gas need at 800, 850 and 900 °C until 60 percent of the ethane has reacted? Use @prop:crk-first-order.
5. The gas runs at 100 m/s. How long is the tube at each of the three temperatures?
6. Now read @fig:crk-how-far-ethane-goes at 800 °C, on the curve without steam. How far can ethane go there at all? What does this say about your first answer?

:::

## What the line says {#sec:crk-line-says}

The points are $1000/T$ = 1.028, 0.977, 0.932, 0.890 and 0.852, with $\ln k$ = −2.18, −0.54, 0.95, 2.31 and 3.55. The line falls by 5.73 while $1000/T$ grows by 0.175. So the slope is $-32.7$ in thousands of kelvin, and $E_\mathrm{a} = 32{,}700\times8.314 = 272$ kJ/mol. That has to come out, because the model was made with it.

60 percent reacted means 40 percent left. So $kt = \ln(1/0.4) = 0.916$.

| Temperature in °C | Time in s | Length at 100 m/s |
| ---: | ---: | ---: |
| 800 | 0.35 | 35 m |
| 850 | 0.091 | 9.1 m |
| 900 | 0.026 | 2.6 m |

A house, a bus and a car. A hundred degrees make the tube more than ten times shorter. In the plant of the published model a tube goes through the fire twice, with about 10 m each time [@xu2024]. The gas there needs some way to get hot, too.

## What the line does not say {#sec:crk-line-does-not-say}

At 800 °C and 2 bar the equilibrium without steam stands at 59 percent. So dry ethane never gets to 60 percent there, however long the tube is. With half a molecule of steam for each ethane it can go to 65 percent. That is close above 60, and there the way back is strong. So the tube has to be longer than 35 m. How much longer? @eq:crk-first-order cannot tell you. The moving picture @fig:crk-stop-in-time can: at 800 °C it needs about 0.59 s, with its steam and its soot. That is 59 m.

And one more doubt. Did the gas run at 850 °C all the way? It came in at 600. It got hot on the way, and the reaction ate a good part of the heat. An engineer cuts the tube into short pieces and computes one after the other. The idea is the same as yours, with more paper.
