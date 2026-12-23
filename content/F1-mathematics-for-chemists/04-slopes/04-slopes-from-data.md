---
title: Slopes from data
---

At half past eleven Wilhelmy's reaction had been slowing down for three and a half hours, as it should. Then it went faster again. Between 180 and 210 minutes the angle fell by 0.108 degrees per minute. In the next half hour it fell by 0.117, and after that by 0.108 once more. The picture on the right of @fig:slo-wilhelmy-points shows the bump.

::: figure fig:slo-wilhelmy-points {fig=f1-04-wilhelmy-points width=1}
Left: the twenty readings of 1850. Right: the size of the slope between each reading and the next one. Data: [@leicester1952].
:::

What happened in the half hour before noon? Did somebody shake the tube? Did the sun come in? Think of a cause of your own before you read on.

Look at the numbers in the table. They end in .00, .25, .50 or .75, all of them. Wilhelmy read his instrument to a quarter of a degree. A quarter of a degree in 30 minutes is 0.008 degrees per minute, and that is the whole bump. Perhaps nothing happened at all. From this one step you cannot know.

The left picture is smooth, and the right one stumbles. Each slope between neighbours is the *difference* of two numbers that are nearly equal, and the small errors do not go away in it. They are most of what is left.

## Little signal, all of the noise {#sec:slo-noise}

How large is the error of a slope? Say that each reading is off by about $\sigma$ ("sigma"), sometimes up and sometimes down. Chapter 11 of this volume says what "about" means here.

::: derivation der:slo-noise (The error of a slope from two readings) {lean="none: a table of all four cases; the general rule is der:sca-sum in volume F3"}
Make it simple: each reading is wrong by exactly $+\sigma$ or $-\sigma$, and one does not know of the other. There are four cases, all equally likely:

| Error of the first | Error of the second | Error of the difference | Its square |
| --- | --- | --- | --- |
| $+\sigma$ | $+\sigma$ | $0$ | $0$ |
| $+\sigma$ | $-\sigma$ | $-2\sigma$ | $4\sigma^2$ |
| $-\sigma$ | $+\sigma$ | $+2\sigma$ | $4\sigma^2$ |
| $-\sigma$ | $-\sigma$ | $0$ | $0$ |

