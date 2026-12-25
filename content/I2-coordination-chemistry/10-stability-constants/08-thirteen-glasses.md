---
title: Thirteen Glasses of 1931
---

Here you find four constants yourself. You get what Jannik Bjerrum put into thirteen glasses and what he measured in them. The glasses are numbers on paper. Nobody mixes them again, and you need nothing but a pencil.

## The question {#sec:stb-glasses-question}

*Copper(II) takes up ammonia. Does it take four at one stroke, or one after the other, and how firmly does it hold each of them?*

Write a prediction before you turn to the numbers. Will the mean number of ammonia climb like a stair, with a flat piece at 1, 2 and 3, or like a ramp? ______ Which constant will be the largest? ______

::: lab lab:stb-thirteen-glasses (Thirteen glasses of 1931) {kind=data data=copper-ammonia-1931}

The lab takes about 50 minutes. You need paper, a pencil and a ruler. A calculator helps. **Not yet tested by a person.**

All glasses are at 18 °C, and all have 2 mol/L of an ammonium salt in them. The numbers are in mol/L. The last column is the logarithm of the third [@bjerrum1931].

| Glass | copper, all | ammonia, all | ammonia, free | $\log[\ce{NH3}]$ |
| --- | --- | --- | --- | --- |
| 1 | 0.02136 | 0.01147 | 0.0000362 | −4.44 |
| 2 | 0.01068 | 0.00861 | 0.0000655 | −4.18 |
| 3 | 0.02135 | 0.01725 | 0.0000660 | −4.18 |
| 4 | 0.01069 | 0.01145 | 0.0001049 | −3.98 |
| 5 | 0.01069 | 0.01713 | 0.000238 | −3.62 |
| 6 | 0.01069 | 0.02289 | 0.000533 | −3.27 |
| 7 | 0.02136 | 0.04598 | 0.000559 | −3.25 |
| 8 | 0.02136 | 0.05754 | 0.001208 | −2.92 |
| 9 | 0.02136 | 0.06790 | 0.002635 | −2.58 |
| 10 | 0.02136 | 0.06911 | 0.002848 | −2.55 |
| 11 | 0.02136 | 0.08030 | 0.00641 | −2.19 |
| 12 | 0.02145 | 0.08245 | 0.00714 | −2.15 |
| 13 | 0.05365 | 0.2735 | 0.06275 | −1.20 |

**Step 1.** For each glass compute how many ammonia one copper ion holds in the mean: $\bar n = (\text{all} - \text{free})/\text{copper}$. Two or three digits are enough.

**Step 2.** Put the thirteen points on the sheet, or on squared paper: $\log[\ce{NH3}]$ to the right, $\bar n$ upwards.

::: figure fig:stb-sheet {fig=i2-10-sheet-thirteen-glasses width=1}
The sheet for Step 2. The dashed lines are the heights that you need in Step 4.
:::

**Step 3.** Draw one smooth curve near the points. It does not have to hit each of them.

**Step 4.** Read where your curve passes the heights 0.5, 1.5, 2.5 and 3.5. For the lowest you must carry the curve on by a hair. The four numbers, without their minus sign, are your $\log K_1$ to $\log K_4$. (Why these heights? At 0.5 the first step is half way. If the steps did not overlap, as many ions would have one ammonia as have none, and then $K_1 = 1/[\ce{NH3}]$. The same goes for the other three.)

**Step 5.** Look at the glasses 2 and 3, and then at 6 and 7. What is different, what is the same, and what does this tell you?

Then go on to @sec:stb-glasses-compare.

:::

## Compare {#sec:stb-glasses-compare}

::: figure fig:stb-glasses-result {fig=i2-10-result-thirteen-glasses width=1}
The thirteen points. Solid line: from the four constants that Bjerrum gives at the end. Dashed line: from the four numbers that one reads off at the half heights.
:::

*Stair or ramp?* A ramp. There is no flat piece at any whole number. So at no moment do all copper ions have one ammonia, or two, or three. At one stroke it does not go either. With one jump from none to four all glasses would have to give the same $\beta_4$. Compute it as if it were so, and $\log \beta_4$ falls from 17.0 in the first glass to 6.5 in the last. A constant that changes by ten powers of ten is none.

*Your four constants.* Here is what we read, beside the constants of the paper:

| | $\log K_1$ | $\log K_2$ | $\log K_3$ | $\log K_4$ | Sum |
| --- | --- | --- | --- | --- | --- |
| read at the half heights | 4.48 | 3.68 | 3.01 | 2.16 | 13.33 |
| Bjerrum, after correction | 4.31 | 3.67 | 3.04 | 2.30 | 13.32 |

Did you come within 0.1 in the middle and miss both ends by more? Then you read well. The *method* misses there, and not your eye. At the height 0.5 some copper ions have two ammonia already, so the curve is there too early. The two in the middle have a neighbour on each side, and the two errors nearly cancel. Even so, the sum comes out right.

*How bad is it?* Take the numbers that were read, and compute from them what each glass should hold. For glass 1 this gives 0.65 where 0.54 was found, and for glass 4 it gives 1.16 where 1.06 was found. For glass 8 it gives 2.56 where 2.64 was found. The constants after correction meet all thirteen within 0.03. So a first guess was made better by asking what it foretells. Bjerrum went this way in 1931 with a pencil.

*The twins.* Glass 3 has twice as much copper as glass 2, and glass 7 twice as much as glass 6. But the free ammonia is nearly the same in each pair, and so is $\bar n$: 0.80 and 0.80, 2.09 and 2.13. **The mean number hangs on the free ammonia and not on the amount of copper.** That is what @def:stb-mean-number says it should do. If two copper ions often shared an ammonia or stood in one complex, the glasses with more copper would lie on a curve of their own. They do not.

*What did you not measure?* The free ammonia. All the skill of 1931 is in that column, and you got it as a gift. The table also does not show how sure it is. Glass 1 has 0.01147 mol/L of ammonia and holds nearly all of it, so an error in the small free part hardly moves $\bar n$. It moves the point to the side instead. (We typed the table from images of the pages. A program has compared it with the text of the scan. No person has done so yet.)

## Change one thing {#sec:stb-glasses-change}

Leave out glass 13 and look at your curve again. Which of the four constants would still be safe, and which would you now be guessing? What would you have asked Bjerrum to measure next, if he had stopped at glass 12?

And one for a long evening: a fifth ammonia can come, but its $\log K_5$ is about $-0.5$. How much free ammonia would the glass need for $\bar n = 4.5$? Does your sheet reach so far?
