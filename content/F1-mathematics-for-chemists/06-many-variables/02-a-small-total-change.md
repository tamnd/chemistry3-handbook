---
title: A small total change
---

The gas has 300 K and 20 L. Now it gets 5 K warmer, and at the same time the piston gives it 1 L more. Heat raises the pressure. Room lowers it. Which of the two wins?

You have both slopes from @ex:var-gas, so make two steps out of the one. First the gas gets warmer while the piston is locked. Then the piston moves while the temperature is held:

| Step | Held | Change of the pressure |
| --- | --- | --- |
| 5 K more | $V$ | $\qty{4.16}{mbar/K} \times \qty{5}{K} = \qty{+20.8}{mbar}$ |
| 1 L more | $T$ | $\qty{-62.4}{mbar/L} \times \qty{1}{L} = \qty{-62.4}{mbar}$ |
| both | | $\qty{-41.6}{mbar}$ |

The litre wins. But nobody told the gas to do one thing after the other. Does it matter? @fig:var-two-steps has the two steps on the surface. They are two edges of a small tile, and the change from A to C is the difference of two heights. You may go over the corner B, or over the other corner, or straight across. The height at C is the same.

::: figure fig:var-two-steps {fig=f1-06-two-steps width=0.85}
From A to C in two steps. Along red-brown lines the volume is held, along green lines the temperature. The dashed way takes the steps in the other order. The steps are drawn ten and five times as long as in the text.
:::

## How good is the sum? {#sec:var-tile}

For a gas we can test it, since we have the formula. At 305 K and 21 L it gives 1.2076 bar, and this is 39.6 mbar less than at the start. The sum of the two steps says 41.6. It is 5 percent too much.

The reason is a small dishonesty. We took both slopes at A. But the second step starts at B, where the gas is warmer and the surface a little steeper, and on the way the surface bends as well. Our sum does not walk on the surface. It walks on a flat tile that touches the surface at A and goes on straight. Now make both steps smaller:

| Step | On the flat tile | On the surface | Too much by |
| --- | --- | --- | --- |
| 5 K and 1 L | −41.57 mbar | −39.59 mbar | 5 % |
| 0.5 K and 0.1 L | −4.157 mbar | −4.137 mbar | 0.5 % |
| 0.05 K and 0.01 L | −0.41572 mbar | −0.41552 mbar | 0.05 % |

A step that is ten times smaller has an error that is ten times smaller in percent. Seen through a lens, a small piece of a bent surface is flat, as in @fig:var-tile-error. It is the same thing that you saw for a curve and its tangent in @sec:the-slope-at-a-point.

::: figure fig:var-tile-error {fig=f1-06-tile-error width=1 interactive=flat-tile}
The surface and the flat tile that touches it at 300 K and 20 L. (a) A large step: at the far corner the tile lies 69 mbar too low. (b) A step ten times smaller, seen through a lens ten times stronger: the gap is 1.0 mbar.
:::

So the rule is exact in the limit. We write it with d in place of Δ, to say that the steps are as small as we like.

