---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, a ruler and a pocket calculator with $10^x$ and $\mathrm{e}^x$. A computer is allowed for the last ones, and it is never necessary. Before each table say what must stay the same in it.

## First steps

::: exercise exr:num-three-halvings {level=1 kind=computation}
A weak acid has $K_\mathrm{a} = 2.0\times10^{-4}$, and the solution holds 0.050 mol/L of it. The pH lies between 2 and 3. Halve three times. For each guess write down the plus side and the minus side of @eq:num-acetic. The hydroxide may be left out; why? In which interval is the pH after the third guess?
:::

::: exercise exr:num-how-many {level=1 kind=estimation}
You know of a concentration only that it lies between $10^{-6}$ and $10^{-1}$ mol/L, and you want it to one percent. How many guesses do you need if you halve the pH? How many if you halve the concentration itself, and the root is near $10^{-6}$? How many if it is near $10^{-3}$?
:::

::: exercise exr:num-which-roots {level=1 kind=data}
@fig:num-prob-roots shows three curves. You look for a positive $x$ at which the curve is zero.

1. How many such places has each curve?
2. For which curves can halving begin with the interval from 0 to 5?
3. Which root does it find in B?
4. What happens in C, and what would you do there?
:::

::: figure fig:num-prob-roots {fig=f1-13-prob-roots width=1}
For @exr:num-which-roots. Three curves and the line of height zero. The dashed line stands at $x = 0$.
:::

::: exercise exr:num-three-steps {level=1 kind=computation}
A substance breaks down in its bottle. Each day the rate is 0.18 of what is there. Follow the share that is left for three days, with forward steps of one day. Do it again with steps of half a day. Make a better answer out of the two, and compare all three with $\mathrm{e}^{-0.54}$.
:::

::: exercise exr:num-next-step {level=1 kind=data views=true}
@fig:num-prob-next-step has the first forward step of a decay, from 8 to 4 mmol/L in 2 minutes. Copy it on squared paper and draw the next two steps. What is the rate constant? Then draw one single step of 5 minutes from the start, with a dashed line. Where does it land?

Now leave the graph. The glass holds molecules that break down one by one. What would the end of the dashed line say about them?
:::

::: figure fig:num-prob-next-step {fig=f1-13-prob-next-step width=0.67}
For @exr:num-next-step. The concentration against the time, with one step already drawn.
:::

::: exercise exr:num-wrong-line {level=1 kind=data}
A turns into B with 0.20 per minute, and B turns into C with 0.10 per minute. Somebody has followed them by hand in steps of one minute (@fig:num-prob-table). One line is wrong. Find it without computing all the lines again. What was forgotten, and what should the line say? Is the next line right?
:::

::: figure fig:num-prob-table {fig=f1-13-prob-table width=0.75}
For @exr:num-wrong-line. The shares of A, B and C, written to three decimals.
:::

::: exercise exr:num-sum-not-enough {level=1 kind=context}
Somebody tests a program for a chain of reactions in one way only: "The sum of all shares stays 1, so it is right." Name three different faults that this test cannot see. For each of them name a test that does see it.
:::

## Two ideas at once

::: exercise exr:num-methanoic {level=2 kind=computation}
Methanoic acid has $K_\mathrm{a} = 1.8\times10^{-4}$. A solution holds 0.010 mol/L. Write the quadratic equation for $x$, the oxonium in mmol/L, without the hydroxide. Take the short formula of @sec:pro-short as the start, and jump twice along the tangent. What is the pH, and by how much was the short formula wrong? Why is it worse here than for ethanoic acid with 0.10 mol/L?
:::

::: exercise exr:num-gas-twenty {level=2 kind=computation}
One mole of carbon dioxide stands at 300 K and 20 bar. Use the numbers of @ex:num-vdw and find its volume with two tangents, from the volume of the simple law. How large is the error of the simple law here, in percent, and how large was it at 50 bar? Why does the start matter less this time?
:::

::: exercise exr:num-longest-step {level=2 kind=derivation}
A cup cools toward the temperature of the room, $T_\mathrm{r}$, and $\mathrm{d}T/\mathrm{d}t = -k\,(T - T_\mathrm{r})$. Show that the *distance* $T - T_\mathrm{r}$ is multiplied by $1 - k\,\Delta t$ in each forward step. What is the longest step that does not explode? Now do the same for a step of Heun, with the factor in @eq:num-heun. Is its longest step longer? What is the smallest value that this factor can have?
:::

::: exercise exr:num-order-runs {level=2 kind=data views=true}
@fig:num-prob-steps shows one decay with $k = 0.10$ per minute and four walks through it. The four runs were: forward steps of 2, of 5 and of 15 minutes, and backward steps of 5 minutes. Which letter is which? Give the factor of one step for each.

The four walks are pictures of numbers in a table. In which of them would the *table* show you a fault at one glance, without the curve of the formula? And which one would you never suspect?
:::

::: figure fig:num-prob-steps {fig=f1-13-prob-steps width=1}
For @exr:num-order-runs. The thick line is the formula. P, Q, R and S are walks in steps.
:::

::: exercise exr:num-two-sours {level=2 kind=estimation}
Equal volumes of lemon juice and of vinegar are mixed for a salad. The mixture holds 0.125 mol/L of citric acid and 0.415 mol/L of ethanoic acid. By itself, thinned in the same way, the lemon part would have pH 1.95 and the vinegar part pH 2.57.

