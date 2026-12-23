---
title: One value from many
---

The parcels have come back, and somebody has to write one number on the paper. Which? For the tablets we have eleven means, from 103 to 204 mg/kg. @fig:man-ways-to-a-common-value compares three ways to make one number of them.

::: figure fig:man-ways-to-a-common-value {fig=f3-11-ways-to-a-common-value width=1}
Three common values for the iodine in the tablets. The mean and the median use all eleven laboratories. For the mean with votes each of the nine laboratories with three results has a vote after its own $s$. Its stated uncertainty, 0.4, is smaller than the dot. The band is the certified value. Computed from [@phillips2016, Table 2].
:::

*The mean* is 135 mg/kg. L137 pulls it up. *The median* (@def:odd-median) is 131, a hair away from the certified value. In a trial with houses that nobody knows, the median is a good first choice.

*The mean with votes* sounds like the best idea of all. Some laboratories repeat much better than others. Should they not have more to say? We gave each laboratory a vote after the uncertainty of its mean, $s/\sqrt{3}$, and found 140.4 ± 0.4 mg/kg. That is the worst of the three. It lies 9.5 mg/kg from the certified value, and it says that it is sure to 0.4.

You can guess who did it. L118 with its $s$ of 1.0 has 53 of 100 votes. The recipe gives the loudest voice to whoever repeats best, and that is not the same as being right. So before we use votes, we should know what they need.

## Votes that are earned {#sec:man-votes}

Suppose now that the uncertainties are honest: each $u$ contains everything that can go wrong in its house. Then unequal votes are the best thing that you can do.

::: derivation der:man-weights (The best votes for two values)
We have two values $x_1$ and $x_2$ of the same thing, with the standard uncertainties $u_1$ and $u_2$. Their errors do not depend on each other. The first value gets the share $q$ of the votes, and the second gets the rest, $1-q$.