The mean of the squares is $2\sigma^2$, so a typical error of the difference is $\sqrt{2}\,\sigma$. The run $\Delta t$ comes from a clock, and we take it as exact. So the slope has the typical error
$$ \frac{\sqrt{2}\,\sigma}{\Delta t}. $$ {#eq:slo-noise}
:::

There is no signal in this formula. The error is the same for a fast reaction and for a slow one. Only the time between the readings helps. Take them ten times closer together, and the error of the slope gets ten times larger. In @fig:slo-two-readings you see it with a ruler.

::: figure fig:slo-two-readings {fig=f1-04-two-readings width=1}
Two readings, each with an error of 0.1 degrees, and the two lines from the ends of the bars. The bars are the same on both sides. With twice the time between the readings, the lines differ by half as much.
:::

Put in the sugar. Rounding to a quarter of a degree makes a typical error of 0.07 degrees by itself, so let us take $\sigma = 0.1$ degrees. For readings 15 minutes apart @eq:slo-noise gives 0.009 degrees per minute, and for 30 minutes 0.005. A bump of 0.008 between two such slopes is nothing to run to the window for.

## Too close, too far {#sec:slo-too-close}

So take readings that are far apart. Is there a price? For sugar we cannot check, since nobody knows the true slope. Let us test it on a curve whose slope we know. For @fig:slo-noise a computer takes $\mathrm{e}^{-0.1\,t}$ with $t$ in minutes, reads it each half minute, and adds a random error of about 0.01 to each reading. The rules of @sec:the-rules give the true slope.

::: figure fig:slo-noise {fig=f1-04-noise width=1}
Slopes from the same simulated readings. (a) From neighbours. (b) From readings 3 minutes apart. (c) From readings 16 minutes apart. In (a) a few slopes lie outside the picture.
:::

In (a) the slopes are useless. Some of them are even positive, as if the substance came back. In (b) they follow the line. In (c) they are the smoothest of all, and they are wrong: they lie below the true slope for the first half of the time. Such an error is worse than the scatter in (a), because nothing in the picture warns you.

What went wrong in (c)? Over 16 minutes the curve bends, and the chord does not have the slope that the curve has in the middle. So there are two errors. The noise gets smaller when the readings move apart, and the error from the bend gets larger. @fig:slo-choose-the-step adds them up for the slope at 10 minutes.

::: figure fig:slo-choose-the-step {fig=f1-04-choose-the-step width=0.85 interactive=slope-step}
The error of a slope from two readings, one before and one after 10 minutes, for the simulated curve. The two parts are added as squares.
:::

The best choice lies near 9 minutes, where the two errors are about equal. The slope is then 0.037 per minute with an error of 0.002, about five percent. Look also how flat the curve is at its lowest point. With 7 or with 11 minutes you would do nearly as well. You need not find the best step. You only have to stay away from the two ends.

::: pitfall pit:slo-connect-the-dots (The program that joins the dots)
A spreadsheet computes slopes between neighbours in a second, and it draws a line through all of them. The result is a wild zigzag, and the eye finds a story in each tooth. Before you explain a tooth, compute $\sqrt{2}\,\sigma/\Delta t$ and compare.
:::

## Use all the readings {#sec:slo-fit}

Between 30 and 90 minutes there are five readings, and the slope from the two ends throws three of them away. A straight line through all five uses each one. The best line, by the method of least squares, has the slope

$$ \frac{\sum (t - \bar{t})\,\alpha}{\sum (t - \bar{t})^2}, $$ {#eq:slo-fit}

where $\sum$ says "add up for all the readings" and $\bar{t}$ ("t bar") is the mean of the times. Chapter 12 derives it. In words: each reading counts with its distance from the middle, so the outer ones count most.

::: example ex:slo-fit (Five readings, one slope)
The times are 30, 45, 60, 75 and 90 minutes, with the mean 60. The distances from the mean are $-30$, $-15$, $0$, $15$ and $30$. The angles are 41.00, 38.25, 35.75, 33.25 and 30.75 degrees. The upper sum is
$$ 30 \times (\qty{30.75}{} - \qty{41.00}{}) + 15 \times (\qty{33.25}{} - \qty{38.25}{}) = -\qty{382.5}{}, $$
and the lower one is $900 + 225 + 0 + 225 + 900 = 2250$. The slope is
$$ \frac{-\qty{382.5}{}}{2250} = -\qty{0.170}{} $$
degrees per minute. The two ends by themselves gave $-0.171$.
:::

Did the work pay? The error of this slope is $\sigma$ divided by the root of the lower sum, $0.1/\sqrt{2250} = 0.0021$ degrees per minute. The two ends give 0.0024. With only five readings the gain is small, because the outer two do most of the work in any case. With 21 readings in the same hour the error would be 0.0012, half as large. Many readings do help, and they also show you a bend or a reading that is far off.

## What the slopes of the sugar say {#sec:slo-sugar-law}

Now we know how to read the run of 1850. Take four slopes, each from two readings around a middle, and not too close. @fig:slo-wilhelmy-chords has them.

::: figure fig:slo-wilhelmy-chords {fig=f1-04-wilhelmy-chords width=0.85}
Four slopes of the run of 1850, in degrees per minute. The dashed line is the angle that Wilhelmy computed for the end of the reaction.
:::

The slopes get smaller, and the angle gets closer to its end. Do the two things belong together? Divide the one by the other.

::: example ex:slo-wilhelmy (From twenty readings to a law)
The end is at $-18.54$ degrees. At 60 minutes the angle is 35.75 degrees, so it still has 54.29 degrees to go. This distance is what is left of the sugar, seen through the instrument. The slope there is $-0.167$, and $-0.167/54.29 = -0.0031$ per minute. The same for all four:

| Middle, min | Slope, degrees per minute | Distance from the end | Slope divided by distance, per minute |
| --- | --- | --- | --- |
| 7.5 | −0.200 | 63.79° | −0.0031 |
| 60 | −0.167 | 54.29° | −0.0031 |
| 240 | −0.113 | 30.04° | −0.0037 |
| 450 | −0.044 | 14.04° | −0.0031 |

The slope falls to less than a quarter. The last column stays nearly the same. It was computed before the slopes were rounded, so your last digit may differ by one.
:::

In each minute about 0.3 percent of the sugar *that is still there* reacts, in the morning and in the evening. By @eq:slo-relative the last column is the slope of a logarithm, and a constant value means an exponential curve. Nobody put the formula in. It came out of the readings. @fig:slo-wilhelmy-relative shows it for all nineteen pairs of neighbours.

::: figure fig:slo-wilhelmy-relative {fig=f1-04-wilhelmy-relative width=0.85}
The size of the slope against the distance from the end. The upright bars show the error for $\sigma$ = 0.1 degrees. The line goes through zero.
:::

The points lie around the line, but not all of them within their bars. Four neighbours between 19 and 32 degrees all lie above it, by three to six times their error. They belong to the hours from half past eleven to half past two. The last two points lie below the line, by two and by almost four times their error. They belong to the last two hours, from half past four to half past six. The table of 1850 also has a few temperatures: 15.5 °C at the start, 18 °C after five and a half hours, and 14.5 °C in the evening. A warmer tube reacts faster, as you saw in @sec:slo-ten-degrees. So the high points may be the warm room, and the low ones the cool evening.

The first of the four high points is the bump. Look back at what you could know about it. The step from 0.108 to 0.117 is no larger than the noise, and that step by itself says nothing. Only the line, which shows where the points should lie, and the three neighbours on the same side make the bump part of something real. This is the use of an error. It tells you when one step is too little to tell a story, and when several of them together are enough.

::: check chk:slopes-from-data
1. A thermometer reads to 0.1 K, with a typical error of 0.1 K. You take a reading each second. How large is the error of a slope between neighbours? And over one minute?
2. A friend takes the slope at 10 minutes from the readings at 10 and at 14 minutes, and you take it from those at 8 and at 12. The time between the readings is the same. Whose error from the bend is smaller, and why? Sketch it.
3. Why does the slope of the best line not change when all the readings are 0.5 too high?
4. In (c) of @fig:slo-noise all the slopes lie on one side of the true line at the start. Would they lie above or below the true slope for a curve that grows, such as $\mathrm{e}^{+0.1\,t}$?
:::

In all of this the slope was the thing to find. There is one value of the slope for which chemists look again and again, and it is the simplest of all: zero.
