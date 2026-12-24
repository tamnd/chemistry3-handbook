---
title: Soft walls and a pencil
---

No wall in a molecule is hard. The electron is held by nuclei, and with enough energy it can leave. So let us give the box walls of a finite height. The floor is at zero, and outside the box the potential energy is 5 eV. This is about what it costs to take an electron out of a metal. The width stays 1 nm (@fig:box-soft-well).

::: figure fig:box-soft-well {fig=q1-02-soft-well width=0.9}
A well of 1 nm with walls of 5 eV. Inside, a function bends toward the axis. Outside, it bends away. At the edges it goes on without a jump and without a kink.
:::

There is no neat formula for the levels of this well. That is no misfortune. Nearly all problems of this book are of this kind, and there is a method that does not care. You let the equation draw the curve, step by step, and you look at where it goes.

## One step {#sec:box-one-step}

Cut the line into steps of the width $s$. Say you know the function at one place and at the place before. What is its value at the next place?

If the curve were straight, it would change by the same amount again. But it bends, and the bend says how much the change itself changes. Over one step the slope changes by the bend times $s$, and so the height changes by the bend times $s^2$ in addition (@fig:box-one-step-of-the-pencil). This is the step by step method of F1 (@eq:num-euler), used twice.

::: figure fig:box-one-step-of-the-pencil {fig=q1-02-one-step-of-the-pencil width=0.9}
Two values and one bend give the next value. The dashed line goes straight on. The bend pulls the curve away from it.
:::

