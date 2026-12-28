---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. An error is always computed minus reference. At 298 K, $RT = 2.479$ kJ/mol. All of this is work on paper.

## First steps

::: exercise exr:err-eight-ketones {level=1 kind=computation}
Eight ketones of the list have the errors +1.2, +1.5, +1.5, +1.1, +0.4, +0.9, +0.5 and −0.3 kJ/mol.

- *(a)* Compute ME, MAE, RMSE and the worst case.
- *(b)* Check the order of @law:err-order with your numbers.
- *(c)* Take off the ME from each error. What are the four numbers now?
- *(d)* The table gives the measured values with an uncertainty of 2.5 kJ/mol. What does this do to your answer in (c)?
:::

::: exercise exr:err-fair-or-not {level=1 kind=context}
Which of these comparisons are fair (@law:err-same-thing)? Say what is wrong in the others and how one could repair it.

- *(a)* The computed energy $E$ of a reaction, with the nuclei at rest, beside a measured heat at 298 K.
- *(b)* The computed wavenumber of a perfect spring beside the band in the spectrum.
- *(c)* The computed energy of the lowest shape of butane beside a measured value for butane gas at 298 K.
- *(d)* The energy of a cheap method beside the energy of a better method, for the same structure and the same reaction.
- *(e)* The computed length of the lowest point beside a measured length that the table marks as $R_\mathrm e$.
:::

::: exercise exr:err-two-methods {level=1 kind=data}
@fig:err-problem-two has the errors of two invented methods, A and B, for the same ten reactions.

- *(a)* Compute ME and MAE of both.
- *(b)* Which one do you take for an eleventh reaction of the same kind, and what do you do with its result?
- *(c)* Which one do you take for the *difference* of two such reactions?
- *(d)* What must you know about the ten reactions before you do (b)?
:::

::: figure fig:err-problem-two {fig=q2-12-problem-two-methods width=1}
For @exr:err-two-methods. Ten errors of two methods, in kJ/mol. The numbers are invented.
:::

::: exercise exr:err-factor {level=1 kind=computation}
A Gibbs energy of a reaction is wrong by $d$. The constant is then wrong by the factor $e^{|d|/RT}$.

- *(a)* Compute the factor for 1, 2, 5 and 10 kJ/mol at 298 K.
- *(b)* You need a constant that is right within a factor of two. How good must the energy be?
- *(c)* At which temperature is 5 kJ/mol only a factor of two?
- *(d)* A computed constant is ten times too large. Is the computed Gibbs energy too high or too low?
:::

## Two ideas, or a graph

::: exercise exr:err-order {level=2 kind=derivation}
Prove @law:err-order for a list of $n$ errors.

- *(a)* Show $|\mathrm{ME}| \le \mathrm{MAE}$. Begin with two errors, one positive and one negative.
- *(b)* Let $a_i = |d_i|$ and let $\bar a$ be their mean. Expand $\frac1n\sum(a_i - \bar a)^2$, which cannot be negative, and get $\mathrm{MAE} \le \mathrm{RMSE}$.
- *(c)* Show that the RMSE cannot be larger than the worst case.
- *(d)* When is $\mathrm{MAE} = \mathrm{RMSE}$? Read the answer from your line in (b).
:::

::: exercise exr:err-gap-of-two {level=2 kind=computation}
A method has errors with a standard deviation of 6 kJ/mol for each of two shapes of a molecule.

- *(a)* How large is the standard deviation of the error of the *gap* between them for $r = 0$, 0.5, 0.9 and 0.99?
- *(b)* From which $r$ on is the gap better known than each energy?
- *(c)* Many papers give an error for energies of shapes that is ten times smaller than the error of the same method for energies to atoms. Give a reason with the word "bonds".
- *(d)* A better method has 2 kJ/mol for each shape and $r = 0$. A cheap one has 6 kJ/mol and $r = 0.97$. Which one gives the better gap?
:::

