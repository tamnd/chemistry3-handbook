---
title: Two averages, one number
---

Both curves come from one number, $p$. So the averages must come from it, too. The first one you know. The second one needs a drawing, or a walk.

## A sum in a square {#sec:flr-sum-in-a-square}

All shares of the mass together must give 1. Do they? In @eq:flr-mass this asks for the sum $1 + 2p + 3p^2 + 4p^3$ and so on, without an end. You do not need calculus for it. You need a square.

::: figure fig:flr-sum-as-a-square {fig=m1-05-sum-as-a-square width=0.9}
A square whose two sides are both cut into pieces of 1, $p$, $p^2$ and so on. All fields with the same colour have the same area. Drawn for $p = 0.7$.
:::

::: derivation der:flr-sum-as-a-square (The sum with x) {lean="none: a drawing for two known sums"}
*One side.* Call the length of a side $S = 1 + p + p^2 + \dots$ Without its first piece the side is $p + p^2 + \dots$, and that is $p$ times the whole side. So $S = 1 + pS$, and
$$ S = \frac{1}{1-p}. $$ {#eq:flr-side}

*The fields.* The field in the corner has the area 1. Next to it lie two fields of the area $p$. Then come three of the area $p^2$, then four of the area $p^3$. Each new colour has one field more.

*The square.* All fields together fill the square, so
$$ 1 + 2p + 3p^2 + \dots = S^2 = \frac{1}{(1-p)^2}. $$ {#eq:flr-square}
:::

Multiply @eq:flr-square by $(1-p)^2$, and the shares of the mass add up to 1. Multiply it by $1-p$ only, and you have the mean number of units in a chain, each length times its share: $X_\mathrm{n} = 1/(1-p)$. This is the Carothers equation (@eq:stg-carothers). In Chapter 4 it came from counting links. Now it comes from chance, and the two agree.

## Stand on a unit {#sec:flr-stand-on-a-unit}

The mass average has a meaning that needs no sum. Mark one *unit* of the sample, any one. How long is the chain in which it sits?

A long chain has more units, so you land in it more often. Each chain counts as often as it has units. This is the weight of the mass average. So *the mass average is the mean length of the chain of a marked unit*.

::: figure fig:flr-stand-on-a-unit {fig=m1-05-stand-on-a-unit width=1}
A marked unit in its chain. To the right the walk is that of the row of digits. To the left it is the same.
:::

::: derivation der:flr-dispersity (The mass average and the dispersity) {lean="none: a walk in two directions"}
*To the right.* From the marked unit to the right end you ask at each unit whether there is a link. This is the row of digits again. The mean number of units is $1/(1-p)$, with the marked one.

*To the left.* The chain has no memory and no direction. So this is $1/(1-p)$, too, with the marked one.

*Together.* We have counted the marked unit twice:
$$ X_\mathrm{w} = \frac{2}{1-p} - 1 = \frac{1+p}{1-p}. $$ {#eq:flr-mass-average}

*The ratio.* Divide by $X_\mathrm{n} = 1/(1-p)$:
$$ \text{Đ} = \frac{X_\mathrm{w}}{X_\mathrm{n}} = 1 + p. $$ {#eq:flr-dispersity}
:::

For the digits this promises $2\times10 - 1 = 19$ units. Our 96 chains have a mass average of 19.01.

A bus stop has the same surprise. Buses leave by chance, one in ten minutes as a mean. You come at any moment. The gap in which you stand is about twenty minutes long, because you land in a long gap more often than in a short one.

## Never far from two {#sec:flr-near-two}

Now read @eq:flr-dispersity from left to right. At the start $p = 0$, there are only single units, and Đ is 1. Then it rises. For each sample that is long enough to be a plastic, $p$ is above 0.98, and Đ lies between 1.98 and 2 (@fig:flr-dispersity-goes-to-two).

::: figure fig:flr-dispersity-goes-to-two {fig=m1-05-dispersity-goes-to-two width=0.95}
The dispersity against the conversion. It is a straight line from 1 to 2. Computed.
:::

This is a strong statement. It holds no fact about nylon or about polyester. It does not name a temperature, a catalyst or a plant. If each end meets by chance and no end knows its length, a dispersity near 2 must come out.

| Sample | Number average, units | Mass average, units |
| --- | --- | --- |
| D | 25 | 49 |
| E | 25 | 26 |
| F | 25 | 80 |

Table: Three samples for the first question.

::: check chk:flr-two-averages-one-number
1. Which sample of the table can have a Flory distribution? What is its $p$?
2. How large are both averages and Đ for $p = 0.995$?
3. How many fields of the area $p^6$ are in the square of @fig:flr-sum-as-a-square?
4. You mark one *chain* and not one unit. Which average do you get?
:::
