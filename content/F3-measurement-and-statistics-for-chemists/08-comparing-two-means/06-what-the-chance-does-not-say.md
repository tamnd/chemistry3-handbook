---
title: What the chance does not say
---

"$P = 0.003$. So the chance that the two drugs are the same is 0.3 percent." You can read sentences of this kind in newspapers and also in good journals. Seven authors collected 25 such misreadings, and this one is their number 1 [@greenland2016].

Go back to @def:two-p-value and look at the "if". You took a world in which the labels make no difference. In that world you counted how often a gap like yours comes up. So $P$ is a chance *inside* that world. It cannot tell you how likely it is that you live there.

It is like rain and wet streets. If it rains, the street is wet with a chance near 100 percent. If the street is wet, it may have rained, or someone has washed a car. The two sentences have the same words and two different answers.

## A thousand recipes {#sec:two-thousand-recipes}

How large can the difference between the two chances be? Let us count in a case where we know the truth.

::: example ex:two-hits (How many hits are false?)
A laboratory tests 1000 recipes for a catalyst. Suppose that 100 of them are better than the old catalyst and that 900 are not. Each is compared with the old one, and a recipe with $P$ below 0.05 is a "hit". The tests are large enough to find 80 of 100 real improvements.

1. Of the 100 good recipes, 80 become hits.
2. Of the 900 others, 5 in 100 become hits by chance. These are 45.
3. Together there are 125 hits, and 45 of them are false. This is 36 percent.

Each hit has a $P$ below 0.05. But more than a third of the hits are wrong (@fig:two-thousand-dots).
:::

::: figure fig:two-thousand-dots {fig=f3-08-thousand-dots width=1}
A thousand recipes, each a small square. Coloured: the 125 hits, of which 80 are real and 45 are not. Pale: the 20 good recipes that the test has missed. Grey: the other 855.
:::

If 500 of the 1000 recipes had been good, there would be 400 real hits and 25 false ones, or 6 percent. The $P$ is the same each time. What you should believe also depends on what was likely before the test, and $P$ does not know about that. This is why a strange claim needs more than one small $P$.

## Twenty tests of nothing {#sec:two-twenty-tests}

A limit of 5 percent means one false alarm in twenty tests, on the average, when nothing is there. @fig:two-twenty-tests shows twenty such tests that a computer made. All forty groups come from one bell. One test has $P = 0.03$.

::: figure fig:two-twenty-tests {fig=f3-08-twenty-tests width=0.9}
The $P$ of twenty tests, each with two groups of five readings from the same bell. The dashed line is the limit at 0.05. Simulated; we show a game with one alarm.
:::

The chance that all twenty stay quiet is $0.95^{20} = 0.36$. So with a chance of 64 percent you get at least one alarm. If you test twenty properties of a new alloy and report only the one with $P = 0.03$, you report the alarm and hide the nineteen. Say how many tests you did. If you want a safe limit for all $m$ tests together, use $0.05/m$ for each one.

The same thing happens when you add readings until $P$ falls below 0.05, or when you leave out one reading after the other. Each new look is another test.

## Not seen is not equal {#sec:two-not-seen}

The second great misreading is about large values. "$P = 0.4$, so there is no difference." @law:two-gap has said it already: a gap that scatter can explain may be real all the same. Two readings in each group hardly ever give a small $P$, unless the gap is many times the scatter. Bad work is not a proof of equality.

Even a perfect test can hide a difference if you ask the wrong question. The next example has 45 samples, more than most tests can offer.

::: example ex:two-milk (Two methods for the fat in milk)
45 samples of human milk were each analysed by two methods. One splits the fat with an enzyme and measures the glycerol, and the other is the old method of Gerber. The results are in g per 100 mL [@possolo2015, example E31].

1. These are pairs. The mean of the 45 differences is $-0.0002$, and their $s$ is 0.087.
2. $u = 0.087/\sqrt{45} = 0.013$, $t = -0.02$, and $P = 0.99$.
3. The range with 95 percent is $\pm 0.026$. On the average the methods agree within about 1 percent of the fat.

