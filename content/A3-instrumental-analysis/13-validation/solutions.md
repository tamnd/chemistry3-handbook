---
title: Answers
---

## The checks

::: answer chk:vad-demand
The first one is too strict. The well is 30 mg/L away from the limit, so an uncertainty of 10 mg/L is enough, and somebody asks for 0.1 mg/L. The second one is too weak. The drink is 3 g/L from its limit, and an uncertainty of 4 g/L cannot decide anything. The third one fits: a third of 6 is 2.

Too strict costs money, time and samples, and in the end somebody may throw out a method that was good enough. The weak demand becomes: "The uncertainty is at most 1 g/L, for a real drink with about 47 g/L of sugar."
:::

::: answer chk:vad-may-it-work
The areas. They jump by 3.8 percent, and the limit is 2. Time, plates and tail are fine. A bubble in the needle or a valve that leaks fits. An old column does not fit, for it would change the plates and the tail. A wrong flow does not fit, for it would move the time. A lamp that dies slowly would make the areas fall one after the other, and these jump up and down.

First stop, and measure no sample. Then rinse the needle, look for a leak, and do the six injections once more.
:::

::: answer chk:vad-read-the-chart
The left trial has a round, wide cloud. The laboratories scatter in themselves, and they need practice. The right trial has a long, thin cloud. Each laboratory works evenly with a truth of its own, and a common standard would help.

The laboratory with the ring is far off the slanted line. It is high with sample 1 and usual with sample 2. So its standard is not to blame. Something happened to one bottle.

Five measurements instead of one help in the left trial. In the right one they would make the thin cloud a little thinner, and it would stay as long as it is.
:::

::: answer chk:vad-find-the-effect
The switch C. Its four results at plus are 52, 51, 52 and 51, and at minus 48, 47, 49 and 48. The sums are 206 and 192, so the effect is $14/4 = 3.5$ mg/L. The effect scatters by $1/\sqrt2 = 0.7$ mg/L, and the border is 1.4 mg/L. The largest of the others is 1.0 mg/L.

Three pairs could have made the same picture: A with E, B with F, and D with G. Multiply their rows, and you get the row C each time.
:::

::: answer chk:vad-missing-test
The last claim, "right for all juices". The line was measured with pure standards in water, the smallest amount with blanks, and the repeats with one orange juice. None of them tells if a mean is right.

Ask for a known addition: some vitamin C goes into a real juice at the start, and the result is compared with the same juice without it. "All juices" needs more than one kind, for example orange, tomato and a dark berry.

The claim is not false. It is open. Nobody has shown it.
:::

## First steps

::: solution exr:vad-three-pairs
1. $D$ is 0.4, −0.4 and 0.6, and $T$ is 40.4, 38.6 and 42.2 mg/L. So $s_D = 0.53$ and $s_T = 1.80$ mg/L.
2. Inside: $0.53/\sqrt2 = 0.37$ mg/L. Between: $\sqrt{(1.80^2-0.53^2)/4} = 0.86$ mg/L.
3. $\sqrt{0.37^2+0.86^2} = 0.94$ mg/L.

With three laboratories all these numbers are rough. The ratio of the variances is 11.6, and for 2 and 2 free distances luck reaches 19 once in 20 times.
:::

::: solution exr:vad-one-effect
1. A: the first four results give 40.4, the last four 35.6. The effect is $4.8/4 = 1.2$ mg/L. F is at plus in the runs 1, 4, 5 and 8, which gives 38.4. The others give 37.6. The effect is $0.8/4 = 0.2$ mg/L.
2. $2 \times 0.3/\sqrt2 = 0.42$ mg/L.
3. Only A counts.
:::

::: solution exr:vad-which-demand
1. The well is 30 mg/L under the limit. So the uncertainty may be 10 mg/L.
2. Y. X scatters less, but it is 30 mg/L too low on hard water. A well with 70 mg/L would look like 40. No number of repeats shows this. Z gives the same decision as Y and costs a hundred times as much.
3. The dots of X lie close together at a wrong place, near −10. The dots of Y lie in a wide cloud around 20, far under 50. The dots of Z lie on one spot at 20.
4. Now the distance is 6 mg/L, and the demand is 2 mg/L. One result of Y is too rough. The mean of seven would do, for $5/\sqrt 7 = 1.9$, if the seven are independent. Or you pay for Z this time.
:::

::: solution exr:vad-four-mornings
1. Only on Monday.
2. Tuesday: the time is 10 percent too long, and everything else is fine. The flow is too low, or the solvent was mixed in another way. That is before the column, in the pump or in the bottle. Wednesday: plates and tail are bad, and the time is right. The trouble is in the column, which is old or dirty. Thursday: only the areas jump. Look at the needle and the valve, before the column.
3. Both peaks stand at 6.0. The one of Monday is narrow, with nearly equal sides. The one of Wednesday is about 1.3 times as wide, because $\sqrt{7400/4100} = 1.34$. It is lower, and it has a long tail to the right.
:::

## Two ideas at once

