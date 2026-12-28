---
title: Two that leave in agreement
---

A wet shirt goes into a tub. You press it, turn it and press it again. After a while the water in the cloth is as soapy as the water in the tub. From now on you can press as long as you like, and nothing changes any more. Why does it stop there?

## What a stage does {#sec:eqs-what-a-stage-does}

The soap walks both ways. At first there is much of it in the cloth and none in the tub, so more goes out than comes back. When both are equally soapy, as much comes back as goes out. This is the balance of all the walkers of @sec:stw-who-crosses. The shirt and the tub now *agree*.

Then you take them apart. The shirt leaves with its share of the water, and the rest stays in the tub. That is all. You have mixed two things, waited until they agreed, and parted them.

::: definition def:eqs-equilibrium-stage (Equilibrium stage) {lean="none: a definition"}
An **equilibrium stage** is a box into which two streams come. Inside they touch until neither changes the other any more. Then they leave by two ways. *The two streams that leave are in balance with each other.* The two that come in need not be.
:::

::: figure fig:eqs-stage-in-four-machines {fig=t2-08-stage-in-four-machines width=1}
The same box in four dresses. A pot in which vapour and liquid part, a tray in a tower, a funnel with two liquids that do not mix, and a tub with cloth.
:::

The box has many dresses (@fig:eqs-stage-in-four-machines). In a pot the two are a liquid and its vapour. On a tray of a tower, vapour bubbles through a layer of liquid. In a funnel two liquids are shaken and then settle. In the tub it is water inside the cloth and water outside. What they agree on differs from case to case. The box is the same.

## In may be anything, out is on the curve {#sec:eqs-in-and-out}

Take a mixture of two liquids and call the more volatile one A. Write $x$ for the mole fraction of A in the liquid and $y$ for the mole fraction of A in the vapour. In this whole chapter $x$ and $y$ without an index belong to A.

If liquid and vapour are in balance, then $y$ follows from $x$. Experiments give the curve, and the next section draws it. So the pair that *leaves* a stage is always a point on this curve. The pair that *enters* can lie anywhere (@fig:eqs-in-any-out-agree).

::: figure fig:eqs-in-any-out-agree {fig=t2-08-in-any-out-agree width=1}
Three stages that get equal amounts of liquid and vapour. Open points are what comes in, full points what goes out. Each pair moves until it sits on the curve. The way has the slope $-1$, because what the liquid loses the vapour gains. Computed with $\alpha = 2.5$, the number of @sec:eqs-one-number.
:::

Two questions are enough for any stage, and they are different in kind.

1. *What comes in goes out.* This is a balance. It holds for every box in the world.
2. *What goes out agrees.* This is the curve. It holds only for a stage, and it comes from a measurement.

::: example ex:eqs-one-stage (Half and half, and half of it boiled)
A feed of 100 mol has 50 mol of A. In a stage 50 mol of it become vapour and 50 mol stay liquid. What is in the two?

The balance of A is $50 = 50x + 50y$, so $x + y = 1$. For this pair the curve is $y = 2.5x/(1 + 1.5x)$, as you will see in the next section. Put it in and multiply by $1 + 1.5x$:
$$ \qty{1.5}{}x^2 + 2x - 1 = 0, \qquad x = \frac{-2 + \sqrt{4 + 6}}{3} = \qty{0.387}{}, \qquad y = \qty{0.613}{} . $$

*Look back.* The vapour has 30.6 mol of A and the liquid 19.4 mol, together 50. The ratio of A to B is 1.58 in the vapour and 0.632 in the liquid. The first is 2.5 times the second, as it should be. One stage has turned 50 percent into 61 percent. That is not much.
:::

## How long is "until"? {#sec:eqs-how-long}

A stage has no time in it. It says where the two arrive, and not when. The clock of @sec:stw-clock says when: a molecule has to walk to the border, and the time goes with the square of the way. So a good machine makes the ways short. It has many bubbles, thin films, small drops or a hand that presses the cloth.

No machine waits for ever. So a real tray does less than an ideal stage, and Chapter 9 counts how much less. The ideal stage is a *model*. It is good for the same reason as a frictionless slope is good: it gives the best that one contact can do.

::: figure fig:eqs-check-is-it-a-stage {fig=t2-08-check-is-it-a-stage width=1}
For the first question. Which of the four boxes is a stage?
:::

::: check chk:leave-in-agreement
1. Look at the four boxes of @fig:eqs-check-is-it-a-stage. In which of them do the two streams that leave agree with each other?
2. A shirt holds 1 L of water with 8 g of soap. It goes into 3 L of clean water, and it leaves with 1 L again. How much soap is still in it?
3. "A stage with a larger tub is a better stage." What is right about this, and what is wrong?
4. Somebody shakes a funnel with two liquids for one second and lets it settle. Is this a stage?
:::
