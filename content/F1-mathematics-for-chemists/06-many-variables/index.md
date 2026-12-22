---
title: Many Variables
---

::: figure fig:var-full-bottle {fig=f1-06-full-bottle width=1}
A steel bottle, cut open. Water fills it up to the cap, and there is no air in it. Then it gets ten kelvin warmer. What is the pressure inside?
:::

Imagine a bottle of thick steel. Somebody has filled it with water to the last drop, so that no air is left under the cap, and has closed it. The water is at 25 °C, and it presses on the steel with 1 bar, like the air outside. Now the bottle lies in the sun until the water is at 35 °C.

This bottle must stay in your head. Nobody should fill a real one like this, for it can burst, and you will soon see why. But what is the pressure inside? Three friends have an answer.

One of them knows gases. Ten kelvin more on 298 K are 3 percent, he says, so the pressure goes up by 3 percent, to 1.03 bar. Another has looked up how water expands. A litre of water gets 3.0 mL larger on the way from 25 to 35 °C, which is less than a teaspoon [@nistfluid2026]. Nothing much will happen. The third looks at @fig:var-full-bottle for a long time and then asks a question back: "Can the bottle get larger?" Take a vote:

1. About 1.03 bar.
2. Hardly more than 1 bar, since water expands so little.
3. Many times 1 bar.
4. We must know more before we can say it.

The tables say about 70 bar [@nistfluid2026]. The weight of 700 metres of water would press as hard. The water needs 3.0 mL more, and the steel does not give them. So the walls have to press until the water fits, and water is hard to press together.

Now think of an open glass beside the bottle. It holds the same water, and the sun warms it by the same ten kelvin. There the water takes its 3.0 mL, the level rises a little, and the pressure does not change at all.

So how much does the pressure of water rise for each kelvin? For the bottle it is about 7 bar. For the glass it is zero. Both answers are true, and both belong to the same water at the same temperature. What makes the difference is what *stays the same* on the way: the volume in the bottle, the pressure in the glass.

The slopes of Chapter 4 had one input. You moved the time, and the concentration followed. Most quantities of chemistry have two inputs or more, and then a slope is only half a sentence until you say what is held. Perhaps you have seen the sign $\left(\frac{\partial p}{\partial T}\right)_V$ in a book of thermodynamics, and shut the book. It is a slope like any other. The small $V$ behind the bracket tells you that you are looking at the bottle and not at the glass.

## Goals

After this chapter you can:

- read a quantity with two inputs as a surface, and cut it into curves with one input;
- find a partial derivative from a formula or from a table, and say what is held;
- add up a small change from its parts, and say how good the sum is;
- find out whether a quantity depends only on the state, or also on the path;
- go from a slope at constant volume to one at constant pressure;
- find the lowest point of a surface, and say what it has to do with the best line through points.

## Are you ready?

1. What are the slopes of $5x$ and of $5/x$? The card in @sec:slo-card has the rules.
2. One mole of an ideal gas has 300 K and 20 L. What is its pressure in bar? Use $p = nRT/V$ with $R = \qty{0.08314}{L.bar/(K.mol)}$.
3. A gas pushes a piston with a constant pressure of 1.2 bar, and its volume grows from 10 L to 15 L. How much work does it do? One litre times one bar is 100 J, as in @sec:are-work.
4. A table gives 1.206 bar at 290 K and 1.289 bar at 310 K. What is the mean slope, with its unit?

The answers are 5 and $-5/x^2$; \qty{1.25}{bar}; \qty{600}{J}; \qty{0.00415}{bar/K}, which is 4.15 mbar/K.

## Predict

One mole of an ideal gas goes from 10 L to 20 L. It has 25 °C at the start and 25 °C at the end, and it goes slowly. There are two ways to do it:

- *Way A.* A bath holds the gas at 25 °C all the time, and the piston goes up while the pressure falls.
- *Way B.* First the gas is heated under a constant pressure until it has 20 L. Then the piston is locked, and the gas cools down to 25 °C.

Does the gas do the same work on both ways? If not, on which one does it do more? And what about the heat that goes in? Write your answer down, with a reason. @sec:state-or-path comes back to it.
