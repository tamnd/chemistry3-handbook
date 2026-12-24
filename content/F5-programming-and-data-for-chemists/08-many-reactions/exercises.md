---
title: Exercises
---

You can do all 16 problems with a pencil and a pocket calculator, and no problem needs a computer. Where a problem gives an output, it comes from the programs of this chapter. The lists and their constants are invented for these problems, except where a problem names the air.

## First steps

::: exercise exr:mny-four-steps {level=1 kind=computation}
@fig:mny-problem-four has four steps and an empty table. The constants are 2, 0.5, 0.3 and 5, from top to bottom. The run begins with 1 of A, 1 of B, and nothing else.

::: figure fig:mny-problem-four {fig=f5-08-problem-four-steps width=1}
Four lines and their table, for you to fill in.
:::

(a) Fill in the table.

(b) How large is each rate at the start? How large are the five slopes?

(c) After 1 s there are 0.4405 of A, 0.3828 of B, 0.4522 of C, 0.0495 of D and 0.0577 of E. Compute the four rates and the five slopes.

(d) How many A and how many B are hidden in one C, one D and one E? Use this to write two sums that must stay. Test both with the numbers of (c).
:::

::: exercise exr:mny-longest {level=1 kind=computation}
Three decays have the constants 5, 0.2 and 3000 per second.

(a) What is the longest safe step of Euler for each of them?

(b) All three run in one glass, and you want to follow them for 10 minutes. How many steps do you need at least?

(c) The fastest one is over after 10 ms. How much of it is left then? Why does it still rule the step after nine minutes?
:::

::: exercise exr:mny-ringing {level=1 kind=computation}
Look at the left picture of @fig:mny-jump-over. In a run with a step of 0.020 s a push of 8 becomes −4.8, then 2.88, then −1.728.

(a) By which number is the push multiplied in each step?

(b) What is the speed $\lambda$? What is the longest safe step?

(c) What would a step of 0.030 s make of the push of 8? Write down the first two values.

(d) What does one step of 0.020 s *from the end* leave of the push?
:::

::: exercise exr:mny-which-sum {level=1 kind=context views=true}
A large molecule E helps a small one, S, to become P. It takes S up, holds it, and lets it go again, changed or unchanged:

```text
E + S -> ES
ES -> E + S
ES -> E + P
```

(a) What do you see in the test tube, if S is colourless and P is yellow? Draw the tube at the start and at the end.

(b) A small box has 3 E and 8 S at the start. A little later there are 2 ES and 4 S. How many E and how many P are in the box? Draw it.

(c) Write the table of the three steps. Find two sums that must stay. Test both with your box.

(d) A program prints E = 1, S = 4, ES = 2 and P = 3 for the same box. Which of the two sums tells you that something is wrong?
:::

## One more idea

::: exercise exr:mny-one-end-step {level=2 kind=derivation}
A becomes B with the constant $k$. There are $a$ of A and $b$ of B, and we take one step of the length $h$ from the end.

(a) Find both amounts after the step. Show that their sum has stayed.

(b) Take $k$ = 0.5 per minute, $h$ = 4 min, $a = 1$ and $b = 0$. What do you get? The right value for A is 0.135.

(c) Take two steps of 2 min instead. Then go as far again, as in @fig:mny-halves. Which of your three numbers is the best one?
:::

::: exercise exr:mny-how-long {level=2 kind=estimation}
A computer takes a million steps of a small network in one second.

(a) You follow one day with steps of $10^{-4}$ s. How long does it work?

(b) In the list of the air the longest safe step of Euler is about $3 \times 10^{-9}$ s. How long does it work now?

(c) Our program with a step from the end tried 11,656 steps. Each of them is far more expensive: it has three parts, about four guesses for each part, and for each guess a table of 23 by 23. Say that one such step costs as much as 10,000 plain ones. Who wins, and by how much?
:::

::: exercise exr:mny-two-alike {level=2 kind=derivation}
In the step `2 A -> B` let the slope of A be $-ka^2$. One step from the end begins with $a = 1$ and lands at $x$.

(a) Write down the equation for $x$. Solve it for $kh = 2$ with the formula for quadratic equations. There are two answers. Which one do you take, and why?

