---
title: Summary
---

A cell with 30 copies is asked one question, and it answers with a different number each time. @fig:rnd-summary has the way from the dice to an answer that another person can check.

::: figure fig:rnd-summary {fig=f5-10-summary-random width=1}
From the seed to the answer. Each box has the question that a stranger may ask about it.
:::

1. *The dice are a rule.* Multiply, add, keep the rest. With the same seed the same story comes again, so write the seed down (@def:rnd-seed). A bad rule can look fine number by number and fail in pairs (@sec:rnd-bad-rules).
2. *A law of decay gives each copy a chance and no date.* In a step of $\Delta t$ the chance is $1 - \mathrm{e}^{-k\Delta t}$. Of 30 copies exactly 15 are left in one cell of seven, and the last one goes when the smooth curve has long been below one (@ex:rnd-last-one).
3. *An answer from trials has a scatter.* Four times the trials halve it (@law:rnd-root-n). Without the scatter the answer is only a number.
4. *A walk can find a law.* Keep what goes down, keep sometimes what goes up, and count where you are, also when nothing moved (@law:rnd-metropolis). The shares of Boltzmann come out by themselves.

You can take these four to any question with too many cases to write down: a queue, a crowd, the shape of a long molecule. Give each part its chance, let the dice fall many times, and say how far the answers lie apart.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $x_\mathrm{next} = (a\,x + c) \bmod m$ | a row of numbers that looks like chance | for a bad choice of $a$, $c$ and $m$; for secrets always |
| $p = 1 - \mathrm{e}^{-k\Delta t}$ | the chance that one copy goes in one step | never for a first-order decay; the short form $k\,\Delta t$ fails when it is not small |
| $1/(Nk)$ | the mean wait for the next event among $N$ copies | when the copies act on one another |
| $u = s/\sqrt n$ | the scatter of a mean of $n$ trials | when the trials know of one another, as in a walk |
| $\mathrm{e}^{-\Delta E/k_\mathrm{B}T}$ | the chance to keep a move up | as a statement about time: a move is no second |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $a$, $c$, $m$ | factor, number to add, size of the wheel | @sec:rnd-wheel |
| $k$ | rate constant of one copy, 1/min | @sec:rnd-chance-in-a-step |
| $p$, $\Delta t$ | chance to go in one step; length of the step, min | @sec:rnd-chance-in-a-step |
| $N$ | how many copies are left | @sec:rnd-clocks |
| $u$ in $1-u$ | a number from the dice, from 0 up to 1 | @sec:rnd-clocks |
| $u$, $s$, $n$ | scatter of an answer, spread of one trial, number of trials | @sec:rnd-root |
| $q$ | a share | @sec:rnd-root |
| $\Delta E$, $k_\mathrm{B}T$ | gap between two levels; energy that the temperature brings | @sec:rnd-metropolis |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. What is random in a pseudorandom number? (@sec:rnd-wheel)
2. Why does a program print its seed? (@sec:rnd-seed)
3. Of 30 copies 12 are left after one half-life. Is something wrong? (@sec:rnd-many-cells)
4. Which copy goes next, and when? (@sec:rnd-clocks)
5. Your answer scatters by 4 percent. What does it cost to get 1 percent? (@sec:rnd-root)
6. A move is refused. What do you count? (@sec:rnd-metropolis)
