---
title: A crowd of small bags
---

It is a hot day, and ten children walk home from the ice-cream shop. Each has a cone with the same ball of ice. One lives next door and arrives with nearly all of it. One lives a long way off and arrives with a wet hand. How much ice comes home in all? Nobody needs a map of the town for that. You need two things: how fast a ball melts, and how long each child walks.

## Each bag has its own clock {#sec:mdl-each-bag}

A vessel is such a town. Put the reacting liquid in thought into many small bags, so small that all molecules in a bag have the same time in the vessel. In each bag the reaction runs as in a small batch (@def:tnk-batch). When a bag comes to the outlet, its reaction is over. At the outlet all the bags are emptied into one bucket.

::: figure fig:mdl-bags-on-a-belt {fig=t6-08-bags-on-a-belt width=1}
Five bags that came in together. Each stays for its own time, and the A in it fades while it is inside. What counts is the mean of the bags that come out.
:::

What does a bag with the time $t$ bring to the bucket? For first order the share $\mathrm{e}^{-kt}$ of its A. How many bags have this time? The curve knows it: the share $E(t)\,\mathrm{d}t$. So multiply the two and add over all times.

::: derivation der:mdl-sum-over-ages (The sum over the ages) {lean="none: a mean over shares, the text says each step"}
1. The share $E(t)\,\mathrm{d}t$ of the molecules stays between $t$ and $t+\mathrm{d}t$ (@def:rtd-distribution).
2. In a reaction of first order each molecule of A has the same chance to react in each second, whatever its neighbours do. So of those that stay for the time $t$ the share $\mathrm{e}^{-kt}$ is still A.
3. Add the A of all groups. What is left, $1-X$, is
$$ 1-X = \int_0^\infty E(t)\,\mathrm{e}^{-kt}\,\mathrm{d}t . $$ {#eq:mdl-sum}
4. *Two tests.* In an ideal tube all molecules stay for $\tau$. Only one group is there, and $1-X = \mathrm{e}^{-k\tau}$. In an ideal tank $E = \mathrm{e}^{-t/\tau}/\tau$, and the integral is $1/(1+k\tau)$. Both are the results of Chapter 1.
:::

There is no model of the vessel in this. You need no stirrer, no wall and no picture. You need the curve and the rate.

::: figure fig:mdl-product-of-two {fig=t6-08-product-of-two width=1}
Two curves and their product. The first says how many stay for this time. The second says how much A they still have. The small area under the product is the A in the bucket.
:::

Real liquid has no bags, and the word is a thought. But there are streams in which it is nearly true. Drops of oil in water that never meet, and grains of a solid, carry their content through the vessel like small closed flasks. For such a stream the picture has a name.

::: definition def:mdl-segregated-flow (Segregated flow) {lean="none: a definition"}
In **segregated flow** the liquid runs through a vessel in parts that never exchange a molecule on the way. Molecules that came in together stay together, and different parts mix only at the outlet.
:::

## Ten rows and a sum {#sec:mdl-ten-rows}

The integral looks like work for a computer. For a measured curve it is a table with four columns.

::: example ex:mdl-ten-bags (How much reacts in the vessel with the invented pulse?)
*What we know.* The curve of @sec:rtd-colour-to-e, one value for each minute, with a mean of 3.35 minutes. A reaction of first order with $k = \qty{0.6}{min^{-1}}$. Many vessels have about this many chances: $k\bar t = 2.0$.

*What we do.* For each minute take the share $E$ and multiply it by $\mathrm{e}^{-kt}$ (@fig:mdl-sum-in-a-table). The first rows are $0.15\times0.549 = 0.082$ and $0.25\times0.301 = 0.075$.

*The sum* of the column is 0.212. So 21 of 100 molecules of A are left, and $X = 0.788$.

*Look back.* An ideal tube with the same mean gives $1-\mathrm{e}^{-2.01} = 0.866$, and a tank 0.668. Our vessel lies between them, as its curve does. Whoever uses only the mean and forgets the curve finds 0.866. Then in place of the 13 percent that he expects, 21 percent of the A run out at the end of the pipe. This is more than one and a half times as much.
:::

::: figure fig:mdl-sum-in-a-table {fig=t6-08-sum-in-a-table width=1}
The whole calculation. Look at the last column: the first two rows bring three quarters of the A that is left.
:::

## Who spoils the result? {#sec:mdl-who-spoils}

Look at the last column of the table once more. Of the 0.212 the molecules of the first two minutes bring 0.158, and they are only 40 percent of the crowd. The quarter that stayed for five minutes and more brings 0.008. Nearly all the A at the outlet comes from those who were in a hurry.

It helps little to keep the slow ones longer. A bag that has been in for eight minutes has reacted to 99 percent, and nothing more can be won in it. If you want a better result, stop the early ones. This is what a wall in a tank does.

The faster the reaction, the more this counts (@fig:mdl-faster-reaction).

| $k$ in 1/min | $k\bar t$ | $X$ from the curve | Tube with the same mean | Left: curve against tube |
| --: | --: | --: | --: | :-- |
| 0.1 | 0.3 | 0.273 | 0.285 | about the same |
| 0.3 | 1.0 | 0.582 | 0.634 | 1.1 times as much |
| 0.6 | 2.0 | 0.788 | 0.866 | 1.6 times as much |
| 1.0 | 3.4 | 0.897 | 0.965 | 2.9 times as much |
| 2.0 | 6.7 | 0.975 | 0.9988 | 21 times as much |

::: figure fig:mdl-faster-reaction {fig=t6-08-faster-reaction width=1 interactive=mdl-faster-reaction}
The same vessel with a slow and with a fast reaction. With the fast one the A at the outlet has nearly all come through in the first minutes.
:::

For a slow reaction the crowd does not matter. Nobody has many chances, and it is enough to know the mean. For a fast one with $k\bar t$ far above one, the shape of the curve decides, and above all its beginning. So before you spend a day on a tracer test, ask what you want from the vessel. For 30 percent a guess will do. For 99 percent you must know the first tenth of the crowd, as in the tank of drinking water in @sec:rtd-first-tenth.

::: figure fig:mdl-check-early-ones {fig=t6-08-check-early-ones width=1}
For the second question below. Two vessels with one mean.
:::

::: check chk:small-bags
1. One half of the molecules stays for 1 minute and the other half for 3 minutes. How much of A is left with $k = \qty{1}{min^{-1}}$? Is it more or less than if all of them stayed for 2 minutes?
2. Vessels P and Q in @fig:mdl-check-early-ones have the same mean. In which of them does more react, for first order with $k\bar t = 3$?
3. Why does the calculation with bags need no word about the stirrer?
:::
