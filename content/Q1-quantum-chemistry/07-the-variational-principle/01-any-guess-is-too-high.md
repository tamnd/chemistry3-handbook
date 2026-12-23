---
title: Any guess is too high
---

Take the plain box first, with hard walls and a flat floor. We know its levels from Chapter 2, so we can check every step. Later we leave the box, and the method stays.

## What does a curve cost? {#sec:gue-cost-of-a-curve}

Your friend's curve is a wave function that nobody has tested. We call such a curve a **trial function** and write $\phi$ for it. It must obey only a few rules. It is zero at the walls, it has no jumps, and it is not zero everywhere. It need not solve any equation.

Chapter 3 told us how to get an average from a function: let the operator act, multiply by the function, and take the area. For the energy this is
$$ E[\phi] = \frac{\int \phi\,\hat H\phi\,\mathrm{d}\tau}{\int \phi^2\,\mathrm{d}\tau}. $$ {#eq:gue-average}
The brackets in $E[\phi]$ say that you put in a whole curve and get out one number. The area at the bottom saves you work. If it is one, the curve is normalized and you can forget it. If it is not, you divide by it, and the height of the drawing does not matter. (All functions of this chapter are real, so no star is needed.)

In a box with a flat floor $\hat H$ has only the part of the motion, and this part asks for the *bend* of the curve. A hand-drawn curve has corners, and a corner has no bend that you could write down. There is a better form.

::: derivation der:gue-slope-form (From the bend to the slope)
*Step 1. A product.* Look at the product of the curve and its slope, $\phi\phi'$. By the product rule its own slope is
$$ (\phi\,\phi')' = \phi'\phi' + \phi\,\phi''. $$

*Step 2. Take the area from wall to wall.* The area under a slope is the value at the end minus the value at the start (@eq:are-ends). But $\phi$ is zero at both walls, so $\phi\phi'$ is zero there too. The left side gives nothing:
$$ 0 = \int \phi'^2\,\mathrm{d}x + \int \phi\,\phi''\,\mathrm{d}x. $$

*Step 3. Read it.* So $-\int\phi\,\phi''\,\mathrm{d}x = \int\phi'^2\,\mathrm{d}x$. The left side is what the operator of the motion needs. The right side is the area under the square of the slope.
:::

A steep curve is an expensive curve. That is the picture of Chapter 1 in a new form: a small room means steep walls of the wave, and steep walls mean energy. So a trial function must not start straight up at a wall, as a half circle does. The area under the square of its slope has no limit. Now divide by the lowest level of the box, $E_1 = h^2/(8mL^2)$. All constants go away, and what is left is a number that you can take from a drawing:
$$ \frac{E}{E_1} = \frac{L^2}{\pi^2}\,\frac{\int \phi'^2\,\mathrm{d}x}{\int \phi^2\,\mathrm{d}x}. $$ {#eq:gue-steepness}

::: figure fig:gue-energy-of-a-curve {fig=q1-07-energy-of-a-curve width=1}
The two areas behind the energy of a curve, for a tent. Below the tent: the square of its height. On the right: the square of its slope, which is the same everywhere. A tent that is twice as high has both areas four times as large, and the energy stays.
:::

@fig:gue-energy-of-a-curve has the two areas for a tent. Let us do it for a smoother curve, the simplest one that is zero at both walls.

::: example ex:gue-parabola (A parabola in the box)
*How good is $\phi = x(L - x)$?* Measure lengths in units of the box, so $L$ is 1 and $\phi = x - x^2$.

*The slope.* It is $1 - 2x$, and its square is $1 - 4x + 4x^2$. The area from 0 to 1 is $1 - 2 + \tfrac43 = \tfrac13$.

*The height.* The square of $\phi$ is $x^2 - 2x^3 + x^4$. The area is $\tfrac13 - \tfrac12 + \tfrac15 = \tfrac1{30}$.

*The energy.* By @eq:gue-steepness
$$ \frac{E}{E_1} = \frac{1}{\pi^2}\cdot\frac{1/3}{1/30} = \frac{10}{\pi^2} = \qty{1.0132}{}. $$

The energy is 1.3 percent too high. For a box of 1 nm the right value is 0.3760 eV, and the parabola gives 0.3810 eV.
:::

@fig:gue-parabola-sine puts the parabola on the right curve. You must look twice to see two lines. With the tent it is easier. Its slope is $\pm2$ and the area under its square is 4. The area under the square of its height is $\tfrac13$. So the energy is $12/\pi^2 = 1.216$ times the right one. That is 22 percent too high.

::: figure fig:gue-parabola-sine {fig=q1-07-parabola-against-sine width=1}
The parabola and the right function, both with the area one under their squares, and below them the difference, ten times enlarged. The parabola is a little too low in the middle and too high near the walls.
:::

::: figure fig:gue-draw-your-own {fig=q1-07-draw-your-own width=0.95 interactive=draw-your-own}
A curve through five points between the walls, joined by straight pieces, and its energy from the two areas. Move one point at a time. Can you bring the bar below the line?
:::

Play with @fig:gue-draw-your-own for a minute, or draw a few curves on paper. With five points you can come down to 1.023, and there you stay. Why?

## An average never lies below the lowest number {#sec:gue-average}

A class writes a test, and the worst mark is 40 points. Can the average of the class be 38? You need no paper for the answer. If each number is 40 or more, the average is 40 or more. The whole proof is this sentence. We only have to see that the energy of a trial function is an average of this kind.

Chapter 3 gives the reason. The true states $\psi_1, \psi_2, \ldots$ of the box are a complete set. Every curve that is zero at the walls is a sum of them, with shares $c_1, c_2, \ldots$ (@fig:gue-average-of-levels). A measurement of the energy gives one of the levels, $E_j$ with the chance $c_j^2$, and nothing between them.

::: derivation der:gue-variational (Why the guess lies too high)
*Step 1. Take the guess apart.* Let $\phi$ be normalized, and write $\phi = c_1\psi_1 + c_2\psi_2 + \cdots$. All chances together are one: $c_1^2 + c_2^2 + \cdots = 1$.

*Step 2. The energy is an average of the levels,* $E[\phi] = c_1^2E_1 + c_2^2E_2 + \cdots$. All mixed terms vanish, because two different states of the box have a product with the area zero.

*Step 3. Take away the lowest level.* Subtract $E_1 = (c_1^2 + c_2^2 + \cdots)\,E_1$ from both sides:
$$ E[\phi] - E_1 = c_2^2\,(E_2 - E_1) + c_3^2\,(E_3 - E_1) + \cdots $$ {#eq:gue-excess}

*Step 4. Look at the signs.* Each square is zero or positive. Each bracket is zero or positive, because $E_1$ is the lowest level. So the sum cannot be negative.
:::

::: figure fig:gue-average-of-levels {fig=q1-07-average-of-levels width=1}
The tent as a sum of the states of the box. Left: the chance of each level. Right: what each level gives to the average. Level 3 has only 1.2 percent of the chance, but it lies nine times as high and gives 11 percent of $E_1$. The even levels have no share, because the tent is symmetric.
:::

Look at what the four steps did *not* use. They never used that there is a box. They need only an operator of the energy with a lowest level and a complete set of states. So the result holds for the friend with her uneven floor, for hydrogen, for helium and for a molecule.

An atom has one more thing to count. Hydrogen also has free states above zero, and they belong to its complete set. There the sum of step 2 goes over into an area. All free states lie above the lowest level too, so the signs of step 4 stay as they are.

::: law law:gue-variational (The variational principle) {evidence=lab:gue-bells-for-hydrogen lean="none: the four steps of der:gue-variational for a finite set of states; planned for the Lean phase of the volume"}
The average energy of every trial function lies at the lowest level of the system or above it:
$$ E[\phi] = \frac{\int \phi\,\hat H\phi\,\mathrm{d}\tau}{\int \phi^2\,\mathrm{d}\tau} \ge E_1. $$ {#eq:gue-variational}
The two are equal only if $\phi$ is a state with the lowest energy.
:::

This is the **variational principle**. To *vary* means to change, and you will change the guess to bring the energy down. The answer to the opening question is the third one. The lowest energy of the uneven box is 0.40 eV or lower.

Read the fine print as well, because each line of it has caught somebody.

- *It is a promise about the lowest level.* A guess that you meant for the second state may lie below the second level.
- *It is one-sided.* It says "not higher than 0.40 eV". Whether the right value is 0.39 or 0.12, it does not say.
- *The energy must be the average with the right operator, and the areas must be right.* If you forget a part of the energy, you can land anywhere.

::: check chk:gue-below
1. Four students compute the energy of four trial functions for a box with $E_1$ = 0.376 eV. They get 0.41, 0.377, 0.36 and 3.4 eV. Which number is certainly wrong? Which could be right although it looks silly?
2. A curve is the right function plus another state, with the chances $c_1^2$ = 0.90 and $c_4^2$ = 0.10. What is its energy in units of $E_1$?
3. In @fig:gue-under-the-line there are three curves and three bars. Which bar cannot belong to any curve?
4. Why does the principle say nothing about the curve $\phi = 1$ from wall to wall, which jumps to zero at the walls?
:::

::: figure fig:gue-under-the-line {fig=q1-07-check-under-the-line width=1}
For question 3 of the check. Three trial functions in a box and three energies, in units of the lowest level. The bars are not in the order of the curves.
:::

## Why a wrong curve can give a good energy {#sec:gue-square}

The parabola is not the right function. At a quarter of the box its height is off by 3 percent, and still the energy is off by only 1.3 percent. This is no luck. Look at @eq:gue-excess once more. The error of the energy has the *squares* of the wrong shares in it. A share of 0.1 comes in as 0.01.

::: derivation der:gue-square-of-the-error (The square of the error)
*Step 1. One wrong part.* Take the right function and add a small piece of one other state, $\phi = \psi_1 + \epsilon\,\psi_j$. The number $\epsilon$ is the error of the curve.

*Step 2. Normalize.* The two chances stand as 1 to $\epsilon^2$. So the state $j$ has the chance $\epsilon^2/(1 + \epsilon^2)$.

*Step 3. Put it into* @eq:gue-excess:
$$ E[\phi] - E_1 = \frac{\epsilon^2}{1 + \epsilon^2}\,(E_j - E_1). $$ {#eq:gue-square}
For a small $\epsilon$ the fraction is $\epsilon^2$.
:::

So the energy is the bottom of a valley (@fig:gue-valley). At the bottom it is flat. A small step to the side costs nearly nothing, and it costs the same to the left and to the right. This is why the method works at all. You may be wrong about the curve, and the energy forgives you most of it.

::: figure fig:gue-valley {fig=q1-07-flat-at-the-bottom width=0.9}
The energy against the share $\epsilon$ of a wrong state, for the states 2, 3 and 10 of the box. All three valleys have a flat bottom at the right energy. The higher the wrong state lies, the narrower the valley is.
:::

::: example ex:gue-tenth (Ten percent wrong)
*What does a wrong share of 0.1 cost?* The fraction is $0.01/1.01 = 0.0099$. In units of $E_1$ the levels are $j^2$.

*Second state mixed in.* The error is $0.0099 \times 3 = 0.030$, or 3 percent.

*Third state.* It is $0.0099 \times 8 = 0.079$, or 8 percent.

*Tenth state.* It is $0.0099 \times 99 = 0.98$. The energy is nearly twice too high.
:::

This is the answer to the prediction. You could not say, because it depends on what was mixed in. @fig:gue-error-square shows the three curves. The third one is as near to the right curve as the other two, but it has small quick waves on it. Quick waves are steep, and steep is expensive. So the energy is a strict judge of wiggles, and a mild judge of slow mistakes. Keep this in mind for the last section.

::: figure fig:gue-error-square {fig=q1-07-error-and-its-square width=1}
Left: the right function with a tenth of state 2, 3 or 10 added. Right: the error of the energy against the error of the curve, on logarithmic scales. All three lines have the slope 2. If the curve gets ten times better, the energy gets a hundred times better.
:::

::: pitfall pit:gue-square-only (The square needs the right centre)
The rule of the square holds for the energy and for the states of the energy. It does not hold for other averages. With a little of state 2 mixed in, the average *place* of the electron moves in step with $\epsilon$, and not with its square. @sec:gue-what-energy-hides shows what this does.
:::

::: check chk:gue-square
1. A guess is off by a share of 0.03 of the state 2. How large is the error of the energy, in percent of $E_1$?
2. You improve a curve until its error is a third of what it was, and what is mixed in stays the same state. What happens to the error of the energy?
3. A smooth curve has an energy of 1.02 in units of $E_1$. What is the largest chance that the state 2 can have in it?
:::

One curve gives one bound. If you do not like it, you can draw another curve and hope. Is there a way that needs no hope?
