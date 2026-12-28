---
title: Two Steady States
---

::: figure fig:hys-opening-monday-tuesday {fig=t6-05-opening-monday-tuesday width=1}
The same tank on two days. The feed, the flow and the stirrer are the same. On Monday it stands at 301 K and does nearly nothing. On Tuesday it stands at 419 K and changes 99 percent of A. Which of the two is right?
:::

A stirred tank gets a feed of 300 K. The pump gives the same flow all day, and nobody turns a knob. On Monday the thermometer in the tank shows 301 K, and nearly all of A leaves as it came. On Tuesday the thermometer shows 419 K, and nearly nothing of A is left (@fig:hys-opening-monday-tuesday).

You look for the mistake. The feed is the same, and so is the flow. The thermometer is in order. You wait an hour, and nothing moves. Monday's tank stays cold, and Tuesday's tank stays hot. *One vessel, one feed, one flow. Can there be two right answers?*

Yes. And in between there is a third one, which you will never see on a thermometer. This chapter shows where the answers come from, which of them can last, and what makes a tank jump from one to the other.

::: figure fig:hys-three-views-two-states {fig=t6-05-three-views-two-states width=1}
A tank with two states, in three views. On the right a bent curve and a straight line meet three times. The whole chapter is about these three points.
:::

In Chapter 4 a vessel warmed itself, and you followed it on its line from one end to the other. A stirred tank has no way from cold to hot. It is the same everywhere. So its reaction runs at the temperature that the reaction itself has made. That is the point in @fig:hys-three-views-two-states where a cold tank stays cold *because* it is cold, and a hot one stays hot because it is hot.

> **A page to read, not to try.** The tank of this chapter is a model with letters. In it the temperature can jump by a hundred degrees. In a real vessel such a jump is a danger, and Chapter 6 is about it. Nobody is asked to light anything here, not even a match. What you do yourself happens on paper.

## Goals

After this chapter you can:

- draw the heat that a tank makes and the heat that its stream carries away, against the temperature;
- find on this graph all the states in which the tank can stand;
- say which of them can last, with two arrows;
- say what ignition and extinction are, and read both edges from a loop;
- explain why a vessel that warms its own feed needs somebody to light it, and what can blow it out;
- read on a map of temperature and conversion where a start ends.

## Are you ready?

1. A tank has $k\tau = 1$, and the reaction is of first order. What is the conversion?
2. A feed has 300 K and an adiabatic rise of 120 K. A quarter of A has reacted, and no heat has left. How warm is the mixture?
3. A rate constant is 0.010 for each second at 350 K. Is it smaller or larger at 340 K? By a little or by about half?
4. A curve climbs from 37 to 60 while $T$ goes from 340 to 350. How steep is it on average?

Compare. In question 1 one half has reacted. In question 2 the mixture has 330 K. In question 3 the constant is about half as large, 0.0045 with a barrier of 80 kJ/mol. In question 4 the curve climbs by 2.3 for each degree. Read the box for each one that did not come easily.

> **The tank.** For first order the tank has $X = k\tau/(1 + k\tau)$ (@eq:tnk-tank-first). All of the tank has the conversion of its outlet.

> **The line.** Without a wall that lets heat pass, $T = T_0 + X\,\Delta T_\mathrm{ad}$ (@eq:wrm-adiabatic-line). The rise $\Delta T_\mathrm{ad}$ belongs to the feed (@def:wrm-adiabatic-rise).

> **The law of Arrhenius.** $k = A\,e^{-E_\mathrm{a}/RT}$, with $T$ in kelvin (@law:fas-arrhenius).

> **Slope.** The slope of a curve at a point says how much the height grows for one step to the right. For a straight line it is the same everywhere.

## Where this chapter stands

Chapter 1 gave the tank, and Chapter 4 gave the line of the heat. Here both must hold at the same time. In Volume T4 you saw a converter that is "lit" or "out" (@sec:hab-lit), as an idea without numbers. Now the numbers come. Section 10.4 finds the same three points on one single grain (@sec:coa-lit). Chapter 6 asks what happens in a pot without a flow, where the hot state is no state but an end.

## Predict

The tank stands cold, with a feed of 300 K. Now somebody warms the feed slowly, over many hours, from 300 to 320 K. What does the temperature in the tank do?

- It follows slowly, and at the end it is about 20 K warmer.
- It follows slowly, and at the end it is about 40 K warmer.
- It follows slowly for a while. Then it jumps by a hundred degrees.

Decide first, and write down one reason. @sec:hys-the-jump-up comes back to it.
