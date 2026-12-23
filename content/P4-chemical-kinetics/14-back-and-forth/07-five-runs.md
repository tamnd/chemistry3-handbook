---
title: Five runs, one mixture
---

**A lab on paper.** You need a pencil, a ruler and a spreadsheet. The record is free, and others made it [@agostini2026]. We did not do this experiment.

## A record and a level {#sec:osc-record}

@fig:osc-opening showed twelve seconds. Here are thirty from the same cell.

::: figure fig:osc-record {fig=p4-14-record-of-a-cell width=1}
Run 1 from 600 to 630 seconds: the voltage between two electrodes, one mean for each fifth of a second. The voltage soars and falls. On its way up again it rests for a moment on a shoulder near 610 mV, and then it jumps.
:::

How long is a round? You must say what a round is before you can count one. The top is a poor mark, because it is flat and it drifts. A level is better. Draw a line at 650 mV and count each place where the curve goes *up* through it.

::: figure fig:osc-count {fig=p4-14-count-the-rounds width=1 interactive=count-the-rounds}
One minute of run 1 and a level at 650 mV. The curve goes up through it twelve times. Move the level: over a wide range the count stays the same. Near the peaks and near the lows it falls to pieces.
:::

::: example ex:osc-five-runs (One minute, twelve crossings)
What is the period of run 1 in this minute?

*First idea.* Twelve rounds in 60 s, so 5.0 s for each. But the minute does not begin and end with a crossing, and the pieces at the two ends count for nothing.

*Better.* The first crossing is at 600.7 s and the twelfth at 657.7 s. Between twelve crossings there are eleven rounds: $57.0/11 = 5.18$ s.

*Check with another level.* At 610 mV and at 700 mV there are twelve crossings too, and the mean is 5.18 s and 5.19 s. The answer does not hang on our choice.
:::

This is the fence with twelve posts and eleven gaps. It costs beginners eight percent here.

## Five times the same {#sec:osc-five-times}

The authors made the same mixture five times between June and September 2026, as a control for other experiments. If a swing belongs to its mixture, the five should agree. Do they?

::: figure fig:osc-five-runs {fig=p4-14-five-runs width=1}
The period in seconds of each round against the time, for the five runs. The line and the number are the median of the run. We took the rounds from the list of peaks of the authors.
:::

::: lab lab:osc-five-runs (Five runs, one mixture) {kind=data data=bz-cell}

All the work here is with numbers. The page does not say how the mixture is made, and it is not a thing for home.

**The table.** The median period in seconds, for each 150 seconds of a run. The program that made it is in the folder of the figures.

| Run | 0 to 150 s | to 300 s | to 450 s | to 600 s | to 750 s | to 900 s | Whole run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6.59 | 5.96 | 5.54 | 5.40 | 5.24 | 5.45 | 5.51 |
| 2 | 6.26 | 5.95 | 5.70 | 5.24 | 5.18 | 5.36 | 5.46 |
| 3 | 6.27 | 5.96 | 5.90 | 5.58 | 5.34 | 5.48 | 5.73 |
| 4 | 6.50 | 5.63 | 5.17 | 5.07 | 5.16 | 5.52 | 5.33 |
| 5 | 7.30 | 6.56 | 6.30 | 6.03 | 6.00 | 6.30 | 6.25 |

**Your work.**

1. **Count.** Take @fig:osc-lab-period. Draw a level at 650 mV, count the crossings upwards, and read the first and the last time. Compute the period of run 5 in this minute.
2. **A bad level.** Now draw the level at 628 mV. What happens at some of the shoulders, and what period would a careless program print?
3. **The age of a run.** Plot the six numbers of each run against the time. In which part is each run fastest? By how many percent is the first part slower than the fastest?
4. **Between the runs.** Compute the mean and the standard deviation of the five numbers in the last column. Compare with the scatter in one run, which is about 0.2 s round its slow drift.
5. **The odd one.** Leave out run 5 and do step 4 again. How many of these new standard deviations is run 5 away from the other four? May you throw it away?
6. **Your sentence.** Write one sentence with the period of this mixture, with a ± and with what is in it.

:::

::: figure fig:osc-lab-period {fig=p4-14-data-lab-period width=1}
For steps 1 and 2. One minute of run 5, with a line for each 5 seconds.
:::

## Compare

Do your own work first. These are our numbers.

- **Count:** ten crossings, from 601.1 to 655.0 s. Nine rounds in 53.9 s give 5.99 s.
- **A bad level:** at 628 mV the curve goes up through the level eleven times, because one shoulder, at 630 s, has a small rise of its own. The program would print 5.36 s, ten percent too short, and it would not blush.
- **The age of a run:** four runs are fastest between 600 and 750 s, and run 4 is fastest between 450 and 600 s. The first part is slower by 26, 21, 17, 28 and 22 percent.
- **Between the runs:** 5.66 ± 0.36 s for one run. In one run the rounds scatter by 0.2 s, and the median of some 150 rounds is far better known than that. So the difference between the runs is no scatter of the clock. Something was not the same.
- **The odd one:** the other four have the mean 5.51 s and the standard deviation 0.17 s. Run 5 is 4.5 of these away. But a standard deviation from four runs is itself poorly known, and nobody has named a fault in run 5. It stays.
- **Our sentence:** "Five runs of this mixture have the mean period 5.7 ± 0.4 s (one standard deviation, between the runs). Each run changes by about a fifth in fifteen minutes."

The record does not tell us *why* the runs differ. A little warmth, an older bottle, another way of filling the cell: each could do it. We compared the numbers, and we were not there.

One more thing is not in the record. It holds a voltage and no colour, no amounts of fuel and no push. So it cannot show that the swing is a limit cycle. It is consistent with one: five fillings gave swings of similar height and pace.
