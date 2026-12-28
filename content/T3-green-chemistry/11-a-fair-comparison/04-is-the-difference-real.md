---
title: Is the Difference Real?
---

"A counts 1.0 kg, and B counts 1.1 kg. So A is better." Every number in such a sentence has a cloud around it. Somebody has guessed how warm the wash is, and somebody else took a factor from a table that is five years old. If the clouds are wide, the sentence can be false although both numbers are honest.

## Two hills {#sec:fpr-two-hills}

Chapter 10 let the inputs of one account vary and drew a hill of results (@sec:lca-hill). Now there are two hills. Let the middle of B be 1.5 times the middle of A. Both have a spread of 0.30, counted on the logarithm. This means that two of three draws lie within a factor of 1.35 around the middle.

::: figure fig:fpr-hills {fig=t3-11-two-hills width=1}
Four thousand draws for each account. The middles are far apart, and the hills still share much ground.
:::

Draw one number from hill A and one from hill B, and look which one is larger. Do it often. The question "is B larger?" then becomes a count: *in how many of a hundred pairs is B larger?*

::: example ex:fpr-how-sure (How often is B larger?)
Both results have a spread of 0.30 on the logarithm, and they have nothing in common. How often is B larger, if its middle is 1.1, 1.5 or 2 times the middle of A?

*The difference of the logarithms* has the middle $\ln 1.1 = 0.095$. Its spread is $\sqrt{0.30^2 + 0.30^2} = 0.424$, because spreads that have nothing in common add as squares.

*In units of the spread* the middle lies at $0.095/0.424 = 0.225$. The part of a normal hill that lies above zero is then 0.589, so 59 of 100.

*The others.* For 1.5 it is $0.405/0.424 = 0.956$, and 83 of 100. For 2 it is $0.693/0.424 = 1.634$, and 95 of 100.

*Look back.* With a ratio of 1.1 one is little better off than with a coin. The word for this is "about the same". We counted 200,000 pairs of random numbers for each ratio, and found the same shares.
:::

::: figure fig:fpr-wins {fig=t3-11-fpr-how-often-wins-b interactive=fpr-how-often-wins-b width=1}
In how many of 100 pairs is B larger? The sliders change the ratio of the middles, the spread, and the part of the spread that both accounts share.
:::

## What both have in common {#sec:fpr-in-common}

In many comparisons the same cloud lies over both numbers. Both cups are washed with the same current. Both bags are carried home from the same shop. If the factor for the current is too large, then it is too large for both, and the ranking does not feel it. This is the rule for shared errors from volume F3 (@eq:prp-shared, @fig:prp-shared-and-separate).

::: figure fig:fpr-common {fig=t3-11-errors-in-common width=1}
Each point is one pair of draws, with the middle of B at 1.1 times the middle of A. Above the line B is larger. Left, the two have nothing in common. Right, four fifths of the variance is shared. A few points of the left graph lie outside the frame.
:::

On the left the points fill a round cloud. On the right they lie along the line. Neither account has become any better, and each number by itself is as unsure as before. But the *difference* is surer. B is now larger in 69 of 100 pairs, and not in 59. (The 300 points of each graph give 67 and 55 of 100. So small a sample is off by a few.)

This works in the other direction too. Take the number for A from one report and the number for B from another. Then nothing is shared, neither the table, nor the year, nor the line. The difference is worse than in any of the two reports. So compare inside one account when you can.

## A case with 20,000 draws {#sec:fpr-dryers}

How does a real report do this? In 2011 a laboratory of a university in the United States compared seven ways to dry a pair of hands [@montalbo2011]. We take two fast electric dryers from it. Into the first one you put your hands, and under the second one you hold them. The number for one pair of dry hands is 4.6 g CO₂e for the first and 8.1 g for the second.

The authors let the computer draw the inputs 20,000 times: the current, the pairs of hands in the life of each machine, the time for drying. The middle of the draws was 3.2 g for the first dryer and 5.7 g for the second, and both hills were wide. (The middles lie below 4.6 and 8.1, because many draws had a cleaner grid or a shorter time.) In a picture they overlap by a large part. How often did the second dryer come out below the first?

- *With nothing in common* it would be in 21 of 100 pairs. This is our own sum, from two smooth hills with the same middles and the same spreads. The true hills are not so smooth. When we draw the inputs of the report again, each dryer on a grid of its own, we get 26.
- *In the report*, in 1.3 of 100 pairs. In each draw both dryers stood in the same washroom, on the same grid. Their drying times were tied together too: when one took long, the other one took long.
- *With free drying times*, in 4.5 of 100 pairs. The authors tried this as well.
- *With people who go when they have had enough*, in 37 of 100 pairs. Here the time comes from the person and not from the dryer, and the two times are not tied.

Four honest counts for one pair of machines: 21, 1.3, 4.5 and 37. The report prints the last three with their conditions, and a few more. Between 1.3 and 37 no machine has changed, only the picture of the people in front of it. Who quotes one of the counts should quote its condition too.

## The words for it {#sec:fpr-words}

What do you write under a comparison? We suggest three steps. They are our habit and not a law.

| B is larger in | Write |
| -------------------- | ------------------------------------------------------------ |
| fewer than 75 of 100 pairs | "A and B are about the same with what we know." |
| 75 to 95 of 100 pairs | "B is probably larger." Name the input that could turn it over. |
| more than 95 of 100 pairs | "B is larger, with this unit, this line and these ranges." |

Even the last sentence keeps its tail. The draws know only the clouds that somebody has put in. If the unit is unfair or a part of the life is missing, all 20,000 draws are wrong together, and the hill is as narrow and as pretty as before. A computer finds the spread. It does not find the thing that nobody has thought of.

And "about the same" is a result. It tells you that you may choose by something else: the price, the noise, the hands of the person who has to clean the room.

::: figure fig:fpr-check-same {fig=t3-11-check-same-or-not width=1}
Three pairs of results. The thin line goes from the lowest to the highest of the middle 95 percent of the draws.
:::

::: check chk:fpr-same (Check yourself)
1. In which pair of @fig:fpr-check-same would you write "about the same"? In which one are you nearly sure?
2. The ranges of the third pair overlap. In spite of this, its authors are sure of the order. What must they know that the picture does not show?
3. Somebody finds 4.6 g for one dryer in one report and 5.0 g for another dryer in another report. Give two reasons not to write "8 percent better".
:::
