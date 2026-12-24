---
title: Balances in Time
---

::: figure fig:tim-opening-missing-number {fig=t1-10-opening-missing-number width=1}
Two gauges. One shows what goes into a tower and the other one what goes out. There is an empty place between them.
:::

On a morning in March 2005 a tower in a refinery in Texas City is filled. The pump brings 132 m³ of liquid in each hour. The tower is as high as a house with seventeen floors, and it is meant to have liquid only at its foot. For three hours the pump runs. The way out is shut, and for three hours probably nothing leaves the tower. The people in the control room can see the flow in on one screen and the flow out on another one. The second gauge is wrong: it shows 27 m³ in each hour, although the valve is closed [@csbtexascity2007].

Look at @fig:tim-opening-missing-number. Which number is missing? You have both flows, and one of them is not even right. Can that be enough?

It is enough. That is the bitter part of the story. Take the 27 of the gauge or the zero of the closed valve: both times far more goes in than comes out. But somebody has to do the sum. No screen did it on that morning. Section 10.1 tells you how it ended, and you will do the sum yourself in five lines.

::: figure fig:tim-three-views-tank {fig=t1-10-three-views-tank width=1}
A tank with salt water, into which clean water flows. What you see, what is in a drop, and what the curve says.
:::

All the chapters before this one had a silent agreement: nothing inside the line changes. What goes in goes out. You had a word for it, *steady*. But no plant was born steady. Somebody opened the first valve, and the tank was empty. Your bath, your room, your kettle and your house are hardly ever steady. So now the word *stored* gets its turn (@fig:tim-three-views-tank).

## Goals

After this chapter you can:

- say how fast a content changes, when you know what goes in and what goes out;
- draw a level from two flows, before you do any sum;
- say how long a tank needs until it is clean, and why "one tank of fresh water" is not enough;
- find the level at which a leaking tank comes to rest, without solving an equation;
- say when a start is over;
- read a curve backwards: from a content to the flow that nobody has measured.

## Are you ready?

1. A box is steady. Each minute 5 kg go in. How much is stored in an hour?
2. How much is $\mathrm{e}^{-1}$, and how much is $\mathrm{e}^{-3}$? Two digits are enough.
3. A quantity $y$ obeys $\mathrm{d}y/\mathrm{d}t = -ky$. What does its curve look like?

These are the answers. In question 1 it is nothing. Steady means that the content does not change, however much runs through. In question 2 it is 0.37 and 0.050. In question 3 it is a curve that falls fast at first and then more and more slowly. In equal times it loses equal *shares*: $y = y_0\,\mathrm{e}^{-kt}$ (@eq:req-exp).

> **Stored is in minus out.** The four terms of @sec:mbl-four-terms are the whole line: what is stored is what goes in, minus what goes out, plus what is made, minus what is used up. In this chapter nothing reacts, except in the lungs of some people who sit in a room.

> **The slope.** $\mathrm{d}m/\mathrm{d}t$ says how fast $m$ changes at one moment, for example in kilograms per hour. In a drawing it is how steep the curve is at this place.

## Predict

You lie in the bath. The tap runs and the drain is open. You turn the tap down to half, and you do not touch the drain. What does the water level do: does it fall at once, does it stay, or can you not say?

Write your answer down, with one sentence for the reason. @sec:tim-two-flows has the solution.
