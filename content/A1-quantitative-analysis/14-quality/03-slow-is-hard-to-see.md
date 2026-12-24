---
title: Slow Is Hard to See
---

An alarm at three standard deviations finds the wrong flask and the forgotten pipette. These are large errors, and they come from one day to the next. But a bottle of base does not lose its strength in one night. What does a chart do with something slow?

## Twelve years of a kilogram {#sec:qua-kilogram}

@fig:qua-kilogram has all the 217 values from the first page. Each point is the difference between two reference kilograms, as the balance found it on one day. The middle and the limits come from the 99 values up to the end of 1984, and they were not touched after that.

::: figure fig:qua-kilogram {fig=a1-14-kilogram-twelve-years width=1}
A check on the kilogram, 217 values from November 1975 to June 1988, with the limits from the years up to 1984. Zero is the mean of these years. Data: [@nistcontrol2012].
:::

Look at the right part. Would you have stopped the work? On which day? You can test yourself in @fig:qua-cover, where you uncover the years one by one.

::: figure fig:qua-cover {fig=a1-14-cover-the-years interactive=cover-the-years width=1}
The same chart, with the future covered. In print you see it at the end of 1984, 1985, 1986 and 1987. In the web edition you uncover year after year, and you say when you would stop. Data: [@nistcontrol2012].
:::

::: example ex:qua-kilogram (What the chart saw)
*Before.* The 99 values up to the end of 1984 have a standard deviation of 0.0307 mg. So the limits lie 0.092 mg from the middle.

*After.* The 118 values from 1985 on have a mean that is 0.0257 mg higher. In units of the scatter this is $0.0257/0.0307 = 0.84$.

*The alarm.* Of these 118 values only 2 lie outside the limits, one in July 1986 and one in January 1987. A shift of 0.84 standard deviations makes 1 value in 65 pass the upper limit, so we expect $118/65 = 1.8$. The chart did what a chart can do. The shift was too small for it.
:::

How long does such a shift stay hidden? The next example has the answer for a shift of one whole standard deviation.

::: example ex:qua-slow-to-see (Waiting for the alarm)
The bell has moved up by one $s$. The upper limit is now only two $s$ away from the new middle. Above it lie 2.28 percent of the results, or 1 in 44. The lower limit is four $s$ away, and nearly nothing lies there.

So, on average, 44 working days go by until the first point outside. This is two months of results that are all too high, and all of them have left the laboratory by then.
:::

## All on one side {#sec:qua-one-side}

Your eye has seen something else in @fig:qua-kilogram. On the right the points are not outside, but most of them are above. A coin that shows heads nine times in a row makes you look at the coin.

::: figure fig:qua-run {fig=a1-14-run-on-one-side width=1}
Nine in a row on one side. Left a method at peace, where this is rare. Right the same method after a shift by one standard deviation. The numbers are invented.
:::

::: example ex:qua-nine-in-a-row (Nine heads)
At peace, a result lies above the middle with the chance ½, like a coin. The chance that nine results in a row all lie above is $(1/2)^9 = 1/512$. All below has the same chance. Together this is $2/512 = 0.39$ percent.

After a shift by one $s$, a result lies above the old middle with a chance of 84 percent. Now nine in a row have $0.84^9 = 0.21$. What was rare has become one in five.
:::

This rule is as rare in peace as the limits at three $s$, and it hears a slow shift much better. There are more rules of this kind. Two results of three beyond the dotted line on the same side is one, and six in a row that rise or fall is another. The handbook of NIST has six, and it asks for eight results on one side where we ask for nine [@nistcontrol2012]. But each new rule also brings its own false alarms. If the limits at three $s$ get three of these rules as helpers, the chart of a method at peace rings each 92 results on average, and no longer each 371 [@nistcontrol2012]. So choose two or three rules *before* you see the points. Whoever looks for a rule afterwards will always find one that rings.