1. The common value is $\bar{x} = q\,x_1 + (1-q)\,x_2$.
2. Each error comes in with its share, and squares add:
$$ u^2 = q^2u_1^2 + (1-q)^2u_2^2. $$
3. Sort by powers of $q$: $u^2 = (u_1^2+u_2^2)\,q^2 - 2u_2^2\,q + u_2^2$. Complete the square:
$$ u^2 = (u_1^2+u_2^2)\left(q - \frac{u_2^2}{u_1^2+u_2^2}\right)^2 + \frac{u_1^2u_2^2}{u_1^2+u_2^2}. $$
4. A square is never below zero. So the smallest $u$ is there where the bracket is zero, at $q = u_2^2/(u_1^2+u_2^2)$. Then the votes stand as
$$ q : (1-q) = u_2^2 : u_1^2 = \frac{1}{u_1^2} : \frac{1}{u_2^2}. $$
5. What is left is the last term, and if you turn it over it is a plain sum:
$$ \frac{1}{u^2} = \frac{1}{u_1^2}+\frac{1}{u_2^2}. $$ {#eq:man-join}
:::

::: lean der:man-weights
**A computer checked this.** Lean checked it for any number of values. Votes in proportion to $1/u_i^2$ give the smallest uncertainty, and any other votes give a larger one. Two things went in as they are: the uncertainties are honest, and no two errors depend on each other.
:::

For more than two values you join the first two, then the third, and so on. Each value has the weight $w_i = 1/u_i^2$, the same weight that a point of a line has in @eq:fit-weights, and
$$ \bar{x} = \frac{\sum w_i x_i}{\sum w_i}, \qquad u = \frac{1}{\sqrt{\sum w_i}}. $$ {#eq:man-weighted-mean}

::: definition def:man-weighted-mean (Weighted mean) {lean="none: a definition, with nothing to prove"}
The **weighted mean** of several values is their mean with unequal votes, $\sum w_ix_i/\sum w_i$. For values with uncertainties the weight is $w_i = 1/u_i^2$. If all weights are equal, it is the plain mean.
:::

::: example ex:man-weights (Two balances)
One method gives 10.0(1) g and another 10.4(2) g for the same thing. What is the common value?

The second uncertainty is twice the first, so the second value has a quarter of the weight. The votes are 4 and 1:
$$ \bar{x} = \frac{4\times \qty{10.0}{} + 1\times \qty{10.4}{}}{5} = \qty{10.08}{g}. $$
The uncertainty comes from @eq:man-join: $1/0.1^2 + 1/0.2^2 = 125$, and $1/\sqrt{125} = 0.09$ g. We write 10.08(9) g.

Does it make sense? The result lies near the better value. Its uncertainty is a little smaller than the better one of the two. The poor value has helped, but not much. And the two do agree: they are 0.4 apart, and the uncertainty of this gap is $\sqrt{0.1^2+0.2^2} = 0.22$ g.
:::

What if you choose other votes? @fig:man-best-votes has the uncertainty for each choice. Near its lowest point the curve is flat, so votes that are a little wrong do little harm.

::: figure fig:man-best-votes {fig=f3-11-best-votes width=1}
The two balances of @ex:man-weights with every possible share of the votes. The lowest point lies at 0.8, which is four votes to one.
:::

## Six institutes {#sec:man-six-institutes}

Who has honest uncertainties, if not the national institutes for measurement? Some years ago six of them measured the same mud. In it was a trace of an industrial substance with the short name PCB 28. Each institute gave its value and its own standard uncertainty, in µg in 1 kg [@possolo2015, example E10]. The values are in @fig:man-pcb-institutes.

::: figure fig:man-pcb-institutes {fig=f3-11-pcb-institutes width=1}
Six national institutes and one substance in one mud. The bars reach one standard uncertainty to each side. The line with the narrow band is their weighted mean with its uncertainty. Data: [@possolo2015, Exhibit 13].
:::

Something is wrong here. NMIJ says 31.9 ± 0.4 and NRC says 35.8 ± 0.4. The gap is 3.9, and its uncertainty is not even 0.6. The two cannot both be right within their own bars. @fig:man-votes shows the votes, and the two institutes with the smallest bars have most of them.

::: figure fig:man-votes {fig=f3-11-votes width=1}
The votes of the six institutes, as widths. Each has a share in proportion to $1/u^2$. Computed from [@possolo2015, Exhibit 13].
:::

How do you see such a case when you have only the numbers? Measure each distance from the common value in units of its own $u$. If the $u$ is honest, the square of this number is about 1 for a typical value. So add up the squares of all $N$ values,
$$ \chi^2 = \sum \left(\frac{x_i-\bar{x}}{u_i}\right)^2, $$ {#eq:man-chi}
and the sum should be near $N-1$. (It is one less than $N$ for the reason that you know from @sec:sca-one-less. The common value was made from the same numbers.) The sign is the Greek letter chi, and the sum is called *[chi squared]{.idx}*.

::: definition def:man-birge (Birge ratio) {lean="none: a definition, with nothing to prove"}
The *[Birge ratio]{.idx}* of $N$ values with the uncertainties $u_i$ is
$$ R_\mathrm{B} = \sqrt{\frac{\chi^2}{N-1}}. $$ {#eq:man-birge}
It says how many times the values scatter more than their own uncertainties allow. Near 1 the uncertainties fit the scatter.
:::

For equal bars you can see this at once. If all $u_i$ are the same $u$, then $R_\mathrm{B}$ is $s/u$, the scatter that you see divided by the scatter that was promised. In @fig:man-birge-by-eye you can train your eye. In the first set the bars are long and the dots hardly differ. That should make you wonder too. Perhaps the uncertainties are too careful, or the laboratories knew each other's values.

::: figure fig:man-birge-by-eye {fig=f3-11-birge-by-eye width=1}
Three sets of six values with their bars. Left: they scatter less than the bars say. In the middle: the bars are honest. Right: the six institutes of @fig:man-pcb-institutes. The first two sets are made up.
:::

::: example ex:man-pcb (Are the six bars honest?)
The six values in µg/kg are 34.30(1.03), 32.90(69), 34.53(83), 32.42(29), 31.90(40) and 35.80(38).

*The common value.* The weights $1/u^2$ are 0.94, 2.10, 1.45, 11.89, 6.25 and 6.93, together 29.6. The weighted mean is 33.30, and its uncertainty is $1/\sqrt{29.6} = 0.18$.

*The squares.* The distances in units of $u$ are 0.97, $-0.58$, 1.48, $-3.03$, $-3.50$ and 6.58. Their squares are 0.9, 0.3, 2.2, 9.2, 12.2 and 43.3. The sum is $\chi^2 = 68$.

*The ratio.* For six values we expect about 5. So $R_\mathrm{B} = \sqrt{68/5} = 3.7$.

The values scatter nearly four times as much as their bars allow. So 33.30(18) is a wrong statement, although each step to it was right.
:::

## What to do when the bars are too short {#sec:man-extra-scatter}

The institutes are careful, and still something is missing in their uncertainties. You know what it looks like: an error that each house has for itself and does not see. In the trial with the tablets it was $s_\mathrm{L}$. Here nobody can say what it is. The guide of NIST calls it *[dark uncertainty]{.idx}* [@possolo2015, page 43].

If you cannot find it, you can at least give it a size. Add the same extra scatter $s_\mathrm{L}$ to every institute, as squares: $u_i^2 + s_\mathrm{L}^2$ in place of $u_i^2$. Make it larger until the six agree, that is, until $\chi^2$ has come down to $N-1$. @fig:man-extra-scatter lets you do this by hand.

::: figure fig:man-extra-scatter {fig=f3-11-extra-scatter width=1 interactive=extra-scatter}
The six institutes, before and after. Left: the bars as stated. Right: with an extra scatter of 1.4 µg/kg for each of them, and now $\chi^2$ is 5. Computed from [@possolo2015, Exhibit 13].
:::

With 1.4 µg/kg the common value moves to 33.6 and its uncertainty grows to 0.6. NIST finds the extra scatter by another recipe and reports 33.6 with an uncertainty of 0.75 [@possolo2015, page 43]. The two recipes agree on the value. They differ on the uncertainty, because six laboratories are few to find a scatter from (@sec:sca-scatter-of-s).

Something else happened on the way. Look at the votes. As stated, NIST had 40 of 100 votes. With the extra scatter it has 19, and all six are nearly equal. The more the houses differ, the less it matters how well each one repeats. That is what went wrong with the tablets at the start of this section. There the $s$ of each laboratory knew only the inside, and with L137 in the trial $s_\mathrm{L}$ was four times as large.

| What you know about the values | What you take |
| ------------------------------ | ------------- |
| nothing about their uncertainties, and one may be wild | the median |
| all were made in the same way | the plain mean |
| honest uncertainties, and $R_\mathrm{B}$ is near 1 | the weighted mean |
| uncertainties, but $R_\mathrm{B}$ is far above 1 | look for the cause; then the weighted mean with an extra scatter |

::: check chk:one-value-from-many
1. Join 20.0(3) and 21.0(3). What are the votes, the common value and its uncertainty?
2. A third value has ten times the uncertainty of the best one. How much does it change the common value?
3. Four values give $\chi^2 = 3.1$. Find $R_\mathrm{B}$. What do you say about the bars?
4. In the trial with the tablets the nine weighted values give $R_\mathrm{B} = 18$. What does that say about $s/\sqrt{3}$ as an uncertainty?
:::
