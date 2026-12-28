---
title: A quarter of a second
---

At 600 °C ethane takes minutes to break. At 850 °C most of it breaks between two ticks of a clock. This section puts numbers on the haste, and then it asks the question of the whole chapter: when do you have to stop?

## The clock of the tube {#sec:crk-clock}

A chain has many steps. But as long as the way back does not count, the whole thing behaves simply: the ethane goes at a speed that grows with the amount of ethane. That is a reaction of the first order (@def:fas-half-life).

::: proposition prop:crk-first-order (What is left) {lean="none: the first-order law of P2 with the constant of a model"}
A gas stays for the time $t$ at one temperature, and its feed breaks with the rate constant $k$. While the way back does not count, the share that is left is
$$ \frac{n}{n_0} = \mathrm{e}^{-kt}, \qquad\text{and the half-life is}\qquad t_{1/2} = \frac{\ln 2}{k}. $$ {#eq:crk-first-order}
:::

For $k$ we need a number, and we have to be honest about it. We found no open table with measured constants that we could print. So we use a *model* of our own:

$$ k = 4.5\times10^{13}\ \text{s}^{-1}\cdot \mathrm{e}^{-272\,000/(RT)}, $$ {#eq:crk-model-rate}

with $RT$ in J/mol. It is chosen so that it gives the right size: seconds at 700 °C and hundredths of a second at 850. Do not take it for a measured law.

::: example ex:crk-half-life (Four half-lives)
*The question.* How long is the half-life of ethane in the model at 700, 800, 850 and 900 °C?

*The plan.* Put the temperature in kelvin into @eq:crk-model-rate, and divide $\ln 2$ by $k$.

*For 850 °C.* $T = 1123$ K, and $272\,000/(8.314\times1123.15) = 29.13$. So $k = 4.5\times10^{13}\times\mathrm{e}^{-29.13} = 10.1$ s⁻¹, and the half-life is $0.693/10.1 = 0.069$ s.

*The four together.*

| Temperature in °C | $k$ in s⁻¹ | Half-life in s |
| ---: | ---: | ---: |
| 700 | 0.11 | 6.1 |
| 800 | 2.6 | 0.27 |
| 850 | 10.1 | 0.069 |
| 900 | 34.9 | 0.020 |

*Look back.* 200 degrees make the reaction 300 times faster. In the range of a cracker, 10 degrees more shorten the half-life by about a quarter.
:::

::: figure fig:crk-half-life-ladder {fig=t4-09-half-life-ladder width=1}
The half-life of ethane between 600 and 900 °C, in the model. Each line of the grid is ten times as long as the next one below. The bands show what else takes that long.
:::

@fig:crk-half-life-ladder shows the fall from minutes to the blink of an eye. At 850 °C half of the ethane is gone before you have finished one blink.

::: example ex:crk-time-in-the-tube (Where the simple law ends)
*The question.* How much ethane has reacted after 0.1, 0.2 and 0.4 s at 850 °C?

*The plan.* The share that reacted is $1 - \mathrm{e}^{-kt}$ with $k = 10.1$ s⁻¹.

*The numbers.* The exponents are 1.01, 2.02 and 4.03, so 64, 87 and 98 percent have reacted.

*Is this possible?* No. @ex:crk-steam says that ethane at 850 °C and 2 bar can go to 80 percent, or to 85 with steam. 98 percent lies above the end of the road.

*Look back.* The law of @prop:crk-first-order has a condition: the way back must not count. At 0.1 s this is nearly true. At 0.4 s it is false. When a computed number passes the equilibrium, the formula has left its field, and the arithmetic will not warn you.
:::

## Ethene is a station {#sec:crk-station}

Now put everything into one picture: the way forth, the way back, and the slow way on to soot. @fig:crk-stop-in-time does it for a gas at 850 °C.

::: figure fig:crk-stop-in-time {fig=t4-09-stop-in-time width=1 interactive=end-of-the-tube}
100 molecules of ethane at 850 °C and 2 bar, with half a molecule of steam for each. The curves are a model: the rate of ethane is @eq:crk-model-rate, and the rate of the soot is invented, so that the picture has the right shape. The dotted line is the end of the tube.
:::

Read the curve of ethene from the left. First it climbs steeply. Then ethane runs short, and the way back slows the climb. At about a quarter of a second it stands on top, at 69 of 100. After that it *falls*, because ethene now goes to soot faster than ethane replaces it. After half a second 59 are left, and after two seconds 22.

So the answer to the question of the chapter is: **less.** Twice the time does not give twice the ethene, and also not a little more. The gas has passed its station.

> **On the top of the hill.** The best moment to stop is when ethene is made as fast as it is lost. Before that you waste ethane, and after that you waste ethene.

Real furnaces do not wait for the top. Shortly before it, much ethane still comes out, but this ethane is not lost. It goes round again (@sec:crk-goes-back). The ethene that has become soot is lost. So the plant stops early. In our examples it stops when 65 percent of the ethane has reacted.

And why not cooler and longer? Move the temperature in the figure. At 800 °C the best moment is at 0.7 s, and it gives 58 of 100. At 900 °C it is at 0.08 s and gives 77. In the model both reactions get faster with the heat, but the good one gains more, because its hill is higher. So a cracker is as hot as its steel allows, and as short as its cooler allows.

## Stop! {#sec:crk-quench}

How do you stop a reaction that is over in tenths of a second? No valve is fast enough, and there is nothing to take away. There is only one way: take the heat out.

::: definition def:crk-quench (Quench) {lean="none: a definition"}
A **quench** is a cooling so sudden that a reaction stops where it is, before its products can go on.
:::

@fig:crk-line-of-temperature follows the gas through the plant. It comes in at about 600 °C. In the furnace it gets to 840 to 860 °C [@xu2024]. Behind the furnace it meets narrow tubes with water around them. There it falls by hundreds of degrees in some hundredths of a second.

::: figure fig:crk-line-of-temperature {fig=t4-09-line-of-temperature width=1}
The temperature of the gas on its way. The temperatures before and after the furnace come from a published model of a plant. The form of the curves and the times are ours.
:::

How cold is cold enough? The model says that at 850 °C half of the ethane breaks in 0.07 s. At 700 °C it takes 6 s, and at 600 °C nearly five minutes. So the first 200 degrees do most of the work. After them the plant can take its time.

The heat is not thrown away. The water around the narrow tubes boils and makes steam at a high pressure, and this steam drives the large machines of the cold end [@doeethylene2000]. The brake of the reaction is the engine of the plant.

## A tube that closes from inside {#sec:crk-soot}

Even a good quench cannot save everything. A little carbon settles on the wall of the tube, day after day. The people in the plant call it *coke*. It is a poor guest. It takes room, so the gas has to squeeze through. And it keeps the heat out, so the steel has to be hotter for the same work (@fig:crk-soot-in-a-tube).

::: figure fig:crk-soot-in-a-tube {fig=t4-09-soot-in-a-tube width=1}
A tube on its first day and after some weeks, cut across. The layer is drawn too thick, so that you can see it.
:::

After a few months the furnace has to stop and get rid of it [@wikipediasteamcracking2026]. That is one more reason for the steam, for a short time, and for a feed that is not too heavy. It also tells you what you see in a large plant: a row of furnaces side by side. One of them can rest while the others work.

::: figure fig:crk-check-stay-longer {fig=t4-09-check-stay-longer width=0.9}
For question 3. The ethene from one tube, against the time in the tube, drawn as a model.
:::

::: check chk:a-quarter-of-a-second
1. At one temperature the half-life is 0.10 s. How much ethane is left after 0.3 s, if the way back does not count?
2. Your formula says that 99 percent of the ethane has reacted. The equilibrium allows 80 percent. Which of the two is wrong, and why?
3. A tube ends at A, B or C in @fig:crk-check-stay-longer. Where does the most ethene come out? Where would a plant stop that can send its ethane round again?
4. Why does a quench work, although it does not take any molecule away?
:::
