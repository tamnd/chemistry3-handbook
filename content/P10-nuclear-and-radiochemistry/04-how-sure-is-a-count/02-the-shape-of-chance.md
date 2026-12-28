---
title: The shape of chance
---

"About three, up or down" is good enough for many days. But some questions need more. How often does a source with a mean of four show nothing at all? If you saw nothing, how strong may the source still be? For such questions we need the chance of *each* count, not only the width of the whole hill.

## Many boxes, few hits {#sec:sur-many-chances}

Take a box of raisin buns. The baker mixed 1000 raisins into dough for 250 buns, so the mean is four raisins in a bun. Nobody placed them. One bun has seven, another has one, and now and then a customer comes back with a bun that has none. A counter meets the same situation. Millions of atoms could decay in this minute, each with a tiny chance, and on the average four of them do.

::: figure fig:sur-rare-chances {fig=p10-04-rare-chances-add-up width=1}
Four fields of 100 boxes, simulated. In each box a click has the chance 4 in 100. The fields hold 3, 7, 3 and 5 clicks.
:::

What matters is only this: many places where something could happen, a tiny chance at each, and no place that knows of another. Then the chance of each count follows from the mean and from nothing else. It does not matter if the mean of 4 came from a million atoms or from a million million.

Volume F1 derives the formula by counting the ways (@der:cha-rare). Here is a second road to it. It is shorter, and you can walk it with a pocket calculator.

::: derivation der:sur-steps (From none to one to two) {lean="none: a limit and a ratio, given in words; the formula is that of F1"}
*We need:* a minute cut into $N$ thin slices, each with a click of the chance $m/N$, where $m$ is the mean.

1. *None.* Each slice must stay empty. The chance is $(1 - m/N)^N$. For thin enough slices this becomes $e^{-m}$. For $m = 4$ and a thousand slices it is 0.0182, and $e^{-4}$ is 0.0183.
2. *One more.* Take a minute with $n - 1$ clicks. Put one more click into any of the empty slices. For thin slices there are about $N$ of them, and each costs the factor $m/N$. Together that is a factor $m$.
3. But now each minute with $n$ clicks was made $n$ times, since any of its clicks could have been the last one that we put in. So divide by $n$:
$$ P(n) = \frac{m}{n}\, P(n-1) . $$ {#eq:sur-next}
4. Go up step by step from $P(0) = e^{-m}$. After $n$ steps you have
$$ P(n) = \frac{m^n}{n!}\, e^{-m} . $$ {#eq:sur-poisson}

*What it says.* As long as $n$ is smaller than the mean, each step makes the chance larger. Beyond the mean each step makes it smaller. The top of the hill lies at the mean.
:::

This is the Poisson distribution, the same as in @eq:cha-poisson. One mean, and all chances are fixed.

## A mean of four {#sec:sur-mean-of-four}

::: example ex:sur-mean-of-four (How often is it silent?)
*The question.* The mean is 4 clicks in a minute. In how many of the minutes is there no click, and in how many are there exactly four?

*None.* $P(0) = e^{-4} = 0.0183$, or 1.8 percent. That is about one minute in an hour.

*Up the hill.* Multiply by $4/1$, then by $4/2$, by $4/3$ and by $4/4$:

| Clicks | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: | --: |
| Chance, percent | 1.8 | 7.3 | 14.7 | 19.5 | 19.5 | 15.6 | 10.4 | 6.0 | 3.0 |

*Exactly four:* 19.5 percent. Four out of five minutes show something else than the mean.

*Look back.* The last step up was by $4/4 = 1$. So 3 clicks are as likely as 4. You may not have guessed this, and the table shows it at once. The nine chances add up to 97.9 percent, and the rest are larger counts.
:::

::: figure fig:sur-shape {fig=p10-04-shape-for-a-mean width=1 interactive=shape-for-a-mean}
The chance of each count for a mean of 4, computed with @eq:sur-poisson. The dark bars lie within one root of the mean, from 2 to 6. In the moving figure you choose the mean.
:::

Look at the shape. It is not even. On the left the hill ends at zero, because nobody can count less than nothing. On the right a thin tail goes on. A minute with 9 or more clicks comes in two percent of the cases. If somebody shows you only this one minute, you will believe in a strong source.

## When a bell will do {#sec:sur-bell}

For a mean of 400 nobody wants to climb 400 steps. Luckily there is no need. When the mean grows, the hill moves away from the wall at zero and gets even, and a bell curve with the spread $\sqrt{m}$ takes its place (@sec:cha-bell-ends).

::: figure fig:sur-bell {fig=p10-04-bell-over-bars width=1}
The chances for a mean of 4 and for a mean of 40, as bars. The line is a bell curve with the same mean and the spread $\sqrt{m}$. Computed.
:::

For a mean of 4 the bell is a poor friend. It gives a chance also to counts below zero. For a mean of 40 bars and bell can hardly be told apart in the figure. A common rule says: from about 25 on, use the bell. Then you may also use its shares. About 68 percent of all counts lie within one root of the mean, and 95 percent within two.

For the first of these shares we checked how good it is. For a mean of 40, the counts from 34 to 46 come in 70 percent of the minutes. For a mean of 4, the counts from 2 to 6 come in 80 percent. Whole numbers do not fit neatly into a smooth range, so some percent of difference stay.

## Nothing came. What now? {#sec:sur-none-seen}

You counted, and there was no click. The rule of the root would give $0 \pm 0$. That reads as "surely nothing", and it is nonsense. *A single minute without a click does not show that there is no source.* The rule fails here because it put the count in place of the mean, and that works only when both are large.

So turn the question round. Ask of each possible mean how often it would stay silent.

::: figure fig:sur-nothing-came {fig=p10-04-nothing-came width=1}
The chance to see no click at all against the mean, $e^{-m}$. At a mean of 3 it is 5 percent.
:::

::: example ex:sur-none-seen (Three were expected)
*The question.* A source should give 3 clicks in the time of the measurement. How often is there none? And what follows when you have seen none?

*The chance.* $P(0) = e^{-3} = 0.0498$. In 5 percent of the cases nothing comes.

*Turned round.* If the mean were larger than 3, a silent measurement would be rarer than 5 percent. So we say: "The mean is below 3, and I am wrong in at most one case out of twenty." If you had counted for ten minutes, the rate is below 0.3 per minute.

*Look back.* This holds for all rare events. A machine presses tablets, and in 300 of them the test finds no broken one. How many percent are broken? Perhaps none, but it may well be up to $3/300$, one percent. Nobody who tested 300 may promise more.
:::

"Three divided by the number of trials" is a rule worth keeping. You can use it for a new medicine that was given to 300 people without a certain side effect, or for a bridge that has stood for 30 years.

::: figure fig:sur-check-chance {fig=p10-04-check-what-chance width=1}
For the check questions. The chances of the counts from 0 to 7 for one mean, computed.
:::

::: check chk:sur-the-shape-of-chance
1. In @fig:sur-check-chance two neighbours are equally high. What is the mean? Use @eq:sur-next.
2. Read from the same figure how often you see no click, and how often at most one.
3. The mean is 1. Compute the chances of 0, 1 and 2 with three steps.
4. A counter was silent for 20 minutes. Which rate can you exclude?
:::
