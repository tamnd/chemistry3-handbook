---
title: The End You Did Not See
---

The coffee has taken the last page of the notebook. What is left are seven points in the flat part of the curve (@fig:elc-lost-page). A ruler laid along them points to nowhere useful, because the curve bends. Before you throw the page away, ask: what does the flat part *know* about the end?

::: figure fig:elc-lost-page {fig=a1-12-curve-with-a-lost-page width=0.98}
A weak acid with a base, up to 90 percent of the end point. The rest of the page is lost. Computed for an acid with $\mathrm{p}K_\mathrm{a}$ 4.76.
:::

## Every point knows the end {#sec:elc-every-point}

Start with an amount of a weak acid HA. Each drop of base turns some of it into $\ce{A-}$. When you have added the volume $V$, the amount of $\ce{A-}$ goes with $V$. What is left of HA goes with $V_\mathrm{e} - V$, where $V_\mathrm{e}$ is the volume at the end point. This is the number that we look for, and it is in every point of the curve from the first drop on.

The pH tells you the ratio of the two:
$$ 10^{-\mathrm{pH}} = K_\mathrm{a}\, \frac{[\ce{HA}]}{[\ce{A-}]} = K_\mathrm{a}\, \frac{V_\mathrm{e} - V}{V}. $$

Now multiply by $V$. That is all.
$$ V \cdot 10^{-\mathrm{pH}} = K_\mathrm{a}\,(V_\mathrm{e} - V) $$ {#eq:elc-gran}

At the left stands something that you can compute from each point of your page. At the right stands a straight line in $V$. It falls, and it reaches zero where $V = V_\mathrm{e}$. The curve that bent is gone (@fig:elc-make-straight).

::: figure fig:elc-make-straight {fig=a1-12-make-it-straight width=1}
From the pH to a line in three steps, after 5, 10 and 15 mL of 20. In the last step the bars go down like the acid that is left, and a ruler finds the end.
:::

(Perhaps you have met this line already, at the end of the data lab in Chapter 5. There it was a trick. Here you learn how far you may trust it.)

What did we do? The pH is a logarithm, so we undid the logarithm. The ratio has $V$ under the line, so we multiplied by $V$. And there is a third thing hidden in the equation. The water that comes from the burette thins both forms in the same way, so it drops out.

::: definition def:elc-gran-plot (Gran plot) {lean="none: a definition, with nothing to prove"}
A **Gran plot** shows a quantity that is computed from each point of a titration and is proportional to what is left before the end point, against the added volume. Its points lie on a straight line, and the line meets the axis at the end point.
:::

The plot is named after the Swedish chemist Gunnar Gran, who worked it out around 1950 [@wikipediagran2026; @gran1952]. You need no computer for it. This was the point, because nobody had one.

## Four points and a ruler {#sec:elc-gran}

::: example ex:elc-gran (The end from four points)
Four lines of the page are readable:

| $V$ in mL | pH | $10^{-\mathrm{pH}}$ in $10^{-6}$ | $V \cdot 10^{-\mathrm{pH}}$ in $10^{-6}$ mL |
| --- | --- | --- | --- |
| 12.00 | 4.936 | 11.59 | 139.1 |
| 14.00 | 5.128 | 7.447 | 104.3 |
| 16.00 | 5.362 | 4.345 | 69.5 |
| 18.00 | 5.714 | 1.932 | 34.8 |

The last column falls by 34.8 for each 2.00 mL. After 18.00 mL there is 34.8 left, so 2.00 mL more: the end point is at 20.00 mL.

The steepness is a present. It is $K_\mathrm{a}$ itself: $34.8 \times 10^{-6}/2.00 = 1.74 \times 10^{-5}$, so $\mathrm{p}K_\mathrm{a} = 4.76$.
:::

::: figure fig:elc-gran-line {fig=a1-12-gran-line interactive=gran-slider width=0.98}
The four points of the example after the sum. The ruler meets the axis at 20.00 mL. In the web edition you cover points one by one and give the meter a small error, and watch the crossing move.
:::

Look back at your prediction from the first pages. The end point is found, and nobody has seen it. How well? The points of the example are computed, so they lie exactly on the line. Real points do not. Suppose that the meter is wrong by the same 0.05 in all of them. Then each product is wrong by the same factor of 1.12. The line gets steeper or flatter, and it turns *round the crossing*. The end point stays where it is. So a wrong zero of the electrode, which would ruin every pH, does no harm here. Only $K_\mathrm{a}$ gets the error.

A wrong *slope* does harm, because it makes a different error in each point. And scatter does harm. An error of 0.02 is 5 percent of a product. Near the end the products are small, and 5 percent of a small number is little on the paper. So the last points before the end carry the line. The first ones are far away, and their errors are long levers.

## A curve without a cliff {#sec:elc-boric}

With a good cliff you would not need all this. So let us take a case where there is none.

Boric acid is weak, $\mathrm{p}K_\mathrm{a} = 9.24$. When you add a base, the pH creeps up and goes on creeping. No dye turns at one drop. In 1955 Vincent Bower and Roger Bates measured buffers of boric acid at the National Bureau of Standards. They wrote down how much sodium hydroxide of 0.1 mol/L belongs to each pH from 8.0 to 10.2, for 50 mL of boric acid of 0.1 mol/L [@bower1955]. The end point must be at 50.0 mL. The table stops at 46.2 mL.

::: figure fig:elc-boric {fig=a1-12-boric-acid-1955 width=0.98}
Boric acid with sodium hydroxide in 1955. Left: the pH, and no cliff anywhere. Right: the last eight points after the sum, and the ruler. The line meets the axis at 50.0 mL. Data: [@bower1955].
:::

@fig:elc-boric has the last eight points of the table as a Gran plot. The best line through them meets the axis at 50.04 mL. The measured pH gives an end point that no eye sees, to a tenth of a percent.

Is this luck? A little of it is. The authors say that their pH may be off by 0.02. If this error ran evenly from $-0.02$ at the first of the eight points to $+0.02$ at the last, or the other way round, the crossing would move by 0.6 mL. So write 50.0 mL with one percent beside it, and be glad about the small number. You do the sum yourself in @lab:elc-gran-ruler.

## Where the line bends {#sec:elc-bends}

If the last points are good, why not take all 23? Look at @fig:elc-bends.

::: figure fig:elc-bends {fig=a1-12-where-the-line-bends width=0.98}
All 23 points of the table after the sum. The line is the one through the last eight. The first points lie high above it. Data: [@bower1955].
:::

The first points leave the line. If you lay a ruler through the first eight, it meets the axis at 35 mL, which is nonsense. So @eq:elc-gran does not hold there. What did it assume? That HA turns into $\ce{A-}$ and into nothing else. Boric acid is not so obedient. Above about 0.025 mol/L its molecules join with borate ions to larger ions, for example with three atoms of boron [@wikipediaborate2026]. The flask had 0.05 mol/L. A boric acid that has joined with borate gives its proton away more easily than one that swims by itself. So the pH is lower than our formula says, and the product is higher. Later, when most of the boric acid is used up, few partners are left for this game.

Ethanoic acid bends at the start for another reason. A part of it is split before the first drop comes. The formula has $V = 0$ there and expects no $\ce{A-}$. Both kinds of acid bend once more at the last points: the pH is now so high that some hydroxide from the burette stays free and turns no acid. For boric acid at 46.2 mL this is about 0.2 mL.

So a Gran plot has a good part, and you can *see* it: it is the part that is straight. This is its best feature. A curve hides its faults, and a line shows them.

## With slopes or with a line {#sec:elc-slopes}

There is an older way to find an end point without a dye. You go through the cliff in small steps and look for the place where the curve is steepest. For this you draw the slope against the volume, and it has a peak. Some draw the slope of the slope and look for its zero (@fig:elc-slopes).

::: figure fig:elc-slopes {fig=a1-12-first-and-second-slope width=0.98}
One titration, two ways to its end. Left and middle: the first slope has a peak and the second slope crosses zero. Right: the Gran plot. The open dots are points that the way does not use. Computed, with a scatter of 0.01 in the pH added.
:::

The way with slopes uses the few points in the cliff and throws the others away. It needs them close together, and taking a difference makes the scatter larger. It needs no formula and works for each reaction. The way with a line uses the many points before the cliff, and it does not need the cliff at all. But it needs the right formula. When the cliff is high, both agree. When the acid is weak or the solution thin, the slopes have nothing to hold on to, and the line still has.

Rain is such a case. The acid in it is so thin that no dye turns well. Charles Ophardt described a titration with a burette, a pH meter and Gran's plot for rain and snow, for students [@ophardt1985].

::: check chk:elc-find-the-end
@fig:elc-check-end has four points of a weak acid after the sum.

1. Lay a ruler on the points. Where is the end point?
2. The point at 6 mL lies a little above the ruler. Would you use it?
3. Somebody forgot to multiply by $V$ and drew $10^{-\mathrm{pH}}$ against $V$. Does it also reach zero at the end point? Is it straight?
4. The meter was set with a wrong buffer, and all pH values are 0.10 too low. What happens to the end point?
:::

::: figure fig:elc-check-end {fig=a1-12-check-find-the-end width=0.98}
For the check. Four points of a titration of a weak acid. Invented numbers.
:::
