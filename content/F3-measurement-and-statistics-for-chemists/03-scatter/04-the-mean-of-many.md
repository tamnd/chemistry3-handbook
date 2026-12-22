---
title: The mean of many
---

You voted at the start of this chapter. Four people weigh one coin, 25 times each, and compare their means. Let us work it out, and begin with something smaller than a mean: a sum of two readings.

## Squares add {#sec:sca-squares-add}

Weigh two bags of sugar, one after the other, and add the two readings. Each reading has its own error. The first may be 3 g too high and the second 4 g too low. Then the sum is only 1 g too low. Another time both are too high, and the sum is 7 g off. What is typical?

::: derivation der:sca-sum (The scatter of a sum)
Let $e_1$ be the distance of the first reading from its true mean, and $e_2$ that of the second. Their mean squares are $s_1^2$ and $s_2^2$, and neither reading knows of the other.

1. The sum of the two readings is $e_1 + e_2$ away from its true mean.
2. The square of this distance is
$$ (e_1 + e_2)^2 = e_1^2 + e_2^2 + 2\,e_1 e_2. $$
3. Repeat the two weighings many times and take the mean of each term. The first two give $s_1^2$ and $s_2^2$.
4. What about the product? @fig:sca-products-cancel shows that it can be positive or negative. Pick all the cases with one value of $e_1$, say 3 g. In these cases $e_2$ is as free as always, so its mean is zero. The mean of $e_1 e_2$ is then 3 g times zero. This holds for each value of $e_1$, so the mean of the product is zero.
5. What is left is
$$ s_\mathrm{sum}^2 = s_1^2 + s_2^2. $$ {#eq:sca-squares-add}
:::

::: figure fig:sca-products-cancel {fig=f3-03-products-cancel width=0.9}
Why the product drops out. Each reading is a little too high or a little too low, so there are four cases. In two of them the product of the errors is positive, and in two it is negative. When the readings do not depend on each other, all four are equally likely.
:::

This is the reason for the squares in the standard deviation. Two scatters of 3 g and 4 g give a sum with a scatter of $\sqrt{3^2 + 4^2} = 5$ g, and not of 7 g. Errors that do not know of each other often cancel in part, and @fig:sca-square-corner draws them as two sides of a square corner. Chapter 6 makes a whole method out of this line.

::: figure fig:sca-square-corner {fig=f3-03-square-corner width=0.85}
Two ways to put scatters of 3 g and 4 g together. End to end they give 7 g, and this is right only if the two errors always go the same way. At a right angle they give 5 g, by the law of Pythagoras, and this is right if neither error knows of the other.
:::

Look at step 4 again, because the result depends on it. If a high first reading makes a high second reading more likely, the product does not average to zero, and the rule is wrong.

## From the sum to the mean {#sec:sca-sum-to-mean}

::: derivation der:sca-mean-of-many (The scatter of a mean)
Take $N$ readings that do not depend on each other. All have the same standard deviation $s$.

1. Add them one after the other. By @eq:sca-squares-add each one adds $s^2$ to the square of the scatter, so for the sum of all $N$ it is $N s^2$.
2. The sum therefore scatters by $\sqrt{N}\,s$. It grows more slowly than the sum itself.
3. The mean is the sum divided by $N$, and its distances from the true mean are divided by $N$ too:
$$ \frac{\sqrt{N}\,s}{N} = \frac{s}{\sqrt{N}}. $$
:::

::: lean der:sca-mean-of-many
**A computer checked this.** Lean checked this for any number of readings: if each one scatters by $s$ and no two of them depend on each other, their mean scatters by $s/\sqrt{N}$. It also checked @eq:sca-squares-add for readings that do not scatter alike. That the readings do not depend on each other went in as it is. When a balance drifts, they do, and the statement says nothing.
:::

::: law law:sca-mean-of-many (The mean of many readings) {evidence=xp:sca-groups-of-four lean="none: an empirical law for real readings; the step from the assumption to the root is der:sca-mean-of-many"}
The mean of $N$ readings that do not depend on each other scatters less than one reading, by $\sqrt{N}$. Its standard uncertainty is
$$ u(\bar{x}) = \frac{s}{\sqrt{N}}, $$ {#eq:sca-mean-of-many}
the **standard deviation of the mean**. Repeating does nothing against an error that is the same each time.
:::

In many books $s/\sqrt{N}$ is called the [standard error]{.idx}. We avoid the name, because it is not an error that anybody made.

So this is the answer to the vote. With 25 weighings each, the four means scatter by one fifth of what single weighings do, since $\sqrt{25} = 5$.

Does the rod agree?

::: experiment xp:sca-groups-of-four (The rod in groups of four)
Take the 100 results of the rod [@youden1984, Table 6] spot after spot, and make 25 groups of four. The law foretells a scatter of $0.00304/\sqrt{4} = 0.0015$ percent for the means of the groups. The 25 means in @fig:sca-means-of-four have a standard deviation of 0.0013 percent.
:::

::: figure fig:sca-means-of-four {fig=f3-03-means-of-four width=0.9}
Means scatter less. Top: the 100 results of the rod. Bottom: the same results in 25 groups of four, in the order of the table, with one dot for the mean of each group. Data: [@youden1984, Table 6].
:::

That is close, and 25 values cannot tell you more exactly, as the next section shows.

Do not mix up the two numbers. The standard deviation $s$ says how far the next single reading may lie from the mean. More readings do not make it smaller. They only tell you its value better. The standard deviation of the mean says how far your mean may lie from the mean of endless readings, and it shrinks.

## The price of a digit {#sec:sca-price}

::: example ex:sca-mean (How many analyses?)
One analysis of the rod scatters by \qty{0.003}{%}. How many do you need for a mean that is good to \qty{0.001}{%}?

Solve @eq:sca-mean-of-many for $N$:
$$ N = \left(\frac{\qty{0.003}{%}}{\qty{0.001}{%}}\right)^2 = \qty{9}{}. $$
Nine analyses. For a mean good to 0.0003 percent, ten times better than one analysis, you need a hundred. Read both from the line in @fig:sca-root-of-n.
:::

::: figure fig:sca-root-of-n {fig=f3-03-root-of-n width=0.8}
The scatter of a mean falls as the root of the number of readings. The line is $s/\sqrt{N}$ for the rod. The dots are the standard deviations found in its 100 results, taken in groups of 1, 2, 4, 5 and 10. Both axes are logarithmic. Data: [@youden1984, Table 6].
:::

On the logarithmic axes of @fig:sca-root-of-n the law is a straight line. It falls by one power of ten while $N$ grows by two. Four times the work halves the scatter. A hundred times the work gives one more digit, as @fig:sca-price-of-a-digit shows. The first few repeats are cheap and useful. After ten or so it is often better to look for a method that scatters less.

::: figure fig:sca-price-of-a-digit {fig=f3-03-price-of-a-digit width=0.9}
What one more digit costs. Each square stands for one reading. One reading has the scatter $s$, and the mean of 100 has a tenth of it. The next digit would need 100 such fields.
:::

## A mean settles {#sec:sca-settle}

Now watch it happen. @fig:sca-running-mean takes the results one after the other and gives the mean of all results so far. The first one was 0.076 percent, much too high. After four results the mean is 0.070, and after twenty it is 0.0677.

::: figure fig:sca-running-mean {fig=f3-03-running-mean width=1 interactive=running-mean}
The mean of the first $N$ results, spot after spot. The dots are the single results. The band reaches from $s/\sqrt{N}$ below the mean of all 100 to $s/\sqrt{N}$ above it, so the line has to end in its centre. Data: [@youden1984, Table 6].
:::

How did the mean get rid of the high first result? You might think that low results came later to pay for it. They did not have to. The results after it scatter round 0.068 as if nothing had happened. The 0.076 is still in the sum. It has only been thinned out, first among four and then among a hundred.

The lone 0.082 comes as number 74. It lifts the mean by 0.0002 percent and pushes the line out of the band for one step. A far result does less harm to a mean of 74 than to a mean of four.

The line is outside the band eight times in all, most of them at the start. For a single mean the chance to lie outside is about one in three. But the dots of this line are not 100 separate means. Each one carries all the results before it, and the last one is the centre of the band. So the line can stay outside for a while at the start, and at the end it has to come in.

::: check chk:the-mean-of-many
1. A pipette scatters by 0.12 mL for one filling. By how much does the mean of 16 fillings scatter?
2. The mean of 5 readings is not good enough, and its scatter has to be halved. How many readings do you need in all?
3. You weigh a flask empty and then full, and take the difference. Each weighing scatters by 0.02 g. By how much does the difference scatter? A minus in front of $e_2$ changes less than you may think.
4. Someone says: "I took 50 readings, so my $s$ is small." What is wrong with this sentence?
:::

Everything here rests on one number, $s$, and we got it from the readings themselves. With 100 of them that sounds safe. How safe is it with three?
