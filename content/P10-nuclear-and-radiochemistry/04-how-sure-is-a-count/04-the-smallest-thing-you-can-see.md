---
title: The smallest thing you can see
---

A laboratory tests mushrooms for caesium-137. The empty counter shows 120 clicks in an hour, the mushrooms show 133. Is there something in them? The difference is $13 \pm 16$. You cannot say yes. But can you say no?

## Two ways to be wrong {#sec:sur-two-mistakes}

Someone has to draw a line before the counting starts: "If the net count is above this, we say that something is there." Wherever the line is drawn, chance can cross it from both sides.

- *A false alarm.* The sample holds nothing, but the clicks were many by luck, and the net count is above the line.
- *A miss.* The sample does hold something, but the clicks were few by luck, and the net count stays below the line.

You met this pair with the blank of a chemical method (@sec:cal-two-errors), and you know it from the smoke detector in the kitchen. Make it more sensitive, and it shouts at each slice of toast. Make it less sensitive, and one night it stays silent.

::: figure fig:sur-two-hills {fig=p10-04-two-hills-two-mistakes width=1 interactive=two-hills-two-mistakes}
The net counts of many samples without a source (left hill) and with one that is just large enough (right hill), for a background of 200 counts. The line $L_\mathrm{C}$ cuts five percent off each hill. In the moving figure you push the line and the source.
:::

*No line is free of both mistakes.* Push it to the right in @fig:sur-two-hills, and the false alarms go down while the misses go up. Only one thing makes both smaller at the same time. The hills must stand further apart, and for that you need more clicks or a lower background.

## The first line: is something there? {#sec:sur-first-line}

We allow a false alarm in five percent of the cases. This number is a habit and no law of nature. A court may want another one than a kitchen.

::: derivation der:sur-lines (Two lines from one background) {lean="none: two bell curves and a quadratic equation with chosen shares of five percent"}
*We need:* sample and background are counted for the same time, in which the background gives $B$ clicks on the average. $B$ is at least about 20, so that a bell curve will do. On a bell curve five percent lie further than 1.645 spreads above the mean.

1. *Without a source* both counts have the mean $B$. The net count has the mean 0, and by @eq:sur-net its spread is $\sqrt{B + B}$. Five percent lie above
$$ L_\mathrm{C} = \qty{1.645}{}\,\sqrt{2B} . $$ {#eq:sur-critical}
2. *With a source* that gives $x$ clicks on the average, the net count has the mean $x$ and the spread $\sqrt{x + 2B}$. Its hill is a little wider.
3. We want only five percent of this hill below the line. So the line must lie 1.645 spreads below $x$: $x - L_\mathrm{C} = 1.645\,\sqrt{x + 2B}$.
4. Square both sides and use $1.645^2 = 2.71$. On the right stands $2.71\,x + 2.71 \cdot 2B$, and the last part is $L_\mathrm{C}^2$. It cancels against the same square on the left. What stays is $x^2 - 2\,L_\mathrm{C}\,x = 2.71\,x$. Divide by $x$ and call this $x$ the detection level:
$$ L_\mathrm{D} = \qty{2.71}{} + 2\,L_\mathrm{C} = \qty{2.71}{} + \qty{3.29}{}\,\sqrt{2B} . $$ {#eq:sur-detect}

*What it says.* Both lines depend on the background and on nothing else. Even without any background you need about three clicks on the average, for otherwise silence is too common. You know this number from @ex:sur-none-seen.
:::

The two lines have different jobs, and they are mixed up in many reports. $L_\mathrm{C}$ is for *after* the measurement. You hold your net count against it and say "found" or "not found". $L_\mathrm{D}$ is for *before* the measurement. It tells how strong a source must be so that you will hardly miss it. A handbook that is used in many laboratories gives the same two formulas [@marlapdetection2004].

Back to the mushrooms. The background was 120, so $L_\mathrm{C} = 1.645\sqrt{240} = 25$. The net count was 13, and that is below the line. The answer is "not found". A source must give 54 clicks in the hour before you can be fairly sure to see it.

## What an hour buys {#sec:sur-what-time-buys}

::: example ex:sur-ten-minutes (Ten minutes, two hours, a night)
*The question.* The background is 2 clicks per minute. How small a rate can you see when you count sample and background for 10, 100 or 1000 minutes each?

*Ten minutes.* $B = 20$, so $\sqrt{2B} = 6.32$. The first line is $1.645 \times 6.32 = 10.4$ clicks. The second is $2.71 + 2 \times 10.4 = 23.5$ clicks. Divided by ten minutes this is 2.35 per minute, more than the background itself.

*The others.* In the same way:

| Time for each | $B$ | $L_\mathrm{C}$ | $L_\mathrm{D}$ | Smallest rate, per minute |
| --: | --: | --: | --: | --: |
| 10 min | 20 | 10.4 | 23.5 | 2.35 |
| 100 min | 200 | 32.9 | 68.5 | 0.69 |
| 1000 min | 2000 | 104 | 211 | 0.21 |

*Look back.* The lines in clicks get *larger* with the time. What gets smaller is the rate. A hundred times the time makes the smallest visible rate about eleven times smaller. For long times it goes with the root again.
:::

Do the bell curves deceive us at 20 clicks? We added up the exact chances of all pairs of counts with @eq:sur-poisson. For the three rows, a false alarm comes in 4.8, 5.2 and 4.9 percent of the cases, and a miss in 5.0, 4.8 and 5.1 percent. The lines do what they promise.

::: figure fig:sur-times {fig=p10-04-table-of-times width=1}
The smallest rate that is seen in 95 of 100 cases against the time for each of the two counts. The three lines belong to three backgrounds, and the dots are the rows of the table. Computed with @eq:sur-detect.
:::

The curves in @fig:sur-times show two ways down. You can go to the right and wait. Or you can jump to the next line below, and that is what Libby did.

## What "not found" says {#sec:sur-not-found}

Think of a cellar without light. You stand at the door and look for a cat. "I saw no cat" can mean two things. If you had a good lamp, there is no cat. If you had a candle, the cat may sit in the far corner. *The sentence is worth as much as the lamp.*

::: figure fig:sur-not-found {fig=p10-04-not-found-is-a-number width=1}
The same dark cellar twice. With a candle, much can hide. With a lamp, only something small can. "Not found" needs the strength of the lamp beside it.
:::

So a good report never writes "0", and it never writes only "not found". It writes: "Not found. The method would have seen 54 clicks per hour in 95 of 100 cases." Then the reader knows what may still hide there. After Section 4.5 you can turn these clicks into becquerels for each kilogram, and this is how it stands in reports about food and water.

There are two more rules, and both are broken often.

*Keep the number, also when it is small or below zero.* A net count of $-8 \pm 15$ is no mistake. With no source at all, about half of all net counts are below zero. If a laboratory throws these away and keeps the others, the mean of many clean samples will look like a small pollution. It was made with a waste basket.

*Do not choose the line after you have seen the count.* Otherwise the five percent mean nothing. You would be like an archer who shoots first and paints the target afterwards.

::: figure fig:sur-check-found {fig=p10-04-check-found-or-not width=1}
For the check questions. Net counts of five samples with their doubts, invented. The background gave 120 clicks in the same time.
:::

::: check chk:sur-the-smallest-thing-you-can-see
1. In @fig:sur-check-found, for which samples do you say "found"?
2. Sample V has a net count below zero. A colleague wants to write 0. What do you answer?
3. The background is 50 clicks. Compute both lines.
4. A laboratory tests 200 clean samples with the line $L_\mathrm{C}$. About how many times will it say "found"?
:::
