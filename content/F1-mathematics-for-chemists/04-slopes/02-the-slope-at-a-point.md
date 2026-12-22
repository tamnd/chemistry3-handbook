---
title: The slope at a point
---

At 60 minutes Wilhelmy read 35.75°. That is one number at one time. Nothing has changed, and no time has passed, so rise over run is zero over zero. Division gives no answer there. Does the reaction have a speed at 60 minutes all the same?

It must have one. The molecules do not wait for a second reading. So come closer. Take a reading before and one after 60 minutes, and let the two move together.

| Interval, min | Its length, min | Change of the angle | Slope, degrees per minute |
| --- | --- | --- | --- |
| 0 to 120 | 120 | −20.75° | −0.173 |
| 15 to 105 | 90 | −15.50° | −0.172 |
| 30 to 90 | 60 | −10.25° | −0.171 |
| 45 to 75 | 30 | −5.00° | −0.167 |

The slopes hardly move. They all say about $-0.17$. Then the table ends, because Wilhelmy read the angle only four times in an hour, and only to a quarter of a degree. A quarter of a degree more or less in one reading moves the last slope by 0.008. For measured data this is the end of the road for now, and @sec:slopes-from-data goes on from here.

A formula has no such end. It gives a value at each point, and you can step as close as you like. What happens then?

## A square that grows {#sec:slo-square}

A thin square sheet of metal is warmed, and each side gets a little longer. How much area does it gain for a little more side?

Call the side $x$. Let it grow by $\Delta x$ ("delta x", the change of $x$). @fig:slo-square-strips shows what is new: two strips along two sides, and one small corner where they meet.

::: figure fig:slo-square-strips {fig=f1-04-square-strips width=0.8}
The new area of a square that grows on two sides. When $\Delta x$ is small, the corner is much smaller than the strips. The growth of a real sheet would be too small to see here.
:::

