---
title: A ceiling for every test
---

You titrate three times and get 20.10, 20.10 and 25.00 mL. The last value is absurd. Compute its distance from the mean, in units of $s$. The mean is 21.73, $s = 2.83$, and so $G = 3.27/2.83 = 1.155$.

Only 1.155? Try 250 mL in place of 25. The mean is 96.7, $s = 132.7$, and $G$ is 1.155 again. The third reading may lie on the moon, and it will not come out farther. @fig:odd-three-readings shows why.

::: figure fig:odd-three-readings {fig=f3-10-three-readings width=0.95}
Two equal readings and a third that moves away. The mean moves with it, and $s$, the length of the bar, grows with it. The third reading is always 1.155 bars from the mean.
:::

The far reading has two effects at once. It goes away from the mean, and it stretches the ruler that you measure with, because $s$ is made from the same readings. The two effects cancel.

## Where the ceiling lies {#sec:odd-ceiling}

::: derivation der:odd-ceiling (No reading can be farther than this)
Take $N$ readings that are not all equal. So there are at least two of them, and $s$ is not zero. One reading, the far one, lies at the distance $d$ from the mean of all.

1. The distances from the mean add up to zero, so the other $N - 1$ readings together lie by $d$ on the opposite side. On the average each of them is $d/(N-1)$ away from the mean.
2. We want $s$ as small as it can be. The far one gives $d^2$ to the sum of squares, whatever the others do. The others give the least when they are all equal, for any spread among them only adds squares. Then they give $(N-1)\left(\dfrac{d}{N-1}\right)^2 = \dfrac{d^2}{N-1}$.
3. So the sum of squares is at least $d^2 + \dfrac{d^2}{N-1} = \dfrac{d^2 N}{N-1}$.
4. Divide by $N - 1$ and take the root. So $s$ is at least $\dfrac{d\sqrt{N}}{N-1}$.
5. Then the distance in units of $s$ is at most
$$ G \le \frac{N-1}{\sqrt{N}}. $$ {#eq:odd-ceiling}
The size of $d$ has dropped out.
:::

::: lean der:odd-ceiling
**A computer checked this.** Lean checked @eq:odd-ceiling for any number of readings that are not all equal. It also checked the least case of step 2. When all readings but one are equal, that one lies exactly at the ceiling, near or far.
:::

@fig:odd-ceiling-balance shows the least case for five readings: $s$ is at least $d\sqrt{5}/4 = 0.56\,d$, and $G$ is at most 1.79.

::: figure fig:odd-ceiling-balance {fig=f3-10-ceiling-balance width=1}
Steps 1 and 2 for five readings. The mean is the balance point. One reading at the distance $d$ on the right needs four at $d/4$ on the left. The squares show what each reading gives to the sum: one large square and four small ones.
:::

Here are some ceilings, $(N-1)/\sqrt{N}$:

| $N$ | 3 | 4 | 5 | 6 | 8 | 10 | 11 | 24 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ceiling | 1.155 | 1.500 | 1.789 | 2.041 | 2.475 | 2.846 | 3.015 | 4.695 | 9.900 |

Read the table with a common rule in mind: "A reading is an outlier if it lies more than three standard deviations from the mean." With ten readings or fewer this can never happen. The rule sounds strict, and in a small set it is asleep. For the rule with two standard deviations the same is true up to five readings. If you want to use a fixed number of $s$, then $s$ must come from somewhere else, from the many earlier runs of the method. @fig:odd-ceiling shows the ceiling together with the limit of the test of Grubbs.

::: figure fig:odd-ceiling {fig=f3-10-ceiling width=1}
The ceiling $(N-1)/\sqrt{N}$ and the limit of Grubbs at 5 percent. Between the two lines is the room in which the test can find something. For three readings it is as thin as a hair.
:::

The 28.95 of the flour is close to its ceiling. It has $G = 4.66$, where 4.695 is the most that 24 readings allow. Put 289.5 in its place, and $G$ goes up to 4.694. So a large $G$ says *that* a value is far out, and it hardly says *how far*. The median and the MAD do. For them 28.95 lies 49 widths out, and 289.5 lies 544 widths out.

## Three readings {#sec:odd-three}

Three readings are common in a chemist's day. Here the room between the limit, 1.1543, and the ceiling, 1.1547, is 0.0004. What must three readings look like to fall into it?

::: example ex:odd-thirty-three (How far must the third one be?)
Two titres lie close together, with the gap $g$ between them. The third lies at the distance $L$ from the middle of the pair. When does the test of Grubbs mark it?

The mean of the three is $L/3$ away from the middle of the pair, so the third reading is $\frac{2}{3}L$ from the mean. The sum of squares has two parts. The pair has $g^2/2$ about its own middle, and the distance between the pair and the third gives $\frac{2}{3}L^2$. So
$$ s^2 = \frac{g^2}{4} + \frac{L^2}{3}, \qquad G = \frac{2L/3}{\sqrt{g^2/4 + L^2/3}}. $$
Set $G$ equal to the limit and solve for $L$. The result is $L = 33\,g$.

If the pair differs by 0.02 mL, the third titre must be 0.66 mL away from it before the test says a word. Every chemist would have seen this without a test. @fig:odd-thirty-three has such a pair and two places for the third titre, all to scale.
:::

::: figure fig:odd-thirty-three {fig=f3-10-thirty-three width=1}
Titres to scale. The pair on the left differs by 0.02 mL. A third titre at 24.31 mL (open ring) looks odd beside the pair, and the test does not mark it. It begins to mark at 24.79 mL, 33 gaps away.
:::

::: pitfall pit:odd-equal-pair (Two readings that are the same)
Now take 20.10, 20.10 and 20.12 mL. The gap is zero, so $G$ is at the ceiling, 1.1547, and that is above the limit. The test calls the 20.12 an outlier, although it lies only 0.02 mL away. The fault is in the rounding. The true gap of the pair is not zero, and the test does not know that. When two of three readings are equal to the last digit, the test of Grubbs means nothing.
:::

So with three readings you cannot find out by calculation if one is wrong. You can look for a cause. Or you can take more readings. In a set of six or eight, a value that is far away stands out for everybody.

::: check chk:a-ceiling-for-every-test
1. What is the largest $G$ that four readings can have? What would the four look like?
2. A program marks each value beyond $3s$ in red. A student has eight results, one of them ten times too large, and nothing is red. Is the program broken?
3. Why does the ceiling of $G$ not hold when $s$ is taken from 200 earlier runs?
:::

Many people meet three readings with another rule, which needs no test and no table: take the two that agree. That was the question at the beginning of this chapter. What is your guess worth?
