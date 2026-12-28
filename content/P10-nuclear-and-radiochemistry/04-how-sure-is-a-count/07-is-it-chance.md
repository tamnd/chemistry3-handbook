---
title: Is it chance?
---

**Not yet tested by a person.** You need a pencil, squared paper and a pocket calculator. Plan for about 40 minutes, and take a friend along if you can.

## Ten blocks {#sec:sur-ten-blocks}

::: lab lab:sur-is-it-chance (Is it chance?) {kind=data data=count-model}

Our program counted 200 minutes, in ten blocks of 20. These are model numbers and no measurement. In nine blocks the mean behind the numbers was the same. In one block we changed it. *Which one, and how sure can you be?*

| Block | 20 minutes, one after the other |
| :-- | :-- |
| A | 14, 6, 8, 6, 9, 6, 13, 8, 5, 9, 14, 7, 8, 11, 4, 6, 8, 3, 5, 9 |
| B | 7, 11, 11, 9, 8, 11, 8, 7, 11, 10, 8, 6, 7, 8, 10, 6, 7, 9, 10, 5 |
| C | 10, 10, 10, 5, 8, 8, 5, 7, 7, 12, 7, 9, 7, 9, 10, 8, 11, 5, 4, 11 |
| D | 11, 8, 16, 6, 15, 7, 6, 7, 11, 11, 5, 1, 16, 11, 12, 5, 13, 6, 12, 7 |
| E | 10, 13, 5, 7, 11, 8, 8, 3, 7, 9, 10, 14, 9, 9, 5, 13, 6, 5, 12, 10 |
| F | 5, 13, 8, 4, 16, 12, 12, 7, 10, 4, 7, 6, 15, 9, 9, 8, 5, 8, 9, 13 |
| G | 14, 12, 11, 11, 8, 8, 12, 10, 14, 15, 11, 12, 14, 10, 9, 16, 8, 9, 19, 15 |
| H | 7, 14, 9, 11, 7, 5, 4, 3, 7, 7, 8, 4, 11, 7, 14, 7, 9, 10, 5, 7 |
| I | 10, 9, 7, 11, 6, 12, 6, 8, 6, 17, 8, 11, 8, 3, 7, 5, 11, 19, 13, 9 |
| J | 15, 14, 9, 10, 10, 9, 9, 12, 8, 12, 7, 7, 11, 9, 9, 8, 10, 10, 7, 14 |

1. *Guess first.* Look at the table for one minute without any sum. Write down the block that you suspect, and your reason.
2. *Draw one block.* Choose a block. Make a bar chart: how often did 1, 2, 3 and so on appear? Can you see a hill with only 20 numbers?
3. *Draw them all.* Put all 200 numbers into one bar chart. Share the work with your friend: one reads, one makes strokes. Where is the top?
4. *Test the root.* Compute the mean of your block and the mean of the squared distances from it. Are the two about equal?
5. *Add up.* Compute the sum of each block. A sum is also a count. What is its doubt? Which sum lies too far from the others?
6. *Judge.* By how many doubts does it lie outside? You looked at ten blocks and not at one. Does that change how sure you are?

:::

Do not read on before you have written down an answer to step 5.

## Compare {#sec:sur-blocks-compare}

**The guess.** Many people point at block D, because it holds a 1 and two 16, or at block I with its 17 and 19. Single wild numbers catch the eye. They tell little.

**The chart.** Twenty numbers give a broken comb and no hill. Two hundred give a hill with its top at 7 to 9 and a longer tail to the right. All 200 numbers have the mean 9.05.

**The root.** For a single block the two numbers can differ much. Here are two examples. Block B has the mean 8.45 and the mean square 3.35, and block D has 9.30 and 15.9. Both are honest chance. Twenty numbers fix a mean well and a spread badly. For all 200 numbers the mean square is 10.45, near the mean, but a little larger. A part of this comes from the changed block.

**The sums.**

| Block | A | B | C | D | E | F | G | H | I | J |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Sum | 159 | 169 | 163 | 186 | 174 | 180 | 238 | 156 | 186 | 200 |

A sum near 180 has a doubt of $\sqrt{180} = 13$. Most blocks lie within one or two such steps. Block G has 238, more than four steps above. That is the one. We gave it a mean of 12 in place of 9.

**The judgement.** A step of more than four is rare by chance, less than one case in ten thousand. Ten blocks make it ten times as likely that one of them does it, still less than one in a thousand. So G stands. Block J with 200 lies one and a half steps up. If you suspected it, you would be wrong, and you could not have known this from the block itself.

*Look back at your guess.* In block G no number is wild except the 19. What gives it away is that it has hardly any small ones. A changed mean does not shout. It shows only when you add up.

## Change one thing {#sec:sur-blocks-change}

Cut block G into two halves of ten minutes, and do the same with two other blocks. A half of 90 has a doubt of 9.5. Would you still have found the change with ten minutes for each block? And how small a change could you find with 20 minutes: a mean of 11, of 10, of 9.5?