::: exercise exr:err-acetone {level=2 kind=derivation}
You want the heat of formation of acetone, $\ce{(CH3)2CO}$, in the gas. (Acetone is a liquid that catches fire easily, and here it is a formula.) @fig:err-problem-paper has a poor reaction for it, $\ce{3 C + 6 H + O -> (CH3)2CO}$.

- *(a)* Count the bonds of each type in acetone, in acetaldehyde $\ce{CH3CHO}$ and in formaldehyde $\ce{H2CO}$.
- *(b)* Build a reaction from these three molecules that has the same number of bonds of each type on both sides.
- *(c)* A data bank gives the heats of formation −170.7 ± 1.5 kJ/mol for acetaldehyde [@cccbdbethanal2022] and −108.7 ± 0.5 kJ/mol for formaldehyde [@cccbdbmethanal2022], both at 298.15 K. A computer gives you the heat of your reaction as $x$. Write the heat of formation of acetone as a formula with $x$.
- *(d)* How large is the uncertainty of your answer that comes from the two measured heats, without the error of $x$?
- *(e)* The measured value for acetone is −217.1 kJ/mol [@cccbdbacetone2022]. Which $x$ should the computer find?
:::

::: figure fig:err-problem-paper {fig=q2-12-problem-paper-reaction width=1}
For @exr:err-acetone. A poor reaction, in which all nine bonds are new, and three molecules for a better one.
:::

::: exercise exr:err-one-bad-line {level=2 kind=data}
Take the ten errors of @sec:err-four-numbers. Their sum is 17.7, the sum of the sizes is 30.3 and the sum of the squares is 140. Now the line of @fig:err-opening comes in as number eleven. Before the repair its error was +25.4 kJ/mol, and after it −2.6 kJ/mol.

- *(a)* Compute ME, MAE, RMSE and the worst case for the eleven, before and after the repair.
- *(b)* Which of the four numbers changes most, and which one least? Count in factors.
- *(c)* The *median* of the sizes is the one in the middle, when you sort them. The ten sizes are 0.4, 0.5, 1.2, 1.5, 2.6, 2.9, 3.4, 4.4, 6.7 and 6.7. What is the median of the eleven, before and after?
- *(d)* Which number would you look at to *find* a bad line? And which one to describe a method, if bad lines may still be in the list?
:::

::: exercise exr:err-ions {level=2 kind=estimation views=true}
A list has 60 neutral molecules and three ions. An invented method has an MAE of 3 kJ/mol for the neutral ones and 40 kJ/mol for the ions.

- *(a)* In a picture: draw the errors of all 63 as points in a row, as you expect them.
- *(b)* In numbers: compute the MAE of the whole list. Compute the RMSE as well, and take all errors of a group as equally large.
- *(c)* Which of the two numbers warns you more?
- *(d)* Somebody makes the list larger, with 600 neutral molecules and the same three ions. What happens to the MAE, and did the method become better?
- *(e)* Write one sentence for the paper that says the truth about this method.
:::

::: exercise exr:err-accuracy-words {level=2 kind=context}
**Read the paragraph.** It is invented.

"The functional reaches chemical accuracy. The mean error for 12 reactions is only 0.8 kcal/mol, and the correlation with the measured values is 0.99. One reaction was left out, because its measured value is doubtful. The method can therefore be used for the design of catalysts."

- *(a)* Find five places at which this chapter makes you ask a question.
- *(b)* Which question would you ask first, and why?
- *(c)* Write the paragraph again as you would like to read it. Invent the missing facts and mark them.
:::

## Three stars

::: exercise exr:err-how-many-cases {level=3 kind=estimation}
**Guess the number first.** How many reactions do you need until the mean absolute error of a method is known to a tenth of itself?

