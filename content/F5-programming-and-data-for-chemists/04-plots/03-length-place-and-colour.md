---
title: Length, place and colour
---

A scale gives you a place. What do you draw there? A bar, a point, a disc, a patch of colour? The numbers are the same, and the eye does something else with each.

## Four ways to show a factor of two {#sec:plt-four-ways}

Cover the numbers in @fig:plt-four-ways with your hand. In each box, how many times larger is the second thing?

::: figure fig:plt-four-ways {fig=f5-04-length-place-area width=1}
The numbers 1 and 2, shown four times: as lengths, as places on an axis, as areas and as strengths of a colour.
:::

With the bars and the points you see it. With the discs it is harder, and you may guess less than two. With the colours you can say that the second is stronger, but "twice" has no meaning there.

This was measured. Two researchers showed people small charts and asked which share of the larger thing the smaller one is. Fifty people judged each chart. The answers were best when both things stood as places along one axis. Lengths without a common beginning were worse, and areas were the worst of all [@heer2010]. A part of the study repeated an older one, and there the order of places and lengths was the same.

So we have a first rule. Give the most important number a place on an axis, and keep area and colour for what may be read roughly.

## A bar is a length {#sec:plt-bar}

Why did the plot of the firm lie, although each bar ended at the right number? Because nobody reads a bar at its end. We see the whole bar, and we compare whole bars.

::: example ex:plt-cut-bar (The bars of the first page)
The numbers are 102 and 100. The axis on the left of @fig:plt-opening begins at 98.

*The lengths:* $102 - 98 = 4$ and $100 - 98 = 2$. So the first bar is $4/2 = 2$ times as long.

*The numbers:* $102/100 = 1.02$. The first is 2 percent larger.

The ink says 2, and the table says 1.02. With the axis from 0 the lengths are 102 and 100, and both say the same.
:::

::: law law:plt-bar-from-zero (A bar begins at zero) {evidence=ex:plt-cut-bar lean="none: a rule for drawing; the step behind it is one division"}
A bar shows its number by its length. Two bars have the ratio of their numbers only if both begin at zero. So the axis of a bar begins at zero, or there is no bar.
:::

You can see how the lie grows. For an axis that begins at $f$, the ratio of the two lengths is $(102 - f)/(100 - f)$. At $f = 50$ this is 1.04, at 90 it is 1.2, and at 95 it is 1.4. At 98 it is 2, and at 99 it is 3. Close to 100 it has no limit.

::: figure fig:plt-lift {fig=f5-04-lift-the-floor width=1 interactive=lift-the-floor}
The floor is at 95, and the bars have the ratio 7 to 5. On the site you lift the floor yourself. At which floor does the new catalyst look three times as fast?
:::

The volume on measurement has the same cut with two yields (@fig:rep-columns-from-zero). It turns up everywhere, and often nobody meant to cheat. A program chose the axis by itself, so that the bars fill the frame, and nobody asked it why [@rougier2014, rule 5]. But the one who sends the plot has signed it.

## A point needs no zero {#sec:plt-point}

Now somebody has learned the law too well and draws each axis from zero. In @fig:plt-room you see what becomes of the temperature of a room in this way.

::: figure fig:plt-room {fig=f5-04-points-need-no-zero width=1}
One day in a room, thirteen invented readings. On the left the axis begins at 0 K. On the right it goes from 18 °C to 24 °C.
:::

On the left everything seems to stand still. On the right you see that the night was cool and the afternoon warm, by 3.5 degrees. Both plots have the right points. The one on the left answers a question that nobody asked, namely how the room compares with a room at absolute zero.

A *point* is read by its place between the ticks. Its distance from the axis below has no meaning, and so the window may lie where the data are. The numbers at the ticks tell everybody where that is.

This is the freedom, and with it comes a duty. If you choose a window, choose it for the question. The next idea forgets this.

::: misconception mis:plt-neutral (A plot shows the data as they are)
*The idea:* the numbers are the numbers, and the plot only makes them visible. Nobody can argue with a plot.

*What is true:* @fig:plt-neutral has the yield of the same five weeks twice, 71, 72, 71, 73 and 74 percent. In one window it looks as if nothing had changed, and in the other like a great step forward. Both are correct, for the window is a choice (@sec:plt-window). Which one is fair? That depends on something that is in neither of them: by how much does the yield change when nobody does anything? If it scatters by 2 percent from week to week, the left plot is the better one. If it scatters by 0.2, the right one is. So give the scatter with the plot.

We looked for a study that counts how many people hold this idea, and we found none.
:::

::: figure fig:plt-neutral {fig=f5-04-error-plot-is-neutral width=1}
Five invented yields in two windows. No number differs between the two plots.
:::

## When there are few, show them all {#sec:plt-few}

You drew two heaps of rings at the beginning of the chapter. Did they look the same? Here are two groups that fit the description.

::: example ex:plt-same-mean (Two groups with the same two numbers)
Eight readings in mg:

Group A: 7, 8, 9, 10, 10, 11, 12, 13.

Group B: 7.6, 7.8, 8.6, 8.8, 11.2, 11.4, 12.2, 12.4.

