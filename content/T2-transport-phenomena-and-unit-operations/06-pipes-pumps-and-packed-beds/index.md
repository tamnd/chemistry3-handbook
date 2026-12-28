---
title: Pipes, Pumps and Packed Beds
---

::: figure fig:pum-opening-tenth-floor {fig=t2-06-opening-tenth-floor width=1}
A house cut open, with a pressure gauge on each floor. The numbers above the pressure of the air were computed for a pipe of 15 mm. Somebody on the tenth floor opens a tap, and all needles move.
:::

You open the tap on the tenth floor, and water comes out. It has climbed thirty metres. Nobody in the house has carried it, and there is no pump in the cellar. Who pays for the way?

Put a gauge on the pipe on each floor (@fig:pum-opening-tenth-floor). While all taps are closed, the needles stand still, and each floor has a little less than the one below. Now somebody at the top takes a shower. All needles fall at once, the top one most. When the tap is closed again, they all come back. So something was taken away, and it was not used up. What was it?

::: figure fig:pum-three-views-pipe {fig=t2-06-three-views-pipe width=1}
Water in a pipe in three views: the pipe that you see, the eddies at its rough wall, and the pressure that falls along the way. The eddies are drawn as an idea and not measured.
:::

Chapter 2 had the smooth flow, where one layer slides on the next and single molecules carry the momentum. In the pipes of a house and of a plant the flow is rough. Whole lumps of water run to the wall and lose their speed there (@fig:pum-three-views-pipe). No formula comes out of a thin slice any more. Somebody has to measure. This chapter is about what people found, and it is one chart.

::: figure fig:pum-look-here-first {fig=t2-06-look-here-first width=1}
Look here first. One pipe, two gauges. The difference of the two needles, on a level pipe, is what the way costs. A pump, a filter and a floating bed of sand are all this picture with another thing between the gauges.
:::

## Goals

After this chapter you can:

- split a pressure into height, speed and friction, and give all three in metres of water;
- read a friction factor from the chart, and say how far you can trust it;
- find the flow where a pump and a pipe agree, and the price of it;
- say why no pump can suck water from twelve metres;
- compute the pressure that a bed of grains takes, and the speed at which it begins to float.

## Are you ready?

1. Water of 20 °C flows with 0.8 m/s through a pipe of 25 mm. How large is its Reynolds number, and is the flow smooth?
2. A smooth flow goes through a pipe. The pipe gets half as wide, and the flow stays the same. By how much does the pressure rise?
3. A pump raises the pressure of 1 m³ of water by 1 bar. How much work is this at least?

The answers are these. In question 1 it is $998\times0.8\times0.025/0.0010 = 20{,}000$, so the flow is not smooth. In question 2 the pressure is 16 times as large. In question 3 it is $1\ \text{m}^3\times10^5\ \text{Pa} = 100$ kJ. If two of the three came at once, go on. If not, read the boxes.

> **Smooth or rough.** The Reynolds number is $\mathrm{Re} = \rho\bar ud/\eta$. Below about 2300 the flow in a long pipe runs in layers, and the law of Hagen and Poiseuille holds (@sec:vsc-reynolds). Above about 4000 it is full of eddies, and we call it *turbulent*. Chapter 5 is the home of this word.

> **The smooth pipe.** For the same flow the pressure goes with the length and with one over the fourth power of the width: $\Delta p = 128\,\eta L\dot V/(\pi d^4)$. This is @eq:vsc-pipe-flow with $d = 2R$.

> **Work through a shaft.** A pump that lifts the pressure of a liquid by $\Delta p$ gives at least the work $\Delta p$ to each cubic metre. One bar is 100 kJ for a cubic metre (@def:enf-shaft-work).

> **Vapour pressure of water.** Water boils when its vapour has the pressure of the outside. At 20 °C this vapour pressure is 2.3 kPa, at 60 °C 20 kPa, at 80 °C 47 kPa and at 100 °C 101 kPa.

## Where this chapter stands

Chapter 2 gave the smooth pipe and the single grain that sinks. Here both come back, larger and rougher: the pipe with eddies, and many grains that lie together. Chapter 5 asks what the eddies do for heat and for molecules. What we pay here for friction buys something there, and Chapter 7 puts both into one machine. The bed of grains becomes a filter cake in Chapter 11 and catches molecules in Chapter 12. How a pump stands in the energy account of a plant is told in Volume T1 (@sec:enf-shaft).

## Predict

Ten cubic metres of water go through a long pipe each hour. The pipe is changed for one of *twice the width*. The same ten cubic metres go through. The friction falls to

- a half
- a quarter
- a tenth
- a thirtieth

Write down one answer and one reason. @sec:pum-twice-the-width has the solution.
