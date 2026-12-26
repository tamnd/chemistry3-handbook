---
title: A pump meets a pipe
---

A pump is bought, and a sign on it says "10 m³/h". Then it is built in, and 7 m³/h come out. Is the pump broken? No. The pipe had a word in it, too.

## Inside a pump {#sec:pum-inside}

::: figure fig:pum-inside-a-pump {fig=t2-06-inside-a-pump width=1}
A centrifugal pump, cut open. Water comes in at the middle of the wheel and is thrown outward. In the widening channel around the wheel it gets slower, and its speed becomes pressure.
:::

The most common pump is a wheel in a case (@fig:pum-inside-a-pump). The water enters at the middle of the wheel. The blades take it round and throw it outward, so that it leaves the wheel fast. Around the wheel lies a channel that gets wider and wider. There the water slows down, and the purse of speed is emptied into the purse of pressure [@wikipediacentrifugal2026].

This explains two things at once. First, the wheel gives *speed*. The energy of motion that one kilogram gets has little to do with which liquid it is, so such a pump gives the same *head in metres* to water and to oil that runs as easily as water. In bar the heavier liquid gets more. Second, the pump does not force a fixed flow through itself. When much water runs through the wheel, there is less time and less push for each kilogram. The head falls.

::: definition def:pum-pump-curve (Pump curve) {lean="none: it names a measured curve"}
The **pump curve** is the head $H_\mathrm{p}$ of a pump against the flow $\dot V$ through it, at one speed of the wheel. It is measured, and the maker gives it with the pump.
:::

::: figure fig:pum-pump-curve-measured {fig=t2-06-pump-curve-measured width=1}
One pump, measured in a laboratory in Surat, India [@baloni2025]. Head, efficiency and power against the flow, each as a share of its value at the best point. We read the points from the printed pictures, so each can be wrong by a few percent.
:::

@fig:pum-pump-curve-measured is such a curve. With a closed valve the pump gives its greatest head, 1.3 times the one at its best point. Then the curve falls, first slowly and then fast. The efficiency is the share of the power that comes out as pressure in the water. It climbs to 66 % and falls again. A pump far from its best point is a heater with a wheel. Even at a tenth of the flow this one takes half of its power.

## Two curves, one point {#sec:pum-duty}

