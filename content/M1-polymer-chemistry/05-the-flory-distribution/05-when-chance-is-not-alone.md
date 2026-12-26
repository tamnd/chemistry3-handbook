---
title: When chance is not on its own
---

A good law helps you twice. When it fits, you know what has happened. When it does not fit, you know that something else has happened. This section is about the second use.

## A curve from the column {#sec:flr-like-a-column}

First we must put the law on the axis of a measurement. A gel column sorts chains by size, and its axis is a logarithm of the mass: each factor of ten takes the same width (Chapter 3). On such an axis the long chains are pressed together. So the curve gets a new shape.

::: figure fig:flr-on-a-log-axis-like-sec {fig=m1-05-on-a-log-axis-like-sec width=1}
The three hills of @fig:flr-mass-share-three-conversions on the axis of a gel column. They now have the same shape and only a different place. Computed.
:::

Two things have changed. The hills have become equal in shape, because each long Flory distribution is the same curve at another scale. And the top is no longer at $X_\mathrm{n}$. It lies at $2X_\mathrm{n}$, near the mass average. The law did not change. The question did: now each strip has the same *factor* of length and not the same number of units.

So always look at the axis before you read a top.

## A real 2.9 {#sec:flr-real-curve}

In Chapter 3 you worked with a real polyethylene, the reference material SRM 1475. Its number average is 18,310 g/mol, and its mass average is 53,070 g/mol [@nbs1475].

::: example ex:flr-two-point-nine (Can it be one Flory crowd?)
The dispersity is $53{,}070/18{,}310 = 2.90$. From $\text{Đ} = 1 + p$ follows $p = 1.90$. But $p$ is a chance, and no chance is larger than 1.

So these chains have not all been made with one $p$.
:::

What is different? Put a Flory curve with the same number average under the measured one (@fig:flr-flory-under-1475).

::: figure fig:flr-flory-under-1475 {fig=m1-05-flory-under-1475 width=1}
The measured distribution of SRM 1475 and the law with the same number average. The measured curve is lower and wider. Data: [@nbs1475]; the law is computed.
:::

The measured curve has more on both sides. By the law 0.02 percent of the mass would be in chains above 200,000 g/mol. Measured are 3.4 percent. On the short side the law puts 1.2 percent of the mass below 3000 g/mol, and measured are 1.8.

How do such curves arise? The easiest way is a mixture. When a catalyst has several kinds of places at which chains grow, each kind has its own $p$. When a kettle is warmer on one side, the same happens. Then several Flory crowds are in one sample. *A mixture of long Flory crowds with different means always has a Đ above 2.*

But be careful with the way back. A Đ of 2.9 tells you that there was not one chance for all chains. It does not tell you which of the reasons it was. Many different curves have the same Đ. For more than that you must look at the whole curve, or at the plant.

## Narrower than chance {#sec:flr-narrower}

Can a crowd be narrower than the law? Yes, when somebody takes a part of the chance away.

- *All chains start together, and none of them stops.* Then each chain has had the same time to grow. Lengths still differ a little, as raindrops on equal tiles do. Chapter 10 makes such chains, with a Đ near 1.05.
- *Two chains join at their growing ends.* Each half is a Flory chain. A short half often meets a long one, and the sum lies nearer to the mean. This gives a Đ of 1.5, and you find it in Chapter 7.
- *Each chain is copied from a plan.* A cell makes a protein with one length, and Đ is 1.

| Đ | What it looks like | One reason that gives it |
| ---- | ------------------------ | ---------------------------------------- |
| 1 | one length | copied from a plan, as a protein |
| 1.05 | a narrow hill | all chains start together, and none stops |
| 1.5 | narrower than the law | two chains of chance join to one |
| 2 | the Flory curve | one chance for all ends |
| 3 | wider on both sides | several crowds in one sample |
| 10 | a wide hill, or two hills | crowds with far different means, or branched chains |

Table: What a dispersity can tell. The numbers are round, and each of them can also have other reasons.

## Back to the law {#sec:flr-exchange}

There is a second way to a Flory distribution, and it needs no growth at all. In a hot polyester the ends do not only join. The alcohol end of one chain can attack a link in the middle of another one. The new link closes, and the old one opens (@fig:flr-pieces-are-exchanged). You met this move in @exr:stg-name-the-moves.

::: figure fig:flr-pieces-are-exchanged {fig=m1-05-pieces-are-exchanged width=1}
An alcohol end attacks a link of another chain. Before and after there are two chains, and the number of units is the same. But the lengths have changed.
:::

Count the chains: two before, two after. Count the units: no change. So the number average stays exactly where it was. But the pieces are cut at places chosen by chance. After enough of such exchanges nobody can tell where a chain came from, and each link sits at a place of chance. This is the Flory distribution again.

::: figure fig:flr-two-narrow-ones-become-one {fig=m1-05-two-narrow-ones-become-one width=1}
Chains of 30 and of 90 units, as many of each. Pieces are exchanged by chance. The two narrow hills melt into the one curve of the law with a mean of 60 units. Simulated, with the law as a line.
:::

A narrow polyester does not stay narrow when it is held hot. Its mean does not move, and still its Đ goes to 2. Chance is patient.

::: figure fig:flr-check-what-happened {fig=m1-05-check-what-happened width=1}
Three samples, K, L and M, on the axis of a gel column. Computed.
:::

::: check chk:flr-when-chance-is-not-alone
1. In @fig:flr-check-what-happened, which sample is a Flory crowd, which one is narrower, and which one is a mixture? Which one could a living chain growth have made?
2. Two samples have the same Đ of 2.9. Do they have the same curve?
3. A polyester is held hot for a long time and in a closed place, so that nothing leaves. Its Đ was 1.2. What happens to its number average, and what to its mass average?
4. A gel column shows the top of a Flory curve at 40,000 g/mol. What is the number average, about?
:::