::: solution exr:vad-two-columns
1. P goes from 9,000 to 8,160 in 14 steps, which is 60 plates a day. Q goes from 12,000 to 7,800, which is 300 a day.
2. P has 3,000 plates to lose. That takes 50 days, so it falls under the demand after the morning 51. Q has 6,000 to lose, which takes 20 days, so after the morning 21.
3. P: $400/51$, about 8 a day. Q: $500/21$, about 24 a day. The column with the better first morning costs three times as much.
4. The number of the last morning, and the sample with which it was measured. "It goes on like this" is our guess, too. Columns can also fail suddenly.
:::

::: solution exr:vad-eight-for-tea
1. In the order A to G: 1.50, −0.05, −0.10, 0.65, 0.10, 0.55 and −2.85 mg/L (@fig:vad-answer-eight).
2. An effect scatters by $1.2/\sqrt2 = 0.85$ mg/L, and the border is 1.7 mg/L. Only G counts. A is near the border and worth a look.
3. The effect is the usual position less the changed one. It is negative, so the longer shaking gives *more*. The usual time leaves caffeine in the leaves.
4. Not yet "shake longer". Longer may still be too short. Test a few times that grow, until the result grows no more. Then write that time down, with the words "at least".

::: figure fig:vad-answer-eight {fig=a3-13-answer-eight-runs width=0.9}
The seven effects of @exr:vad-eight-for-tea. The grey band is twice the scatter of an effect.
:::
:::

::: solution exr:vad-certificate
1. A part of the second door, and only for the day on which it was written. Since then somebody has used the balance, and somebody has carried it.
2. For example: lay the same thing on it ten times and look at the scatter. Then a mass that is known from elsewhere, for example 100 mL of water in a dry flask of good glass, or a set of masses from another school. A third good test: put one thing on each corner of the pan.
3. None of them. It gives you the number with which you compare: if your ten repeats scatter by much more than 0.01 g, the balance has changed.
:::

::: solution exr:vad-two-clouds
1. X: inside $2.0/\sqrt2 = 1.4$, between $\sqrt{(64-4)/4} = 3.9$ mg/L. Y: inside $4.5/\sqrt2 = 3.2$, between $\sqrt{(25-20.25)/4} = 1.1$ mg/L.
2. X is a long, thin cloud, four times as long as wide. Y is nearly round.
3. X had its own standards. Each laboratory carried its private error to both samples. Y had a common standard, and the hand threw its luck anew each time.
4. X: the number, because there the signal becomes an amount with the help of the standard. Y: the sample, because there the drop goes in.
:::

## An evening's work

::: hint exr:vad-derive-pairs
Write the two readings of one sample as $\mu + e_1$ and $\mu + e_2$. What is the mean of $D^2$ over a great number of samples?
:::

::: solution exr:vad-derive-pairs
1. $D = e_1 - e_2$, for the true amount $\mu$ falls out. Its mean over many samples is zero, and its variance is $s^2 + s^2 = 2s^2$. So the mean of $D^2$ is $2s^2$. From $n$ samples we estimate it by $\sum D^2/n$, and $s^2 = \sum D^2/(2n)$.
2. Here both readings belong to the same sample. We *know* that the true difference is zero, so nothing must be taken off. With two bottles the true difference $\mu_A - \mu_B$ is not known. It would sit in each $D^2$ and look like scatter. So we first take off the mean of $D$, and this costs one free distance.
3. The squares add to 0.55. So $s = \sqrt{0.55/10} = 0.23$ mg/L.
4. If the afternoon is lower by $\delta$, the mean of $D^2$ is $2s^2 + \delta^2$. The formula puts the fall of the lamp into the scatter. You see it in the signs: nearly all $D$ point to the same side. It is better to throw a coin for the order.
:::

::: hint exr:vad-derive-effect
The variance of a mean of four is $s^2/4$. In the plain way the effect is a difference of two means of $m$ runs. For question 4 the effect is a mean of $N/2$ results less a mean of the other $N/2$.
:::

::: solution exr:vad-derive-effect
1. The mean of four independent results has the variance $s^2/4$. The effect is the difference of two such means, so its variance is $s^2/4 + s^2/4 = s^2/2$, and its scatter is $s/\sqrt2$.
2. One run each: $\sqrt2\,s$. With $m$ runs each: $s\sqrt{2/m}$.
3. $2/m = 1/2$ gives $m = 4$. With one usual run and seven switches these are $8 \times 4 = 32$ runs.
4. The variance is $2 \times s^2/(N/2) = 4s^2/N$, so the scatter is $2s/\sqrt N$. The plain way needs $m = N/2$, and with $N$ kinds of runs this makes $N^2/2$.

| $N$ | Switches | Scatter of an effect | Runs in the plain way |
| --: | --: | --: | --: |
| 4 | 3 | $1.00\,s$ | 8 |
| 8 | 7 | $0.71\,s$ | 32 |
| 12 | 11 | $0.58\,s$ | 72 |
| 16 | 15 | $0.50\,s$ | 128 |

The more switches you have, the more the plan saves. Its price grows as well, because more pairs hide behind each effect.
:::

::: hint exr:vad-alarms-a-year
Use the two chances of @ex:vad-false-alarm. For question 3 draw the shifted curve and the two limits. How far is each limit from the middle of the shifted curve?
:::

