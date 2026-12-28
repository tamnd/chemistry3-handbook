---
title: Summary
---

A stirred tank works at one point of the reaction, the last one. A tube goes through all of them. The curve of $1/r$ says which of the two is the better way.

::: figure fig:tnk-summary-two-shapes {fig=t6-01-summary-two-shapes width=1}
The chapter in three pictures: one point, all points in turn, and first the one and then the other.
:::

- *Three ideal vessels.* A batch waits, a tank mixes, a tube queues (@def:tnk-batch, @def:tnk-stirred-tank, @def:tnk-plug-flow).
- *The tank has the mixture of its outlet,* at every place. The feed falls to this level at the door (@sec:tnk-fall-at-the-door).
- *Space time* is the volume divided by the volume flow at the inlet (@def:tnk-space-time).
- *The product $k\tau$ counts chances.* The Damköhler number does the same for any order (@def:tnk-damkohler).
- *A tube is a batch that travels.* What the clock does in the one, the metre does in the other (@sec:tnk-travels).
- *The tube does not work harder. It shares better:* each molecule gets the same number of chances (@sec:tnk-chances-of-a-tube).
- *Two areas.* The tank is a rectangle, the tube is the area under the curve (@fig:tnk-two-areas).
- *A falling rate asks for a tube* (@prop:tnk-tube-needs-less). The purer the product, the more it matters.
- *A valley asks for a tank first and a tube behind it,* with the cut at the bottom (@sec:tnk-first-tank-then-tube).
- *A gas that gets more molecules has less time* and is thinner than you think (@sec:tnk-gas-correct).

Five numbers that are good to remember:

| What | Number |
| --- | --- |
| two chances, first order, in a tank and in a tube | 67 % and 86 % |
| chances for 90 %, in a tank and in a tube | 9 and 2.3 |
| from 90 to 99 %, a tank and a tube must grow | 11 times and 2 times |
| tank against tube at 90 %, second order | 10 times the volume |
| a gas that doubles, first order, tube to 60 % | a third more volume |

## The signs and the formulas

| Sign or formula | Meaning | Where |
| --------------------------------- | ---------------------------------- | ---------------- |
| $\dot V$, $V$ | volume flow at the inlet, volume of the vessel | @eq:tnk-tank-balance |
| $\tau = V/\dot V$ | space time | @eq:tnk-space-time |
| $c_0$, $c$, $X$ | A in the feed, A at the place, share of A that has reacted | @eq:tnk-tank |
| $\tau = c_0X/r$ | stirred tank, with the rate at the outlet | @eq:tnk-tank |
| $\tau = c_0\int_0^X \mathrm{d}X/r$ | tube, and also the time of a batch | @eq:tnk-tube |
| $X = k\tau/(1+k\tau)$ | tank, first order | @eq:tnk-tank-first |
| $X = 1-\mathrm{e}^{-k\tau}$ | tube, first order | @eq:tnk-tube-first |
| $\mathrm{Da} = \tau r_0/c_0$ | time given, divided by time needed | @eq:tnk-damkohler |
| $\varepsilon_V$ | share by which a gas grows if all of A has reacted | @eq:tnk-gas-concentration |

## Five questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. At which place of an ideal stirred tank is the rate the highest? (@sec:tnk-fall-at-the-door)
2. What does the number $k\tau = 3$ tell you, in words and without a formula? (@sec:tnk-chances)
3. Draw $1/r$ for a reaction of first order, and put the two areas for 80 percent on it. (@sec:tnk-two-areas)
4. When is a tank the smaller vessel, and what do you put behind it? (@sec:tnk-valley)
5. Why must a tube be larger if its gas gets more molecules? (@sec:tnk-gas-pushes)
