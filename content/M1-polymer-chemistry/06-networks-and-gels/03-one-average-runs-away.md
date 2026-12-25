---
title: One average runs away
---

You have a sample shortly before the gel point. It still flows. What do its two averages say? One of them sounds an alarm, and the other one notices nothing.

## Stand on a unit {#sec:gel-stand-on-a-unit}

In @sec:flr-stand-on-a-unit you marked one unit by chance and asked for the length of its chain. The answer was the mass average. We do the same with a tree of three-armed units.

First look at one arm only. Let $b$ be the mean number of units in the *branch* behind a link. The branch begins with one unit. This unit has two more arms, and each of them has a link with the chance $p$, with a branch of the same kind behind it. So
$$ b = 1 + 2p\,b, \qquad b = \frac{1}{1-2p}. $$ {#eq:gel-branch}

::: derivation der:gel-mass-average (Both averages of the tree) {lean="none: two means of a count"}
*Mass average.* The marked unit counts as one. It has three arms, each with a link of the chance $p$ and a branch of $b$ units behind it:
$$ X_\mathrm{w} = 1 + 3p\,b = \frac{1+p}{1-2p}. $$ {#eq:gel-mass-average}

*Number average.* Count molecules, as in @sec:stg-four-numbers. $N_0$ units have $3N_0$ arms. Of these $3N_0\,p$ have reacted, and two arms make one link. So there are $\tfrac32N_0\,p$ links, and each link has taken away one molecule. What is left is $N_0(1 - \tfrac32p)$, and
$$ X_\mathrm{n} = \frac{1}{1-\tfrac32p}. $$ {#eq:gel-number-average}
:::

Now compare the two denominators. The first one is zero at $p = \tfrac12$, the gel point. The second one is zero only at $p = \tfrac23$. At the gel point the number average is 4 (@fig:gel-averages-near-the-point).

::: figure fig:gel-averages-near-the-point {fig=m1-06-averages-near-the-point width=1}
The two averages of a mixture of three-armed units before the gel point. The upper curve has no top. The axis goes up in factors of ten. Computed.
:::

::: example ex:gel-runaway (Four steps to the gel point)
Three-armed units join with each other. How do the averages change on the last tenth of the way?

| $p$ | $X_\mathrm{n}$ | $X_\mathrm{w}$ | $\text{Đ}$ |
| --- | --- | --- | --- |
| 0.40 | 2.5 | 7.0 | 2.8 |
| 0.45 | 3.1 | 14.5 | 4.7 |
| 0.49 | 3.8 | 74.5 | 20 |
| 0.499 | 4.0 | 750 | 188 |

*Look at the last two lines.* Less than one arm in a hundred has reacted between them. The mass average is ten times larger, and the number average has hardly moved.
:::

How can both be true? Most molecules are still single units and pairs. They are many, and the number average listens to them. A few molecules have become very large. They are few, but they hold a part of the mass that counts, and the mass average listens to these.

At the gel point the *chance* that a marked unit sits in the giant is still zero. Only the mean size has lost its limit.

## One giant and many small ones {#sec:gel-giant}

What does the crowd look like just after the point? We let a program join 3000 units with three arms by chance. At $p = 0.40$ the largest molecule had 43 units. At $p = 0.55$ it had 1399, nearly half of all, and the second one had only 35 (@fig:gel-giant-among-small).

::: figure fig:gel-giant-among-small {fig=m1-06-giant-among-small width=1}
The ten largest molecules among 3000 units with three arms, at three conversions. At 0.4 and at 0.5 they are a family. At 0.55 one of them has eaten the others. Simulated.
:::

There is never a second giant. If there were two, each with a huge number of free arms, a link between them would come at once.

## What is still loose {#sec:gel-what-is-loose}

After the gel point the material has two parts. The net is the [gel fraction]{.idx}. The loose molecules in it are the [sol fraction]{.idx}, and a good solvent can wash them out. How large is the loose part?

::: derivation der:gel-loose-share (The loose share for three arms) {lean="none: a quadratic equation with two roots"}
*One arm.* Let $u$ be the chance that the way through an arm comes to an end somewhere. It ends at once if there is no link, with the chance $1 - p$. If there is a link, it ends when *both* further arms end, with the chance $u^2$. So
$$ u = (1-p) + p\,u^2. $$ {#eq:gel-arm-ends}

*Solve it.* One root is $u = 1$: all ways end. This is right below the gel point. The other root is
$$ u = \frac{1-p}{p}. $$ {#eq:gel-arm-root}
It is below 1 when $p$ is above $\tfrac12$, and from there on it is the right one.

*One unit.* A unit is loose when all three of its arms come to an end. This has the chance $u^3$, so the loose share of the mass is
$$ w_\mathrm{sol} = \left(\frac{1-p}{p}\right)^3. $$ {#eq:gel-loose}
:::

Test the root: put it into @eq:gel-arm-ends. The right side is $(1-p) + (1-p)^2/p = (1-p)/p$, and this is $u$ again.

::: example ex:gel-share (How fast does the loose part go?)
At $p = 0.55$ the root is $0.45/0.55 = 0.818$, and $0.818^3 = 0.55$. In the same way:

| $p$ | Loose, percent of the mass | In the net, percent |
| --- | --- | --- |
| 0.50 | 100 | 0 |
| 0.55 | 55 | 45 |
| 0.60 | 30 | 70 |
| 0.70 | 7.9 | 92 |
| 0.80 | 1.6 | 98 |

*Read it.* At 0.60 four arms in ten are still free. But seven units in ten belong to one molecule.
:::

::: figure fig:gel-share {fig=m1-06-gel-share width=1 interactive=gel-share}
The share of the mass in the net, against the conversion, for three-armed units. It is zero up to the gel point and then climbs steeply. The points come from a simulation with 200,000 units.
:::

One detail is worth a look. The loose molecules after the gel point behave like a mixture *before* it. The large molecules have the most arms, so the net catches them first. The small ones are left.

## What flows and what does not {#sec:gel-what-flows}

A liquid flows because each molecule can move past its neighbours. Before the gel point all molecules are finite, so all of them can. The liquid gets thicker, because the large molecules have to move, and the larger they are the harder this is.

At the gel point the molecule from wall to wall appears. To let it flow you must break bonds. A weak push cannot do this. So the thickness of the liquid does not go up to some high number. It goes up without a limit (@fig:gel-what-flows).

::: figure fig:gel-what-flows {fig=m1-06-what-flows width=1}
Three glasses that lie on their sides, below, at and above the gel point. Under each glass stand the share of the net and the mass average of the loose molecules. A sketch with computed numbers.
:::

This gives a test on the bench. Push a sample to and fro a little and measure the answer. A liquid resists the *speed* of the push. A solid pushes back with the *distance*. An instrument measures both parts, and near the gel point the second one overtakes the first one. In @sec:gel-one-measured the time of this crossing is taken as the gel point.

::: figure fig:gel-check-which-average-runs {fig=m1-06-check-which-average-runs width=1}
Two curves, A and B, for the averages of units with *four* equal arms.
:::

::: check chk:gel-one-average-runs-away
1. Which curve of @fig:gel-check-which-average-runs is the mass average? At which conversion does it run away, and why there?
2. For four equal arms the number average is $1/(1-2p)$. How large is it at the gel point?
3. A sample of three-armed units has $X_\mathrm{n} = 2.5$. What is $p$? Does it still flow?
4. At $p = 0.6$ somebody washes out the loose part. Which share of the mass is lost?
:::
