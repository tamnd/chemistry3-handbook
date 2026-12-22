---
title: Summary
---

Does lemon juice have a pH, when no formula can give it? It has one, and you found it with a pencil, by asking ten times whether a guess was too high or too low. @fig:num-chapter-map puts the four ways of this chapter on one page.

::: figure fig:num-chapter-map {fig=f1-13-chapter-map width=1}
Four ways to an answer without a formula. The first two find one number, and the last two follow a curve.
:::

- *A solution without a formula.* An equation can have one answer that is known to as many digits as you want, and no formula for it.
- *First the question of how many.* If one side only rises and the other only falls, there is at most one root. If the sign changes and the curve makes no jump, there is at least one.
- *Balance the charges.* Plus must equal minus in each solution. This one line gives the equation for the pH, for any mixture of acids and salts.
- *Halving.* Each guess cuts the interval in two. A digit costs three to four guesses. For a concentration, halve the pH and not the concentration.
- *The tangent.* The height divided by the slope says how far to jump. Near the root the number of right digits doubles with each jump. Far from it the jump can lead to a wrong root, or nowhere.
- *Forward steps.* The slope now, times a short time, gives the next value. Half the step gives half the error for Euler, a quarter for Heun and a sixteenth for the method with four slopes.
- *Two runs.* Do each computation twice, the second time with half the step. The difference shows the size of the error.
- *Stiff equations.* The fastest process sets the longest forward step, even when it is long over.
- *Backward steps.* They take the slope at the end of the step. They never explode, and each of them asks for the root of an equation.
- *Four tests.* Halve the step, watch what must stay the same, compute a case with a known answer, and do it in a second way.

## The formulas and their limits

| Formula | Number | It holds when |
| ------------------------ | ------------ | ------------------------------ |
| charges of an acid in water | @eq:num-acetic | the acid has one proton and nothing else has a charge |
| charges of the juice | @eq:num-lemon | all other ions of the juice, such as potassium, are left out |
| mean charge $z$ | @eq:num-mean-charge | the acid has three protons, and the constants fit the water |
| width after $n$ guesses | @eq:num-width | the root was inside at the start |
| next guess of Newton | @eq:num-newton | always as a sum; it helps near the root, where the slope is not zero |
| $e_\mathrm{new}$ from $e^2$ | @eq:num-double | the quadratic equation of the acid, start above zero |
| forward step of Euler | @eq:num-euler | the step is short beside the time in which the slope changes |
| step of Heun | @eq:num-heun | a loss in proportion to $y$, and a short step |
| longest step $\Delta t < 2/k$ | @eq:num-stable | a forward step, and a loss in proportion to $y$ |
| backward step | @eq:num-backward-factor | a loss in proportion to $y$; calm for each step, right only for short ones |

The charge balances are chemistry. They are as good as the list of the ions and as the constants. The other lines are mathematics, and most of them were shown for one kind of equation only. For other rates the same words hold with other numbers, and the second run with half the step is there to find out.

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------------- | ------------ |
| $h$ | $[\ce{H3O+}]$ in mol/L, written as a pure number | @sec:too-high-or-too-low |
| $K_1, K_2, K_3$ | the three acid constants of citric acid | @sec:too-high-or-too-low |
| $z$ | mean number of minus charges on one acid molecule | @sec:too-high-or-too-low |
| $F(x)$ | the expression that must become zero | @sec:follow-the-tangent |
| $e$ | error of a guess, unit of $x$ | @sec:follow-the-tangent |
| $\Delta t$ | length of a step, unit of time | @sec:step-through-time |
| $k$ | rate constant, one over a unit of time | @sec:step-through-time |
| $k\,\Delta t$ | the share that one forward step takes away | @sec:fast-and-slow |

## Six questions for tomorrow

Answer them with the book closed, a day from now. If one does not come, go to the section in brackets.

1. How do you know that a weak acid has only one pH? (@sec:too-high-or-too-low)
2. Why does lemon juice have no step after its first proton? (@sec:too-high-or-too-low)
3. What does the tangent do better than halving, and what can go wrong with it? (@sec:follow-the-tangent)
4. You have run a program once. What do you do to learn how good its number is? (@sec:step-through-time)
5. What is a stiff equation, and why does a short beginning not help? (@sec:fast-and-slow)
6. Name the four tests. Which of them finds a wrong constant? (@sec:can-you-trust-it)
