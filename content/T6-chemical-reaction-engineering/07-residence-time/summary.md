---
title: Summary
---

A vessel has one space time and a whole crowd of residence times. A drop of tracer draws the crowd as a curve, and the curve tells you what is inside the walls.

::: figure fig:rtd-summary-ask-the-vessel {fig=t6-07-summary-ask-the-vessel width=1}
A test in five steps. The last one compares the clock of the crowd with the clock of the pump.
:::

- *Three clocks.* The pump has the space time, each molecule has a residence time, and the crowd has a mean (@sec:rtd-three-clocks).
- *A tracer experiment* marks some of the water with a pulse or a step (@def:rtd-tracer-experiment).
- *$E(t)$ is a share for each minute.* A share is an area under it (@def:rtd-distribution). *$F(t)$ is the share that has left*, @eq:rtd-f.
- *Look for the tracer first.* The flow times the area must be what you put in, as @eq:rtd-found says.
- *The mean is the balance point,* and in a healthy vessel it is the space time (@prop:rtd-mean-is-space-time).
- *A cut tail makes the mean too short* and the crowd too narrow (@sec:rtd-tail).
- *The faces.* A tank falls from the start, a row of tanks makes a hill, a tube is a needle, and a slow flow in layers waits for half the time and then drags a tail (@fig:rtd-known-faces).
- *A short cut* shows at the start of the curve and leaves the mean as it is (@sec:rtd-short-cut).
- *A dead zone* makes the mean too short (@def:rtd-dead-zone).
- *Walls do not change the mean.* They keep back the first tenth, and in a tank of drinking water this is what counts (@sec:rtd-first-tenth).

Five numbers that are good to remember:

| What | Number |
| --- | --- |
| old water left in a stirred tank after 1, 3 and 4.6 space times | 37 %, 5 % and 1 % |
| $\sigma^2/\bar t^{\,2}$ for a tube, for $N$ tanks, for one tank | 0, $1/N$, 1 |
| the first water in a slow round pipe | after half the space time |
| the first tenth of one stirred tank, and of two in a row | $0.11\,\tau$ and $0.27\,\tau$ |
| how long to wait in a test | 5 space times |

## The signs and the formulas

| Sign or formula | Meaning | Where |
| --------------------------------- | ---------------------------------- | ---------------- |
| $\tau = V/\dot V$ | space time, the clock of the pump | @def:tnk-space-time |
| $E(t) = c/\int c\,\mathrm{d}t$ | residence time distribution, from a pulse | @eq:rtd-e |
| $F(t) = \int_0^t E\,\mathrm{d}t$ | share that has left before $t$; from a step $c/c_0$ | @eq:rtd-f |
| $\bar t = \int tE\,\mathrm{d}t$ | mean residence time | @eq:rtd-mean |
| $\sigma^2$ | square of the spread of the times | @eq:rtd-spread |
| $E = \mathrm{e}^{-t/\tau}/\tau$ | stirred tank | @eq:rtd-tank |
| $E = \tau^2/(2t^3)$ from $\tau/2$ on | slow flow in a round pipe, in layers | @eq:rtd-layered |
| $\beta$, $\delta$ | share of the stream in a short cut, share of the volume that is dead | @eq:rtd-two-faults |
| $t_{10}$ | time at which the first tenth has left | @sec:rtd-first-tenth |

## Five questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. Why must you not say that a quarter of the salt leaves *at* two minutes? (@sec:rtd-colour-to-e)
2. A test gives a mean that is a third shorter than the space time. Name three possible reasons. (@sec:rtd-mean-is-tau)
3. Draw $E(t)$ for one tank, five tanks and a tube with the same mean. (@sec:rtd-row)
4. Why does the mean not show a short cut, and what does? (@sec:rtd-short-cut)
5. What does a wall in a water basin change, and what does it not change? (@sec:rtd-walls)
