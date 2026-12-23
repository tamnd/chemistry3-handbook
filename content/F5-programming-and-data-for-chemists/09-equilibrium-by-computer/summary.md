---
title: Summary
---

You know what was put in, and you want to know what is in there. Between the two stand a table, two laws and a walk in powers of ten. @fig:eqc-summary has all of it.

::: figure fig:eqc-summary {fig=f5-09-summary-bottle width=1}
The whole chapter in one line: name the species, count what was put in, walk in logarithms, read the answer, and doubt it.
:::

1. *Words from letters.* Each species is written with a few stones, and water is not counted. The ion $\ce{OH-}$ is $\ce{H+}$ minus one times. The charge checks each row (@def:eqc-component).
2. *One line for each word.* The logarithm of an amount is a constant plus the logarithms of its stones (@law:eqc-mass-action).
3. *What was put in is still there.* Each stone has a total, and the total of $\ce{H+}$ may be below zero (@law:eqc-totals). The reactions do not wait for each other. They are all at rest together.
4. *Walk in powers of ten.* A step in plain amounts can end below zero. A step in logarithms cannot. And no step is longer than one power of ten (@alg:eqc-walk).
5. *An answer is as good as its list.* The program finds amounts and no names. Double a constant to see if it matters, look into a second table, and compare with a bottle that somebody measured (@sec:eqc-shake, @sec:eqc-missing).

The same table and the same walk work for blood, for the sea, for a lake with metals in it and for a glass of lemonade. Only the rows are others.

## Formulas

| Formula | What it is good for | When it fails |
| ------------------------ | ------------------------ | ------------------------ |
| $\lg c_i = \lg K_i + \sum_j a_{ij} x_j$ | the amount of any species from the stones | when there is much salt: then correct the constants |
| $\sum_i a_{ij} c_i = T_j$ | the balance of each stone | when a gas leaves or a solid forms |
| $\sum_i z_i c_i = \sum_j z_j T_j$ | a check of the recipe | it does not see a wrong constant or a missing pair |
| $2.303 \sum_i a_{ij} a_{ik} c_i$ | the slope of balance $j$ for the logarithm $x_k$ | far from the answer: then make the step shorter |

## Symbols

| Symbol | Meaning and unit | Where |
| ------------ | -------------------------------------- | ------------ |
| $a_{ij}$ | how often the stone $j$ is in the species $i$, a whole number | @sec:eqc-words |
| $c_i$ | amount of the species $i$, mol/L | @sec:eqc-constants |
| $K_i$ | constant for the way from the stones to the species | @sec:eqc-constants |
| $x_j$ | logarithm of the amount of the stone $j$ | @sec:eqc-constants |
| $T_j$ | total of the stone $j$, mol/L, for $\ce{H+}$ also below zero | @sec:eqc-total-h |
| $d_j$ | step of the logarithm $x_j$ | @sec:eqc-steps-in-logs |
| $z_i$ | charge of the species $i$ | @sec:eqc-charge |
| $I$ | ionic strength, mol/L | @sec:eqc-salt |

## Six questions for tomorrow

Close the book, and answer them a day from now. The section to go back to is in brackets.

1. How do you write $\ce{OH-}$ with the stone $\ce{H+}$? (@sec:eqc-minus-one)
2. What is the total of $\ce{H+}$, and what is it not? (@sec:eqc-total-h)
3. Why are there only five unknowns and not 15? (@sec:eqc-count)
4. How can a right calculation end at an amount below zero? (@sec:eqc-below-zero)
5. Why did the pH stay when all constants were doubled? (@sec:eqc-predict-answer)
6. Which fault does no test of the program see? (@sec:eqc-missing)
