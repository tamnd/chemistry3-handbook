---
title: The value in the middle
---

The mean is a balance point (@sec:sca-balance-point). A weight far out has a long arm, so one far value can move it without any limit. Take the first five results of the flour, 2.9, 3.1, 3.4, 3.4 and 3.7. Their mean is 3.3. Now let the last one wander off to the right, as in @fig:odd-mean-runs-away. When it reaches 28.95, the mean is 8.35, and no reading is near it.

::: figure fig:odd-mean-runs-away {fig=f3-10-mean-runs-away width=1 interactive=mean-runs-away}
One of five readings moves out to the right. The mean follows it. The reading in the middle of the row stays where it was. Four of the five values are the first four of the flour [@possolo2015, example E22].
:::

Look at the middle one of the five dots. Nothing happens to it. It has two readings on its left and two on its right, and it does not matter how far away they are.

::: definition def:odd-median (Median) {lean="none: a definition, with nothing to prove"}
Put $N$ readings in the order of their size. If $N$ is odd, the **median** is the reading in the middle of the row. If $N$ is even, it is the mean of the two readings in the middle.
:::

Try it by hand. The places 13 to 17 of the flour table hold 5.28, 3.37, 3.03, 3.03 and 28.95. In order they are 3.03, 3.03, 3.37, 5.28 and 28.95, so the median is 3.37. With the sixth value of the group, 3.77, there are two in the middle, and the median is $(3.37 + 3.77)/2 = 3.57$. The mean of the six is 7.9. @fig:odd-median-by-hand shows both rows.

::: figure fig:odd-median-by-hand {fig=f3-10-median-by-hand width=0.9}
The median of five readings and of six, by putting them in order. The marks count from both ends to the middle. Data: [@possolo2015, example E22].
:::

::: derivation der:odd-median (Why one far value cannot pull the median away)
Take five readings in order, $x_1 \le x_2 \le x_3 \le x_4 \le x_5$. The median is $x_3$.

1. Move $x_5$ up by any amount. It stays the last one, so the order does not change, and $x_3$ is still in the middle.
2. Move $x_1$ instead, from the lower end to a place far above all others. Now the order is $x_2, x_3, x_4, x_5, x_1$, and the middle is $x_4$.
3. So whatever happens to one reading, the median cannot leave the space between $x_2$ and $x_4$. The three readings in the middle hold it.
4. The mean moves by one fifth of the distance that the one reading has moved, and there is no end to that.
5. Let three of the five go far out on the same side. Then the middle one is among them, and the median is lost too.
:::

::: lean der:odd-median
**A computer checked this.** Lean checked the rule for any odd number of readings, $2k + 1$. When $j$ of them change, and $j$ is not more than $k$, the median moves by at most $j$ places along the old row. When more than half of the readings lie beyond a mark, the median lies beyond it too. An even number of readings is not in the proof.
:::

Step 5 is the limit of the method. The median holds as long as less than half of the readings are bad. For the 24 results of the flour that would be 11.

## How wide is the heap? {#sec:odd-mad}

The standard deviation has the same weakness as the mean, only worse, because it squares the distances. For the 24 results it is 5.30 µg/g. Without the 28.95 it would be 0.69. Go one $s$ down from the mean of 4.28, and you are at $-1.02$, less than no copper at all.

So we do for the width what we did for the middle. Find the distance of each reading from the median. Drop the signs. Put the distances in order, and take the one in the middle.