When does our kilogram have nine in a row? At the beginning of September 1986. But if you are honest and look at the good years with the same rule, you find two such rows there as well, one high at the beginning of 1982 and one low in February 1984. For 99 independent results we would expect 0.2 such rows and not 2. So the good years had slow waves of their own. Results that are taken in the same weeks share the same air, the same dust and the same hands, and this makes them alike. The law of one in 370 has the condition "do not depend on each other", and here it does not hold fully. This is no reason to throw the chart away. It is a reason to look for the cause before you say "shift".

## A mean with a memory {#sec:qua-memory}

There is a third way to look, and it uses all points at once. Take the mean of the last results. This makes the scatter small and leaves the shift as it is. But which results? Yesterday should count more than last year.

So let each new result have a fifth of the vote, and let the past keep the rest (@fig:qua-memory):
$$ z_\text{new} = \qty{0.2}{}\,x + \qty{0.8}{}\,z_\text{old}. $$ {#eq:qua-memory}
It starts at the middle, $z = \bar{x}$. Yesterday's result then has a weight of $0.2 \times 0.8 = 0.16$, the one of two days ago 0.128, and so on. After two weeks nearly nothing of a result is left. Statisticians call it the exponentially weighted moving average, and we call it the mean with a memory.

::: figure fig:qua-memory {fig=a1-14-mean-with-a-memory width=1}
Who has a vote in the mean with a memory. The newest result has a fifth, and each older one has 0.8 of the vote of the next. All votes add up to 1.
:::

Such a mean scatters less than a single result, by a factor of $\sqrt{0.2/1.8} = 1/3$. You can derive this in @exr:qua-memory-derive. So its limits are three times narrower: they lie *one* $s$ from the middle and not three. And a lasting shift comes through whole.

@fig:qua-memory-step has the kilogram with this mean, started at the middle on the first day of 1985. In 47 of the 118 cases it lies outside its limits, in five stretches of up to 15 measurements.

::: figure fig:qua-memory-step {fig=a1-14-memory-finds-the-step width=1}
The kilogram from 1985 on, and the mean with a memory. Its limits are a third as wide as those for a single point. It leaves them for the first time in July 1986. Calculated from [@nistcontrol2012].
:::

Be careful with this picture, because it is easy to tell a better story than the true one. The mean with a memory left its limits for the first time in July 1986. This was one measurement after the first single point lay outside. So it was not faster. What is the gain, then? A single point outside asks: "Was this a bad day?" People repeated the calibration, the new value was good, and they went on. The mean with a memory is outside, comes back for three measurements, and is then outside eleven times on end. It says: "This was not one day. The middle has moved."

For a shift of one $s$ the gain in time can be counted as well. On average, the single points need 44 days, and the mean with a memory needs 11. And its false alarms are rarer, about one in 560 days.

And why did the kilogram move? The handbook names what is possible: one of the two reference kilograms has changed, or the balance has [@nistcontrol2012]. The page does not say which it was. A chart tells you *that* and *when*, and never *why*. For the why you need the notes in the margin.

## Four signals {#sec:qua-four-signals}

@fig:qua-signals collects what you have now. Read each chart with the question: what could do this?

::: figure fig:qua-signals {fig=a1-14-four-signals width=1}
Four signals and a usual cause for each of them. The numbers are invented.
:::

- **One point outside, and peace after it.** A slip on one day: a wrong flask, an air bubble, two samples exchanged.
- **A jump.** From one day on, all points lie higher or lower. Something was replaced on this day: a new standard, a new bottle, a repaired instrument. Look into the notebook.
- **A slope.** Each week a little more. Something grows old: a base that takes up carbon dioxide (@sec:std-carbon-dioxide), a lamp, a control sample that dries out. Yes, the control sample itself can be the thing that changes.
- **A wider scatter, with the same middle.** Something has become loose: a dirty tip, a new hand, a room without air conditioning.

::: check chk:qua-which-signal
@fig:qua-check-signals has four charts and four stories.

1. Which story belongs to which chart?
2. For the story with the control sample that dries out: does the chart go up or down, if the analyte stays in the bottle and the water leaves?
3. A laboratory uses a new control bottle each month and draws all months on one chart. Which false signal can this give?
:::

::: figure fig:qua-check-signals {fig=a1-14-check-which-signal width=1}
For the check. Four charts, and four stories in another order. The numbers are invented.
:::