::: derivation der:var-total (The total change) {lean="none: it is the statement that a smooth function has a linear approximation, and the library Mathlib has it"}
1. In the first step only $T$ moves. By the meaning of a slope the pressure changes by $\left(\frac{\partial p}{\partial T}\right)_V \Delta T$, up to an error that shrinks faster than $\Delta T$.
2. In the second step only $V$ moves, and the slope is that at B. It differs from the slope at A by an amount that is proportional to $\Delta T$, if the surface has no edges. So the error that we make with the slope at A is proportional to $\Delta T \times \Delta V$. This is a product of two small numbers.
3. Let both steps get smaller together. The errors shrink with the square of the step, and the two parts of the sum shrink only with the step itself. What is left is
$$ \mathrm{d}p = \left(\frac{\partial p}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial p}{\partial V}\right)_T \mathrm{d}V. $$ {#eq:var-total}
:::

This is called the [total differential]{.idx} of the pressure. Read it aloud: the change of the pressure is the part from the temperature plus the part from the volume. Each part is a slope times a step, and each slope holds what the other part moves. A third input would add a third part. If somebody lets in more gas, $\left(\frac{\partial p}{\partial n}\right)_{T,V}\mathrm{d}n$ joins the sum.

## Three slopes in a ring {#sec:var-cyclic}

The rule can do more than add. What if we know the answer already? On a line of equal pressure $\mathrm{d}p$ is zero. Then the two parts of @eq:var-total cancel each other, and this links the slopes.

::: derivation der:var-cyclic (The third slope from the other two)
1. Walk along a line of equal pressure. There $\mathrm{d}p = 0$, so
$$ 0 = \left(\frac{\partial p}{\partial T}\right)_V \mathrm{d}T + \left(\frac{\partial p}{\partial V}\right)_T \mathrm{d}V. $$
2. The quotient $\mathrm{d}V/\mathrm{d}T$ on this way has the pressure held. It is the third slope:
$$ \left(\frac{\partial V}{\partial T}\right)_p = -\frac{\left(\frac{\partial p}{\partial T}\right)_V}{\left(\frac{\partial p}{\partial V}\right)_T}. $$ {#eq:var-third-slope}
3. Turn the slope below the line over, since $\left(\frac{\partial V}{\partial p}\right)_T$ is one over $\left(\frac{\partial p}{\partial V}\right)_T$: both belong to the same curve, with $T$ held. Bring all to one side:
$$ \left(\frac{\partial p}{\partial T}\right)_V \left(\frac{\partial T}{\partial V}\right)_p \left(\frac{\partial V}{\partial p}\right)_T = -1. $$ {#eq:var-cyclic}
:::

::: lean der:var-cyclic
**A computer checked this.** Lean checked @eq:var-third-slope and @eq:var-cyclic for any surface that has a total change at the point. For the first of them the slope with the volume must not be zero. The lines of equal pressure and of equal temperature went in as curves that have a slope. That the surface of a real substance is smooth is a result of measurements, and where a liquid boils it has an edge.
:::

@fig:var-three-slopes has the numbers of our gas. Test @eq:var-third-slope with them. Minus 4.157 mbar/K over −62.36 mbar/L makes 0.0667 L/K, the same number that we read from the line on the map in @sec:var-contour.

@eq:var-cyclic looks like a mistake in print. Do the $\partial p$, the $\partial T$ and the $\partial V$ not cancel, and leave +1? They would if they were numbers. But the $\partial p$ of the first slope belongs to a step with the volume held, and that of the last one to a step with the temperature held. They are two different changes. The minus sign has a plain reason in the gas. Warming raises the pressure, and more room lowers it. So to keep the pressure, the volume must go *up* with the temperature. At least one of the three slopes has to be negative, and in a gas it is that of $V$ with $p$.

::: figure fig:var-three-slopes {fig=f1-06-three-slopes width=0.85}
The three slopes of one mole of gas at 300 K and 20 L, in a ring. Each arrow goes from the input to the output, and its colour says what is held. Multiply the three numbers.
:::

## Two numbers for water {#sec:var-alpha-kappa}

Now back to the bottle. Water has no short formula, but it has tables, and two slopes are enough. How much does water grow when it gets warmer in an open glass? And how much does it give way when it is pressed? Both are changes of a volume. A large glass grows more than a small one, so chemists divide by the volume and get numbers that belong to the water:

$$ \alpha_V = \frac{1}{V}\left(\frac{\partial V}{\partial T}\right)_p, \qquad \kappa_T = -\frac{1}{V}\left(\frac{\partial V}{\partial p}\right)_T. $$ {#eq:var-alpha-kappa}

The first is the [coefficient of thermal expansion]{.idx}, the share by which the volume grows for each kelvin. The second is the [compressibility]{.idx}, the share by which it shrinks for each bar. The minus sign is there to make it positive.

The tables give densities. A litre of water keeps its mass, so its volume grows by the same small share by which its density falls. @fig:var-water-tables has the five readings that we need [@nistfluid2026].

::: figure fig:var-water-tables {fig=f1-06-water-tables width=1}
Five densities of water. On the left the pressure is held, on the right the temperature. Divide each change by its step and by the density at 25 °C, and you have the two numbers.
:::

Warming by one kelvin makes water larger by 257 parts in a million. Pressing with one bar more makes it smaller by 45 parts in a million. Look at these two. It takes almost six bar to undo one kelvin.

::: example ex:var-bottle (The full bottle, solved)
The bottle is full, it is closed, and we take its steel as stiff. So the volume of the water cannot change, $\mathrm{d}V = 0$. Write the total change of $V$, with $T$ and $p$ as the inputs:
$$ 0 = \mathrm{d}V = \alpha_V V\,\mathrm{d}T - \kappa_T V\,\mathrm{d}p. $$
The volume cancels. It does not matter how large the bottle is:
$$ \left(\frac{\partial p}{\partial T}\right)_V = \frac{\alpha_V}{\kappa_T} = \frac{\qty{2.57e-4}{K^{-1}}}{\qty{4.52e-5}{bar^{-1}}} = \qty{5.7}{bar/K}. $$ {#eq:var-bottle}
:::

@fig:var-water-two-steps says the same without a formula. Let the water grow first, as if the glass were open. Then press it back to its old size. The pressure that you need for this is the pressure in the bottle.

::: figure fig:var-water-two-steps {fig=f1-06-water-two-steps width=1}
One litre of water in two steps. The 3.0 mL are drawn much too large. In the closed bottle both steps happen at once.
:::

## Is it true? {#sec:var-bottle-test}

We used five readings, and in none of them was the volume held. The same tables also have a page on which it *is* held. There the water keeps 997.048 kg/m³, whatever the temperature. From 25 to 30 °C the pressure rises there by 6.3 bar/K, and from 30 to 35 °C by 7.5 bar/K. So at 25 °C itself the slope must be a little less than 6.3. If it grows evenly, it is 5.7. That is our number, from other readings.

But a slope at 25 °C is good for a small step. Ten kelvin are not small. @fig:var-isochore shows how the straight line falls behind: with 5.7 bar/K all the way you would expect 58 bar at 35 °C, and the table has 70.

::: figure fig:var-isochore {fig=f1-06-isochore width=0.85}
The pressure of water that cannot grow, from the tables of NIST. The dashed line starts with the slope of @ex:var-bottle and keeps it.
:::

What has changed on the way? Mostly $\alpha_V$. At 35 °C it is $\qty{3.46e-4}{K^{-1}}$, a third more than at 25 °C, because warm water expands faster than cool water. Take $\alpha_V$ from the table for each degree and add up ten small steps. Then you get 68 bar. The rest is $\kappa_T$, which changes a little too.

A real bottle is not stiff to the end. Steel also grows when it is warmed, and the pressure stretches it, so the water gets a part of its room after all, and the pressure stays somewhat lower. A glass bottle cannot stretch by much before it breaks.

## Why there is a bubble in the neck {#sec:var-bubble}

Look at a bottle of water in a shop. It is never full to the cap, and @fig:var-bubble-saves shows what this is good for. Suppose that 970 mL of water and 30 mL of air are in it, at 1 bar and 25 °C. At 35 °C the water needs 2.9 mL more. It takes them from the air, which now has 27 mL. The air is warmer and has less room, so its pressure is
$$ \qty{1}{bar} \times \frac{\qty{30}{mL}}{\qty{27.06}{mL}} \times \frac{\qty{308}{K}}{\qty{298}{K}} = \qty{1.15}{bar}. $$

A bubble of 30 mL turns 70 bar into 1.15 bar. Air gives way more than twenty thousand times as easily as water, since a gas at 1 bar loses a whole percent of its volume for each hundredth of a bar.

::: figure fig:var-bubble-saves {fig=f1-06-bubble-saves width=1}
Two bottles at 35 °C. A little air in the neck takes up what the water needs. The step of the level is drawn too large. The small amount of water vapour and the air that dissolves are left out here.
:::

::: check chk:a-small-total-change
1. Work out the total change of the pressure for 2 K more and 0.5 L less, from 300 K and 20 L. Do the two parts help each other or fight?
2. By how much must the volume grow so that 5 K more leave the pressure as it is? Find it with @eq:var-third-slope, and then with $V/T$.
3. The error in the table of @sec:var-tile falls from 5 to 0.5 percent when the step is ten times smaller. By which factor does it fall in mbar?
4. A liquid has $\alpha_V = \qty{1.0e-3}{K^{-1}}$ and $\kappa_T = \qty{1.0e-4}{bar^{-1}}$. How many bar for each kelvin in a full steel flask? Is it more or less dangerous than water?
5. A smaller bubble holds 5 mL of air in 1 L. Estimate what is left of it at 35 °C, and the pressure.
:::

We went from A to C over one corner or over the other, and the pressure at C did not care. That is so natural that we said it in one sentence. But ask the same gas how much *work* it did on the two ways, and you get two answers. How can you tell from a formula which kind of quantity you have?
