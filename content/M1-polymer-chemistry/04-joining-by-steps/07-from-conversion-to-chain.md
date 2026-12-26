---
title: From conversion to chain
---

**A lab on paper.** You need a calculator and half an hour. This is the first half of the milestone of the volume. The second half is in Chapter 3, with a real curve.

## The question {#sec:stg-lab-question}

You get a list of conversions, and later a measured table. Can you say how long the chains are? And can you go the other way, from a measured mass to the ends that nobody saw?

::: lab lab:stg-from-conversion-to-chain (From conversion to chain) {kind=data data=M1/polyester-in-the-solid materials=none}

**First part: from ends to length.**

1. *Guess first.* In a flask 95 of 100 ends have reacted. How many units has a chain? Write down a number before you go on.
2. Compute the mean length for $p$ = 0.50, 0.90, 0.95, 0.98, 0.99 and 0.995.
3. Compute how many chains are left of 1000 units for each $p$.
4. Between which two rows do the fewest links form? Between which two does the mean length grow most?

**Second part: from mass to ends.**

A polyester with the short name PEF stood in the hot solid under a pump. Its unit has the mean mass $M_0 = \qty{91.07}{g/mol}$. The table has the number averages in g/mol [@kasmi2017]. The starting sample is the same in each column.

| Time, h | 190 °C | 200 °C | 205 °C |
| --- | --- | --- | --- |
| 0 | 5152 | 5152 | 5152 |
| 1 | 5966 | 7116 | 8335 |
| 2 | 7116 | 8650 | 10,286 |
| 3.5 | 7414 | 10,286 | 11,314 |
| 5 | 8024 | 10,967 | 13,103 |

5. Compute the mean length in units for the column of 205 °C.
6. Go back from each length to the links for each unit, $p = 1 - 1/X_\mathrm{n}$. Give three digits after the point.
7. Compute the links that are missing for 1000 units, $1000/X_\mathrm{n}$.
8. Draw the length against the time on the axes of @fig:stg-datalab-axes. Put a straight line through the first two dots, and see where the other three lie.
9. Do steps 5 and 7 for the last row of the other two columns.

:::

::: figure fig:stg-datalab-axes {fig=m1-04-datalab-axes width=1}
Axes for step 8. Copy them, or draw into the book.
:::

A test for step 5: the first dot has 56.6 units.

## The analysis {#sec:stg-lab-analysis}

10. How many times longer are the chains after five hours at 205 °C? By how much has $p$ changed?
11. The molar masses come from the viscosity of a solution. The authors read the viscosity to 0.01 of its unit. At 5152 g/mol the next possible reading gives 5419 g/mol. How many units is this step? Is the difference between 7116 and 7414 in the first column a real growth?
12. Look for equal numbers in different columns. Why are there any?
13. Write three sentences: what the table says, what you had to assume, and what the table does not say.

## What we found {#sec:stg-lab-found}

Do your own work first. This is ours.

*First part.* The mean lengths are 2, 10, 20, 50, 100 and 200 units. Of 1000 units 500, 100, 50, 20, 10 and 5 chains are left. The fewest links form in the last step, five of them, and there the mean doubles from 100 to 200.

*Second part, 205 °C.*

| Time, h | $M_\mathrm{n}$, g/mol | Units | $p$ | Links missing for 1000 units |
| --- | --- | --- | --- | --- |
| 0 | 5152 | 56.6 | 0.982 | 17.7 |
| 1 | 8335 | 91.5 | 0.989 | 10.9 |
| 2 | 10,286 | 112.9 | 0.991 | 8.9 |
| 3.5 | 11,314 | 124.2 | 0.992 | 8.0 |
| 5 | 13,103 | 143.9 | 0.993 | 7.0 |

After five hours the chains at 190 °C have 88 units and those at 200 °C have 120. There 11.3 and 8.3 links are missing for 1000 units.

*The line.* The first two dots promise 231 units after five hours. The sample has 144.

*The reading.* One step of the last digit is $267/91.07 = 2.9$ units at the start of the table, and more for longer chains. So 7116 and 7414 are neighbours on this ladder. The growth between them is one step of the reading, and it may be real or not. The equal numbers, 7116 and 10,286, have the same reason: they are the same reading of the viscosity.

*What the table does not say.* The table has no conversion. We computed $p$ from the length, and for this we assumed open chains, with two ends each and no rings. The authors also measured the acid ends of their samples, but they show these numbers only in a picture. And the table does not say how the lengths are spread around the mean. For this you need Chapter 5.