(b) Find the same answer with guesses, as in @fig:mny-guess. Begin with $x = 1$ and make three better guesses.

(c) The right value is $1/(1 + kh)$. Compare for $kh = 2$ and for $kh = 200$. What would one step of Euler give in the second case?
:::

::: exercise exr:mny-lost-atom {level=2 kind=data}
A friend writes the list of the slow decay of $\ce{N2O5}$ (@mech:fas-n2o5) into a file. He starts with 1 mol of it in one litre. No message appears, and all curves are smooth. You add up the nitrogen atoms at each moment, and you get @fig:mny-problem-lost.

```text
N2O5 -> NO2 + NO3 ; 0.044
NO2 + NO3 -> N2O5 ; 7.5e8
NO2 + NO3 -> NO + NO2 + O2 ; 2.9e5
NO + NO3 -> NO2 ; 1.6e10
```

::: figure fig:mny-problem-lost {fig=f5-08-problem-lost-atom width=1}
What the program gave, and the sum of the nitrogen atoms in all substances.
:::

(a) How much nitrogen is there at the start, and how much at the end? What should it be?

(b) Count the atoms of each step. Which line is wrong? How do you repair it?

(c) Explain the end value. How many $\ce{NO2}$ come from two $\ce{N2O5}$ in the wrong list, and how many in the right one?

(d) Why does the sum fall slowly, and not at once?
:::

::: exercise exr:mny-two-tolerances {level=2 kind=context}
Use the table of @sec:mny-not-promised.

(a) You need a figure of A from 0 to 40 s, 5 cm high. With a tolerance of $10^{-2}$ the error of A at 40 s is 0.0006. How far is this on the paper? Is it good enough?

(b) You want to find a constant from the tail of the curve, and for this A at 400,000 s must be right to 0.1 %. Which tolerance do you take?

(c) By which factor does the number of steps grow when the tolerance gets ten times smaller? Give a reason for this factor with step 4 of @alg:mny-step-control.

(d) How many steps do you expect for $10^{-6}$?
:::

::: exercise exr:mny-steady {level=2 kind=derivation views=true}
B of @sec:mny-three-lines is made slowly and eaten fast. After the first moment its slope is tiny compared with what flows in and out (@law:nev-steady-state-fair). So put the slope of B to zero.

(a) Show that $3 \times 10^7\, b^2 + 10^4\, b\, c = 0.04\, a$.

(b) At 40 s $a = 0.7158$ and $c = 0.2842$. Find $b$, and compare it with 9.186 × 10⁻⁶, which the good program gives.

(c) How large is $b$ just after the first moment, when $a = 1$ and $c = 0$?

(d) Draw the glass at 40 s, and beside it a box of 100,000 particles in words: how many are A, how many are B, how many are C? Could you draw this box?

(e) The friend from the first page wanted to leave B out. What do you tell her now? Which steps of a run may she spare with this equation, and which moment does she lose?
:::

## An evening's work

::: exercise exr:mny-three-tanks {level=3 kind=computation}
Three steps stand in a row: `A -> B ; 0.5`, `B -> C ; 2` and `C -> D ; 0.1`. The constants are per minute. At the start there is 1 of A.

(a) Write the equations for one step from the end, with $h$ = 1 min. In which order can you solve them, without any guess?

(b) Take two such steps. Test the sum.

(c) Take four steps of Euler with $h$ = 1 min. What do you notice? What does @eq:mny-longest say?

(d) The right values at 2 min are 0.368, 0.117, 0.471 and 0.045. With four steps of 0.5 min from the end you would get 0.410, 0.116, 0.422 and 0.053. Compare with (b). What did half the step do to the error of A?
:::

::: exercise exr:mny-swing {level=3 kind=context}
Here is an invented list that swings. X makes more of itself, Y eats X and grows from it, and Y fades. (A substance that makes more of itself has a chapter of its own: @sec:osc-one-makes-two.)

```text
X -> 2 X ; 1
X + Y -> 2 Y ; 1
Y -> Z ; 1
```

(a) Write the slopes of X and Y. At which amounts do both stand still?

(b) Start with X = 1 and Y = 0.5. Take three steps of Euler with $h$ = 0.5.

