---
title: How far is too far?
---

Many laboratories have had a rule like this: a reading that lies more than two standard deviations from the mean goes out. For a bell only 5 of 100 readings lie so far out, so the rule sounds careful. Now think of a set of 24 honest readings. Each of them has its chance to be the far one. How often will at least one of them lie beyond $2s$?

In 72 of 100 sets. We let a computer draw many sets of 24 readings from one perfect bell, and that is the count. The rule finds a culprit in nearly three of four sets, and there is none.

## The farthest of many {#sec:odd-farthest}

In every set some reading is the farthest from the mean. Call its distance, counted in standard deviations, $G$:
$$ G = \frac{|x_\text{far} - \bar{x}|}{s}. $$ {#eq:odd-grubbs}
How large is $G$ when nothing is wrong? @fig:odd-farthest-of-n shows it for three sizes of a set.

::: figure fig:odd-farthest-of-n {fig=f3-10-farthest-of-n width=1}
How far the farthest reading lies in honest sets, simulated: 300 sets of 5, of 24 and of 100 readings, one dot for each set. The mark is the median. The short line is the limit that 5 of 100 sets pass.
:::

For five readings the middle of the crowd is at 1.4, for 24 at 2.2, and for 100 at 2.7. The more readings you take, the farther out the farthest one lies. That is no surprise. Whoever buys more tickets wins more often. So a rule with a fixed number, two or three, cannot be right for all sets. The limit has to grow with $N$.

## The test of Grubbs {#sec:odd-grubbs-test}

Frank Grubbs, a statistician, worked out such a limit in 1950, and the [test of Grubbs]{.idx} uses it [@nistgrubbs]. The idea is this. Suppose that all readings come from one bell. Find the distance that the farthest reading passes in only 5 of 100 such sets. That distance is the limit for this $N$. If your $G$ is larger, then either you have met one of the rare sets, or the far value does not belong to the bell. @fig:odd-limit-from-the-crowd finds the limit for 24 readings in this way.

::: figure fig:odd-limit-from-the-crowd {fig=f3-10-limit-from-the-crowd width=1}
The distance $G$ of the farthest reading in 20,000 simulated sets of 24 readings, all from one bell. The height of a bar is the number of sets. The dark bars lie beyond 2.80, and they hold 5 of 100 sets. The arrow is the $G$ of the flour, which @ex:odd-flour computes. Data of the flour: [@possolo2015, example E22].
:::

| $N$ | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 15 | 20 | 24 | 30 | 50 | 100 |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| limit, 5 percent | 1.154 | 1.481 | 1.715 | 1.887 | 2.020 | 2.127 | 2.290 | 2.548 | 2.708 | 2.802 | 2.908 | 3.128 | 3.384 |
| limit, 1 percent | 1.155 | 1.496 | 1.764 | 1.973 | 2.139 | 2.274 | 2.482 | 2.806 | 3.001 | 3.112 | 3.236 | 3.482 | 3.754 |

We computed these numbers from the formula that NIST gives [@nistgrubbs],
$$ G_\text{limit} = \frac{N-1}{\sqrt{N}}\sqrt{\frac{t^2}{N - 2 + t^2}}, $$ {#eq:odd-grubbs-limit}
where $t$ comes from Student's table for $N - 2$ degrees of freedom. Its chance is the 5 percent, shared among the $N$ readings and the two sides. A sheet knows it: with $N$ in the cell A1, write `=T.INV.2T(0.05/A1, A1-2)`. For 24 readings $t = 3.49$ and the limit is 2.80.

A published table may show smaller numbers. Then it asks only on one side, for example only if the *highest* value is too high. For eight readings this limit is 2.03, and ours for both sides is 2.13. You may use the one-sided table only if you had chosen the side before you saw the data.

::: example ex:odd-flour (Two tests for the flour)
Are 28.95 and 5.28 too far out? @fig:odd-grubbs-line shows the answer in one picture.

**The 28.95.** All 24 results have the mean 4.280 and $s = 5.297$. So
$$ G = \frac{\qty{28.95}{} - \qty{4.280}{}}{\qty{5.297}{}} = \qty{4.66}{}. $$
The limit for 24 readings is 2.80. The value lies far beyond it.

**The 5.28.** Take the 28.95 out and compute again. The mean of the other 23 is 3.208, and $s = 0.687$. So
$$ G = \frac{\qty{5.28}{} - \qty{3.208}{}}{\qty{0.687}{}} = \qty{3.02}{}. $$
The limit for 23 readings is 2.78. So 5.28 is too far as well, but by less. With the limit for 1 percent, 3.09, it would stay.

**And then?** Without both, the farthest one is 2.2, and it lies only 1.72 standard deviations from the mean. The limit for 22 is 2.76. The heap holds together. We went on after the first value here because the picture shows one after the other, far apart. As a routine it is not a good habit, and the end of this section shows why.
:::

::: figure fig:odd-grubbs-line {fig=f3-10-grubbs-line width=0.95}
The limit of the test for sets of 3 to 100 readings, and the three tests of @ex:odd-flour. Above the lines a reading is too far out. The scale of $N$ goes up in equal factors. Data: [@possolo2015, example E22].
:::

The 28.95 needs no table. The 5.28 does, and it depends on the percent that you choose. So choose before you look. A test whose limit is picked afterwards says what you want it to say.

## What the 5 percent mean {#sec:odd-five-percent}

The limit is made so that 5 of 100 honest sets pass it. Those sets lose a good reading. If your laboratory makes 200 honest sets in a year and drops all that the test marks, about ten good readings go into the bin, each with a certificate from the statistics. That is the price, and it cannot be zero.

The test also assumes a bell. A crowd that leans to one side, like the waits for a click in @fig:sca-not-every-heap-is-a-bell, has a long tail of honest high values. There the test marks good readings all the time. Draw the dots, and ask if the heap without its far value looks like a bell.

::: pitfall pit:odd-again-and-again (Test, drop, test again)
Take a value out and $s$ becomes smaller. Now the next one looks far, and so on. With the fixed rule of $2s$, repeated until nothing is outside, our simulated sets of 24 honest readings lost 1.7 readings on the average. One set in 13 lost five or more. The $s$ of what was left was 16 percent too small. With the limit of Grubbs the same game costs little, since it stops at the first step in 95 of 100 sets. But NIST advises against such a chain [@nistoutliers]. If there are two far values, the first test may stay silent, and the chain ends before it begins. For more than one far value there are other tests, and the page of NIST names two [@nistgrubbs].
:::

## One hides another {#sec:odd-masking}

Now something that the test cannot see. Here are nine made-up readings:

3.0, 3.1, 3.2, 3.2, 3.3, 3.3, 3.4, 3.5 and 5.0.

The mean is 3.44 and $s = 0.60$, so $G = 2.58$. The limit for nine is 2.22. The 5.0 is out. Now a tenth reading comes in, and it is 5.0 as well. The evidence that something is wrong has become stronger, you would think. The mean goes up to 3.60 and $s$ to 0.75. Now $G = (5.0 - 3.60)/0.75 = 1.86$, and the limit for ten is 2.29. The test finds nothing at all (@fig:odd-one-hides-another).

::: figure fig:odd-one-hides-another {fig=f3-10-one-hides-another width=1 interactive=one-hides-another}
Eight readings in a heap, a ninth at 5.0, and a tenth. Above, the tenth is 3.6, and the 5.0 lies beyond the limit. Below, the tenth is 5.0 too, and the limit has moved out past both. The grey zone goes from the mean to the limit on each side. All numbers are made up.
:::

Each of the two far values pulls the mean towards itself and makes $s$ large, and so it covers the other one. Statisticians call this [masking]{.idx}. The test of Grubbs is made for one far value. With two of them on the same side it can go blind. NIST gives the same warning [@nistoutliers].

The median and the MAD are not deceived. For the ten readings the median is 3.3 and 1.4826 MAD is 0.22, so both far values lie nearly eight widths out. So this is the better tool for a first look at a new set. Count the distances from the median in units of 1.4826 MAD, and look again at each reading that lies more than 3.5 such units out [@nistoutliers]. In the flour that marks 28.95 and also 5.28, which lies 3.6 units out. The mark is a sign to look for a cause. It has no exact percent, as the limit of Grubbs has.

::: check chk:how-far-is-too-far
1. Five titres: 20.12, 20.15, 20.10, 20.14 and 20.42 mL. Compute $G$ for the last one and compare it with the limit.
2. Why is the limit for 100 readings larger than the limit for 10?
3. A set of 12 readings has $G = 1.9$. Does this prove that all 12 are good?
4. A method gives results in two heaps, because two chemists read the scale in different ways. What does the test of Grubbs say about it?
:::

Look once more at the first column of the table. For three readings the limit is 1.154 at 5 percent and 1.155 at 1 percent. Why do the two nearly agree? And why are these limits so small? There is a wall behind them.
