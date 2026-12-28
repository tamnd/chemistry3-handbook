---
title: Five Groups and Two Bottles
---

## One chart for ten numbers {#sec:vad-one-chart}

Each group measured two bottles. *Can one picture show who was unlucky and who had a wrong standard?*

Draw a square. To the right goes the answer for drink A, and upwards the answer for drink B. Each group is one dot. Then draw the two means as lines. They cut the square into four fields (@fig:vad-two-bottles).

::: figure fig:vad-two-bottles {fig=a3-13-two-bottles-one-chart width=1}
The five groups in a chart of two samples. The crossing lines are the means, 64.6 and 64.5 mg/L. The slanted line goes through the point where they cross, at 45°. Data of [@harcher2025].
:::

What would pure luck do? Luck throws a coin for each bottle. High on A would say nothing about B. The dots would fall into all four fields, in a round cloud.

What would a wrong standard do? A standard that is too weak makes both answers too high. A strong one makes both too low. So the dot moves *along the slanted line*, up to the right or down to the left.

Each dot has done both things. Look at the groups 4 and 5 at the top right and at group 1 at the bottom left: they lie near the slanted line, far from the middle. Group 2 lies far off the line. It is low on A and above the mean on B.

This chart is due to W. J. Youden, and Harvey's textbook works through it [@harveyac21]. Its idea is simple. *Two samples that are nearly alike, one measurement of each, and many people.*

::: figure fig:vad-clouds {fig=a3-13-clouds-round-and-long interactive=bias-and-scatter width=1}
Three clouds with 40 model groups each. Left: only scatter inside a group. Middle: both. Right: groups that differ much from each other and work evenly.
:::

## Two numbers from the cloud {#sec:vad-two-numbers}

A cloud has a length along the slanted line and a width across it. The width shows nothing but luck. *Can we get two honest numbers out of it?*

Take the sum and the difference for each group: $T = A + B$ and $D = A - B$. In the difference everything that a group brings to both bottles falls out. In the sum it stands twice.