The pipe has a curve, too. Water must be lifted by the height $z$, also when it hardly moves. The friction comes on top, and in a rough flow it goes nearly with the square of the flow. So the pipe *asks for* the head
$$ H = z + C\,\dot V^2 . $$ {#eq:pum-system}
The number $C$ holds the length, the width, the roughness, the bends and the valves. Close a valve a little, and $C$ grows.

The pump *offers* a head that falls with the flow. The pipe asks for a head that rises with it. In a steady flow the two must be equal, so the point where the curves cross is the only one that can last (@fig:pum-two-curves-agree).

::: figure fig:pum-two-curves-agree {fig=t2-06-two-curves-agree width=1 interactive=pum-two-curves-agree}
The falling curve is the pump, and the rising one is the pipe. They agree at one point. The numbers are our own round numbers. On screen you move the height of the tank and the valve, and the point walks.
:::

What if the flow is a little too large for a moment? Then the pipe asks for more than the pump offers. The water gets slower until they agree again. If the flow is too small, the pump offers more than the pipe asks for, and the water gets faster. So the point holds itself, like a ball in a bowl.

::: example ex:pum-duty (Which flow comes out?)
A pump gives $H_\mathrm{p} = 32 - 0.08\,\dot V^2$, in metres with $\dot V$ in m³/h. The tank is 12 m higher, and the pipe asks for $H = 12 + 0.12\,\dot V^2$.

*They agree* when $32 - 0.08\,\dot V^2 = 12 + 0.12\,\dot V^2$, so $\dot V^2 = 20/0.20 = 100$. The flow is 10 m³/h, and the head is 24 m. Half of it lifts the water, and the other half is friction.

*Power.* The water gets $\rho gH\dot V = 998\times9.81\times24\times10/3600 = 650$ W. If the efficiency is 65 %, the shaft takes 1000 W.

*Look back.* Neither the pump nor the pipe alone decided this flow. A sign on the pump that says "10 m³/h" is only true for this one pipe.
:::

::: figure fig:pum-check-new-point {fig=t2-06-check-new-point width=1}
For the second question below. The tank above fills up, and its water surface rises from 12 to 16 m. Where does the new point lie?
:::

::: check chk:a-pump-meets-a-pipe-one
1. In @ex:pum-duty the pipe gets old and rough. Does the flow rise or fall? What happens to the head of the pump?
2. In @fig:pum-check-new-point the water in the tank rises by 4 m. Choose A, B or C, and say why.
3. A pump runs against a closed valve. How large are the flow and the useful power? Where does the energy of the motor go?
:::

## Less water, please {#sec:pum-valve-or-slower}

Now the house needs only 6.3 m³/h. There are two ways. The first is to turn a valve until the flow is right. The second is to turn the wheel more slowly.

The valve is quick and cheap. It makes the curve of the pipe steeper. At 6.3 m³/h the pump offers 28.8 m, more than before. The pipe without the valve would ask for 16.8 m. The difference of 12 m is thrown away in the valve. That is 42 % of what the pump gave.

What does a slower wheel do? If it turns with the share $n$ of its speed, every speed inside is the share $n$. So the flow at the same angle of the blades goes with $n$, the head goes with the square of a speed, with $n^2$, and the power, which is flow times head, with $n^3$. These are the *affinity laws* [@wikipediaaffinity2026]. They are a model that takes the efficiency as unchanged, and this is nearly right for a moderate change. In Surat the best efficiency was 66 % at full speed and 64 % at half speed [@baloni2025].

::: figure fig:pum-valve-or-slower {fig=t2-06-valve-or-slower width=1}
The same 6.3 m³/h in two ways. On the left the valve is turned, and the hatched area is the power that the valve throws away. On the right the wheel turns with 79 % of its speed, and nothing is thrown away.
:::

::: example ex:pum-slower (The same flow for less)
At the speed $n$ the pump of @ex:pum-duty gives $H_\mathrm{p} = 32\,n^2 - 0.08\,\dot V^2$. (Put $\dot V/n$ into the old curve and multiply the head by $n^2$.) At 6.3 m³/h the pipe asks for 16.8 m.

So $32\,n^2 = 16.8 + 3.2 = 20.0$, and $n = 0.79$.

The power of the water is $\rho gH\dot V$. With the valve it is $998\times9.81\times28.8\times6.3/3600 = 490$ W. With the slower wheel it is 290 W, which is 0.58 of it. With the same efficiency the motor takes 0.58 of the power, too.

*Look back.* The flow is only 37 % less than at the start, but the slower wheel gives 290 W in place of 650 W. A valve is a brake. Nobody would drive a car with the foot down and rule the speed with the brake.
:::

## Two pumps {#sec:pum-two-pumps}

If one pump is not enough, take two. Will they bring twice the water?

::: figure fig:pum-two-pumps {fig=t2-06-two-pumps width=1}
Two equal pumps with the pipe of the example. One after the other their heads add up. Side by side their flows add up. In both cases the pipe has the last word, and the flow is far from twice as large.
:::

Two pumps one after the other give twice the head at each flow. Here it is $64 - 0.16\,\dot V^2$, and the point moves to 13.6 m³/h. Two pumps side by side give twice the flow at each head. Then the point is at 12.0 m³/h (@fig:pum-two-pumps). Neither is near 20. In this pipe the friction counts much, and it goes with the square of the flow. So when a pipe asks for much head, one after the other is better. When it asks for little, as a short wide pipe does, side by side is better. *Draw the two curves first, then buy.*

::: check chk:a-pump-meets-a-pipe-two
1. A pump turns with half its speed. To which share do its head and its power fall at the same angle of the blades?
2. A long pipe is level and has only friction, so it asks for $H = C\,\dot V^2$. By which factor must the wheel slow down to give half the flow, and which share of the power is left?
3. A short, wide pipe goes 12 m up and has hardly any friction. You have two pumps like the one in the example. How much water comes with one of them, with two side by side and with two one after the other?
:::
