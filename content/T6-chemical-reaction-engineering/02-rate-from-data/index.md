---
title: Rate from Data
---

::: figure fig:rfd-opening {fig=t6-02-opening-one-table-two-lines width=1}
One table, two rate laws. On the left both of them pass through the readings. On the right are the two stirred tanks that they ask for.
:::

Somebody gives you a table. It has nine times and nine concentrations, and it belongs to a reaction A → B in a flask. You are to say how large a stirred tank must be, if it is to turn 90 percent of A into B at 10 litres a minute.

Two students take the table home. One tries a first-order law, and the curve fits. The other one tries a second-order law, and the curve fits as well. Then they compute the tank. The first one orders 5 cubic metres. The second one orders 44.

::: figure fig:rfd-three-views {fig=t6-02-three-views-rate width=1}
One rate, three views. The colour in a flask gets weaker. Molecules of A change, and in the same time fewer of them change when fewer are left. The slope of a curve gets flatter.
:::

Nobody has made a mistake in the sums. The table was too short to tell the two laws apart, and the tank stands in a place where nobody had measured. A tank does not care how good a fit looked. It runs at *its* concentration, and there the law must be true.

(The table is invented for this book. We know its law, because we computed the readings with it and added a small error to each. @sec:rfd-which-one gives the answer.)

::: figure fig:rfd-look-here-first {fig=t6-02-from-reading-to-vessel width=1}
Look here first. Readings give a rate, rates give a law, and the law gives a vessel. At each arrow an error is passed on, and it can grow.
:::

This chapter goes along the arrows. It asks two things at each of them. What do we know now? And how large is the doubt?

## Goals

After this chapter you can:

- say what a batch, a stirred tank and a tube show without any computing: a curve, a point or a sum;
- choose between a short step and a long run, and compute the error of a rate from the error of a reading;
- tell a first-order law from a second-order law, and say how far the run must go for this;
- read a rate off a tank at rest;
- give an activation energy together with its error;
- plan the next run, so that it answers your question and not another one.

## Are you ready?

1. A reaction of order one has a constant of 0.030 per minute. How much of A is left after 40 minutes?
2. What do you draw against what, to get a straight line from a second-order reaction?
3. Two rate constants belong to two temperatures. Which quantity is on the horizontal axis of the line of Arrhenius?
4. Four people measure the same thing, and each of them has an error of 2 percent. How large is the error of their mean?

The answers are these. There is $\mathrm{e}^{-1.2} = 0.30$ of it left (@eq:fas-first-order). You draw $1/c$ against the time (@eq:fas-second-order). It is $1/T$, with $T$ in kelvins (@eq:fas-arrhenius-line). The error is $2/\sqrt{4} = 1$ percent, if the four errors have nothing to do with each other. If one of these was hard, read the boxes.

> **Two laws, two curves.** Order one: $c = c_0\,\mathrm{e}^{-kt}$. Order two: $c = c_0/(1 + k_\mathrm{II}c_0t)$. Both begin at $c_0$ and both fall. The second one falls more and more slowly than the first.

> **Tank and tube.** In a stirred tank at rest the whole liquid has the concentration of the outlet, and the reaction runs at that low concentration all the time. In a tube each piece of liquid begins at $c_0$ and falls on the way, as in a small batch that travels. The space time $\tau$ is the volume divided by the flow.

> **An error of a difference.** Two readings with the same error $\sigma$ have a difference with the error $\sqrt2\,\sigma$. The difference can be small. Its error is not.

## Predict

You know two concentrations, each to one percent of the first one. Between them 10 percent of A has reacted. You divide the difference by the time, and you call it the rate. How well do you know this rate?

- to about 1 percent
- to about 3 percent
- to about 14 percent

Write down your choice. @ex:rfd-ten-percent has the answer.

::: figure fig:rfd-difference-eats-digits {fig=t6-02-difference-eats-digits width=1}
Two large bars and their difference, all with the same scale. The small whiskers at the large bars are no longer small at the difference.
:::
