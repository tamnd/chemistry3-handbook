---
title: More Than One Number
---

A guest does two things, it pulls and it spreads. We have packed both into one number. Should we not use two? People have done this for a long time [@swain1968]. The points then lie nearer to the line, and the price for this is seldom printed beside it. In this section you compute the price.

## Push and spread apart {#sec:ham-apart}

You can make a rough split yourself. A guest in *meta* sends its message along the first road, the pull through bonds and space. A guest in *para* uses both roads. So take $\sigma_m$ as the share of the pull, and the difference $\sigma_p - \sigma_m$ as the share of the spread.

::: figure fig:ham-push-spread {fig=o3-07-push-and-spread width=1}
A rough split of ten guests. Left bar: $\sigma_m$, mostly pull. Right bar: $\sigma_p - \sigma_m$, mostly spread over the ring.
:::

@fig:ham-push-spread sorts the guests better than any single number.

- Fluorine, chlorine, methoxy and OH *pull* along the bonds and *push* into the ring. Their bars point in opposite directions.
- Nitro, trifluoromethyl and the acyl group pull along both roads.
- Methyl pushes a little along both.

The split is rough. The pull is not equally strong in *meta* and in *para*, and a little of the spread reaches *meta* too. Later authors made better ones. The names that you will meet are Swain and Lupton, for a split like this one, and Hansch, Leo and Taft, for a large survey of the constants [@swain1968; @hansch1991]. We know these two papers only by their titles, and no number of this chapter is from them.

With a split you fit two slopes, one for each road. For a guest in *para*:
$$\lg\frac{k}{k_0} = \rho_1\,\sigma_m + \rho_2\,(\sigma_p - \sigma_m).$$ {#eq:ham-two-slopes}
For a guest in *meta* only the first part is left. If the two slopes are equal, you are back at the old equation. If the second one is larger, the reaction feels the spread more than the acid does. That is a real question about a mechanism, and it is a good reason for a second number.

## What a new number costs {#sec:ham-price}

It is not a good reason that the points then lie nearer to the line. They always do. Give a sheet any list of numbers as a second ruler, for example the last digits of telephone numbers, and the fit gets better. It cannot get worse, because the sheet is free to put a zero in front of the new list.

::: figure fig:ham-price {fig=o3-07-price-of-a-parameter width=1}
A game with the computer. Nine points that are noise, fitted with one, two, three and up to eight lists of random numbers. $R^2$ climbs on average by one eighth with each list, and with eight it is 1.
:::

@fig:ham-price shows how much a useless ruler brings. For nine points that are only noise, one useless list gives $R^2 = 1/8$ on average, two give 2/8, and eight give 1. A plot with nine points and eight slopes goes through every point and says nothing.

So ask each time: *does the new number bring more than a useless one would?* For $n$ points and $p$ fitted numbers (the slopes and the height at zero), divide what is left over by $n - p$ and not by $n$. Then a new number has to earn its place. F3 has the same idea under the name of the scatter from the residuals (@sec:fit-n-minus-two).

In the esters $R^2$ is 0.985, so 0.015 of the spread is left. One useless list takes a seventh of this rest on average, and $R^2$ goes up to 0.987. If a colleague shows you such a step and calls it a discovery, you know what to answer. In @exr:ham-second-parameter you do this test with real numbers.

## The rule for a paper {#sec:ham-paper}

When you read a Hammett plot, look for five things. How many points? Which guests, and are *meta* guests among them? Which ruler, and was it chosen before or after? What is the error of the slope? And what did the authors do with the points that do not fit?

::: figure fig:ham-drug-line {fig=o3-07-drug-line width=1}
From rates to living things. The same idea with other rulers.
:::

Around 1960 Corwin Hansch of Pomona College asked whether what a substance does in a living thing also follows from a few numbers of its guests (@fig:ham-drug-line). He added a ruler for how well a molecule goes from water into oil, and he fitted lines with several slopes at once [@wikipediahansch2026]. The search for medicines still works with such lines, and so what a new number costs is a daily question there.

::: check chk:ham-price
1. Which of the ten guests in @fig:ham-push-spread has the largest spread into the ring? Which one pulls most?
2. A fit has six points and one slope. A second slope is added, and $R^2$ goes from 0.90 to 0.92. How much would a useless list bring on average?
3. For which reactions do you expect that $\rho_2$ of @eq:ham-two-slopes is much larger than $\rho_1$?
4. Eight points, one slope, one height at zero. How many points are "free" to show the scatter?
:::
