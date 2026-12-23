---
title: How many readings?
---

Suppose that two methods do differ, and that the gap is as large as the scatter $s$ of one reading. You make two readings with each method. How often will you find a $P$ below 0.05? In 10 of 100 such experiments. With five readings each it is 29 of 100. Most people who work like this end with a wide range and write "no difference found". They could have known it before they began.

## Three numbers before the first {#sec:two-three-numbers}

You need three numbers for a plan.

- *The gap that matters.* It is not the gap that you hope for. It is the smallest one that would make you act: change the method, reject the batch, look for a new gas.
- *The scatter $s$ of one reading.* You take it from old readings of the same kind, or you make some first.
- *The risk.* Which false alarms do you accept, and how often may you miss a gap that is there? Many people take 5 in 100 for the first and 20 in 100 for the second.

::: derivation der:two-plan (The number of readings for a gap) {lean="none: two numbers from the table of the bell and one step of algebra"}
1. You will call a gap real if it is larger than $1.96\,u$. This is the limit of the bell for 5 false alarms in 100.
2. The gap that you find scatters around the true gap, with the width $u$. If the true gap is $1.96\,u$, half of the experiments miss it. To be above the limit in 80 of 100 cases, the true gap must lie another $0.84\,u$ further out. So
$$ \text{gap} = (\qty{1.96}{} + \qty{0.84}{})\,u = \qty{2.80}{}\,u. $$
3. Two groups of $N$ readings with the same $s$ have $u = s\sqrt{2/N}$.
4. Put this in, and solve for $N$:
$$ N = 2 \cdot \qty{2.80}{}^2 \left(\frac{s}{\text{gap}}\right)^2 \approx 16 \left(\frac{s}{\text{gap}}\right)^2 \text{ for each group.} $$ {#eq:two-plan}
5. In pairs there is one list with $u = s_\mathrm{diff}/\sqrt{N}$, and the 2 in front goes away:
$$ N \approx 8 \left(\frac{s_\mathrm{diff}}{\text{gap}}\right)^2 \text{ pairs.} $$ {#eq:two-plan-pairs}
:::

The first two steps are easier to see than to read. In @fig:two-plan-two-bells one limit cuts both bells, and you must push the lower one so far that only 20 of 100 stay on the wrong side.

::: figure fig:two-plan-two-bells {fig=f3-08-plan-two-bells width=0.95}
The gap that you find, in a world without a gap (above) and in a world with a gap of $2.80\,u$ (below). The limit cuts 5 of 100 from the upper bell, half of them at each end, and 20 of 100 from the lower one.
:::

The derivation uses the bell, and you will use $t$. This costs one or two readings more. @fig:two-how-many-readings and the table have the exact numbers for two groups:

| gap divided by $s$ | 2 | 1.5 | 1 | 0.75 | 0.5 | 0.25 |
| ------------------------------ | ------ | ------ | ------ | ------ | ------ | ------ |
| readings in each group | 6 | 9 | 17 | 29 | 64 | 253 |

The number to keep in your head is 16. A gap as large as $s$ takes about 16 readings in each group, and half the gap takes four times as many.

::: figure fig:two-how-many-readings {fig=f3-08-how-many-readings width=0.95 interactive=found-of-hundred}
How many readings each group needs to show a gap in 80 of 100 experiments, with a limit of 5 percent. The dots are the numbers of the table. Both axes are stretched for small numbers, so that each step is a doubling.
:::

::: example ex:two-plan (Two methods for iron in water)
A new method for iron in river water is cheaper than the old one. A gap of 0.2 mg/L would matter. The rivers differ, and results from one river to the next scatter by $s = 0.4$ mg/L.

1. *Two groups.* Different samples for each method: $N = 16 \cdot (0.4/0.2)^2 = 64$ for each group. This is 128 analyses.
2. *Pairs.* Split each sample and use both methods on it. From a first trial we know that the differences scatter by $s_\mathrm{diff} = 0.15$ mg/L. Then $N = 8 \cdot (0.15/0.2)^2 = 4.5$, so five pairs, and with two more for the $t$ we take seven. This is 14 analyses.

The question is the same and the answer is as good. The pairs save 114 analyses.
:::

There are three ways to a better plan, and more readings are the most expensive one. If you halve $s$ with a better method, it is worth as much as four times the readings. If you take pairs, the scatter between the samples is gone. Only then think of a larger $N$.

The plan is only as good as its $s$. By @eq:sca-s-of-s, an $s$ from five old readings is uncertain by about 35 percent. $N$ goes with the square, so it can be wrong by 70 percent. Plan generously.

## Until it works {#sec:two-until-it-works}

"The first five readings gave $P = 0.09$. So we took some more until it was clear." It sounds like careful work, and it is a machine for false alarms.

We let a computer do it 20,000 times, with two groups from one bell, where there is nothing to find. It starts with five readings in each group. Then it adds one to each, tests again, and stops as soon as $P$ is below 0.05. After five readings there are 5 false alarms in 100, as promised. If one goes on up to ten, there are 12. Up to fifty there are 27 (@fig:two-until-it-works).

::: figure fig:two-until-it-works {fig=f3-08-until-it-works width=0.9}
How many of 100 experiments have raised a false alarm, if you test after each new pair of readings and stop at the first $P$ below 0.05. The dashed line is what a single test promises. Simulated, 20,000 experiments.
:::

So fix $N$ before you start, and test once. If the range is too wide in the end, say so, and plan a new experiment. The first one has told you the $s$ for it.

## One page before the first reading {#sec:two-one-page}

A plan fits on one page of a notebook, as in @fig:two-plan-before. It has the question, the gap that matters, and $s$ with its source. Then come the pairs or groups, $N$, the order by lot and the test. It also says what you will do with a reading that looks wrong. The date is the most important line. It shows that you chose the test before you knew which one would please you.

::: figure fig:two-plan-before {fig=f3-08-plan-before width=0.85}
A page of a notebook, written before the first reading. The plan is the one of @ex:two-plan.
:::

Which test goes with which question? @fig:two-question-to-test has the way. This chapter covers three of its ends. For three groups or more, do not test each pair of groups. With five groups there are ten pairs, and you have read what ten tests do. Chapter 11 has one test for all of them.

::: figure fig:two-question-to-test {fig=f3-08-question-to-test width=1}
From the question to the test. $\nu$ is the number of degrees of freedom.
:::

And Rayleigh? Could he have saved work? His gap was 10.6 mg and the $s$ of the worse source 1.4 mg. For a gap of 7.7 $s$ the table has no column. Three fillings of each kind would have been enough to see it. We tried: take any three of his eight and any three of his seven. There are 1960 ways to do that, and each one gives $P$ below 0.05. But a $P$ was not what he needed. He had to find out what the gap was made of. So he changed one thing after the other: the compound that gave the nitrogen, and the way to take the oxygen out of the air [@rayleigh1894]. Each change was a new question. Most of his fifteen fillings answer those, and not the question if there is a gap.

::: check chk:how-many-readings
1. One reading scatters by 0.3 mg, and a gap of 0.2 mg would matter. How many readings does each group need?
2. A new balance has half the scatter. What happens to $N$?
3. A friend has eight readings in each group and $P = 0.07$. She adds four to each and gets $P = 0.04$. What should she write?
4. Which end of @fig:two-question-to-test fits? (a) Water from eight rivers, above and below a factory. (b) Twelve tablets, with 500 mg on the label. (c) Three laboratories analyse one powder, five times each.
:::