*The means:* both sums are 80, and $80/8 = 10$.

*The spreads:* the distances from the mean in A are −3, −2, −1, 0, 0, 1, 2, 3. Their squares add up to 28. For B the squares are 5.76, 4.84, 1.96 and 1.44, each of them twice, and this is 28 as well. So both have the standard deviation $\sqrt{28/7} = 2.0$ mg (@eq:sca-standard-deviation).
:::

::: figure fig:plt-same-mean {fig=f5-04-same-mean-same-spread width=1}
The two groups as bars with a line of one standard deviation, and the same two groups as rings. The short line is the mean.
:::

As bars they are twins. As rings they are strangers. Group A is one heap around 10. Group B has two heaps, and nothing at all near 10. The mean of B is a value that no sample had. A chemist who sees B will ask at once: were there two bottles, two days, two persons? The bars never let anybody ask.

::: misconception mis:plt-bar-is-group (A bar with its little line shows the group)
*The idea:* the bar is the mean, the line is the scatter, and with both of them the group is described.

*What is true:* groups of completely different shape have the same two numbers. A bar with a line hides how many readings there are, whether they form one heap or two, and whether one of them lies far away. Four authors went through 703 papers from the leading quarter of the journals of physiology, all from the first three months of 2014. 85.6 percent of these papers had at least one bar plot for numbers of this kind. In three quarters of the papers the smallest group had only two to six readings [@weissgerber2015]. Two to six rings need no more room than a bar. So show them, as in @sec:plt-few.
:::

What about equal readings? In group A the 10 occurs twice, and two rings at the same place look like one. Move them aside a little, as in @fig:plt-show-each. The sideways place has no meaning here, so nothing is falsified. Say it in the caption if somebody could misread it.

::: figure fig:plt-show-each {fig=f5-04-show-each-point width=1}
Eight readings, of which two are equal. Without the small step aside you count seven.
:::

And a line? Between points a line says: "in between it goes like this". You may draw it if you know something about the between, for example a law that you have fitted.

::: misconception mis:plt-smooth-line (A smooth line makes the points better)
*The idea:* six points look poor. A smooth curve through all of them looks like science.

*What is true:* a curve that visits each point also visits each error. In @fig:plt-smooth the line on the left has two hills and two valleys. Did the dye come back twice under the lamp? No, the readings scatter a little, and the program drew the scatter as if it were chemistry. The curve on the right was computed for a dye that fades by the same share in each second. It misses the points by a little, and it says something about the dye. If you have no such law, leave the points as they are, and show all of them (@sec:plt-few).

We did not find a study on this idea.
:::

::: figure fig:plt-smooth {fig=f5-04-error-r-looks-good width=1}
Six invented readings, with a line that a drawing program offers and with a computed curve.
:::

## Three ways to shout {#sec:plt-shout}

*Two axes.* Two curves in one frame, one with its numbers on the left, the other with its numbers on the right. Each scale can be chosen freely, and so the curves can be laid on top of each other at will. In @fig:plt-two-axes the quantities M and N run together on the left as if one made the other. On the right they part. No number was changed, only a window. If you want to show that two quantities belong together, plot the one against the other.

::: figure fig:plt-two-axes {fig=f5-04-two-axes-one-story width=1}
Two invented quantities over ten years, twice. The numbers of M are on the left axis and those of N on the right axis.
:::

*The pie.* Five shares lie between 17 and 23 percent. Put them in order with the help of the pie in @fig:plt-pie. It takes a while, because you compare angles and areas. As points on a line the order is there at once. A pie can say "this is nearly a half". For more than three shares, or for shares that are nearly alike, it is of little use.

::: figure fig:plt-pie {fig=f5-04-pie-against-points width=1}
The same five shares as a pie and as points in the order of their size.
:::

*The picture that grew.* Somebody shows the use of water with drops: 10 L last year, 20 L this year. The new drop is twice as high, and because a drop must look like a drop, it is also twice as wide. Its area is four times as large, and that is what we see (@fig:plt-drops). For twice the area the height may only grow by $\sqrt{2} = 1.41$. A real drop of twice the height would even hold eight times as much. The same thing happens with discs, when a program takes the number for the radius instead of the area [@rougier2014, rule 7].

::: figure fig:plt-drops {fig=f5-04-area-that-shouts width=1}
A drop for 10 L and two drops for 20 L. The red one has twice the height, and the green one has twice the area.
:::

Colour is the last of the four ways, and it has a section of its own (@sec:plt-lightness). Before that we must speak about the little lines.

::: figure fig:plt-check-which {fig=f5-04-check-which-plot width=1}
For the check: a table with three groups of five readings, and three plots of it.
:::

::: check chk:length-place-and-colour
1. Which of the three plots in @fig:plt-check-which would you send, and what does it show that the other two hide?
2. A plot shows the pH of a stream over a year as points, on an axis from 6 to 8. A friend says: "You must begin at zero." What do you answer?
3. The mass of a sample falls from 50 g to 40 g, and it is shown with bars on an axis from 30 g. Which ratio do the bars show, and which one do the numbers have?
4. A map shows towns as discs. One town has nine times as many people as another. How many times wider is its disc?
:::
