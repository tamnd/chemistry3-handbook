---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up.

## First steps

::: exercise exr:nev-ratio-twenty {level=1 kind=computation}
In a chain $\ce{A -> B -> C}$, $k_1$ is 0.030 and $k_2$ is 0.60 per minute. How much B is there at its highest, in percent of the A at the start, and when? By how much is the short formula $[\mathrm{B}] = (k_1/k_2)[\mathrm{A}]$ wrong after an hour, and in which direction?
:::

::: exercise exr:nev-guests-and-water {level=1 kind=estimation}
*(a)* A café has 300 guests in a day of ten hours. Each time you count, about 12 sit there. How long does a guest stay?

*(b)* Your body holds about 40 L of water, and about 2.5 L go through it in a day. How long does a water molecule stay on the average? Guess first: a day, two weeks or a year?

*(c)* Why does this mean stay not tell you when the last of today's molecules will leave?
:::

::: exercise exr:nev-short-way-or-not {level=1 kind=computation views=true}
Three mechanisms $\ce{A <=> B}$, $\mathrm{B} \longrightarrow \mathrm{C}$ have these constants, in 1/s.

| Mechanism | $k_1$ | $k_{-1}$ | $k_2$ |
| --- | --- | --- | --- |
| P | 0.50 | 200 | 2.0 |
| Q | 0.20 | 3.0 | 30 |
| R | 2.0 | 1.0 | 3.0 |

Compute the steady state and the short way for each. Which formula may you use, and for which one neither? Then change the view. Say for each mechanism what happens to 100 molecules of B, and sketch how much B you would see beside A.
:::

::: exercise exr:nev-lower-the-pass {level=1 kind=computation views=true}
A profile has its first pass 70 above A, a valley at 55 and its second pass at 82, in kJ/mol. All steps have the same frequency factor, and it is 25 °C ($RT$ = 2.479 kJ/mol). Which step has the control, and how large is it? What activation energy would you measure? Now somebody finds a catalyst that lowers the second pass by 15 and nothing else. Draw the new profile. Say in words where most B go now. Is the reaction faster by $\mathrm{e}^{15/2.479} = 425$ times?
:::

## Two ideas at once

::: exercise exr:nev-nitrogen-and-oxygen {level=2 kind=derivation}
Nitric oxide and oxygen give brown $\ce{NO2}$. @fig:nev-problem-nitrogen shows a mechanism with a hidden pair, $\ce{N2O2}$. Find the rate law with a steady state for the pair. At which end does the law have the order three that P2 found with a fast equilibrium? Which order would you see at the other end? Harold Johnston writes that the law of order three holds over the whole range of pressures that was studied [@johnston2001, page 18]. What does this tell you about the pair?
:::

::: figure fig:nev-problem-nitrogen {fig=p4-06-problem-nitrogen-and-oxygen width=1}
For @exr:nev-nitrogen-and-oxygen. Two $\ce{NO}$ meet, part again or wait for an oxygen.
:::

::: exercise exr:nev-sum-below {level=2 kind=derivation}
A complex A loses a partner, $\ce{A <=> B + P}$, and the hidden B takes a new one, $\mathrm{B} + \mathrm{D} \longrightarrow \mathrm{C}$. Find the rate law. What is the order in D when there is little D, and when there is a lot? What does more P do in each of the two cases? A friend measures only with a lot of D and says: "D is not in the law, so D is not in the mechanism." What do you answer?
:::

::: exercise exr:nev-gas-with-no {level=2 kind=context}
Some $\ce{NO}$ is in a bulb with $\ce{N2O5}$ and $\ce{NO2}$ at 25 °C, and it is kept at a hundredth of the $\ce{NO2}$. Use $k_1$ = 0.044 per second and the table of @sec:nev-catch. How fast does $\ce{N2O5}$ go now, and what is its half-life? Compare with 5.7 hours without $\ce{NO}$ and 16 seconds with a lot of it. Which equation has the whole reaction when there is a lot of $\ce{NO}$?
:::

::: exercise exr:nev-how-long-to-wait {level=2 kind=estimation}
Three reactions all have a half-life of an hour, and in each of them a hidden B goes on to C and never back. A single B stays 2 µs in the first, 0.3 s in the second and 20 minutes in the third. How long is the beginning, before a steady state is fair? How large is the error after it? In which reaction is the word "hidden" wrong?
:::

