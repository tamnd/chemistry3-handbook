---
title: Two Drinks, One Question
---

Which of the two drinks has more quinine, A or B? Five groups have measured both. Their ten results are real, and they are free for all [@harcher2025]. Now you say what they mean.

**Write down a guess.** Look at the table for ten seconds. A, B, or neither?

::: lab lab:glw-five-groups (Does drink A have more quinine than drink B?) {kind=data data=A3/tonic-water-groups}

**Not yet tested by a person.** All work is with numbers. Nobody needs the drinks.

The table has the quinine in the drink, in mg/L, as the paper gives it.

| Group | 1 | 2 | 3 | 4 | 5 |
| --- | --: | --: | --: | --: | --: |
| A | 61.76 | 60.23 | 64.67 | 68.78 | 67.57 |
| B | 60.48 | 65.52 | 63.19 | 66.09 | 67.21 |

Table: Ten results.

1. **Two means.** Compute the mean of A and the mean of B. Which is larger, and by how much?
2. **Five differences.** For each group compute A minus B. How many groups found more in A?
3. **Mean and scatter.** Compute the mean and the standard deviation of the five differences (@def:sca-standard-deviation). Divide the standard deviation by $\sqrt 5$ (@law:sca-mean-of-many).
4. **Judge.** Is the mean difference more than twice as large as the number of step 3?
5. **Your sentence.** Write one sentence for somebody who has to choose between A and B by their quinine. Do not say more than the numbers say.

:::

## Work it out {#sec:glw-lab-groups}

Finish your own work before you read on.

**The means** are 64.60 and 64.50. A has 0.10 more.

**The differences** are +1.28, −5.29, +1.48, +2.69 and +0.36. Four of five groups found more in A! This sounds like an answer. But a coin that falls five times shows four or five times the same side in 3 of 8 cases.

**Mean and scatter.** The mean is 0.10. The standard deviation is 3.13, and divided by $\sqrt 5$ this gives 1.40. So the difference is $0.10 \pm 1.40$ mg/L.

**The judgement.** 0.10 is far less than 2.80. *We cannot tell which drink has more.*

Now be careful with the sentence. "Both have the same amount" is **not** what the numbers say. A could have 2 mg/L more than B, or B 2 more than A, and these five groups would not have seen it. A good sentence is: "If the two differ, then it is by less than about 4 mg/L, and five groups were too few to see it."

Why 4 and not 2.8? The factor 2 of step 4 is a rough rule for many values. Five values say little about their own scatter, so a careful person takes 2.78, and with four values 3.18. Such factors stand in the tables of statistics under the letter $t$.

Why did we take differences and not the scatter of A and of B? Because each group has its own ruler (@sec:glw-groups). A strong standard makes A and B wrong together. The difference takes this out. Here it did not help much, for group 2 differs from all others.

## Change one thing {#sec:glw-lab-groups-change}

Leave group 2 out, and compute steps 2 to 4 once more. Now the mean difference is 1.45, and its uncertainty is 0.48. Suddenly A seems to have more, by three times the uncertainty! But now there are only four values, and they want the factor 3.18. Even this is not clear.

One group decides it. So who may take group 2 out? Nobody, unless there is a reason that was found in the notebook and not in the result. Chapter 13 comes back to these ten numbers, with better tools.

How many groups would it take to see a difference of 1 mg/L? Twice the uncertainty must be less than 1, so $2 \times 3.13/\sqrt n < 1$, and $n$ is 40.
