---
title: One tank, one point
---

The short step has to be short, because the rate must not change on the way. In a stirred tank it does not change at all. Every spot in it has the same concentration, that of the outlet. So you may let half of A react, or nine tenths of it, and you still get *one* rate.

## At rest {#sec:rfd-at-rest}

::: figure fig:rfd-tank-at-rest {fig=t6-02-tank-at-rest width=1}
A stirred tank at rest. What flows in, what flows out and what reacts add up to nothing, minute after minute. Not to scale.
:::

A stirred tank with a steady flow is *at rest* when its outlet no longer changes. The word is about the numbers and not about the liquid, which turns fast.

::: proposition prop:rfd-tank-gives-the-rate (A tank at rest gives the rate) {lean="none: a balance with a condition from physics"}
A well-mixed tank has the volume $V$, a steady flow $\dot V$ and the space time $\tau = V/\dot V$. Its outlet no longer changes, and the density stays the same. Then the rate at the concentration $c$ of the outlet is
$$ r = \frac{c_0 - c}{\tau} = \frac{c_0X}{\tau}. $$ {#eq:rfd-tank-rate}
This holds for every rate law, and for every conversion.
:::

The reason is one line long. In a time $t$ the flow brings $\dot V c_0t$ and takes away $\dot Vct$. Nothing piles up, so the difference has reacted, and it did so in the volume $V$.

Compare the errors. In the thin bed you have the noise and the bend. Here there is no bend. The error is $\sqrt2\,a/X$ as before, and you may make $X$ as large as you like. The textbook praises this vessel for the same reason: it gives rates directly, at any extent of the reaction [@davis2003, Section 3.5].

## Six flows, six rates {#sec:rfd-six-flows}

::: figure fig:rfd-points-from-a-tank {fig=t6-02-points-from-a-tank width=1}
Six flows give six rates. Both axes count in powers of ten, so the slope of the line is the order. The numbers are invented, with a second-order law.
:::

::: example ex:rfd-six-flows (An order without calculus)
A tank of 2.0 L gets a feed with $c_0 = 1.00$ mol/L. Six flows are set one after the other. Each time you wait until the outlet is at rest. The outlets are in the third column. (All numbers are invented.) What is the order?

| Flow, mL/min | $\tau$, min | $c$, mol/L | $r$, mol/(L min) |
| ---: | ---: | ---: | ---: |
| 200 | 10 | 0.85 | 0.0150 |
| 100 | 20 | 0.77 | 0.0115 |
| 40 | 50 | 0.62 | 0.0076 |
| 20 | 100 | 0.50 | 0.0050 |
| 10 | 200 | 0.39 | 0.00305 |
| 4 | 500 | 0.27 | 0.00146 |

*The rates.* Each one takes one line. For the third flow: $r = (1.00 - 0.62)/50 = \qty{0.0076}{mol/(L.min)}$.

*The order.* Take the first and the last line. The concentration falls by the factor 3.15, and the rate by 10.3. So the order is $\ln 10.3/\ln 3.15 = 2.0$. The line through all six points gives 2.00 too.

*The constant.* $r/c^2$ is 0.0200 at the fourth flow, so $k_\mathrm{II} = \qty{0.020}{L/(mol.min)}$.

*Look back.* We tried no law and drew no slope of a curve. And the last point is the rate at 73 percent of conversion. A tank that must work there needs no other information.
:::

The last sentence of the example is the strongest reason for this tool. A rate at the *place where the vessel will work* is worth more than a law from another place.

There is a picture that uses it. Draw $1/r$ against the conversion. The space time of a tank is a rectangle in it, and that of a tube is the area under the curve. Chapter 1 has it. The six points of this table are enough to draw it, and nobody has to name an order.

## The price is time {#sec:rfd-price-of-a-point}

::: figure fig:rfd-check-has-it-settled {fig=t6-02-check-has-it-settled width=1}
Three outlets after the flow was changed at the time zero. The grey band is the error of the probe.
:::

After you change the flow, the old liquid is still in the tank. Without a reaction, a share $\mathrm{e}^{-t/\tau}$ of it is there after the time $t$. After one space time this is 37 percent, after three it is 5, and after five it is less than 1. With a reaction the tank comes to rest sooner, because the reaction also forgets. A rule for all cases is: wait for three space times, look, and look once more after the fourth.

Now see what this costs. Three space times at the flow $\dot V$ need the volume $3\tau\dot V = 3V$. So each point costs three tanks full of feed, *whatever the flow is*. A slow flow does not save anything. It only takes longer.

For the six flows of the example this is 36 L of feed and 44 hours, for six points. The batch gave fourteen points from one flask in 200 minutes. This is why people take a small tank for it, and why they take a tank at all only when the batch cannot help. Reactions on grains are such a case, and so are long reactions with a catalyst that gets tired.

::: check chk:rfd-settled
Look at @fig:rfd-check-has-it-settled.

1. Which of the three outlets may you use for a rate now?
2. One of them looks calm and is not at rest. How do you see it?
3. The third one goes up and down for ever. What could be the reason, if the pump is in order? (This is a guess. Chapter 5 comes back to it.)
:::

## A bed that pretends to be a tank {#sec:rfd-loop}

Grains lie in a bed, and gases are hard to stir. How do you get a tank then? You send the fluid round in a circle.

Take a thin bed and a pump. Of the fluid that leaves the bed, a small part goes out, and most of it goes back to the inlet. Say that it goes round 20 times before it leaves. In each round only a twentieth of the conversion happens, so all grains meet nearly the same mixture. That is a tank. Yet the outlet shows the *whole* conversion, which is large and easy to measure.

So the loop has the small step inside and the large difference outside. Davis and Davis describe three such vessels, two with a wheel inside and one with a pump outside, and they show by a balance that a strong loop comes near to a stirred tank [@davis2003, Section 3.5]. It is the usual tool for rates on grains.
