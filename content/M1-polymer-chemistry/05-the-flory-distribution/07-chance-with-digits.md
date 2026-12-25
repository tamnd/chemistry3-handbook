---
title: Chance with digits
---

**A lab on paper.** You need a pencil, a calculator and three quarters of an hour. Two people are faster than one: one cuts, and the other one writes.

## The question {#sec:flr-lab-question}

Can you make a sample of polymer chains with a page of digits? And how far is your sample from the law?

::: lab lab:flr-chance-with-digits (Chance with digits) {kind=activity kit=kitchen materials="paper 2 pieces"}

@fig:flr-lab-digits-sheet has 1000 digits in 20 rows. Each digit is one unit. The rows belong together: the end of a row goes on in the next one.

1. *Guess first.* The chance of a link is 0.9. How long will the mean chain be? How long will the longest one be? What will be the most frequent length? Write the three numbers down.
2. Draw a line after each 9, through all twenty rows.
3. Count the units of each chain, with the 9 at its end. Write the lengths in a list. Leave out the digits after the last 9.
4. How many chains do you have? How many units do they have together? Compute the number average.
5. Square each length, and add the squares. Divide by the number of units. This is the mass average.
6. Compute the dispersity.
7. Make a tally for the lengths in steps of five: 1 to 5, 6 to 10, 11 to 15 and so on. Write down the number of chains and the number of units in each step.
8. Draw two bar charts with these numbers, one above the other: chains above, units below.

:::

::: figure fig:flr-lab-digits-sheet {fig=m1-05-lab-digits-sheet width=1}
One thousand random digits, 50 in each row. A program drew them with a fixed start.
:::

A test for step 3: the first four chains have 8, 17, 7 and 2 units.

## The analysis {#sec:flr-lab-analysis}

9. Compute what @eq:flr-number promises for each step of five. Multiply by your number of chains. Where is the difference largest?
10. Take your first ten chains, and compute their mean. Take the next ten. How far are these means from each other?
11. How many of your chains are longer than the mean of 10 units? Which share of the units do they own?
12. Does the long chain at the end change your number average much? Does it change the mass average?
13. Write three sentences: what the sheet shows, what you assumed, and what would be different in a flask.

## What we found {#sec:flr-lab-found}

Do your own work first. This is ours, counted by a program.

*The averages.* There are 96 chains, and they have 988 units. The last 12 digits belong to a chain that has no end yet. The number average is 10.29 units, and the mass average is 19.01. So Đ is 1.85. The law promises 10, 19 and 1.90.

*The tally.*

| Units | Chains | The law | Units together | The law |
| ------------ | ---- | ---- | ------ | ---- |
| 1 to 5 | 38 | 39.3 | 110 | 110 |
| 6 to 10 | 25 | 23.2 | 200 | 181 |
| 11 to 15 | 11 | 13.7 | 142 | 175 |
| 16 to 20 | 10 | 8.1 | 175 | 144 |
| 21 to 25 | 6 | 4.8 | 140 | 109 |
| 26 to 30 | 2 | 2.8 | 54 | 78 |
| 31 and more | 4 | 4.1 | 167 | 163 |

*The means of ten.* The first ten chains have a mean of 6.8, and the next ones 10.8, 9.3, 10.1 and 19.0. A sample of ten chains tells you little.

*Longer than the mean.* 33 of the 96 chains have more than 10 units. That is 34 percent, and they own 69 percent of the units. The law says 35 and 70 percent.

*The longest chain.* It has 47 units. Without it the number average falls to 9.91, by 4 percent. The mass average falls to 17.6, by 7 percent. The mass average listens to the long ones.

*A flask.* A gram of plastic has $10^{19}$ chains and not 96. Its averages have no scatter that anybody could see. But in the flask the assumption of one chance for all must be tested. In the row of digits it is true, because we made it so.
