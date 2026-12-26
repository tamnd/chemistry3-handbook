---
title: A Tube and a Clock
---

A crowd leaves a stadium at one whistle. After a kilometre it is a long line of people. Everybody walks at about the same speed, so why is it a line?

::: figure fig:clm-stadium {fig=a3-09-leave-the-stadium width=1}
A crowd at the gate and after a kilometre. Some people stopped to talk, to buy something or to tie a shoe.
:::

You know the answer from the benches of Chapter 8. The line in @fig:clm-stadium is made of *stops*. Stand at the end of the road with a clock, and you do not need to follow anybody. You only write down when each one passes.

## From the strip to the tube {#sec:clm-strip-to-tube}

::: figure fig:clm-rolled {fig=a3-09-strip-becomes-a-tube width=1}
The strip of Chapter 8 becomes a tube. The powder stays, the liquid runs through, and a detector waits at the end.
:::

A strip has two weak points. Its water gets slower and slower, and it ends at the edge of the paper. So people put the powder into a tube, close it, and push the liquid through. Such a filled tube is a *column* (@fig:clm-rolled). The liquid is still the mobile phase, and the filling is the stationary phase.

::: figure fig:clm-three-views {fig=a3-09-three-views-column width=1}
A column in three views. On the screen each kind of guest becomes one hill.
:::

What changes for a molecule? Nothing at all. It floats, sits down, lets go and floats again, as in the middle of @fig:clm-three-views. What changes is the question that we ask. On a strip all molecules have the same *time*, and we ask how far they came. In a column all of them have the same *way*, and we ask when they arrive.

::: definition def:clm-retention-time (Retention time) {lean="none: a definition, with nothing to prove"}
The **retention time** $t_\mathrm{R}$ of a substance is the time from the moment when the sample goes into the column to the top of its peak at the detector. The time of a substance that never stops is $t_0$.
:::

::: figure fig:clm-read-peak {fig=a3-09-read-a-peak width=1}
What you can read from a peak: its time, its height, two widths, its area and its tail. The small hump at the left has never waited.
:::

Take a minute for @fig:clm-read-peak, because the whole chapter uses its words. The plot is a *chromatogram*: the signal of the detector against the time. The small first hump comes from something that the filling does not hold, for instance a bit of the liquid in which the sample was dissolved. It marks $t_0$. Nothing can arrive earlier, for nothing goes faster than the liquid.

A peak has two widths, and that is a common trap. One is the width at half its height, $w_{1/2}$. A program can measure it well. The other is the width at the foot, $w$. You draw the two flanks as straight lines down to the base, and measure between the points where they arrive.

## Who rested, and how long? {#sec:clm-rested}

All molecules float for the same time $t_0$, because all of them have the same way to go and the same speed on it. The rest of $t_\mathrm{R}$ is sitting. So the share of the time that a substance was held is
$$ \frac{t_\mathrm{R} - t_0}{t_\mathrm{R}} . $$ {#eq:clm-rest-share}

::: figure fig:clm-late {fig=a3-09-late-because-it-rests width=1}
Three substances in a model. Each bar shows the minutes that a molecule floats and the minutes that it rests. The part in motion is equally long for all.
:::

::: example ex:clm-rest (Three times and three shares)
*In @fig:clm-late the hump comes at 1.5 minutes and the peaks at 3.0 and 6.0 minutes. Which share of its time did each substance rest?*

*Solution.* The hump rested for no time at all. The first peak rested for $3.0 - 1.5 = 1.5$ minutes, that is 0.50 of its time. The second one rested for 4.5 minutes, and that is 0.75.

*Check.* The shares in motion are 0.50 and 0.25, and $0.50 \times 3.0 = 0.25 \times 6.0 = 1.5$ minutes. Both floated equally long.
:::

In Chapter 8 a ratio was promised a name: the time held for each minute of floating. Here it is
$$ \frac{t_\mathrm{R} - t_0}{t_0} , $$ {#eq:clm-held}
so 1 for the first peak and 3 for the second. People who work with columns call it the *retention factor* [@harveyac21]. That is bad luck, for the same two words mean $R_\mathrm{f}$ on a strip, and the two numbers run in opposite directions. A spot that stays low has a small $R_\mathrm{f}$ and a large ratio of @eq:clm-held. When you read these words somewhere, look whether a column or a plate is meant. We write the ratio out each time.

Is this number worth more than the time? Yes, for one good reason. Let the pump run a little faster, and all times change. The ratio stays, for floating and sitting become shorter together. So a substance is known by its *ratio* and not by its minutes, and still better by a comparison with a known one on the same day.

::: figure fig:clm-check-read {fig=a3-09-check-read-a-peak width=1}
A peak with four arrows, for @chk:clm-read.
:::

::: check chk:clm-read
1. Which arrow in @fig:clm-check-read is the retention time, which is $w_{1/2}$, and which is $w$? What is the fourth one?
2. Use @fig:clm-check-read: which share of its time did the substance rest?
3. A friend finds a peak *before* $t_0$. What do you think?
4. The pump runs at half its speed. What happens to $t_0$, to $t_\mathrm{R}$ and to the ratio of @eq:clm-held?
:::