::: law law:vad-two-samples (What two samples tell) {evidence=lab:vad-five-groups lean="none: the rule that variances add, applied to a sum and a difference"}
Many groups measure two samples that are nearly alike, once each. The scatter inside a group is the same for both samples, and a group shifts both samples by the same amount. Then
$$ s_\text{in} = \frac{s_D}{\sqrt 2} , \qquad s_\text{between}^2 = \frac{s_T^2 - s_D^2}{4} . $$ {#eq:vad-two-samples}
If the second number comes out negative, the data show no difference between the groups.
:::

::: derivation der:vad-two-samples (Why the shift falls out) {lean="none: a sum of independent parts, with variances that add"}
**Step 1.** Write each answer as a sum of three parts. The group has a shift $g$, and each answer has its own luck $e$. So $A = \mu_A + g + e_A$ and $B = \mu_B + g + e_B$.

**Step 2.** The difference is $D = \mu_A - \mu_B + e_A - e_B$. The shift is gone. Two independent pieces of luck are left. Their variances add, also in a difference, so $s_D^2 = 2 s_\text{in}^2$.

**Step 3.** The sum is $T = \mu_A + \mu_B + 2g + e_A + e_B$. The shift stands there twice, and its variance is counted four times: $s_T^2 = 4 s_\text{between}^2 + 2 s_\text{in}^2$.

**Step 4.** Take step 2 from step 3: $s_T^2 - s_D^2 = 4 s_\text{between}^2$.
:::

::: example ex:vad-two-bottles (The five groups by hand)
@fig:vad-sums has the sums and the differences. Their standard deviations are $s_T = 5.60$ and $s_D = 3.13$ mg/L.

*Inside a group:* $3.13/\sqrt 2 = 2.2$ mg/L.

*Between groups:* $\sqrt{(5.60^2 - 3.13^2)/4} = \sqrt{5.39} = 2.3$ mg/L.

*One answer of one group, as a stranger sees it:* $\sqrt{2.2^2 + 2.3^2} = 3.2$ mg/L.

So the two kinds of scatter are about equally large. A group that repeats its work ten times makes the first one small. It cannot touch the second one.
:::

::: figure fig:vad-sums {fig=a3-13-two-of-groups width=1}
Sums and differences of the ten answers, in mg/L. The last two lines have the mean and the standard deviation.
:::

*What is in the 2.3?* We called it "between groups". But each group worked in another week, with its own standards and its own line. The authors also write that the strong standard had to be made anew several times. So a tired lamp, a warm room and a wrong flask are all in this number, and the chart cannot part them. The honest name is "between weeks with groups".

## Is there a bias at all? {#sec:vad-is-there-bias}

Five dots are few. Perhaps the cloud is long only by luck. *How sure is the second number?*

If the groups did not differ, sums and differences would scatter alike. So compare the two variances (@eq:two-f): $5.60^2/3.13^2 = 3.2$. With five groups there are 4 and 4 free distances, and mere luck goes above 6.4 once in 20 times. *We have 3.2. So it is not proven that the groups differ.* It is also not proven that they agree. Five dots cannot say it.

This is worth a second look. The best guess for the scatter between groups is 2.3 mg/L, and a value of zero is still possible. Both sentences are true. A report needs both.

::: example ex:vad-same-or-not (Two drinks or one?)
The mean of the five differences is 0.1 mg/L, and they scatter by 3.1 mg/L. So the uncertainty of the mean is $3.13/\sqrt 5 = 1.4$ mg/L. A gap of 0.1 with an uncertainty of 1.4 is no gap that anybody can see. You did this test in @lab:glw-five-groups, and there group 2 decided much.

Look at group 2 in the new chart. It lies 5.4 mg/L from the mean difference, 1.72 times the standard deviation. In a set of five no dot can lie farther than 1.79 times, because a far dot stretches the standard deviation itself. By luck the farthest dot gets to 1.72 only about once in 25 sets. So group 2 *is* strange.

May you throw it out? No. Nobody knows of a slip, and we chose this dot after we had seen it, because it is the farthest. In five dots there is always a farthest one. What hangs on it you see in @lab:vad-five-groups.
:::

## How far do laboratories differ? {#sec:vad-how-far}

One answer scatters by 3.2 mg/L. *Is this a shame for five groups of students?* We need something to compare with.

F3 has a rule of thumb (@mod:man-horwitz). William Horwitz looked at trials in which many laboratories got the same sample. How far they differed hung mostly on the *mass fraction* $C$, and hardly on the substance or the method:

$$ \frac{s_R}{\text{mean}} = 2^{\,1 - \qty{0.5}{} \log_{10} C}\ \text{percent} . $$ {#eq:vad-horwitz}

::: figure fig:vad-horn {fig=a3-13-rule-of-the-horn width=1}
The rule of thumb, drawn to both sides of the mean of all laboratories, so that it looks like a horn. The green dot shows how far one group scatters for the tonic water.
:::

::: example ex:vad-rule-of-thumb (Students and laboratories)
A litre of tonic water weighs about 1 kg, so 65 mg/L are about $65 \times 10^{-6}$ as a mass fraction. Its logarithm is $-4.19$. The rule gives $2^{1 + 2.09} = 8.5$ percent, which is 5.5 mg/L.

The five groups scatter by 3.2 mg/L, or 5.0 percent. They are inside the horn.

For 1 mg/L the rule gives 16 percent, and for 1 µg/L 45 percent. A result with a scatter of 45 percent sounds bad. For a trace it is the usual thing.
:::

Is the comparison fair? Not fully. The five groups shared one room and one instrument, and the rule is about laboratories that share nothing. So the students *should* do better than the rule. We can say only this: nothing here is worse than usual.

## Which cloud needs what? {#sec:vad-which-cloud}

The shape of the cloud tells you what to do. A round, wide cloud means that each group scatters in itself. Then the steps by hand need care: a better pipette, more practice, more repeats. A long, thin cloud means that each group works evenly, and each has its own truth. Then more repeats are lost time. Give them all the same standard.

One group far out on the slanted line has a private error in both bottles. One group far off the line made a slip with one bottle.

In @fig:vad-clouds you can set the two kinds of scatter yourself. Try to make a cloud of five dots that looks long, with no difference between groups at all. It will not take you long.

::: check chk:vad-read-the-chart
@fig:vad-check-chart shows two trials with twelve laboratories each.

1. Which trial needs practice, and which one a common standard?
2. What happened in the laboratory that is marked with a ring?
3. In which trial would it help if every laboratory measured five times instead of once?
:::

::: figure fig:vad-check-chart {fig=a3-13-check-read-the-chart width=1}
Check question. Two trials with two samples each. The crossing lines are the means. Models.
:::
