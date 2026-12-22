---
title: When Algebra Fails
---

::: figure fig:num-lemon {fig=f1-13-lemon width=1}
Lemon juice after a spoon of baking soda. The foam is carbon dioxide. The strip of indicator paper is orange, near pH 2. What colour will it have after the next spoon, and after the one that follows?
:::

A cook has squeezed two lemons for a sauce, and it is far too sour. So a little baking soda goes into the tall glass of @fig:num-lemon. The juice foams up and settles, and it is less sour than before. A second spoon follows, and a third. Each spoon holds the same amount of soda. Does each one lift the pH by the same amount?

All the chemistry for the answer stands in volume P2. Citric acid gives away three protons, each with its own $\mathrm{p}K_\mathrm{a}$. The soda takes protons and leaves as carbon dioxide and water, and its sodium stays behind. In the end the solution has as much plus charge as minus charge. That is one equation with one unknown, the concentration of the oxonium ion. It looks as if only a little algebra were missing.

But the equation is of degree five. For degree two you know a formula with a square root. For degrees three and four there are formulas too, longer ones. In his last year at school in Norway, Niels Henrik Abel believed that he had found the one for degree five. He was asked for an example with real numbers, and while he worked on it he found his own mistake. In 1824 he proved that nobody will ever find it: no formula with roots solves every equation of degree five [@mactutorabel].

Does the juice then have no pH? It has one: a strip of indicator paper in the glass takes a colour. An answer can exist, and be only one, and be known to as many digits as you want, while no general formula gives it to you. What you need is a guess and a test: is my guess too high or too low? With this question, a pencil and a pocket calculator you will find the pH after each spoon. An answer of this kind, numbers instead of a formula, is called a **numerical solution**.

The second half of the chapter does the same with time. Most rate equations of real chemistry have no solution that anybody could write down, and people compute them all the same, one small step after the other. Weather, engines, the air over a city and the dose of a medicine are worked out in this way. You will do such steps by hand, see them go wrong, and learn how to find out whether a computed number can be trusted.

## Goals

After this chapter you can:

- show that an equation has exactly one root, before you look for it;
- find the root by halving, and say beforehand how many guesses it will take;
- find it faster along the tangent, and name the starts from which this goes wrong;
- follow a rate equation in small steps, and use half the step to see the error;
- say why a step can be too large, and what a backward step does about it;
- test a number that a program gives you.

## Are you ready?

1. What is the slope of $x^2$ at the point $x = 3$? @sec:slo-square has it.
2. An acid has $\mathrm{p}K_\mathrm{a} = 4.76$. What is its $K_\mathrm{a}$?
3. Which quantity falls when the pH rises, and by what factor for one step of the scale?
4. A solution holds sodium, chloride, oxonium and hydroxide ions, and nothing else with a charge. Write the balance of its charges.
5. A lake warms by 0.02 °C each hour. By how much does it warm in 90 minutes, if the rate stays the same?

The answers are 6; $10^{-4.76} = 1.74\times10^{-5}$; the concentration of oxonium, by a factor of ten; $[\ce{Na+}] + [\ce{H3O+}] = [\ce{Cl-}] + [\ce{OH-}]$; 0.03 °C.

## Predict

Citric acid has three protons to give. Soda goes into the juice bit by bit, until each acid molecule has lost all three. Before you read on, choose one of the curves in @fig:num-three-guesses, or draw one of your own, and write down your reason.

::: figure fig:num-three-guesses {fig=f1-13-three-guesses width=1}
Three guesses for the pH of the juice while soda goes in. In A the curve has a jump after each proton. In B it climbs slowly and has one jump, after the last proton. In C it goes straight up.
:::

Keep the sheet. The numbers come at the end of @sec:too-high-or-too-low.
