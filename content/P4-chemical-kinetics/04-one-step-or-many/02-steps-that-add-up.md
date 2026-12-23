---
title: Steps that add up
---

Ozone falls apart when a little nitrogen monoxide is in the air. Two steps do it, and an oxygen atom is around to start with:
$$ \ce{NO + O3 -> NO2 + O2}, \qquad \ce{NO2 + O -> NO + O2}. $$
Add them as you add two lines of a calculation. Everything on the left goes to the left, everything on the right to the right:
$$ \ce{NO + O3 + NO2 + O -> NO2 + O2 + NO + O2}. $$
$\ce{NO}$ stands on both sides, and $\ce{NO2}$ does too. Cross them out, and $\ce{O3 + O -> 2O2}$ is left. What cancels has been there all the same. You only cannot see it in the sum.

::: figure fig:ste-steps-cancel {fig=p4-04-steps-cancel width=1}
Two steps in their frames, and the sum below without one. What stands on both sides is crossed out.
:::

## Made and used, used and made {#sec:ste-two-kinds-of-hidden}

Two substances cancelled, and they are not of the same kind. Follow each through the two lines in the order of the events. $\ce{NO2}$ is *made* first and *used* afterwards. $\ce{NO}$ is *used* first and *made* again afterwards. The first is an intermediate (@def:fas-intermediate). The second is a [[catalyst]]: it must be there at the start, and at the end it is there again.

::: figure fig:ste-hidden {fig=p4-04-hidden-made-and-used width=1}
The amount of a hidden substance during the reaction. An intermediate starts at zero, rises, and goes back to zero. In this volume its colour is always the same purple.
:::

::: figure fig:ste-catalyst-or-intermediate {fig=p4-04-catalyst-or-intermediate width=1}
The same two steps, read twice. An arrow follows $\ce{NO}$ from its use to its return, and another one follows $\ce{NO2}$ from its making to its use.
:::

The constants of the two steps are known, and so is the constant of the direct step $\ce{O + O3 -> 2O2}$. In $\unit{cm^3/s}$ for each pair of particles they are $1.8 \times 10^{-14}$, $1.0 \times 10^{-11}$ and $8.0 \times 10^{-15}$ at 25 °C [@atkinson2004, pages 1463 and 1464]. An oxygen atom that meets an $\ce{NO2}$ reacts a thousand times as easily as one that meets an $\ce{O3}$. So a little $\ce{NO2}$ can do much. This is why the sum says so little: it is the same sum with and without the helper.

## How often each step runs {#sec:ste-how-often}

In the list for $\ce{N2O5}$ in P2 (@mech:fas-n2o5) one step runs twice for each turn of the equation. There we saw it by looking. For a longer list you need a method.

Let step $j$ run $s_j$ times. A hidden substance must come out even: made as often as used. For $\ce{NO3}$ step 1 makes one, step 2 uses one and step 3 uses one. So $s_1 - s_2 - s_3 = 0$. For $\ce{NO}$ step 2 makes one and step 3 uses one, so $s_2 - s_3 = 0$. The smallest whole numbers are $s_2 = s_3 = 1$ and $s_1 = 2$. With them the sum is
$$ \ce{2N2O5 + 2NO2 -> 4NO2 + O2 + 2NO2}, $$
and two $\ce{NO2}$ cancel. The equation of the pupil comes out.

::: figure fig:ste-how-often {fig=p4-04-how-often-each-step width=1}
How often each step runs for one turn of the equation. The two hidden substances fix the numbers: each must be made as often as it is used.
:::

These numbers are counts for one turn of the equation. They say nothing about speed. The first step of $\ce{N2O5}$ runs forward and back many times before a step 2 happens once. In the balance you count only the difference, forward minus back.

::: pitfall pit:ste-adds-up (Adding up is not enough)
That a list adds up to the right equation is the first test and the weakest one. You can invent ten lists for any equation in an evening, and all of them add up. A list that fails is dead. A list that passes has only been let in through the door.
:::

::: check chk:steps-that-add-up
1. Add the three steps of @fig:ste-check-adds-up. Do they give the equation that stands below them?
2. In the list of question 1, which substances are hidden, and is one of them a catalyst?
3. A list has the steps $\ce{A -> B}$, $\ce{B -> C}$ and $\ce{C -> A}$. What is the sum, and what does this list do?
4. Somebody adds $\ce{Br2 -> 2Br}$, $\ce{Br + H2 -> HBr + H}$ and $\ce{H + Br2 -> HBr + Br}$, each once. What stands in the sum that should not be there? Which of the three may you leave out of the sum?
:::

::: figure fig:ste-check-adds-up {fig=p4-04-check-adds-up width=0.8}
For the check questions 1 and 2. Three steps with invented substances, and an equation.
:::

Adding tells what is gone at the end. Now you want to know what is there *during* the reaction, second by second. For this the list must become a set of equations.
