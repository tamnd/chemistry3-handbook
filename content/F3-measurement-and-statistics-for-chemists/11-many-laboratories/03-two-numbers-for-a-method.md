---
title: Two numbers for a method
---

A shop sells the tablets. The label says 140 mg of iodine in 1 kg. A test magazine has one portion measured by L115 and prints: "Only 123. Too little!" The shop has one portion measured by L118 and answers: "It is 141." Both have a report with a stamp. Does one of them lie?

You need a yardstick for the distance between two reports, 18 mg/kg. A trial gives you one, or rather two.

::: definition def:man-reproducibility (Repeatability and reproducibility as numbers) {lean="none: a definition, with nothing to prove"}
The *repeatability standard deviation* $s_\mathrm{r}$ is the scatter of single results from the same laboratory: the same person, method and apparatus, and only a short time between the results.

The **reproducibility** of a method is its precision when place, person and apparatus are all different. Its number is $s_\mathrm{R}$, the scatter of single results that come from different laboratories.
:::

The two letters are easy to mix up. The small r is the small scatter, the one inside. The large R is the large one. It contains the small one, by @eq:man-both, so it can never be smaller.

::: derivation der:man-limit (How far may two results lie apart?)
Two results have the same standard deviation $s$, and each has its own error.

1. Their difference has the square $s^2 + s^2 = 2s^2$ (@eq:sca-squares-add). So it scatters by $\sqrt{2}\,s$ around zero.
2. If the errors follow the bell, a value lies within 1.96 standard deviations of the middle in 95 of 100 cases.
3. So in 95 of 100 pairs the two results lie closer together than
$$ \qty{1.96}{}\,\sqrt{2}\,s = \qty{2.8}{}\,s. $$ {#eq:man-limit}
4. For two results from one laboratory put $s = s_\mathrm{r}$. For one result from each of two laboratories put $s = s_\mathrm{R}$.
:::

::: lean der:man-limit
**A computer checked this.** Lean checked the $\sqrt{2}$ of step 1. It also checked step 3 for any factor $k$ in the place of 1.96: the share of the pairs that lie closer together than $k\sqrt{2}\,s$ is the share of the bell within $k$ standard deviations of its middle. Two things went in as they are: the errors follow the bell, and the two results do not depend on each other. That this share is 95 of 100 for 1.96 is a fact about the bell that you find in a table. It is not in the proof.
:::

In @fig:man-where-the-28-comes-from you see the bell of step 1 grow wider, and the two limits of step 3.

::: figure fig:man-where-the-28-comes-from {fig=f3-11-where-the-28-comes-from width=1}
Above, the bell of one result. Below, the bell of the difference between two results. It is 1.41 times as wide, and so its limits stand at $2.8\,s$ and not at $1.96\,s$.
:::

::: example ex:man-two-reports (The shop and the magazine)
Do 123 and 141 mg/kg disagree? Each is a single result from one portion.

We use the eight laboratories without L137. They have $s_\mathrm{r} = 6.8$ and $s_\mathrm{R} = 14.6$ mg/kg.

*Two results from one laboratory* may lie $2.8\times 6.8 = 19$ mg/kg apart.

*Two results from two laboratories* may lie $2.8\times 14.6 = 41$ mg/kg apart.

The reports come from two laboratories, so the second limit counts. You see both in @fig:man-limit-of-two-results. The distance is 18 mg/kg, less than half of the limit. The reports do not disagree. The magazine has shown nothing about the tablets, and the shop has not either.

With L137 in the trial the limit would be 79 mg/kg. Then nearly any two reports would agree, and a limit that forgives everything is of no use. So whoever uses such a limit must know which laboratories went into it.
:::

::: figure fig:man-limit-of-two-results {fig=f3-11-limit-of-two-results width=1}
The two reports, and the two limits as lengths. For two results from the same laboratory the distance would be close to the limit. For two laboratories it is nothing special. Computed from [@phillips2016, Table 2].
:::

The picture also tells the other half of the story. If *one* laboratory had found 123 and then 149 in the same powder, the distance of 26 would be too large. Then something went wrong, and the laboratory has to look for it. Among the eight laboratories this happens. L123 has 122 and 143 among its three results and L160 has 138 and 161, and both distances are above 19. With 24 pairs you expect one such case. Two are no scandal, but remember that the eight do not all repeat equally well.

## The honest uncertainty of one report {#sec:man-one-report}

Most of us never see a trial. We see one report, with a mean of $N$ results and perhaps an $s$. What is the uncertainty of this mean? The $s/\sqrt{N}$ of Chapter 3 contains only the repeats. The error of the laboratory is in it as well, and the laboratory does not know its size. A trial does. By step 2 of @der:man-two-parts
$$ u = \sqrt{s_\mathrm{L}^2 + \frac{s_\mathrm{r}^2}{N}}. $$ {#eq:man-one-report}

For L118 its own three results give $1.0/\sqrt{3} = 0.6$ mg/kg. With the trial it is $\sqrt{12.9^2 + 6.8^2/3} = 13.5$ mg/kg, more than twenty times as much. The certified value lies 10 mg/kg away from its mean. Measured with the 0.6 that is a disaster. Measured with the 13.5 it is ordinary (@fig:man-honest-bar).

::: figure fig:man-honest-bar {fig=f3-11-honest-bar width=1}
One mean with two bars. Each bar reaches one standard uncertainty to each side, and so does the band of the certified value. Computed from [@phillips2016, Table 2 and page 6].
:::

So how do you know the numbers of a method without a trial of your own? Good written methods come with them. Behind such a method there was a trial, and at its end you find a line like "$s_\mathrm{r} = 0.9$ percent, $s_\mathrm{R} = 1.6$ percent". After thousands of trials with foods and medicines there is also a rule of thumb: the scatter inside a laboratory is typically one half to two thirds of the scatter among laboratories [@horwitz2006, page 1095]. In our trial without L137 it is $6.8/14.6 = 0.47$, a little less than a half.

| You have | Its typical distance from the true value |
| ------------------------ | ---------------- |
| one result | $s_\mathrm{R}$ |
| the mean of $N$ results from one laboratory | $\sqrt{s_\mathrm{L}^2 + s_\mathrm{r}^2/N}$, never below $s_\mathrm{L}$ |
| the mean of one result from each of $N$ laboratories | $s_\mathrm{R}/\sqrt{N}$, if no error is common to all |

The last three words of the table are its weak place. A trial shows the errors that differ from house to house. If all houses use a method that loses a tenth of the iodine, then all are low, and no $s$ in this section knows about it. For that you need a sample whose iodine is known by another way.

::: check chk:two-numbers-for-a-method
1. A method for salt in bread has $s_\mathrm{r} = 0.02$ and $s_\mathrm{R} = 0.05$ g in 100 g. Two laboratories report 1.21 and 1.33. Do they disagree?
2. One laboratory finds 1.21 and then 1.29 with the same method on the same morning. What should it do?
3. Which is better for the uncertainty here: four results from one laboratory, or two results from two? Use @eq:man-one-report.
4. A company writes on its website: "Our precision is 0.5 percent." What do you ask?
:::
