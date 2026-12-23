---
title: How well do you know s?
---

Most chemists do not take a hundred readings. They take three. So let us give the rod to somebody with little time, who analyses it three times and stops. The table has 33 such groups of three. Here are the standard deviations of the first ten groups, in thousandths of a percent:

| Group | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $s$ | 4.5 | 2.6 | 2.6 | 1.2 | 2.3 | 2.1 | 0.6 | 4.5 | 2.5 | 0.6 |

One rod, one method, one laboratory. All 100 results together gave 3.0. In groups of three the largest $s$ is nearly eight times the smallest. @fig:sca-ten-groups-of-three has the results behind the table.

::: figure fig:sca-ten-groups-of-three {fig=f3-03-ten-groups-of-three width=0.85}
The first ten groups of three results. The dots are the results, and the bar beside them reaches one $s$ to each side of their mean. Data: [@youden1984, Table 6].
:::

If ten students had handed in these numbers, you might praise number 7 for careful work and send number 1 back to the bench. Both would be unfair. Number 7 had three results that fell close together, and number 1 did not.

## The scatter of a scatter {#sec:sca-scatter-of-s}

A standard deviation from a few readings is a result with an uncertainty of its own. How large is it? For the rod we do not know the true answer, so take a bell whose true standard deviation is known. Call it $\sigma$. @fig:sca-s-from-three draws samples from it, 30 of three readings and 30 of thirty readings, and marks the $s$ of each.

::: figure fig:sca-s-from-three {fig=f3-03-s-from-three width=1 interactive=spread-of-s}
Thirty values of $s$, each from three readings (left) and each from thirty readings (right). All readings come from one bell curve, whose true standard deviation $\sigma$ is the line. The readings are simulated, with a fixed start of the random numbers.
:::

On the left the values lie anywhere from nearly zero to more than twice $\sigma$. And they are not spread evenly round the line: 20 of the 30 lie below it. That is no accident. For a bell the shares can be computed. With three readings, 63 of 100 samples give an $s$ below $\sigma$, and 22 of 100 give less than half of it. So a small sample flatters more often than not.

How does it get better with more readings? We have the tool for this already. The square $s^2$ is a mean, a mean of squared distances, and we know how a mean scatters.

::: derivation der:sca-s-of-s (The uncertainty of $s$) {lean="none: an approximation, for a scatter that has nearly the shape of the bell"}
Let $e$ be the distance of a reading from the true mean. The mean of $e^2$ is $\sigma^2$.