::: solution exr:vad-alarms-a-year
1. At two standard deviations 17.0 percent of 250 mornings, about 42. At three 1.08 percent, about 3.
2. About 85 hours and about 5 hours.
3. The shifted curve has its middle at 3. The limit at 3 cuts it in half, so the fault is seen with the chance 50 percent. The limit at 2 lies one standard deviation below the middle, so it is seen with 84 percent.
4. Limits at two: 16 percent of six faults are missed, about one a year, and this costs $0.16 \times 6 \times 40 = 38$ hours. With the false alarms it is 123 hours. Limits at three: three faults are missed, 120 hours, and 125 hours with the alarms. *There is no difference that one could trust.* What decides is the price of a missed fault. If a wrong result can hurt somebody, take the narrow limits and live with the alarms.
:::

::: hint exr:vad-what-to-pay
In the deep plan an effect is a mean of two less a mean of two. For question 3 there are four ways to set two switches, and you can do each of them twice.
:::

::: solution exr:vad-what-to-pay
1. Wide: $s/\sqrt2 = 0.71\,s$. Deep: $\sqrt{s^2/2+s^2/2} = s$.
2. The deep plan finds $s$ by itself, for each run is done twice, and the four pairs give four free distances. And it changes one switch at a time, so no pair can hide behind an effect. When it says "the filter", it is the filter.
3. The four ways are: both usual, only warmer, only another solvent, and both changed. Each is done twice. You get the effect of the warmth, the effect of the solvent and what they do *together*, each one with a scatter of $0.71\,s$, and $s$ itself from the four pairs. You learn nothing on the other five switches.
4. For twenty schools take the wide one. You do not know what the schools will change, and you must fear all seven. If only you use the recipe, you hold most switches still by yourself, and the deep plan on the three that you cannot hold is better. This is a judgement, and another person can judge in another way.
:::

::: hint exr:vad-sixth-group
The new values are $T = 161$ and $D = 1.0$ mg/L. For question 3 compute the ratio once with six groups and once with five.
:::

::: solution exr:vad-sixth-group
1. The dot lies nearly on the slanted line, far to the upper right. The two bottles agree, so the work was even. Something that both bottles share is off by about 16 mg/L, for example a standard that is weaker than its label.
2. $s_T = 14.0$ and $s_D = 2.8$ mg/L. Inside: 2.0 mg/L. Between: 6.8 mg/L.
3. No. The ratio is 24.5, and one dot makes it. For the first five groups it is still 3.2. The test says: "These six do not agree." It does not say which ones.
4. The mean of A is 67.3 mg/L with the sixth group and 64.6 without it. Print both, and say why. The middle value of the six, 66.1 mg/L, hardly feels the sixth group, and it is a good number for this case (@sec:tru-known-addition has other ways to find a hidden error).
5. Ask for the notebook: the mass on the balance, the flasks, the age of the standard. And ask them to measure a standard of another group. If they find it too high by a quarter, the riddle is solved.
:::

::: hint exr:vad-kitchen-scale
For twenty coins the masses add, and so do the variances. For the straight line lay the coins down in groups of five.
:::

::: solution exr:vad-kitchen-scale
1. Cake: 5 g may be wrong, so $u \le 1.7$ g. Dye: 0.1 g may be wrong, so $u \le 0.03$ g.
2. The sum is $20 \times 7.52 = 150.4$ g. If the coins scatter independently, $u = \sqrt{20} \times 0.034 = 0.15$ g. In F3 you saw that coins of one package are alike, so it may be some tenths of a gram. Next to steps of 1 g this is good enough.
3. *Bias:* all twenty coins should show 150 g. *Repeatability:* take them off and put them back ten times. *Line:* 5, 10, 15 and 20 coins should show 38, 75, 113 and 150 g. A scale can be right at 150 g and wrong at 38 g.
4. Near zero the scale does not follow small amounts that come gently. A test at 150 g would never show this. *Test at the amount that you want to weigh.*
5. For the cake it is good, if your tests come out well. For the dye it is useless. The step of 1 g is thirty times the uncertainty that you may have, and no repeating helps when it shows 0 each time.
:::

::: hint exr:vad-ninety-nine
Do not work with percent. Take the 1,000 wells and count the two kinds one by one.
:::

::: solution exr:vad-ninety-nine
1. From the 10 wells over the limit the strip finds nearly all, 9.9 on average, so 10. From the 990 good wells it calls 1 percent bad, 9.9, so 10 again. About 20 strips cry.
2. About 10 of the 20. *Every second alarm is false, and the strip is still right in 99 percent of all cases.* The good wells are so many that their few errors weigh as much as all the bad ones.
3. For example: How far from the limit were the wells of the test? A strip that parts 10 from 100 may fail between 48 and 52. On which water was it tested, hard or soft, clear or brown? Does another salt colour it as well? How far do two strips scatter in one glass?
4. Another *method*, in a laboratory that tests water. If the strip was wrong because of something in this water, a second strip from the same box will be wrong again. The two are not independent. Until the answer is there, the office for drinking water in your town can say what to do.
:::