Now take the bend from @eq:box-pencil-form, with steps of $s = 0.05$ nm. Then $26.25 \times 0.05^2 = 0.0656$, and the rule for the pencil has two lines:
$$ \text{new change} = \text{old change} + \qty{0.0656}{}\,(V - E) \times \text{height}, $$
$$ \text{new height} = \text{height} + \text{new change}. $$ {#eq:box-pencil-rule}

Take energies in eV. Inside the well $V - E$ is negative, so the change gets more and more negative, and the curve turns down. In the wall $V - E$ is positive, and the curve turns up.

## Where to begin {#sec:box-where-to-begin}

The well looks the same from the left and from the right. So its functions do, too, up to a sign. The lowest one has no node, and it has its hill in the middle. So put $x = 0$ in the middle and begin there, with the height 1 and the slope zero. The height is free, because we can normalize later. Only half of the well is left to do.

One detail at the start. In the middle the curve is flat, and a step begins there and not half a step before. So the first change gets only *half* of the bend. And one detail at the edge. The place $x = 0.50$ nm belongs half to the well and half to the wall, so we take $V = 2.5$ eV there.

::: example ex:box-pencil (Ten steps with a pencil)
We guess an energy. Hard walls would give 0.376 eV. Soft walls leave more room, so the level is lower. Try $E = 0.27$ eV. Then inside the well each step adds $0.0656 \times (-0.27) = -0.0177$ times the height.

| Step | $x$, nm | Height | Added by the bend | New change |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 0.00 | 1.0000 | −0.0089 | −0.0089 |
| 1 | 0.05 | 0.9911 | −0.0176 | −0.0264 |
| 2 | 0.10 | 0.9647 | −0.0171 | −0.0435 |
| 3 | 0.15 | 0.9212 | −0.0163 | −0.0598 |
| 4 | 0.20 | 0.8614 | −0.0153 | −0.0751 |
| 5 | 0.25 | 0.7863 | −0.0139 | −0.0890 |
| 6 | 0.30 | 0.6972 | −0.0124 | −0.1014 |
| 7 | 0.35 | 0.5959 | −0.0106 | −0.1119 |
| 8 | 0.40 | 0.4839 | −0.0086 | −0.1205 |
| 9 | 0.45 | 0.3634 | −0.0064 | −0.1270 |
| 10 | 0.50 | 0.2364 | +0.0346 | −0.0924 |

Row 1 as an example: the height is $1 - 0.0089 = 0.9911$. The bend adds $-0.0177 \times 0.9911 = -0.0176$, and the change becomes $-0.0089 - 0.0176 = -0.0264$ (we kept one more digit).

In row 10 the sign turns. The curve has reached the wall with the height 0.24. It is *not* zero there.
:::

::: figure fig:box-pencil-table {fig=q1-02-pencil-table width=0.9}
One row of the table, taken apart. Two numbers come from the row above, one is computed from the height, and two go on to the row below.
:::

Take a pencil and do rows 1 to 5 yourself. It takes a few minutes, and after it the wave equation is no longer a formula to look at. It is a rule for what to do next.

## Too low, too high {#sec:box-too-low-too-high}

Go on into the wall. There each step adds $0.0656 \times 4.73 = 0.310$ times the height. With $E = 0.27$ eV the curve sinks to 0.079 at 0.65 nm. Then it turns up again and never comes back: 0.19 at 0.80 nm, 1.6 at 1.00 nm. Such an electron would be found more and more often the farther you go from the well. There is no way to give this function the area one. It is no state.

So try 0.28 eV. The curve bends a little more inside, comes to the wall lower and steeper, and cuts through the axis at 0.65 nm. Then it runs away downward: −0.21 at 0.80 nm, and −2.0 at 1.00 nm (@fig:box-shoot-too-low-too-high). It is no state, either.

::: figure fig:box-shoot-too-low-too-high {fig=q1-02-shoot-too-low-too-high width=0.97}
Three trial energies in the well with walls of 5 eV, computed with the rule of the pencil. Too low, and the curve runs away upward. Too high, and it runs away downward. Between them is one energy whose curve lies down on the axis.
:::

Between 0.27 and 0.28 there is an energy for which the curve does neither of the two. It sinks and lies down. This energy is the level. At 0.80 nm the two trials have the heights 0.189 and −0.211, so zero lies 47 hundredths of the way from one to the other: 0.2747 eV.

*Why are only some energies allowed?* Here is the answer. No law forbids the others. The equation has a curve for each energy, and nearly all of these curves run away. Only for a few energies does the curve fit into the world at both ends (@fig:box-find-the-level).

::: figure fig:box-find-the-level {fig=q1-02-find-the-level width=0.9 interactive=find-the-level}
A curve for one trial energy. On the web page you change the energy until its tail lies down. You will not hit it exactly, and the curve will run away farther out. A computer has the same trouble.
:::

How good is a pencil? An exact calculation for this well gives 0.2718 eV. We are 1 % too high. The step is the reason. With steps of 0.10 nm the error is 3.5 %, and with 0.025 nm it is 0.26 %. Half the step gives about a quarter of the error.

## All levels of the well {#sec:box-soft-levels}

The next level has a node in the middle. So begin with the height zero there and with some slope, and use the same rule. Then comes a function with two nodes that begins flat again, and so on. @fig:box-levels-hard-and-soft has the results, computed with small steps.

::: figure fig:box-levels-hard-and-soft {fig=q1-02-levels-hard-and-soft width=0.9}
The levels of a box of 1 nm. Left with hard walls, right with walls of 5 eV. Each soft level is lower, and there are only four of them. Above the wall every energy is allowed. Computed.
:::

| Level | Hard walls, eV | Walls of 5 eV, eV | Chance outside the well |
| ---: | ---: | ---: | ---: |
| 1 | 0.376 | 0.272 | 0.008 |
| 2 | 1.504 | 1.077 | 0.035 |
| 3 | 3.384 | 2.379 | 0.092 |
| 4 | 6.016 | 4.059 | 0.23 |

Three things to see. First, each level is lower than its brother with hard walls. The wave leaks a little into the wall, so it has more room and bends less. Second, there are only four levels. An electron with more than 5 eV is not held. Its curve swings outside, too, and does not run away, so for it *each* energy is allowed. Zhu and Singh asked students in several courses about wells of this kind, and about 40 % thought that a well with finite walls has separate levels only [@zhu2012]. Third, the higher the level, the more the electron is outside.

::: remark
**Is there a formula after all?** For this one well you can fit a cosine inside to a falling curve outside, by hand. The fit works only when $\frac{\pi L}{\lambda}\tan\frac{\pi L}{\lambda} = \frac{\kappa L}{2}$, with $\kappa$ from the next section. This gives levels 1 and 3. For 2 and 4 take a sine, and there is a second formula of the same kind. You still have to find the energy by trial. Change the shape of the floor a little, and even this is gone. The pencil does not mind.
:::

::: check chk:box-pencil
1. A curve in a well runs away upward in @fig:box-check-runaway. It has no node. Is the energy too high or too low?
2. Another one in the same figure has one node and runs away downward. Between which two levels does its energy lie?
3. Make the walls 10 eV high. Does the lowest level go up or down? Between which two numbers must it lie?
4. In row 10 of the table we used 2.5 eV. What would change if you forgot it and used 0?
:::

::: figure fig:box-check-runaway {fig=q1-02-check-runaway width=0.95}
For the first and the second question. Two curves for trial energies in a well.
:::
