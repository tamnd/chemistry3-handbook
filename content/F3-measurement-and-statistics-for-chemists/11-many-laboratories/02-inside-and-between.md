---
title: Inside and between
---

In @fig:man-inside-and-between there are two arrows. The short one says how far results differ inside one laboratory. The long one says how far the means of the laboratories differ. We want a number for each of them.

::: figure fig:man-inside-and-between {fig=f3-11-inside-and-between width=1}
The nine laboratories that reported three results for the iodine. Short arrow: the typical scatter inside one laboratory, $s_\mathrm{r}$. Long arrow: the typical scatter of the laboratories, $s_\mathrm{L}$. Each arrow is one standard deviation long. Data: [@phillips2016, Table 2].
:::

The short one is easy. Each laboratory has its own $s$ from its three results. A single $s$ from three results is a poor guess (@sec:sca-scatter-of-s), but nine of them together are a good one. We take the mean of their *squares*, because squares are what adds.

The long one has a trap in it. Take the nine means and compute their standard deviation. Is this the scatter between the laboratories? Nearly. But a mean of three results also scatters by chance, even if all laboratories were perfectly equal. A part of what you see between them comes from the inside.

::: derivation der:man-two-parts (The two parts of a trial)
Every laboratory makes $N$ results.

1. Write one result as
$$ \text{result} = \text{true value} + \text{error of the laboratory} + \text{error of this one repeat}. $$
The error of the laboratory is the same in all of its $N$ results. Among the laboratories it scatters with the standard deviation $s_\mathrm{L}$. The error of the repeat is new each time, and it scatters with $s_\mathrm{r}$.
2. Take the mean of the $N$ results of one laboratory. The error of the laboratory stays in it in full. The errors of the repeats partly cancel, and their mean scatters by $s_\mathrm{r}/\sqrt{N}$. The two errors do not know of each other, so their squares add, as in @eq:sca-shared-part:
$$ s_\mathrm{means}^2 = s_\mathrm{L}^2 + \frac{s_\mathrm{r}^2}{N}. $$
3. The trial gives us $s_\mathrm{means}$ and $s_\mathrm{r}$. So we can take the small part off:
$$ s_\mathrm{L}^2 = s_\mathrm{means}^2 - \frac{s_\mathrm{r}^2}{N}. $$ {#eq:man-between}
4. Now ask for one single result from a laboratory that you know nothing about. It has one error of each kind:
$$ s_\mathrm{R}^2 = s_\mathrm{L}^2 + s_\mathrm{r}^2. $$ {#eq:man-both}
:::

::: lean der:man-two-parts
**A computer checked this.** Lean checked steps 2 and 4 for any number of repeats. Step 1 went in as it is: each result is such a sum, and no two of its errors depend on each other. The two parts in the proof are the true ones. A trial gives only guesses for them, and with guesses the right side of step 3 can come out below zero.
:::

Step 1 is a model, and it holds as long as all laboratories repeat about equally well. In @fig:man-iodine-by-laboratory that is only roughly true. L118 has $s = 1.0$ and L160 has 11.8. So the $s_\mathrm{r}$ that comes out describes a typical laboratory and none in particular.

::: example ex:man-iodine (The iodine, split by hand)
How large are the two parts in the trial with the tablets?

We take the nine laboratories with three results each. L152 reported only one result and L103 two.

| Laboratory | L107 | L115 | L118 | L123 | L137 | L139 | L160 | L179 | L182 |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| mean | 136.0 | 124.0 | 141.0 | 131.3 | 204.3 | 103.3 | 148.0 | 131.0 | 123.7 |
| $s^2$ | 37 | 3 | 1 | 114.3 | 6.3 | 60.3 | 139 | 7 | 5.3 |

*Inside.* The nine squares add up to 373.3. Their mean is $373.3/9 = 41.5$, so $s_\mathrm{r} = \sqrt{41.5} = 6.4$ mg/kg.

*The means.* Their standard deviation is $s_\mathrm{means} = 27.9$ mg/kg, and its square is 776.

*Between.* With @eq:man-between
$$ s_\mathrm{L} = \sqrt{776 - \frac{\qty{41.5}{}}{3}} = \sqrt{762} = \qty{27.6}{mg/kg}. $$

*Both.* With @eq:man-both
$$ s_\mathrm{R} = \sqrt{762 + \qty{41.5}{}} = \qty{28.4}{mg/kg}. $$

Does it make sense? The long arrow is four times as long as the short one, as in the picture. Now look at the squares. Of 803 in $s_\mathrm{R}^2$, 762 come from the laboratories. That is 95 percent.
:::

What if every laboratory had made 100 repeats, and not three? Then the 14 that we took off would shrink to 0.4, and the means would still scatter by 27.6. For the common value of the trial, more repeats in the same houses are nearly useless. More houses help (@fig:man-more-repeats-or-more-houses).

::: figure fig:man-more-repeats-or-more-houses {fig=f3-11-more-repeats-or-more-houses width=1}
The uncertainty of the common value, computed from the two parts of @ex:man-iodine. Open circles: nine laboratories with one, two, three and more results each. Full dots: one result from each of 9, 18, 27 and more laboratories.
:::

@fig:man-two-sliders lets you set the two parts yourself.

::: figure fig:man-two-sliders {fig=f3-11-two-sliders width=1 interactive=two-sliders}
Six simulated laboratories with three results each. Left: they differ little, but none repeats itself well. In the middle: both parts are equal. Right: each repeats itself well, and they do not agree with each other. The marks are the means.
:::

Start with the scatter between the laboratories at zero, and look only at the means. They still differ. A reader who sees six means side by side would find a best laboratory and a worst one, and there is none.

Then set the inside to 8 and the laboratories to 1. The figure works like you, with @eq:man-between and the 18 results. Under the root it finds a number below zero, and it writes 0. That is no mistake. So small a difference between the houses drowns in the repeats, and this trial cannot see it.

## Squares, and one laboratory less {#sec:man-one-less}

Two numbers whose squares add are the short sides of a triangle with a right angle, and $s_\mathrm{R}$ is the long side. In @fig:man-squares-of-a-trial you see why the small part hardly matters. The long side is only a little longer than the larger of the two short ones.

::: figure fig:man-squares-of-a-trial {fig=f3-11-squares-of-a-trial width=1}
The two parts as the sides of a triangle, in mg/kg. Left: all nine laboratories. Right: the same trial without L137. Computed from [@phillips2016, Table 2].
:::

The right triangle is the same trial without L137. The scatter between the laboratories falls from 27.6 to 12.9. Is this always so when one is left out? @fig:man-without-one-laboratory leaves out each of the nine in turn.

::: figure fig:man-without-one-laboratory {fig=f3-11-without-one-laboratory width=0.95}
The scatter between the laboratories, computed nine times, each time without one of them. The line is $s_\mathrm{L}$ with all nine. Computed from [@phillips2016, Table 2].
:::

Eight laboratories change next to nothing when they go. One of them makes more than half of the whole scatter. The standard deviation squares the distances, so the one at 204 shouts louder than all others together. You know this from Chapter 10, and its advice holds here too. First look for a cause, then decide, and write down both results. We have no cause for L137. So we say: *with all nine laboratories $s_\mathrm{L} = 27.6$ mg/kg, and without L137 it is 12.9 mg/kg.*

::: pitfall pit:man-mean-as-proof (The laboratory with the smallest scatter)
L118 has the smallest $s$ of all, 1.0 mg/kg, and its mean lies 10 mg/kg above the certified value. L123 has $s = 10.7$ and hits it within 0.4. That is luck, because with this $s$ a mean of three results scatters by 6. But the lesson is general. A small $s$ inside one laboratory says that the person repeats the same steps well. It says nothing about the steps.
:::

::: check chk:inside-and-between
1. Five laboratories make two results each. The means scatter by $s_\mathrm{means} = 5.0$ and $s_\mathrm{r}$ is 4.0, both in mg/kg. Find $s_\mathrm{L}$ and $s_\mathrm{R}$.
2. In another trial every laboratory makes one result. Can you find $s_\mathrm{r}$? Can you find $s_\mathrm{R}$?
3. All laboratories of a trial use the same bottle of standard solution, and it is 5 percent too weak. In which of the two parts do you see it?
4. You have money for 12 analyses of the tablets. Is it better to order 12 from one laboratory or one from each of 12?
:::
