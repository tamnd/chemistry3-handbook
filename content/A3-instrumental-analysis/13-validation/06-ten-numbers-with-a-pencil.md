---
title: Ten Numbers with a Pencil
---

What can five groups and two bottles say, and what can they not say? You draw the chart yourself. It takes a sheet of squared paper and half an hour.

::: lab lab:vad-five-groups (Who was unlucky, and who had another ruler?) {kind=data data=tonic-water-groups}

**Write down a guess first.** Which of the five groups made a slip with one bottle? Which ones were high or low with both?

You need squared paper, a ruler and a calculator. The numbers are in the folder `data/A3/tonic-water-groups` of this book, and here with two decimals, in mg/L:

| Group | 1 | 2 | 3 | 4 | 5 |
| --- | --: | --: | --: | --: | --: |
| Drink A | 61.76 | 60.23 | 64.67 | 68.78 | 67.57 |
| Drink B | 60.48 | 65.52 | 63.19 | 66.09 | 67.21 |

1. **Draw the chart.** Use @fig:vad-lab-chart or your own square, with the same scale on both sides. Put in the five dots and write the numbers of the groups beside them.
2. **Draw the two means.** They are two lines. Then draw the slanted line through their crossing.
3. **Look before you compute.** Which dots lie along the slanted line? Which one lies off it?
4. **Sums and differences.** Compute $T$ and $D$ for each group, and then their standard deviations.
5. **The two kinds of scatter.** Use @eq:vad-two-samples.
6. **Is the second one sure?** Divide the variance of the sums by the variance of the differences. Mere luck reaches 6.4 once in 20 times for 4 and 4 free distances.
7. **The rule of thumb.** Compute how far different laboratories would differ at 65 mg/L (@eq:vad-horwitz), and compare it with one answer of one group.
8. **Write two sentences.** The first one says what these groups can tell about the two drinks. The second one says what they cannot tell.

:::

::: figure fig:vad-lab-chart {fig=a3-13-lab-chart-of-two width=0.9}
An empty chart for the ten numbers.
:::

## Compare {#sec:vad-lab-compare}

*The chart.* It should look like @fig:vad-two-bottles. Groups 4 and 5 are high with both drinks, group 1 is low with both, and group 3 is in the middle. Group 2 lies off the slanted line.

*The numbers.* The sums are 122.24, 125.75, 127.86, 134.87 and 134.78 mg/L, and they scatter by 5.60. The differences are 1.28, −5.29, 1.48, 2.69 and 0.36 mg/L, and they scatter by 3.13. So the scatter inside a group is 2.2 mg/L, and between the groups it is 2.3 mg/L.

*Sure?* The ratio of the variances is $31.4/9.78 = 3.2$, and this is less than 6.4. The slant of the cloud can be luck.

*The rule of thumb* gives 5.5 mg/L, and one answer of one group scatters by 3.2 mg/L.

*Two sentences.* For example: "Both drinks have about 65 mg/L of quinine, and a difference of up to 4 mg/L between them would not have been seen. The five groups cannot say if they differ from each other, and they cannot say if all of them are wrong together."

The last half of this is easy to forget. All five used the same instrument and, as far as we can tell from the paper, the same quinine for their standards. *An error that all of them share does not show in any chart of groups.* Only a sample with a known content could find it, and there was none. The paper added known amounts once, and it found $57 \pm 26$ mg/L from two repeats. This is too rough to decide.

## Change one thing {#sec:vad-lab-change}

*Leave group 2 out* and compute step 5 again. The scatter inside a group falls to 0.7 mg/L, and the scatter between groups is 3.0 mg/L. Now the ratio of the variances is 40, and for 3 and 3 free distances luck reaches 9.3 once in 20 times. Suddenly the groups differ "for sure".

One dot holds the whole answer. May you leave it out? Only if the notebook of group 2 tells of a slip. The result by itself is no reason.

*Plan a better trial.* With which change would you learn more: five groups with four bottles, or ten groups with two bottles? Ten groups are better for the question if groups differ, because the second number of @eq:vad-two-samples has one voice for each group. Four bottles are better for the scatter inside a group.

Who has done this lab? A program has computed it. No class has drawn this chart from this page yet.