::: exercise exr:nev-table-without-b {level=2 kind=data}
A reaction $\ce{A -> B -> C}$ was followed with two instruments, one for A and one for C. Nobody could see B. All numbers are in percent of the A at the start.

| Time, min | 0 | 2 | 5 | 10 | 15 | 20 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A | 100.0 | 81.9 | 60.7 | 36.8 | 22.3 | 13.5 | 5.0 |
| C | 0.0 | 10.5 | 32.7 | 59.1 | 75.2 | 85.0 | 94.5 |

Find $k_1$. Find B at each time, and then the quotient of B and A. What do you see? Find $k_2$ with the short formula, and then with the exact late quotient $k_1/(k_2 - k_1)$. The readings are good to 0.1. Which of your numbers for B would you trust?
:::

::: exercise exr:nev-which-is-dead {level=2 kind=context}
Two closed flasks show the same weak colour of the same substance B, and in both the colour has not changed for ten minutes. In one flask B is part of a reaction that runs. In the other everything is at equilibrium. You may use any instrument, and you may add one thing. Name two tests that tell the flasks apart, and say what you expect in each flask.
:::

::: exercise exr:nev-equal-constants {level=2 kind=computation}
Take $k_1 = 1$ and $k_{-1} = k_2 = 10$ per second. Compute the constant of the steady state, and compare it with the exact 0.4875. How well does the warning $q\,k_{-1}/(k_{-1} + k_2)$ do? Then make step 1 faster by 10 percent, in both directions, and after that only step 2. How much does the whole gain each time? And if you make both faster?
:::

## A long evening

::: exercise exr:nev-sum-is-one {level=3 kind=derivation}
Show that the controls of all steps add up to 1, for any list of steps with a steady rate. Then think about this case: a colleague finds 0.7 for one step, 0.5 for a second, and is sure of both. What must be true of the rest of the mechanism?
:::

::: exercise exr:nev-two-hidden {level=3 kind=derivation}
Now two hidden substances in a row: $\ce{A <=> B}$, $\mathrm{B} \rightleftharpoons \mathrm{D}$, $\mathrm{D} \longrightarrow \mathrm{C}$, with $k_1$, $k_{-1}$, $k_2$, $k_{-2}$ and $k_3$. Write a balance for B and one for D, and find the whole constant. Show that it becomes $k_1$ when nobody turns back. Find the three controls, and check that they add up to 1. Which one is large when both ways back are fast?
:::

::: exercise exr:nev-search-failed {level=3 kind=context}
A group believes that A turns into C through a hidden B. A has 0.010 mol/L and a half-life of 10 minutes. Their instrument can see B from $\qty{1.0e-6}{mol/L}$ on, and it sees nothing. The report says: "There is no B." Write the sentence that they should have written, with a number in it. Then plan two more searches. For each one, say what they would see if B is real and what if it is not.
:::

::: exercise exr:nev-order-with-pressure {level=3 kind=data}
A gas A falls apart. Its order is one, but the constant depends on the total pressure of the gas around it. M is the concentration of all molecules together.

| M, mmol/L | 0.20 | 0.50 | 1.0 | 2.0 | 5.0 | 20 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $k$, 1/s | 0.00455 | 0.0100 | 0.0167 | 0.0250 | 0.0357 | 0.0455 | 0.0490 |

Somebody proposes that A gets its energy in a hit, $\ce{A + M -> A^* + M}$, loses it in another hit, or falls apart, $\ce{A^* -> C}$. Find the law with a steady state for $\ce{A^*}$. Which plot gives a straight line? Read from it all that you can. How many of the three constants do you get, and which step has the control at low and at high pressure?
:::

::: exercise exr:nev-what-next {level=3 kind=context}
You know these things about a reaction from A to C. The order in A is one. A product P that forms beside C does not change the rate. A catcher makes the reaction twice as fast, and more of it does not help. A band of light was seen after a flash, but nobody knows whose it is. You have money for *one* more measurement. Write down two mechanisms that fit all this. Choose the measurement that tells them apart, and foretell its result for each.
:::