1. How far does a single $e^2$ typically lie from $\sigma^2$? The mean square of this distance is the mean of $(e^2 - \sigma^2)^2$. Multiply out and average. It is the mean of $e^4$, minus $\sigma^4$.
2. The coins of @sec:where-the-bell-comes-from tell us the mean of $e^4$. Let each head push by $+1$ and each tail by $-1$. For ten coins $\sigma^2$ is then 10, and the 1024 ways give 280 as the mean of $e^4$. That is $2.8\,\sigma^4$. For more and more coins the factor goes to 3, and this is its value for the bell.
3. So the mean square is $3\sigma^4 - \sigma^4 = 2\sigma^4$. One $e^2$ scatters by $\sqrt{2}\,\sigma^2$.
4. In $s^2$ there are $N - 1$ free distances. By @eq:sca-mean-of-many their mean scatters by $\sqrt{2}\,\sigma^2/\sqrt{N-1}$, which is $\sqrt{2/(N-1)}$ of $\sigma^2$.
5. We want $s$ and not $s^2$. If $s$ is too large by 1 percent, $s^2$ is too large by 2 percent. So the relative uncertainty of $s$ is half of that of $s^2$:
$$ \frac{u(s)}{s} \approx \frac{1}{\sqrt{2(N-1)}}. $$ {#eq:sca-s-of-s}
:::

Step 5 is good for small changes only, so for two or three readings the result is a rule of thumb. The guide to uncertainty has a table of exact values for the bell [@jcgm2008, Table E.1]. The dots in @fig:sca-s-gets-better are these values, and the curve is our formula. The two are close even for three.

::: figure fig:sca-s-gets-better {fig=f3-03-s-gets-better width=0.8}
How uncertain $s$ is, as a part of $s$ itself. The curve is @eq:sca-s-of-s. The dots are the exact values for the bell from the guide to uncertainty [@jcgm2008, Table E.1]. The axis of $N$ is logarithmic.
:::

::: example ex:sca-s-of-s (Is this $s$ worth anything?)
How uncertain is an $s$ from 3, 5, 10 and 50 readings?

Put them into @eq:sca-s-of-s:
$$ \frac{1}{\sqrt{2 \times 2}} = \qty{0.50}{}, \qquad \frac{1}{\sqrt{2 \times 4}} = \qty{0.35}{}, \qquad \frac{1}{\sqrt{2 \times 9}} = \qty{0.24}{}, \qquad \frac{1}{\sqrt{2 \times 49}} = \qty{0.10}{}. $$
From three readings $s$ is uncertain by half. Even fifty readings leave it uncertain by a tenth.
:::

::: simulation sim:sca-spread-of-s (A thousand hurried chemists) {sim=spread-of-s}
The program draws the samples for you, as many as you like, and puts the share that it finds beside the exact one. Without any change a thousand chemists take three readings each.

- Give each chemist five readings with `-n 5`, and then ten with `-n 10`. How many of 100 still find less than half of $\sigma$? Guess before you run it.
- The share below $\sigma$ was 63 of 100. Try `-n 100`. Does the flattery ever stop?
- The last line compares @eq:sca-s-of-s with the exact value for the bell. For which $N$ is the rule of thumb good to one part in a hundred?
:::

Two things follow at once. The first is about digits. A spreadsheet gives $s = 0.003036$ percent for the 100 results. With $N = 100$ the formula says that this is uncertain by 7 percent, or 0.0002. So write 0.0030 and stop. One or two digits are enough for a standard deviation, and most of the time the second one is already soft.

The second settles a comparison from the last section. The means of four in @fig:sca-means-of-four scattered by 0.0013 percent, where the law foretold 0.0015. We had 25 means, so the 0.0013 is uncertain by $1/\sqrt{48}$, about 14 percent. The gap is no larger than that.

## Two readings that agree {#sec:sca-two-that-agree}

What is the smallest sample that has an $s$ at all? Two readings. Many laboratories work in pairs, and a pair that agrees feels good. "Both gave 0.066 percent, so the scatter is zero."

The rod can test this feeling. Each of its 50 spots was analysed twice, and @fig:sca-pairs-that-agree counts how far apart the two results are. At four of the 50 the two results are the same to the last digit, and $s$ is 0.000. Nobody would say that the method is perfect at these four spots and poor at the other 46. The results come in steps of 0.001 percent and scatter by three steps. Then two results fall on the same step about one time in eleven, by chance (@fig:sca-same-step).

::: figure fig:sca-pairs-that-agree {fig=f3-03-pairs-that-agree width=0.85}
The gap between the two results of a spot, for the 50 spots of the rod. The four pairs that agree are the left end of a wide heap. Data: [@youden1984, Table 6].
:::

::: figure fig:sca-same-step {fig=f3-03-same-step width=0.8}
All pairs that two results of the rod can make. The darker a cell, the more often the pair comes. The cells with a frame are the pairs that agree. Computed from a bell with the mean and the $s$ of the 100 results.
:::

So two equal readings do not say that a method has no scatter. They say that you have two readings.

## Borrow from the past {#sec:sca-borrow}

What can you do, if three readings are all you have time for? You can use the readings of other days.

Look at the 50 pairs again. One pair says little about the scatter, but there are 50 of them, and each brings one free distance. Average their squares $s^2$, and take the root. It gives 0.0030 percent, the same as before. It rests on 50 free distances, so it is known to a tenth.

Average the squares and not the standard deviations. The plain mean of the 50 values of $s$ is 0.0025 percent, which is too small, because small samples so often give too little. For $s^2$ this does not happen. That was the promise of $N - 1$ in @sec:sca-one-less.

::: remark rem:sca-old-readings (A few readings and many old ones)
Keep the repeats of each day in one list. Take $s$ from the whole list, and divide it by the root of the number of readings that you took today. This holds as long as the method, the tool and the kind of sample stay the same.
:::

A bathroom scale, a burette or a method for magnesium is used hundreds of times, and its scatter need not be found from zero each day. If there is no list, then three readings are what you have, and the honest way is a wider interval. How much wider is the question of Chapter 7.

::: check chk:how-well-do-you-know-s
1. How many readings do you need for an $s$ that is uncertain by one fifth?
2. A student reports $s = 0.04387$ mL from five titrations. How should the number be written?
3. Two methods are tested with three readings each. The first has $s = 0.02$ g and the second $s = 0.04$ g. Does the first scatter less?
4. Three groups measured with one balance, with three readings each, and found $s = 1$, 2 and 3 mg. Find one $s$ for the balance.
:::

So far, each step in this chapter has had one small condition in it: no reading knows of the other. We wrote it down each time and went on. Now we take 2000 coins and see what happens when nobody checks it.
