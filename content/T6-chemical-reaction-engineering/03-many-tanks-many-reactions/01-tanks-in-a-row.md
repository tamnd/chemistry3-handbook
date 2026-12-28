---
title: Tanks in a row
---

One stirred tank with two chances turns 67 percent of A into B. Now cut the tank in two. Each half gets its own stirrer, and the outlet of the first runs into the second. There is not one litre more than before. The conversion goes up to 75 percent.

::: figure fig:sel-row-of-tanks {fig=t6-03-row-of-tanks width=1}
Three equal tanks, one after the other, with two chances in all. The columns show how much A is in each of them. The dashed line is the level in one large tank with the same volume. Not to scale.
:::

Why does a wall help? In one large tank the whole reaction runs at the low level of the outlet. In a row only the *last* tank has this low level. The first one is still rich in A, and there the reaction is fast (@fig:sel-row-of-tanks). Each wall keeps a rich part from being thinned by a poor one.

::: definition def:sel-tanks-in-series (Tanks in series) {lean="none: a definition, with nothing to prove"}
**Tanks in series** are stirred tanks in a row, where the whole outlet of each tank is the feed of the next one. $N$ is the number of tanks. If nothing else is said, all tanks have the same volume and the same rate constant, and $\tau$ is the space time of all of them together.
:::

Chapter 1 had such a row already, without the name. There a tube was cut into ten slices, and each slice was reckoned with the rate at its end (@ex:tnk-tube-in-ten-steps). A slice that is mixed is a small tank.

## A factor for each tank {#sec:sel-a-factor}

For a reaction of first order you need no new idea. Each tank sees the same number of chances, and each of them leaves the same share.

::: derivation der:sel-row-of-tanks (N equal tanks, first order) {lean="none: the balance of one tank, used N times"}
*One tank.* Its space time is $\tau/N$, so it gives $k\tau/N$ chances. By @eq:tnk-tank-first the share of A that comes out is
$$ \frac{c_1}{c_0} = \frac{1}{1 + k\tau/N}. $$

*The next tank.* Its feed is $c_1$. In a first-order reaction the share that is left does not depend on the feed. So the second tank multiplies by the same factor, and so does the third.

*After $N$ tanks* the factors are multiplied $N$ times:
$$ 1 - X = \left(1 + \frac{k\tau}{N}\right)^{-N}. $$ {#eq:sel-row}
:::

::: example ex:sel-one-two-many (One tank, two tanks, many tanks)
*What we know.* First order, two chances in all, $k\tau = 2$. This is the test of the volume. We cut the same volume into more and more tanks.

*Two tanks:* $1 - X = (1 + 1)^{-2} = 0.250$. *Three tanks:* $(1 + 0.667)^{-3} = 0.216$. And so on:

| Tanks | 1 | 2 | 3 | 5 | 10 | 100 | tube |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $X$ | 0.667 | 0.750 | 0.784 | 0.814 | 0.8385 | 0.862 | 0.865 |

*Look back.* The first wall brings 8 percent, the second one 3, and the next ninety-seven together 8. Nearly half of the way from the tank to the tube is done with one wall.
:::

::: figure fig:sel-stairs-to-the-tube {fig=t6-03-stairs-to-the-tube width=1 interactive=sel-how-many-tanks}
The same task for 1, 3 and 10 tanks: 90 percent of A. Each tank is a rectangle under its own outlet. The part that sticks out over the curve is the price of mixing. In the moving version you choose the number of tanks.
:::

Look at @fig:sel-stairs-to-the-tube. This is the map of Chapter 1, with $c_0/r$ against the conversion. One tank is one block. Three tanks are three steps of a stair, and ten tanks are a fine stair. The finer the steps, the closer they lie to the curve. The area *under* the curve is the tube.

::: proposition prop:sel-row-tends-to-tube (A long row is a tube) {lean="none: the known limit of (1 + x/N)^N for large N"}
If $k\tau$ stays the same and $N$ grows, then $X$ of @eq:sel-row grows with each tank, and it comes as close as you like to $1 - \mathrm{e}^{-k\tau}$, the conversion of a tube.
:::

You can see it without a proof. In a row of a thousand tanks each molecule must pass through a thousand small rooms. It can stay a little longer in one of them and a little less in the next. In the sum nearly all molecules stay equally long, and this is what makes a tube a tube.

## How many are enough? {#sec:sel-how-many}

A tank costs money, and so do its stirrer, its pipes and the person who cleans it. The gain gets smaller with each wall. Where do you stop? This depends on how much A may be left.

::: figure fig:sel-how-many-tanks {fig=t6-03-how-many-tanks width=1}
How many chances a row needs in all, for three conversions. The orange squares at the right are the tube. The axis on the left goes in steps of ten.
:::

| Conversion | 1 tank | 2 tanks | 3 tanks | 5 tanks | 10 tanks | tube |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.90 | 9.0 | 4.3 | 3.5 | 2.9 | 2.6 | 2.3 |
| 0.99 | 99 | 18 | 10.9 | 7.6 | 5.8 | 4.6 |
| 0.999 | 999 | 61 | 27 | 15 | 10 | 6.9 |

The table has the chances $k\tau$ of the whole row, and so it has the volume. For 90 percent the second tank halves the volume. For 99 percent it saves more than four fifths. *The purer the product, the more a wall is worth.* After three or four tanks the other costs begin to count, and few people would argue for the tenth.

There is one more reason to know this formula. No real tube is a perfect tube, and no real tank is a perfect tank. In Chapter 8 the number $N$ becomes a way to say how far a real vessel is from both.

## Unequal tanks {#sec:sel-unequal}

You have one large tank and one small one in the yard. Which one goes first?

For first order the answer is that it does not matter. Each tank multiplies by its own factor, and $a \times b$ is $b \times a$. For other orders it matters a little. A reaction of second order wants its rich part kept rich for as long as possible, so the *small* tank goes first and takes the first bite. In @exr:sel-small-or-large-first you compute both ways, and you will find that the gain is less than one point of conversion.

What if the curve of $1/r$ has a valley? Then a tank in front is the best thing in the world, because it jumps to the bottom of the valley (@sec:tnk-first-tank-then-tube). The size of the first tank then follows from the place of the valley, and not from what stands in the yard.

::: figure fig:sel-check-unequal-tanks {fig=t6-03-check-unequal-tanks width=1}
Check question. The same two tanks in two orders, for a first-order reaction. The large one gives 1.5 chances and the small one 0.5. Which row converts more?
:::

::: check chk:sel-row
1. Look at @fig:sel-check-unequal-tanks. Compute the conversion of both rows. Then compare with two equal tanks that have the same two chances in all.
2. A row of four tanks has a level of 0.10 at its end. The reaction is of first order, and the tanks are equal. What is the level after the first two?
3. Somebody pulls the wall between two tanks out. Nobody changes the flow. Does the conversion go up or down? What do you say if the reaction makes its own helper?
:::
