---
title: Bars that mean three things
---

A mean stands on the page, with a thin line through it and a short stroke at each end. Nearly every paper has such lines, and they are called *error bars*. What do they tell you? Without words, nothing.

## One group, three lines {#sec:plt-three-bars}

Take ten readings of one sample: 7, 8, 8, 9, 10, 10, 11, 12, 12 and 13 mg. Their mean is 10 mg. Now somebody asks you for "the error bar". Which one?

::: figure fig:plt-three-bars {fig=f5-04-one-bar-three-meanings width=1}
Ten invented readings, and three lines that people draw at their mean. All three are computed from the same ten numbers.
:::

You can compute each of them with a pencil.

1. *The scatter of the readings.* The squares of the distances from the mean add up to 36, and $\sqrt{36/9} = 2.0$ mg. This is the standard deviation. It says how far a *single* reading lies from the mean, as a rule.
2. *The uncertainty of the mean.* $2.0/\sqrt{10} = 0.63$ mg. This is the standard deviation of the mean (@eq:sca-mean-of-many). It says how far the *mean* may lie from the one that you would get with endless readings.
3. *The interval for 95 percent.* With ten readings it is 2.26 times as wide as the second one, $\pm 1.4$ mg (@law:rep-few-readings). In 95 of 100 such experiments an interval made in this way holds the true value, if the method has no bias.

The longest line is more than three times as long as the shortest. Whoever wants to look precise draws the second and says nothing. Of the papers on physiology with bar plots 78 percent showed the mean with its standard error, which is our number 2 [@weissgerber2015]. We do not say that anybody wanted to deceive. But these papers show how well the mean is known, and many readers will take the line for the scatter.

::: figure fig:plt-bar-words {fig=f5-04-bar-with-words width=1}
Two captions for one point with its line. The second one says how many readings there are and what the line is.
:::

The cure costs one sentence. It names the kind of the line and the number of the readings, as on the right of @fig:plt-bar-words. The first rule in a well-known list for biologists asks for exactly this [@cumming2007]. A picture that comes without this sentence goes back to its author. It is no question of style, since the number cannot be read without it (@sec:rep-bars).

## Which one do you need? {#sec:plt-which-bar}

Ask what your sentence is about. Is it about the samples, or about the mean?

"The tablets of this batch differ" is a sentence about the tablets. It needs the standard deviation, or still better all the points. "The batch has 10 mg per tablet" is a sentence about the mean, and it needs one of the other two.

The three lines also behave differently when you go on measuring. @fig:plt-more has the same kind of sample with 4, 10, 40 and 160 readings.

::: figure fig:plt-more {fig=f5-04-more-readings-shorter-bar width=1}
More readings. The scatter stays what it is, and the mean gets better known.
:::

The grey lines do not get shorter. The balance does not scatter less because you use it more often. The blue lines shrink with the square root: from 4 to 160 readings by $\sqrt{40} = 6.3$. So a short line of the second kind can mean two things, a method that scatters little or a patient person. Only the number of readings tells you which.

If a paper gives you one of the lines and the number $n$, you can compute the others. A line of $\pm 0.5$ mg is said to be the uncertainty of a mean of 16 readings. Then the standard deviation is $0.5 \times \sqrt{16} = 2.0$ mg.

::: pitfall pit:plt-three-readings (Three readings and a bar)
Three readings are a poor basis for any of these lines. In about one case of five their standard deviation comes out less than half as large as it should be (@sec:sca-price says more on this). Draw the three rings, and everybody sees what you have. The same list of rules says so [@cumming2007].
:::

## Lines that touch {#sec:plt-touch}

Two means stand side by side, each with its line. Many people have a quick rule for this: if the lines overlap, there is no difference, and if there is a gap, there is one. In the volume on measurement you saw why this fails (@der:rep-overlap). Here are two pairs that you would judge wrongly with it.

::: figure fig:plt-overlap {fig=f5-04-overlap-is-no-test width=1}
Two pairs of means, each from ten readings with the standard deviation 2.0 mg. Beside each pair stands the difference, with its interval for 95 percent.
:::

On the left the lines are intervals for 95 percent, and they overlap. The means differ by 2.2 mg. The difference has an interval of its own, $\pm 1.9$ mg, and zero is not in it. So the difference is clear. On the right the lines are uncertainties of the mean, and there is a gap between them. The means differ by 1.5 mg, the interval is again $\pm 1.9$ mg, and zero is well inside. The difference is not clear.

::: misconception mis:plt-touch (Lines that touch mean that there is no difference)
*The idea:* the lines overlap, so the two samples are the same.

*What is true:* a line belongs to *one* mean. The question is about the difference, and that has an uncertainty of its own. The errors of the two means do not both go to their ends at the same time, so their squares add, and not their lengths. Compute the difference, give it a line, and look where zero is (@eq:rep-clear). Better still, draw this line in the plot.

And even if zero is inside, the two samples need not be the same (@sec:plt-touch). You only know that ten readings cannot tell them apart.

We read no study that counts how many people judge in this way. The volume on measurement has more on it (@mis:rep-overlap).
:::

::: figure fig:plt-check-bars {fig=f5-04-check-bars width=1}
For the check: sixteen invented readings with the standard deviation 2.0 mg, and their mean with a line.
:::

::: check chk:bars-that-mean-three-things
1. The line in @fig:plt-check-bars goes from 9.5 to 10.5. Which of the three lines is it?
2. A caption says "mean ± standard deviation, $n = 25$", and the line is $\pm 0.40$ mg. How long is the line for the uncertainty of the mean?
3. A friend measures 100 times instead of 4 times and hopes that the standard deviation gets smaller. What will he see?
4. The lines of two means are intervals for 95 percent, and they do not overlap. Is the difference clear?
:::
