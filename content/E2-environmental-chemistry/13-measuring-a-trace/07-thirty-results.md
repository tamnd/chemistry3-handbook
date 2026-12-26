---
title: Thirty Results and Fourteen Gaps
---

This is a lab on paper with real numbers. A water works in the United States had to look for PFAS at the twelve places where its water goes into the pipes. The letters A to L stand for the places. The results are public [@epaucmr2026]. You get them as they came from the laboratory, with all their gaps.

## The list {#sec:trc-list}

::: lab lab:trc-ten-values (What does the works have in its water?) {kind=data data=two-rounds}

You need the table, paper and three quarters of an hour. All numbers are PFOA in ng/L. The reporting limit was 4 ng/L. The places A, B and D take their water from a river, and the other nine take it from wells. The river was asked four times in a year and the wells twice, half a year apart or less.

| Place | Water | First | Second | Third | Fourth |
| --- | --- | ---: | ---: | ---: | ---: |
| A | river | 4.5 | 6.0 | 4.1 | 9.1 |
| B | river | < 4 | < 4 | 5.9 | 4.1 |
| D | river | 5.4 | 6.1 | 7.9 | 6.7 |
| C | wells | < 4 | < 4 | | |
| E | wells | < 4 | < 4 | | |
| F | wells | < 4 | < 4 | | |
| G | wells | 4.3 | < 4 | | |
| H | wells | 4.1 | 4.0 | | |
| I | wells | < 4 | 5.3 | | |
| J | wells | < 4 | < 4 | | |
| K | wells | 4.7 | 5.5 | | |
| L | wells | < 4 | < 4 | | |

1. **Predict.** Look at the table for ten seconds. Is the mean of all thirty nearer to 3, to 4 or to 5?
2. **Count.** How many of the thirty results have a number?
3. **Three means.** Compute the mean of all thirty with 0 for each gap, with 2, and with 4. Which of the three would you give to a newspaper?
4. **The wrong mean.** Compute the mean of the numbers only. How far is it from the other three?
5. **The median.** Sort the list. Is the one in the middle hidden, or can you see it?
6. **River and wells.** Compute the range of the mean for the river and for the wells. May you say which has more?
7. **The law.** Since 2024 there is a legal limit of 4.0 ng/L in the United States, for the yearly mean at each place [@epapfasrule2024]. For which of the three places at the river can you say on which side it is?

:::

## What we found

These are our own results from the table. Do yours first.

*The count.* Sixteen of the thirty have a number, and they add up to 87.7. Fourteen are below 4.

*Three means.* With zeros the mean is $87.7/30 = 2.9$ ng/L, with half the limit it is 3.9, and with the limit 4.8. None of the three is for a newspaper. The sentence for the newspaper is: "The mean is between 2.9 and 4.8 ng/L" (@fig:trc-thirty).

*The wrong mean.* The numbers by themselves give $87.7/16 = 5.5$. This is above the whole range. Whoever leaves out the gaps finds more PFOA than there can be.

*The median.* Of thirty values the middle lies between the fifteenth and the sixteenth. Fourteen are hidden, so the fifteenth and the sixteenth are the two smallest numbers, 4.0 and 4.1. The median is 4.05 ng/L. One more gap, and you could not have said it.

::: figure fig:trc-thirty {fig=e2-13-thirty-results width=1}
The thirty results, place by place. A dot is a number, and a bar goes from zero to the limit. Below are the ranges of the mean for the river and for the wells. They do not touch. Measured [@epaucmr2026], the ranges are computed.
:::

*River and wells.* At the river ten of twelve results have a number, and the mean lies between 5.0 and 5.7 ng/L. At the wells there are six of eighteen, and the mean lies between 1.6 and 4.2. The two ranges do not touch. So in this year the water from the river had more PFOA than the water from the wells, and you know this *without filling one gap*. This is what a list with gaps can do when it is treated honestly.

*The law.* Place A has a mean of 5.9 and place D one of 6.5. Both are above 4.0. Place B has two gaps, and its mean is between 2.5 and 4.5. So the measurement cannot say on which side it lies. The rule can, for it counts a value below 4.0 as zero and gets 2.5. Now you see why a law needs such a rule, and why its result is no finding about the river.

But careful with the word "above". The samples were taken before the limit was made, and the rule gives the works some years of time. In May 2026 the agency proposed to keep the limit for PFOA and to let a works ask for two more years [@epaucmr2026]. So the table shows what was in the water in 2023 and 2024. It does not show that somebody broke a law. And what such an amount means for a body is the question of Chapter 14.

**What the data rule out.** "The wells are clean." At four of nine well places PFOA was found at least once. "The river is always worse." On two days place B was below the limit, while K had 4.7 and 5.5.

**What they do not tell.** They do not say where the PFOA comes from. They say nothing about the days between the samples, and four days are few for a river (@sec:trc-days). At place A the highest of the four values is more than twice the lowest.

*How good are the numbers?* The method asks that a sample made up near the limit is found again to within 50 percent of its true value [@epamethod5332019]. So 4.1 and 4.0 are not two different amounts. They are the same line, seen twice.