(c) A program went on. After 4 time units Euler has X = −0.02. From the end, with the same step, X and Y stay between 0.5 and 1.5 and come closer and closer to 1 and 1. The true curve does neither. It runs round and round on the same track for ever. What does each method do to a swing?

(d) For the true curve the number $V = X - \ln X + Y - \ln Y$ never changes. Compute it for the start. After 3.5 time units Euler has X = 0.293 and Y = 3.133. After 4 time units the other method has X = 0.841 and Y = 1.156. What is $V$ for these two?

(e) Somebody shows you a run in which a swing dies out. How do you find out whether the reaction does this, or the program?
:::

::: exercise exr:mny-one-and-two {level=3 kind=derivation}
Why may the program "go as far again"? Take a decay with $z = kh$, and one step from the end.

(a) For small $z$ we have $\frac{1}{1 + z} = 1 - z + z^2 - \dots$ and $\mathrm{e}^{-z} = 1 - z + \frac{z^2}{2} - \dots$ How large is the error of one step?

(b) Do the same for two half steps, with the square of $\frac{1}{1 + z/2}$.

(c) So why is twice the second minus the first a better answer? Which power of $z$ can its error have at most?

(d) Test it with $z = 0.1$. Compute all three errors.

(e) The program accepts the better answer, but it measures the error of the worse one. Is this honest?
:::

::: exercise exr:mny-which-constant {level=3 kind=data}
You have money to measure *one* rate constant of the clean air again. You want to know HO at noon better. The first column of numbers says how HO changes with 10 percent more of the constant, from our program. The second is the factor by which the constant may be wrong, up or down, as the two evaluations give it.

| Step | HO at noon, with 10 % more | The constant may be wrong by a factor of |
| :-- | --: | --: |
| 6: `O* + N2` | −3.6 % | 1.26 |
| 8: `O* + H2O` | +5.3 % | 1.26 |
| 11: `HO + CO` | −3.5 % | 1.12 |
| 12: `HO + CH4` | −3.7 % | 1.20 |
| 19: `HO2 + NO` | +1.2 % | 1.26 |
| 23: `HO2 + CH3O2` | −0.4 % | 2.0 |
| 24: `HO + NO2` | −2.0 % | 2.0 |

(a) Which step moves HO most in the first column? Which constant is known worst?

(b) Take each constant at its upper end, and estimate how much HO changes. Take it as a straight line first: twice the percent, twice the effect.

(c) Which constant would you measure again?

(d) For a factor of 2 the straight line is too simple. With $\text{HO} \sim k^{s}$ find $s$ for step 24 from the first column, and estimate again.

(e) Step 1, the light on ozone, moves HO by 5.7 %, and it is not in the table. Why not? What would you do about it?
:::

::: exercise exr:mny-seven-digits {level=3 kind=computation}
A small chip keeps numbers with 7 digits, and a computer keeps 16. Both follow A → B with 0.04 per second for 40 s, with steps of Euler from A = 1. Between 0.5 and 1 the numbers with 7 digits stand $6 \times 10^{-8}$ apart, and those with 16 digits stand $1.1 \times 10^{-16}$ apart.

(a) By how much does the first step change A, when there are a million steps? How many places of the 7-digit scale is this?

(b) And with a hundred million steps? What does the chip do with the result?

(c) At which number of steps would the computer with 16 digits have the same trouble? How long would it take, at a million steps in a second?

(d) The error of Euler here is about $0.26/n$ for $n$ steps. The rounding gave an error of $5.6 \times 10^{-5}$ at a million steps, and it grows with $n$. Where is the best number of steps for the chip, roughly?
:::

::: exercise exr:mny-file-for-a-friend {level=3 kind=context}
A friend sends you this file. "It runs," he writes, "and the curves look smooth."

```text
O3 -> O2 + O ; 3e-4
O + O2 -> O3 ; 1.5e-14
NO + O3 -> NO2 ; 1.8e-14
```

(a) One step is not balanced. Which one? What is missing?

(b) The program needs only what is there. Which four things do *you* need before you can trust a single number?

(c) In the list of @sec:mny-air-list the second step has another partner on both sides. What does this change in the unit of its constant? What would you ask your friend about his number?

(d) Write a better file: comments at the top, and one comment for each line.

(e) Write two tests that a third person can do with your file without asking you.
:::