::: definition def:odd-mad (Median absolute deviation) {lean="none: a definition, with nothing to prove"}
The **median absolute deviation**, for short MAD, is the median of the distances of the readings from their median, without their signs:
$$ \mathrm{MAD} = \text{median of } |x_i - \text{median}|. $$ {#eq:odd-mad}
:::

@fig:odd-mad-by-hand does it for the five readings with the median 3.37. The distances are 1.91, 0, 0.34, 0.34 and 25.58. In order: 0, 0.34, 0.34, 1.91 and 25.58. So the MAD is 0.34. The two far values are in the row, but how far they are does not count.

::: figure fig:odd-mad-by-hand {fig=f3-10-mad-by-hand width=0.9}
From five readings to their MAD. Above, the distance of each from the median. Below, the same distances in the order of their length, with the middle one marked. The longest is cut. Data: [@possolo2015, example E22].
:::

The MAD is not a standard deviation. Half of the readings lie nearer to the median than one MAD and half lie farther out. On the bell, half of the readings lie within 0.6745 standard deviations of the middle. So for a heap that looks like a bell, one MAD is about $0.6745\,s$, and
$$ s \approx \frac{\mathrm{MAD}}{\qty{0.6745}{}} = \qty{1.4826}{}\,\mathrm{MAD}. $$ {#eq:odd-robust-s}

::: example ex:odd-flour-middle (The middle and the width of the flour)
What do the 24 results say when the far values may not shout?

In order, the 12th result is 3.37 and the 13th is 3.40. So the median is \qty{3.385}{\micro g/g}. The distances from it, in order, have 0.355 at the 12th and at the 13th place. So the MAD is 0.355, and
$$ \qty{1.4826}{} \times \qty{0.355}{\micro g/g} = \qty{0.53}{\micro g/g}. $$
Does it make sense? Leave both far values out and compute the usual way. The 22 results of the heap have the standard deviation 0.53. The MAD has found the same width with the far values still in the list.
:::

@fig:odd-box-of-the-flour compares the two descriptions. One belongs to the heap, and the other to nothing that you can see. In the new units you can also say how far out the two are. The 5.28 lies $(5.28 - 3.385)/0.53 = 3.6$ widths above the median, and the 28.95 lies 49 widths above it.

::: figure fig:odd-box-of-the-flour {fig=f3-10-box-of-the-flour width=1}
The same 24 results with two descriptions. Above: the median with 1.4826 MAD to each side. Below: the mean with one $s$ to each side, which reaches below zero. The 28.95 is off the scale to the right, in both. Data: [@possolo2015, example E22].
:::

## What the median costs {#sec:odd-cost-of-the-median}

@fig:odd-three-middles has three results for the flour. The median looks good there. Why not always take it, then? Because it wastes something. It uses the size of one or two readings, and of all others only the side on which they stand. If the readings are honest and follow the bell, the mean uses all of them and is the better guess. In a trial with 400,000 simulated sets of 24 honest readings, the median scattered 1.22 times as much as the mean. You would need 36 readings with the median to be as sure as with 24 and the mean. That is the price of the insurance.

::: figure fig:odd-three-middles {fig=f3-10-three-middles width=0.9}
Three numbers for the copper in the flour, each with one standard uncertainty. For the median it is $1.22 \times 0.53/\sqrt{24} = 0.13$, which holds if the heap is like a bell. Computed from [@possolo2015, example E22].
:::

Compare the three. The median and the mean without 28.95 lie close together, and their bars overlap. The mean of all 24 stands apart, and its bar is so long that it says almost nothing. When the mean and the median of a set differ by more than you expect, look at the dots. That is a good use of the median even if you report the mean.

::: pitfall pit:odd-median-of-two-heaps (A middle where nothing is)
The median and the MAD describe one heap. Mix ten coins of 2.5 g with ten of 3.1 g, and the median lies at 2.8 g, where there is no coin. No single number describes two heaps. Draw the dots first.
:::

::: check chk:the-value-in-the-middle
1. Find the median and the MAD of 12, 15, 11, 14, 38, 13 and 13.
2. The 38 in the list was a slip of the pen for 18. How do the median and the mean change when it is repaired?
3. All readings of a list are changed from grams to milligrams. What happens to the median and to the MAD?
4. Four of seven readings in a list are the same, to the last digit. What is the MAD? What does it tell you?
:::

The 5.28 is 3.6 widths out and the 28.95 is 49. Both look far. But how far is too far? In a large heap some honest reading must be the farthest one, so there has to be a rule that knows how many readings there are.
