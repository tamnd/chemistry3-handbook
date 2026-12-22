---
title: Five beliefs about computing
---

For some topics of this book somebody has counted how many learners hold a false belief. For computing with steps we know of no such count. The five boxes below are beliefs that we would expect, and some of them were our own while we wrote the programs for this chapter. Answer the question in each box before you read on.

::: misconception mis:num-no-formula (No formula, no answer)
The equation for the lemon juice has no solution with roots. Does that make its pH less exact than $\sqrt{2}$?

No. You can have the pH to ten digits, and the next ten cost about thirty more guesses. What does your calculator do when you press the key for $\sqrt{2}$ or for $\mathrm{e}^x$? It has no list of all the answers. It works out a number to as many digits as the display needs, and then it stops. A formula with a root sign in it only hands the last piece of work to somebody else. "There is no formula" is a sentence about our signs, and not about the glass (@sec:too-high-or-too-low).
:::

::: misconception mis:num-program-is-right (The program gave it, so it is right)
A program prints an oxonium concentration of $-1.327$ mmol/L, and it reports no error. Is it broken?

It has worked well. It was asked for a number that makes an expression zero, and this number does. Three things can be wrong while every sum is right: the equation, a constant, and the choice among several roots. The program sees none of them. Look for a value that cannot be, put the number back into the equation, change the step, and find a case with a known answer (@sec:num-four-tests).
:::

::: misconception mis:num-shorter-is-better (Shorter steps are always better)
Ten steps for the pentoxide leave an error of 0.017, and a hundred steps leave 0.0017. Will ten million steps be a million times better than ten?

Not if the numbers are rounded. In @fig:num-too-short each result is kept to six decimals, like the numbers in a table. Down to ten thousand steps the error falls as promised. Then it climbs again. With a million steps the share comes out as 0.556 and not as 0.407, and with two million it stays at 1.000 for ever. The loss in one step is then smaller than half of the last decimal. It is rounded to zero, and nothing ever happens. Your computer keeps about sixteen digits and not six, so the turn comes much later there. But it does come. It is the valley of @sec:apx-valley once more, with the bend on one side and the noise on the other.
:::

::: figure fig:num-too-short {fig=f1-13-too-short width=1}
The error of the method of Euler for the pentoxide after ten minutes. Both scales go in powers of ten. In the runs of the solid line the loss and the new share of each step were rounded to six decimals.
:::

::: misconception mis:num-tangent-finds-it (The tangent always gets there in the end)
You try $x^3 - 2x + 2 = 0$ with the start 0. The first tangent lands at 1. How many more jumps do you need?

No number of jumps is enough. From 1 the tangent leads back to 0, and from 0 it leads to 1. @fig:num-to-and-fro shows the two lines. A start at 0.1 does not help, because after some jumps it falls into the same loop. A start at $-2$ goes to $-1.8$, then to $-1.7699$ and to the root, $-1.7693$. The doubling of the digits is a promise for a start that is near the root, and not for any start (@sec:num-jump-to-nowhere). So count the jumps, and when there are more than about ten, stop and halve.
:::

::: figure fig:num-to-and-fro {fig=f1-13-to-and-fro width=1}
The curve $x^3 - 2x + 2$ with two of its tangents. Each of them lands where the other one starts.
:::

::: misconception mis:num-three-protons-three-steps (Three protons make three steps)
Citric acid gives three protons. How many steps does the pH have, while soda goes into the juice?

One, and it comes at the end. A step needs a gap: one proton must be nearly gone before the next begins to go. The three $\mathrm{p}K_\mathrm{a}$ values of citric acid are so near to one another that two protons are always leaving at the same time, and their steps run into one slope (@sec:num-the-curve). Phosphoric acid also has three protons, and its first two steps can be seen, because its values lie far apart (@sec:buf-many-protons). The number of the protons does not decide this. The distances between the constants do, and you can test it in your kitchen (@lab:num-lemon).
:::

In all five the computer is trusted too much or too little. What it gives you is an answer to the question that you typed. Was it the question that you had?
