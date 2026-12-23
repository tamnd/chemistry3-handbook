---
title: What is left over
---

Take the reading, take away the fit, and look at what is left over. The rest is called a residual (F3, Chapter 9), and it is the part of the data that your law did not explain. If the law is right, only the errors of the readings are left. They should look like errors: up and down, with no plan.

So a good fit leaves boring residuals. The interesting ones are a message.

## Three orders on trial {#sec:hon-three-orders}

Chapter 2 has the curves for order zero, one and two (@sec:fad-the-power). We fit all three to run 26, each with its own best start and its own best constant. Every law gets the best chance that it can have.

::: figure fig:hon-residuals-of-three-orders {fig=p4-03-residuals-of-three-orders width=1}
Run 26 with three laws, and below each what is left over. Order zero stops at nothing and leaves gaps up to 32 mmHg. Order two leaves up to 28. Order one leaves less than 1 mmHg, and its residuals are drawn on the same scale as the others.
:::

::: example ex:hon-order-by-residual (An order from what is left over)
The number $\bar{d}$ is the mean size of a residual, without its sign, in run 26.

| Order | $\bar{d}$, mmHg | $\bar{d}$ as a part of the start | $r^2$ | Signs of the residuals |
| --- | --- | --- | --- | --- |
| 0 | 14.5 | 4.4 % | 0.950 | `+++--------+++++` |
| 1 | 0.35 | 0.11 % | 0.99997 | `+++-+----++-++++` |
| 2 | 13.5 | 4.1 % | 0.958 | `--+++++++-------` |

Two of the laws miss the points by forty times as much as the third. The gauge was read to 1 mmHg, so only order one can live with these data. The signs say it too. Order two is too high, then too low, then too high again. A curve of the wrong shape crosses the data two times, and between the crossings the residuals keep one sign.
:::

Look at the column $r^2$. It compares your curve with no law at all, a level line (@def:fit-r2). A value of 0.958 sounds like a school grade near the top, and the law behind it is wrong by 28 mmHg at the end of the run. So $r^2$ is no judge of a law. The residuals are.

## Learn to read them {#sec:hon-read-residuals}

A pattern in the residuals has a shape, and the shape often has a cause that you can name.

::: figure fig:hon-patterned-residuals {fig=p4-03-patterned-residuals width=1}
Four sets of residuals with one size of scatter. Noise: nothing more to find. A bow: the curve has the wrong shape. A step: something happened at one moment, as when somebody touches the instrument. A trend at the end: the end is wrong, or the zero of the instrument drifts. All invented.
:::

A bow is what a wrong order leaves. A step has nothing to do with chemistry in most cases, and the notebook may know more about it than the computer: "11:20, door opened". A trend at the end is the subject of the next section.

Then there is the fan, narrow on one side and wide on the other. It says nothing against the law. It says that the points have different errors, and that you gave them equal weights.

How much pattern is too much? There is a small test that needs no formula. Count how often the sign changes from one point to the next.

::: figure fig:hon-runs-of-signs {fig=p4-03-runs-of-signs width=1}
The signs of the residuals in run 26 for two of the notes. If chance made them, each neighbour would change the sign about every second time: 7.5 changes in 15 steps, uncertain by 1.9. The equal-vote line of note 1 has 2. The curve of note 3 has 8.
:::

With a coin for each step, 15 tosses give 2 heads or fewer only 4 times in 1000. So the residuals of note 1 are no accident: plus at the start, minus in the middle, and one large plus at the last point. The line has been pulled. (The test is rough. A fit makes neighbours differ a little by itself, and a table that was read from a drawn curve makes them agree. Take it as a hint to look, and not as a verdict.)

::: figure fig:hon-residual-reader {fig=p4-03-residual-reader width=1 interactive=residual-reader}
Choose the order, and choose how long you follow the run. Below the curve you see what is left over. Begin with order two and a short run, and find the time when it can no longer hide.
:::

## A run that says nothing {#sec:hon-too-short}

If you played with @fig:hon-residual-reader, you have met the second lesson of this section. A wrong law needs *room* to show itself.

@fig:hon-too-short-to-know has a run that was stopped when 30 percent had reacted. Its signal has an error of about 1 percent. Order one leaves a scatter of 0.70, and order two leaves 0.77. Both sets of residuals look like noise, and they are noise. You could throw a coin. But the two laws disagree about the future. For minute 30 the first one promises 17 percent left, and the second one 32.

::: figure fig:hon-too-short-to-know {fig=p4-03-too-short-to-know width=1}
Two laws through the same ten points. Within the run nobody can tell them apart. Follow the curves to minute 30, and one reading there decides. Invented readings with a scatter of 1 percent of the start.
:::

How long is long enough? Chapter 2 looked at the *largest* gap with a start that is known (@sec:fad-how-far). Now the start is free too, and we take the mean gap. We let a computer make perfect points of order one, without any error, and fit order two to them as well as it can. The gaps that remain are all that the wrong law can ever show you.

| Part that has reacted | Mean gap of the wrong law, % of the start | $r^2$ of the wrong law |
| --- | --- | --- |
| 30 % | 0.4 | 0.998 |
| 50 % | 1.4 | 0.992 |
| 75 % | 3.6 | 0.974 |
| 90 % | 5.9 | 0.951 |

(The mean here is the root of the mean square, for 20 points with equal steps.) Compare the middle column with your instrument. With an error of 1 percent for each reading you cannot tell order one from order two in the first 30 percent. After 75 percent a few points are enough.

And look at the last column. It goes the wrong way! The *shorter* the run, the better the $r^2$ of the wrong law. Whoever stops early gets a fine number for a law that nobody has tested.

::: pitfall pit:hon-too-good (Too good is a message too)
Suppose that your instrument has an error of 1 mmHg and your residuals are 0.1. Do not celebrate. Somebody has smoothed the numbers before you got them, or the program has as many free numbers as you have points. In run 26 the scatter is 0.45 mmHg, and the gauge was read to 1. We know the reason (@sec:hon-valley), and we will not use this small scatter without a remark.
:::

::: check chk:what-is-left-over
1. A fit of order one to a run leaves these signs: `----+++++++++---`. What would you try next?
2. Your friend shows $r^2$ = 0.9991 for a line of logarithms and says that the order is one. Which picture do you ask for?
3. A run was stopped at 25 percent. Order one and order two fit equally well. What do you write in the report about the order?
4. @fig:hon-check-pattern shows what is left over after a plain line of logarithms with equal votes. The gauge has the same error at all times. What is wrong here: the law, or something else?
:::

::: figure fig:hon-check-pattern {fig=p4-03-check-pattern width=0.8}
For the check question 4. The residuals of $\ln c$, with a line of equal votes. Invented readings of a decay of order one.
:::

So far somebody told us where the run ends. What if nobody knows?
