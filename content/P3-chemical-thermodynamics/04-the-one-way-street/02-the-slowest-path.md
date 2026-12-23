---
title: The Slowest Path
---

## Sand on a piston {#sec:one-sand}

Is there any event that can run back? Look for one where hardly anything happens at each moment.

One mole of a thin gas stands in a cylinder at 25 °C, and a large bath of water around it keeps it at this temperature. Above the piston there is no air, so only the weight on the piston presses. This weight is sand. At the start the gas has a pressure of 2 bar and a volume of 12.4 L. Now somebody takes away half of the weight in one grab. The piston jumps up, the gas fills 24.8 L, and it presses with 1 bar. The gas has pushed against 1 bar all the way, so the work that it did is
$$ \qty{1}{bar}\times(\qty{24.79}{L}-\qty{12.39}{L}) = \qty{1240}{J}. $$

To get the gas back, the person puts the whole weight on again. The piston falls, and this time 2 bar press over the same way. That costs 2479 J. The gas is where it was, and the person has paid 1240 J more than the gas gave. The money for the way back is not in the till.

Now take the sand off in two portions. The gas first pushes against 1.5 bar and then against 1 bar, and it does 1446 J of work. On the way back it takes 2066 J. The gap is only half as large. With one grain at a time, as in @fig:one-sand-on-a-piston, hardly anything is lost.

::: figure fig:one-sand-on-a-piston {fig=p3-04-sand-on-a-piston width=1}
The same gas between the same two states. (a) Half of the weight goes at once, and the piston jumps. (b) The sand goes grain by grain. At each moment the sand presses nearly as hard as the gas does, and one grain more would turn the piston round.
:::

How much is lost? For equal steps of the pressure from $p_1$ down to $p_2$ you can add up the rectangles, or you can see it in one step. On the way out the gas pushes in each step against the pressure at the *end* of the step. On the way in the sand presses in the same step with the pressure at the *other* end. The two rectangles of a step differ by one step of the pressure, $(p_1-p_2)/N$, times the width of the rectangle. All widths together are $V_2-V_1$. So the gap after $N$ steps out and $N$ steps in is
$$ \frac{(p_1-p_2)(V_2-V_1)}{N} = \frac{\qty{1240}{J}}{N}. $$ {#eq:one-gap}

@fig:one-steps-get-finer has the numbers. Both sums run to the same limit, one from below and one from above. The limit is the area under the curve of the gas (Chapter 2),
$$ RT\ln\frac{V_2}{V_1} = \const[4]{R}\times\qty{298.15}{K}\times\ln 2 = \qty{1718}{J/mol}. $$

With a thousand steps the gas gives 1717.7 J, and the way back costs 1718.9 J. Nobody has that much patience, and it does not matter. What counts is that there is a limit, and that both ways have the same one.

::: definition def:one-reversible-path (Reversible path) {lean="none: a definition in words"}
A path is reversible when the system is balanced at each moment, up to a difference as small as you like: in pressure with whatever pushes, in temperature with whatever gives or takes heat. A tiny change of the surroundings then turns the process round, and on the way back everything, inside and outside, passes the same states. Such a change is a **reversible process**.
:::

A reversible path is a limit, as a circle is the limit of polygons with more and more sides. No real event runs on it. But you can compute along it, because at each moment the gas has *one* pressure and *one* temperature. In the jump of the piston it has neither: the gas under the piston is thinner than at the bottom, and for a moment no gauge would know what to show.

::: figure fig:one-steps-get-finer {fig=p3-04-steps-get-finer width=1 interactive=steps-get-finer}
Work out and work in for one mole at 25 °C between 2 bar and 1 bar. (a) Four steps: the light rectangles are the work out, and the dark rims on top are what the way back costs more. (b) The two sums against the number of steps. The gap is 1240 J divided by the number.
:::

The word is older than this use of it and has other meanings. In volume S4 a reversible change of a substance is one that can be undone somehow, such as melting. Here the word is stricter. Ice that melts in a warm hand can be frozen again, but not on a path that leaves no trace.

## Heat over a small gap {#sec:one-small-gap}

The piston lost work, because two pressures were not equal. Heat has the same trouble with two temperatures.

Let 1000 J flow from a plate into a room at 20 °C, which is 293.15 K. If the plate is 20 K warmer than the room, the entropies change by
$$ \frac{\qty{1000}{J}}{\qty{293.15}{K}}-\frac{\qty{1000}{J}}{\qty{313.15}{K}} = \qty{3.411}{J/K}-\qty{3.193}{J/K} = \qty{0.218}{J/K}. $$

With a gap of 2 K the total is 0.0231 J/K, and with 0.2 K it is 0.00233 J/K. A gap that is ten times smaller makes about ten times less entropy. It also makes the heat ten times slower, because through the same wall the flow of heat is nearly in proportion to the gap. @fig:one-nearly-balanced has both. So there are two prices, one in entropy and one in time, and you can choose which one you pay.

For a reversible path the gap has to be as small as you like, and the time has no end. This is why nobody has a perfect engine, and why a perfect engine would be useless: it would do its work, and never be ready.

::: figure fig:one-nearly-balanced {fig=p3-04-nearly-balanced width=1}
1000 J of heat go into a room at 20 °C. Each step to the right makes the gap ten times smaller. The new entropy gets ten times smaller, and the time ten times longer. The time is given as a multiple of the time at 20 K.
:::

## How far from the slowest path? {#sec:one-scale}

@fig:one-the-lost-area shows a fast way out beside the slow one. The area that is missing is work that nobody got. It is not missing in the account. The gas has done less work, so it took in less heat from the bath, and the energy stayed out there. No joule disappears. What disappears is a chance. This energy is now heat in a large bath of one temperature, and the sentence of Kelvin says that no engine in rounds makes work out of that.

::: figure fig:one-the-lost-area {fig=p3-04-the-lost-area width=1}
One mole at 25 °C goes from 2 bar to 1 bar. The dark area is the work of the jump, 1240 J. The light area on top, 478 J, is what is missing to the 1718 J of the slow path.
:::

We can put real events on a scale. Let the gas go out and back between the same two states, and ask which part of the work for the way in had come out on the way out. For the slowest path it is all of it. @fig:one-real-events-on-a-scale has some others.

::: figure fig:one-real-events-on-a-scale {fig=p3-04-real-events-on-a-scale width=1}
How much of the work for the way back was won on the way out? The gas goes between 2 bar and 1 bar at 25 °C. Where the figure names steps, they are equal. On the left end the gas streams into an empty flask and does no work at all.
:::

At the left end stands a gas that streams into an empty flask. Nothing pushes against it, so its work is zero, and all the work of the way back has to come from somebody. A tyre that bursts, a match and a falling glass are near this end. At the right end the scale has a mark and no event. A good piston in a slow engine comes near it, and so does a battery that gives a tiny current. Chapter 6 uses this.

Between the ends lie all things that happen. You can say of each how far it is from the right end, and the next sections turn this into a number that holds for any event, with or without a piston.

::: check chk:one-slow-path
1. A gas goes from 2 bar to 1 bar in 20 equal steps and back in 20 steps. How much work is lost?
2. @fig:one-check-can-it-turn has five changes. Which of them are close to a reversible path? For each of the others, name the two things that are not balanced.
3. Can ice melt on a reversible path? How warm must the room be?
4. Why does nobody want a perfect engine in a car?
:::

::: figure fig:one-check-can-it-turn {fig=p3-04-check-can-it-turn width=1}
Five changes for the check above. The boxes are for your answer.
:::