First guess: is the mixture more sour than the lemon part, and by much or by a little? Then write the balance of the charges for both acids together. Test pH 1.95; the mean charge of citric acid there is $z = 0.0897$. Which of the two acids gives the oxonium?
:::

::: exercise exr:num-own-exponent {level=2 kind=computation}
Find the number that is its own power: $x = \mathrm{e}^{-x}$. No formula with the usual keys of a calculator gives it.

1. Show that there is one such number and not two (@fig:num-prob-own-exponent).
2. Find it with the tangent, from $x = 0.5$. The slope of $\mathrm{e}^{-x}$ is $-\mathrm{e}^{-x}$.
3. Find it by putting the answer back in, as in @sec:apx-back-in. How many rounds do you need for three decimals? Compare.
:::

::: figure fig:num-prob-own-exponent {fig=f1-13-prob-fixed-point width=0.68}
For @exr:num-own-exponent. The two sides of the equation, and the path of a number that is put back in again and again, from 0.2.
:::

::: exercise exr:num-tank {level=2 kind=context views=true}
A reaction gives off heat in a closed tank, and no heat gets out. At the start the tank has 20 °C, and when everything has reacted it will have 60 °C. In between the temperature is $T = 20 + 40\,(1 - c)$, with $c$ for the share that is left. The rate is $k\,c$. At 20 °C the constant $k$ is 0.05 per minute, and it doubles with each 10 degrees.

Follow the tank for 10 minutes with forward steps of 2 minutes. Write five columns: time, $c$, $T$, $k$ and the loss in the step. In a tank that is kept at 20 °C, 0.607 would be left after 10 minutes. What is left here? Runs with steps of 1, 0.5 and 0.25 minutes give 0.219, 0.202 and 0.194. What is your best answer?

Then tell the story without numbers. What does somebody see who watches only the thermometer?
:::

## Longer ones

::: exercise exr:num-base-one-root {level=3 kind=derivation}
A solution holds 0.10 mol/L of ammonia and 0.10 mol/L of ammonium chloride. The ammonium ion is an acid with $\mathrm{p}K_\mathrm{a} = 9.25$ [@iupac2026].

1. Write the balance of the charges. All the nitrogen together is 0.20 mol/L, and the chloride is 0.10 mol/L.
2. Prove that it has exactly one positive root, in the way of @thm:num-one-root. Which side rises with $h$ now? Name two fences.
3. Find the root by halving, or read it from @fig:num-prob-base and then test it. In P2 you would have said "equal amounts, so the pH is the $\mathrm{p}K_\mathrm{a}$" (@sec:ratio-sets-ph). How good is that here?
:::

::: figure fig:num-prob-base {fig=f1-13-prob-base width=0.8}
For @exr:num-base-one-root. The plus and the minus charge in the solution, for each pH that it could have.
:::

::: exercise exr:num-how-many-steps {level=3 kind=estimation}
A turns into R with 0.001 per second, and R turns into P with 1000 per second. You want to follow A until 5 percent of it are left, and one percent of error in A is good enough for you.

How long do you have to follow it? How many forward steps does that take at least, and why does the one percent not help you? How many backward steps does it take, if only the error in A counts? Estimate the error with what you know about half the step. Then compare the *work* and not only the number of the steps.
:::

::: exercise exr:num-heun-fourth {level=3 kind=derivation}
Show for a decay why the error of the method of Heun falls to a quarter when the step is halved. Write $x = k\,\Delta t$, and use one more term of the series in @sec:apx-taylor than the factor of Heun has.

1. By how much does one step miss, for a small $x$?
2. There are $N$ steps to the time $t$, so $x = kt/N$. Add up the misses. What happens to each of them on the way to the end?
3. Test your formula with the pentoxide: $kt = 0.9$ and 5, 10 and 20 steps. The true errors are 0.002 27, 0.000 53 and 0.000 128.
4. In the right part of @fig:num-prob-heun the second rate is read at the *true* end of the step, which nobody knows beforehand. Does that take away too much or too little? The method of Heun reads it where its trial lands. Show that this takes away too little, and that you get your answer to part 1 again.
:::

::: figure fig:num-prob-heun {fig=f1-13-prob-heun width=1}
For @exr:num-heun-fourth. The rate during one step. The area below the curve is the true loss, and the coloured area is what is taken away in excess. On the right the second rate is the one at the true end.
:::

::: exercise exr:num-keeps-the-sum {level=3 kind=data}
A turns into B with 0.10 per minute, and B turns into C with 0.05 per minute. A program follows them in steps of 2 minutes. The sum of its three numbers is 1 after each step, half the step changes the numbers only a little, and nothing is ever negative. And yet its rule is wrong. @fig:num-prob-keeps-the-sum shows the numbers beside the formula.

| time, min | A | B | C |
| --- | --- | --- | --- |
| 0 | 1.000 | 0.000 | 0.000 |
| 2 | 0.800 | 0.100 | 0.100 |
| 4 | 0.640 | 0.180 | 0.180 |
| 6 | 0.512 | 0.244 | 0.244 |

1. Cover the formula with your hand. Find two things in the table that cannot be true for this chain.
2. Which wrong rule makes these numbers? Compute the first three steps with the right one.
3. Which of the four tests of @sec:num-four-tests find the fault, and which do not? Name a known case that finds it.
:::

::: figure fig:num-prob-keeps-the-sum {fig=f1-13-prob-keeps-the-sum width=1}
For @exr:num-keeps-the-sum. Points: the program. Curves: the formula.
:::
