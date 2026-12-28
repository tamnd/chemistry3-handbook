---
title: Mixing Models
---

::: figure fig:mdl-opening-one-curve-three-answers {fig=t6-08-opening-one-curve-three-answers width=1}
One measured curve and three engineers. Each of them has a picture of the vessel, and each picture has a number.
:::

Three engineers get the same sheet of paper. On it is the curve of a stirred vessel, measured with a pulse of salt. The question is the same for all three: a reaction of first order will run in this vessel, with two chances to react during the mean stay. How much of the feed will react?

The first one says: "This is a row of 1.6 tanks. I get 0.727." The second one shakes his head. "It is a tube in which the water mixes a little to the front and to the back. I get 0.741." The third one has cut the curve into strips and treats each strip as a small bag. "I need no picture at all", she says. "I get 0.716."

::: figure fig:mdl-three-views-bags {fig=t6-08-three-views-bags width=1}
The crowd in three views. A stream comes out. Each part of it has its own time. The sum over all parts is the answer.
:::

Who is right? The three numbers lie close together, though the three pictures have nothing in common. That is good news, and this chapter explains it. The bad news comes at its end. You get the original record of that vessel and do the work yourself. Then you find that all three have trusted a number that nobody had checked, and that the honest answer is not a number with three digits. It is a range.

In Chapter 7 you made the curve of a crowd. Here the crowd meets a reaction.

## Goals

After this chapter you can:

- compute a conversion from a measured curve, with no picture of the vessel;
- turn the spread of a curve into the number of tanks, and into a Péclet number;
- say how close a tube comes to an ideal one, and what brings it closer;
- build a vessel from ideal pieces, and compute what the pieces do together;
- say for which reactions the curve is enough, and give two limits when it is not;
- state a prediction with its range, and say what to measure next.

## Are you ready?

1. A curve $E(t)$ is 0.20 for each minute between the third and the fourth minute. Which share of the molecules leaves in this minute?
2. A reaction of first order has $k = \qty{0.5}{min^{-1}}$. Which share of A is left in a flask after 4 minutes?
3. A stirred tank and a tube both have $k\tau = 2$. How much reacts in each?
4. In a second-order reaction half of the A is gone. By what factor has the rate fallen?

Compare your answers. In question 1 it is 0.20, one fifth. In question 2 it is $\mathrm{e}^{-2} = 0.135$. In question 3 the tank gives 0.667 and the tube 0.865. In question 4 the rate has fallen to a quarter. With a slip in one of them, read the box that belongs to it.

> **The curve of a vessel.** $E(t)$ is a share for each unit of time, and an area under it is a share of the molecules (@def:rtd-distribution). Its middle is the mean $\bar t$, and its width is the standard deviation $\sigma$ (@sec:rtd-columns).

> **First order.** The share of A that is left in a batch falls as $\mathrm{e}^{-kt}$ (@sec:fas-first-order). For second order it is $1/(1+kc_0t)$ (@sec:fas-second-order).

> **Tank and tube.** For first order a tank gives $X = k\tau/(1+k\tau)$ (@eq:tnk-tank-first) and a tube $X = 1-\mathrm{e}^{-k\tau}$ (@eq:tnk-tube-first). The product $k\tau$ counts the chances of a molecule to react.

> **A row of tanks.** For $N$ equal tanks $\sigma^2/\bar t^{\,2}$ is $1/N$ (@sec:rtd-row).

## Where this chapter stands

Chapter 1 had ideal vessels with a reaction. Chapter 7 had real vessels without one. This chapter puts the two together, and it still keeps one temperature. Volume T2 explains how eddies and diffusion mix a liquid, and we use only one number from there. The last page is the milestone of the volume. On it you do the whole way from a record to a prediction, with a pencil.

## Predict

Two vessels have the same curve $E(t)$. No test with a tracer can tell them apart. A reaction of first order gives the same conversion in both. Now a reaction of *second* order runs in them, with the same feed and the same flow. What do you expect?

- the same conversion again, because the curve is the same
- two different conversions, though the curve is the same
- it depends on the size of the vessels

Write down one answer and one reason. @sec:mdl-tank-and-tube-again has the solution.