::: derivation der:slo-square (The slope of $x^2$) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
The area before is $x^2$ and the area after is $(x + \Delta x)^2$. Multiply it out:
$$ (x + \Delta x)^2 = x^2 + 2x\,\Delta x + (\Delta x)^2. $$
Take away the old area. What is left is the two strips and the corner:
$$ (x + \Delta x)^2 - x^2 = 2x\,\Delta x + (\Delta x)^2. $$
Divide by the step $\Delta x$. We may do so, because the step is small but not zero. It cancels once in each term:
$$ \frac{(x + \Delta x)^2 - x^2}{\Delta x} = 2x + \Delta x. $$ {#eq:slo-square-chord}
This is the mean slope, exactly, for a step of any size. Now let the step get smaller and smaller. The term $2x$ stays where it is, and the rest goes away with the step. The slope at the point $x$ is $2x$.
:::

Put in numbers. A side of 3 cm grows by 1 cm, then by 0.1 cm, then by 0.01 cm. @fig:slo-chord-table has the slopes: 7, 6.1, 6.01, 6.001. You see where they go. They go to 6, which is two times 3.

::: figure fig:slo-chord-table {fig=f1-04-chord-table width=0.75}
The mean slope of the area for four steps from the side 3 cm. The unit is $\mathrm{cm^2}$ divided by cm, so cm.
:::

None of them *is* 6. The slope at the point is the number to which they come as near as you like, if only the step is small enough. Do you want to be nearer than 0.000 001? Take a step of less than 0.000 001. This is the whole idea of the chapter, and it needs a name.

::: definition def:slo-derivative (The slope at a point) {lean="none: a definition, with nothing to prove"}
Let $f$ be a quantity that depends on $x$. The **derivative** of $f$ at the point $x$ is the number to which the mean slope
$$ \frac{\Delta f}{\Delta x} = \frac{f(x + \Delta x) - f(x)}{\Delta x} $$ {#eq:slo-chord}
comes as near as you like when the step $\Delta x$, forward or backward, is small enough. It is written
$$ \frac{\mathrm{d}f}{\mathrm{d}x}. $$ {#eq:slo-derivative}
:::

Say "d f by d x", or in words "the slope of $f$ against $x$". The upright d reminds you of the $\Delta$: a change, but one that has become as small as you like. For a concentration $c$ and a time $t$ you write $\mathrm{d}c/\mathrm{d}t$ and say "how fast the concentration changes at this moment". The unit is the unit of $c$ over the unit of $t$, as for each slope.

::: remark rem:slo-new (If this is new to you)
Many people stop at the words "as near as you like". Do it once with your fingers. Type $3.0001^2$ into a calculator, take away 9, and divide by 0.0001. The display shows 6.0001. Now do it with 3.00001 and 0.00001, and it shows 6.00001. You never have to divide by zero, and you never have to know what "infinitely small" means. You only watch where the numbers go.
:::

Mathematicians have a short sign for "the number to which it goes": they write $\lim$ for *limit*. Volume math3:N1, Chapter 7, says with full care when such a number exists.

## A gas under pressure {#sec:slo-gas}

Now a formula from chemistry. One mole of a gas at 25 °C takes the volume $V = nRT/p$. If you press harder, it gets smaller. How much smaller, for a little more pressure? The pressure stands below the line, so first we need the slope of $1/x$.

::: derivation der:slo-inverse (The slope of $1/x$) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
The change of $1/x$ is one fraction minus another. Bring them over one line:
$$ \frac{1}{x + \Delta x} - \frac{1}{x} = \frac{x - (x + \Delta x)}{x\,(x + \Delta x)} = \frac{-\Delta x}{x\,(x + \Delta x)}. $$
Divide by the step $\Delta x$. It cancels:
$$ \frac{1}{\Delta x}\left(\frac{1}{x + \Delta x} - \frac{1}{x}\right) = -\frac{1}{x\,(x + \Delta x)}. $$
When the step gets smaller, $x + \Delta x$ goes to $x$, and the right side goes to $-1/x^2$. So the slope of $1/x$ at the point $x$ is $-1/x^2$.
:::

The minus says that $1/x$ falls when $x$ grows. The square says that it falls steeply where $x$ is small and hardly at all where $x$ is large. You can see both in @fig:slo-gas-tangents, where a gas stands for the $1/x$.

In $V = nRT/p$ the factor $nRT$ is a fixed number, as long as nobody warms the gas. It stands in front of each step of the derivation and in front of the result:

$$ \frac{\mathrm{d}V}{\mathrm{d}p} = -\frac{nRT}{p^2}. $$ {#eq:slo-gas}

::: figure fig:slo-gas-tangents {fig=f1-04-gas-tangents width=0.85}
One mole of an ideal gas at 25 °C, with the slope at three pressures. Twice the pressure makes the volume half as large, but the slope four times smaller.
:::

::: example ex:slo-gas (One more bar)
One mole of a gas, $n = \qty{1}{mol}$, is at $T = \qty{298.15}{K}$ and $p = \qty{1}{bar}$. Its volume is
$$ V = \frac{n\,\const[4]{R}\,T}{p} = \qty{24.79}{L}. $$
The slope is this volume divided by the pressure once more, with a minus:
$$ -\frac{n\,\const[4]{R}\,T}{p^2} = \qty{-24.79}{L/bar}. $$
Test it with real steps. Add 0.01 bar, and the volume is 24.544 L. This is 0.245 L less for 0.01 bar, so the mean slope is $-24.5$ L/bar, close to the derivative. At 2 bar the volume is 12.39 L. That is 12.39 L less for one bar, only half of what the slope says.
:::

Did the slope lie? It told you how fast the gas shrinks *at* 1 bar. On the way to 2 bar the gas gets harder to press, and the slope changes all the time. A slope at a point is good for small steps. For large ones it is a first guess, and you can see in @fig:slo-chord-to-tangent on which side the guess lies.

::: figure fig:slo-chord-to-tangent {fig=f1-04-chord-to-tangent width=1 interactive=gas-chord}
One mole of an ideal gas at 25 °C. The solid straight line goes through the point at 1 bar and a second point. When the second point comes closer, the solid line turns into the dashed one, the tangent. Its slope is $-24.8$ L/bar.
:::

The dashed line has a name. The [tangent]{.idx} at a point goes through this point of the curve and has the slope of the curve there. To draw one by hand, lay a ruler on the curve so that near the point the curve leaves it in the same way on both sides.

## Look closer, and it is straight {#sec:slo-zoom}

Why is one straight line good enough for a curve? @fig:slo-zoom looks at the gas through a magnifying glass. In the first window you see a bend. Ten times larger, the bend is almost gone. A hundred times larger, nobody can tell the curve from its tangent.

::: figure fig:slo-zoom {fig=f1-04-zoom width=1}
The gas of @ex:slo-gas around 1 bar, with its tangent (thin). The small square in each window is the next window. The upright axis is the volume, enlarged in the same way.
:::

This is what a derivative is good for. Near a point, a curve is as simple as a straight line, and the derivative is the slope of this line. Chapter 12 of this volume makes a method of it.

## Where it does not work {#sec:slo-corner}

A glass with 100 g of ice in 100 g of water stands on a warm plate that gives it 100 joules each second. Somebody stirs. The heat melts ice, and the temperature stays at 0 °C. One mole of ice needs 6007 J [@feistel2006, table 19], so the ice lasts for 5.6 minutes. Then the last piece is gone, and the 200 g of water get warmer, by 7.2 K in each minute. @fig:slo-corner shows the whole run.

::: figure fig:slo-corner {fig=f1-04-corner width=0.8}
A temperature with a corner. Computed for perfect stirring, with 4.18 J for a gram of water and a kelvin and with no loss of heat to the room.
:::

What is the slope at the corner? Step back from it, and each mean slope is 0. Step forward, and each is 7.2 K/min. The two sides do not go to one number, so at this point there is no derivative. Look through the magnifying glass as long as you like: a corner stays a corner.

In a real glass the corner is a little round, because a piece of ice still melts in one place while the water next to it is already warm. A sharp corner belongs to the model. But whenever a measured curve bends within a moment, something in the glass has come to an end or has begun. Chemists look for such places on purpose.

## The two curves that cross {#sec:slo-crossing}

Back to the question of the opening. The concentrations of A and of B cross after five minutes. @fig:slo-height-or-slope shows such a pair.

::: figure fig:slo-height-or-slope {fig=f1-04-height-or-slope width=0.85}
Two computed curves. At 5 minutes both substances have 2.9 mmol/L. The dashed lines are the tangents there: A loses 0.72 mmol/L in a minute, and B loses 0.23.
:::

At the crossing the two *concentrations* are equal. The rates are the slopes, and the slopes are not equal. You can even say which is larger without any number. Before the crossing A is above B, and after it A is below B. So A falls faster at this place.

If you wrote "equally fast", you have read the height and not the slope. That happens easily, since the height is what the eye sees first. One question helps. Am I asked how much there is, or how fast it changes?

::: check chk:the-slope-at-a-point
1. The side of a square is 5 cm. What is the slope of its area at this point, with its unit? What does @eq:slo-square-chord give for a step of 0.2 cm?
2. At which pressure does a gas shrink faster for a little more pressure, at 1 bar or at 10 bar? By what factor? Use @eq:slo-gas.
3. Somebody says: "At 60 minutes the angle was 35.75°, so the rate was 35.75 divided by 60, about 0.6 degrees per minute." What is wrong? What does the number 0.6 tell, if anything?
4. The graph of a temperature runs level and then drops at a corner. What could have happened in the glass?
:::

To find two slopes we multiplied out, divided and let the step shrink. Must you do this for each formula of chemistry? No. Four rules do it for nearly all of them.
