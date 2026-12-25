---
title: The last percent
---

A curve can hide what matters. @fig:stg-length-against-conversion shows the mean length against the conversion. For most of the way it seems that nothing happens. Then the curve turns up like a wall.

::: figure fig:stg-length-against-conversion {fig=m1-04-length-against-conversion width=1 interactive=slide-the-conversion}
The mean length against the share of ends that have reacted, for equal numbers of both ends. Four marks are at 90, 95, 98 and 99 percent. Computed from the Carothers equation.
:::

## Ask what is left {#sec:stg-what-is-left}

The wall is an effect of the question. We asked how many ends have reacted. Ask the other question: how many ends are *left*? At 95 percent 5 of 100 are left, and at 99.5 percent half of one. This is ten times less, so the chains are ten times longer.

::: figure fig:stg-scale-that-opens-the-end {fig=m1-04-scale-that-opens-the-end width=1}
The same equation against the share of ends that are left, on a scale where each step is a factor of ten. The wall has become a straight line. Computed.
:::

In @fig:stg-scale-that-opens-the-end each step to the right takes away nine tenths of the free ends, and each step makes the chains ten times longer. No step is better than another one. You can also say it like this: *half the ends, twice the length*.

So how far must a reaction go? Turn @eq:stg-carothers round:
$$ p = 1 - \frac{1}{X_\mathrm{n}}. $$ {#eq:stg-wanted}

| Wanted length, units | Conversion | Free ends of 1000 |
| --- | --- | --- |
| 10 | 0.900 | 100 |
| 50 | 0.980 | 20 |
| 100 | 0.990 | 10 |
| 200 | 0.995 | 5 |
| 500 | 0.998 | 2 |

Table: The price of a length. From 200 to 500 units only three more ends of 1000 must react.

Compare this with the work of Volume O2. There a yield of 95 percent means that 5 percent of the molecules are something else. You can separate them, throw them away and keep a pure product. Here you cannot. The ends that have not reacted sit on the product, one at each end of each chain. No filter takes them off.

## The monomer goes first {#sec:stg-monomer-goes-first}

There is another surprise in the crowd of @fig:stg-who-joins-whom. The single molecules disappear early. How many are left?

A single molecule is one whose two ends are both free. The chance that one end is free is $1 - p$. If the two ends do not know of each other, the chance for both is
$$ (1-p)^2. $$ {#eq:stg-free-monomer}

At 50 percent this is a quarter of all units. At 90 percent it is one unit of 100, and the mean chain has only 10 units. So an analysis that finds no monomer any more says nothing about long chains. Nearly all of the way to them still lies ahead.

::: figure fig:stg-monomer-goes-first {fig=m1-04-monomer-goes-first width=1}
Two things against the conversion. The falling curve is the share of the units that are still single molecules. The rising one is the mean length. Computed.
:::

Keep this picture for Chapter 7. There the chains grow in another way: long chains are there from the first minute, beside a lot of monomer that has not reacted yet.

## How long does the tail take? {#sec:stg-tail}

The last ends are few, and few ends meet rarely. So the end of the reaction is slow. How slow?

We need one assumption. *An end reacts at the same speed at a short chain and at a long one.* The end does not know how long its chain is. A long molecule is slow as a whole, but its end moves with the few units next to it, and it looks for a partner in a small region. This is a model, and it is the usual one.

::: derivation der:stg-second-order (The length grows as a straight line) {lean="none: a rate law and its integral"}
*Rate.* Both sorts of ends have the same concentration $c$. A link needs one of each, so
$$ -\frac{\mathrm{d}c}{\mathrm{d}t} = kc^2. $$

*Integral.* This is the second order of @der:fas-second-order. From the concentration $c_0$ at the start,
$$ \frac{1}{c} = \frac{1}{c_0} + kt. $$

*Length.* The share of ends that are left is $c/c_0 = 1 - p$. Multiply by $c_0$:
$$ X_\mathrm{n} = \frac{c_0}{c} = 1 + kc_0t. $$ {#eq:stg-line}
:::

Is this good or bad news? The length grows by the same amount in each hour. It does not slow down. But the *links* form more and more slowly, because few ends are left. The line stays straight all the same, because each new unit of the mean needs fewer links than the one before.

::: figure fig:stg-length-is-a-line-in-time {fig=m1-04-length-is-a-line-in-time width=1}
One reaction, drawn in two ways. The conversion rises fast and then creeps. The mean length is a straight line. The time is counted in units of the time that the first half needs. Computed.
:::

::: example ex:stg-time-of-the-tail (Ten units and a hundred)
A reaction follows @eq:stg-line. It needs one hour to bring the mean length from 1 to 10. When is it at 100?

The mean must grow by 9 units for the first mark and by 99 for the second one. The rule gives the same growth in each hour, so the time is $99/9 = 11$ hours.

In the first hour 90 percent of the ends react. In the ten hours after it, 9 percent more.
:::

Real reactions of this kind bend. The melt gets thick, the ends meet more slowly, and water has a longer way out. A real curve in @sec:stg-solid shows such a bend. But the main lesson stays: a long chain is a matter of patience, and the patience is not spent on the mass. It is spent on the last few ends.

::: figure fig:stg-check-what-conversion {fig=m1-04-check-what-conversion width=0.9}
Three samples on the scale of what is left. The numbers of the axis are the shares of free ends.
:::

::: check chk:stg-the-last-percent
1. Read the mean lengths of the samples R, S and T in @fig:stg-check-what-conversion. What are their conversions?
2. A batch goes from 98 to 99 percent, and another one from 50 to 51. Both make the same number of links. By what factor does the mean length grow in each?
3. Which share of the units is still single at $p = 0.95$?
4. A reaction with a straight line of length needs two hours from 1 to 21 units. How long does it need from 101 to 121?
:::