- *(a)* Errors that follow a bell with its middle at zero have an MAE of $0.798\,\sigma$. The sizes $|d|$ have the standard deviation $\sqrt{1 - 0.798^2}\,\sigma$. Compute it.
- *(b)* What is the standard uncertainty of the MAE for $n$ cases, as a part of the MAE?
- *(c)* How many cases do you need for a tenth?
- *(d)* Two methods have an MAE of 3.0 and 3.4 kJ/mol. How many cases do you need to tell them apart, if the difference should be twice its own uncertainty? Take the two lists as separate.
- *(e)* In truth both methods were tested on the *same* reactions. Why does that help, and which old friend of @sec:err-two-wrong is at work?
:::

::: exercise exr:err-own-test {level=3 kind=context views=true}
A method has eight numbers that were adjusted to ten reactions. Its MAE on these ten is 0.3 kJ/mol.

- *(a)* In a picture: draw ten points and a curve with eight free numbers through or near them. Where is the eleventh point?
- *(b)* In numbers: how many free numbers would hit all ten reactions exactly, whatever the method knows of chemistry?
- *(c)* The author takes out one reaction after the other, adjusts again and tests on the one that was left out. The MAE is now 4 kJ/mol. Which of the two numbers goes on the first page?
- *(d)* He tries 40 forms of the method, tests all of them with the way of (c), and prints the best one. Is his number still honest? What is missing?
:::

::: exercise exr:err-is-it-a-result {level=3 kind=context}
You compute that shape A lies 1.2 kJ/mol below shape B. The interval for the gap is ±2.0 kJ/mol, for 95 of 100 cases.

- *(a)* Is "A is the lower one" a result? Write a sentence that you can defend.
- *(b)* Between which limits does the share of A lie at 298 K, if there are only these two shapes and each counts once?
- *(c)* Take the half width as twice a standard deviation of a bell. How probable is it that A is the lower one? The part of a bell below 1.2 standard deviations is 0.885.
- *(d)* A colleague says, "The interval holds zero, so the two are equal." What do you answer?
- *(e)* What could you do to make a result out of it? Name two ways.
:::

::: exercise exr:err-three-witnesses {level=3 kind=data}
Three methods and a table give the energies of six reactions in kJ/mol. All numbers are invented.

| Reaction | Table | Method P | Method Q | Method R |
| ---: | ---: | ---: | ---: | ---: |
| 1 | −52 | −49 | −55 | −51 |
| 2 | −118 | −114 | −121 | −117 |
| 3 | −87 | −75 | −81 | −77 |
| 4 | +14 | +17 | +10 | +15 |
| 5 | −205 | −202 | −209 | −192 |
| 6 | −33 | −29 | −36 | −32 |

- *(a)* Make the 18 errors.
- *(b)* Which reaction has a doubtful reference? Which one shows a weak method? How do you tell the two cases apart?
- *(c)* What value would you expect for the doubtful reference? Give a range.
- *(d)* P and Q use the same grid, the same functions and nearly the same formula. How much is their agreement worth?
- *(e)* You open the old paper of the doubtful line and find 78 in place of 87. Which rule tells you what to do now with the other five lines?
:::

::: exercise exr:err-with-the-size {level=3 kind=derivation}
A method makes each bond too weak by the same amount $\varepsilon$. Look at the alkanes $\ce{C_nH_{2n+2}}$.

- *(a)* Show that the molecule has $3n + 1$ bonds. How large is the error of its energy to atoms?
- *(b)* Take $\varepsilon = 1.5$ kJ/mol. Compare methane with decane, $n = 10$. How does an MAE from small molecules mislead you?
- *(c)* Look at the reaction on paper $\ce{C_nH_{2n+2} + (n-2) CH4 -> (n-1) C2H6}$. Show that both sides have the same bonds. What is the error now?
- *(d)* The same method also leaves out a weak attraction between each two $\ce{CH2}$ groups that stand near each other. Does this error go away in the reaction of (c)? In which direction is the energy of a long chain wrong?
- *(e)* How would you find out, with a table of ten alkanes, which of the two errors a method has?
:::
