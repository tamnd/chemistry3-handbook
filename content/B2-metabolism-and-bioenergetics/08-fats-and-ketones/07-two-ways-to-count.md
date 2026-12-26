---
title: Two Ways to Count
---

**Not yet tested by a person.** The heats are measured, and an AI agent took them from the pages of the NIST Chemistry WebBook. No person has compared the rows with the pages, and no reader has done this lab for us yet.

## The question {#sec:ket-data-lab}

Chemists burned seven fatty acids in a closed steel vessel and measured the heat. A cell takes the same acids apart and makes ATP. *How much of the heat of each $\ce{CH2}$ does the cell catch?*

::: lab lab:ket-two-ways-to-count (Seven fires and one line) {kind=data data=fatty-acids-burned}

You need a pencil, graph paper and a calculator. The work takes about 40 minutes.

| Carbon atoms | Heat of burning in kJ/mol | Uncertainty |
| ---: | ---: | ---: |
| 8 | 4799.9 | 0.8 |
| 10 | hidden | 0.9 |
| 12 | 7377.0 | 0.9 |
| 14 | hidden | 1.4 |
| 16 | 9977.2 | 1.6 |
| 18 | hidden | 1.9 |
| 20 | 12574.2 | 1.5 |

All acids are taken as liquids, and all numbers come from one group [@nistfattyacids2026].

1. **Guess.** Will the four points lie on a straight line? Should the line go through zero?
2. **The slope.** Take the first and the last number. How many kJ/mol comes with each $\ce{CH2}$?
3. **Predict.** Use your line to say what the acids with 10, 14 and 18 carbon atoms give. Write the three numbers down before you read on.
4. **ATP.** With @eq:ket-atp-of-a-chain each $\ce{CH2}$ gives 7 ATP. Take 30.5 kJ/mol for one ATP. Which share of the heat is this?
5. **Look back.** What was your first idea? Does the share depend on the length of the chain?

:::

## What came out for us

*The slope.* From the two ends it is $(12574.2 - 4799.9)/12 = 647.9$ kJ/mol. A straight line through all four points has the slope 648.1.

::: figure fig:ket-two-counts {fig=b2-08-two-ways-to-count width=1}
Left, the measured heats of seven fatty acids against their length, with the line through four of them. Right, how far the three hidden ones lie from this line. Measured values: N. Adriaanse, H. Dekker and J. Coops 1965, from the NIST Chemistry WebBook [@nistfattyacids2026]. We took off the minus sign and added the line.
:::

*The hidden ones.*

| Carbon atoms | Our line | Measured | Miss |
| ---: | ---: | ---: | ---: |
| 10 | 6089.8 | 6079.3 | −10.5 |
| 14 | 8682.1 | 8676.7 | −5.4 |
| 18 | 11274.4 | 11280.1 | +5.7 |

The misses are below 0.2 percent. But they are several times as large as the uncertainties on the page. Is it the line or are it the numbers? The three misses go from minus to plus as the chain grows. Perhaps the true curve is a little bent. Perhaps the acids were not equally pure. Seven numbers cannot tell us.

*The share.* 7 ATP are $7 \times 30.5 = 213.5$ kJ, and $213.5/648.1 = 0.33$. *The cell catches about one third of the heat of each $\ce{CH2}$.* For the whole palmitic acid it is $106 \times 30.5/9977 = 0.32$. For glucose with 30 to 32 ATP it is 0.33 to 0.35. The two fuels are caught nearly equally well.

**What the data say.** Each $\ce{CH2}$ adds the same heat, within a small part of a percent. This is what one expects when each of them has the same bonds and the same neighbours.

**What the data do not say.** They say nothing about ATP. The 7 comes from the books of @sec:ket-seven-cuts. And the 30.5 kJ/mol belong to the standard state. In a real cell ATP is worth more, in a red blood cell about 55 kJ/mol. With this number the share is 0.59. A share without its conditions is only half a number. (Besides, we divide a Gibbs energy by a heat. For fuels like these the two are close.)

**The trap of the mixed table.** For hexadecanoic acid the same page has a second number for the liquid, from another group: 10028.6 kJ/mol. It is 51 kJ/mol larger, about thirty times the uncertainty that each group gives. If you had taken this one for 16 and ours for 14, the two $\ce{CH2}$ between them would seem to give 676 each. *A small difference between two large numbers is safe only if both come from the same hands.*

**Change one thing.** Take the slope from 8 and 12 only, and then from 16 and 20 only. How much do they differ? What does this tell you about the last digit of 648.1?