May one replace the other? Look at @fig:two-milk-fat first. In the 15 leanest samples the first method is higher by 0.029 in the mean. In the 15 richest it is lower by 0.041. The dots fall in a slant, and the two ends cancel in the mean.
:::

::: figure fig:two-milk-fat {fig=f3-08-milk-fat width=1}
The difference of two methods for 45 samples of milk, against the mean of both. The short lines are the means of the 15 leanest, the 15 middle and the 15 richest samples. Data: [@possolo2015, Exhibit 45].
:::

The test had one question: is the mean difference zero? It gave a good answer to that. A mother with rich milk has another question. Draw the differences before you test their mean.

## Seen is not large {#sec:two-seen-is-not-large}

The third misreading takes a small $P$ for a large effect. Remember that $u$ falls with $\sqrt{N}$. With enough readings any gap gets a small $P$.

Two machines fill bottles with 500 mL, and each scatters by 1 mL. Somebody weighs 2000 bottles from each and finds a gap of 0.1 mL. Then $u = \sqrt{1/2000 + 1/2000} = 0.032$ mL, $t = 3.2$ and $P = 0.002$. The gap is real, and it is two drops in a bottle (@fig:two-big-n-small-gap). Nobody has to repair a machine for that.

::: figure fig:two-big-n-small-gap {fig=f3-08-big-n-small-gap width=1}
Two machines with a gap of 0.1 mL. Left: what single bottles hold. The two bells have 96 percent of their area in common. Right: the means of 2000 bottles with one standard uncertainty to each side, on an axis that is stretched about sixteen times. Computed, with made-up machines.
:::

@fig:two-interval-and-verdict has this case in the first row, and four others. Each has a verdict and a range. The verdict puts cases 2 and 3 in the same box, although case 2 has shown that the gap is small and case 3 has shown nothing at all. The range keeps them apart.

::: figure fig:two-interval-and-verdict {fig=f3-08-interval-and-verdict width=1}
Five comparisons of two filling machines (made-up numbers). The bars are the ranges for 95 percent. In the grey zone, up to 1 mL to each side, a gap would not matter to anybody. The verdict on the right knows only if zero is in the range.
:::

## What to write {#sec:two-what-to-write}

So what do you write into a report? Three things, in this order: the gap with its unit, its range, and what was compared with how many readings. $P$ may stand at the end.

::: remark rem:two-report (A report that can be used)
"With drug 2 the ten patients slept 1.6 h longer per night than with drug 1 (0.7 to 2.5 h with 95 percent; ten pairs, $P = 0.003$)."

Give $P$ as a number and not as "below 0.05". Only for tiny ones, "below 0.001" is enough, for nobody can trust the far tail of a curve so well [@greenland2016, misinterpretation 12].
:::

You may have noticed that this chapter leaves the word "significant" to other people. In statistics it means "$P$ is below the limit that we chose". In plain English it means "important". Most readers hear the second. Leave the word out, and give the number.

And the limit itself? 5 percent is a habit. A $P$ of 0.049 and one of 0.051 say the same thing. For a new element you would ask for much less than 0.05. To decide which of two teas to buy, 0.2 would be enough.

::: check chk:what-the-chance-does-not-say
1. "$P = 0.02$, so the result will be found again in 98 of 100 repetitions." What does 0.02 say in truth?
2. A test of a new filter gives $P = 0.30$, and the range of the gap is $-2$ to $+7$ mg/L. A gap of 5 mg/L would be a great success. What do you report?
3. In a laboratory 14 of 20 new recipes are good. The test finds 80 of 100 good ones and raises 5 false alarms in 100. About how many hits do you expect, and how many of them are false?
4. You have tested ten metals in water for a gap, and one has $P = 0.03$. Which limit would be safe for all ten together?
:::

A wide range is the worst result of an experiment, because it leaves everything open. Could we have known before the first reading that it would be so wide?
