---
title: Look at what is left
---

In 1973 the statistician Francis Anscombe published four small tables [@anscombe1973]. Each has eleven points. They come from no experiment. He made them up, and with care. Put each table into the formulas of the last two sections, and this comes out [@nisteda2012].

| | Set 1 | Set 2 | Set 3 | Set 4 |
| --- | --- | --- | --- | --- |
| Mean of $x$ | 9.0 | 9.0 | 9.0 | 9.0 |
| Mean of $y$ | 7.50 | 7.50 | 7.50 | 7.50 |
| Slope $B$ | 0.50 | 0.50 | 0.50 | 0.50 |
| Constant $A$ | 3.0 | 3.0 | 3.0 | 3.0 |
| $u_B$ | 0.12 | 0.12 | 0.12 | 0.12 |
| Scatter $u$ | 1.24 | 1.24 | 1.24 | 1.24 |

You get the same line four times, and it is equally sure each time. Are the four tables alike? Make yourself a picture in your mind before you look at @fig:fit-anscombe-four.

::: figure fig:fit-anscombe-four {fig=f3-09-anscombe-four width=1}
The four sets of Anscombe with their best line, $y = 3.0 + 0.50x$. Data: [@nisteda2012].
:::

Only the first set is what the formulas assume. The second is a smooth curve, and a line is the wrong idea. In the third, ten points lie on a perfect line with the slope 0.35, and one point pulls the best line away from them. In the fourth, ten points stand at the same $x$ and say nothing about a slope. The whole slope hangs on one point. If it is wrong, all is wrong, and nobody can tell.

The formulas cannot see this. Your eyes can, in one second. So the first rule of this section is short: **draw the points before you believe the line.**

## Four shapes {#sec:fit-four-shapes}

A graph with a steep line has one weakness. The line fills the paper from one corner to the other, and the residuals are tiny beside it. Take the line away and draw only the residuals, as large as the paper allows. In @fig:fit-anscombe-rest, the bow of set 2 and the rogue of set 3 stand out.

::: figure fig:fit-anscombe-rest {fig=f3-09-anscombe-rest width=1}
What the line leaves over in the first three sets. Computed from [@nisteda2012].
:::

If the line is right, the residuals are errors, and errors have no plan. You should see points on both sides of zero, everywhere about equally wide, in no order. There are three common ways to be different (@fig:fit-residuals-four-shapes).

::: figure fig:fit-residuals-four-shapes {fig=f3-09-residuals-four-shapes width=1}
Residuals against $x$, simulated. The first is what you hope for. Each of the others breaks one of the conditions.
:::

| Shape | What it tells you | What to do |
| --- | --- | --- |
| No order | nothing against the line | go on |
| A bow | the points follow a curve | use a shorter range, or fit a curve |
| A fan | the scatter grows with $x$ | give the points unequal votes (@sec:where-to-put-the-points) |
| A rogue | one point is of another kind | look for the cause before you do anything (Chapter 10) |

There is a fifth shape, and it hides. Draw the residuals a second time, not against $x$ but in the order in which you took the readings. If they climb or fall with time, something has drifted: a lamp that warms up, a solution that dries out. Chapter 4 tells you how to plan for it (@sec:the-order-of-the-work).

## The clock, seen again {#sec:fit-clock-residuals}

Now look at our own line. For the five means we had the residuals $-7.3$, $-1.5$, $+7.5$, $+8.1$, $-6.8$. Low, low, high, high, low: is that a bow? In @fig:fit-clock-residuals you see both runs of each mixture.

::: figure fig:fit-clock-residuals {fig=f3-09-clock-residuals width=0.9}
The residuals of all ten runs of the clock, with the best line through all ten. A bar joins the two runs of one mixture. The dashed line goes through the middles of the bars. Data: [@kerr2019, Table 1].
:::

Two things stand out.

*A fan.* The two runs with the least vitamin C differ by 5 s, and those with the most by 33 s. A longer wait scatters more. So the single $u$ that we used for all points is too large on the left and too small on the right.

*Perhaps a bow.* The middles of the bars go up and come down. But on the right a third run could move the middle by 10 s or more, and then the bow is gone. Five points can look like a bow by chance. If you give five residuals their signs at random, three groups of equal signs, as we have here, are nothing special.

So the honest answer is: we cannot tell. To find out, you would need more runs at the far end, where the bow shows most and the times scatter most.

## A line that looks perfect {#sec:fit-perfect-line}

The opposite case is more dangerous, because nobody asks. In 1954 Roger Bates and Vincent Bower measured the voltage of a silver electrode against a hydrogen electrode at 17 temperatures from 0 to 95 °C, each of them with many cells [@bates1954, Table 1]. The left side of @fig:fit-line-to-residual shows the points and the best line. Would you doubt it?

::: figure fig:fit-line-to-residual {fig=f3-09-line-to-residual width=1 interactive=line-to-residual}
The standard potential of the silver/silver chloride electrode. Left: 17 temperatures and their best line, with the slope $-0.76$ mV for each degree. Right: the residuals of the same line in millivolts. Data: [@bates1954, Table 1].
:::

On the right side the same residuals are drawn ten times as tall. They form a clean bow. At 0 °C the line is wrong by 3.8 mV, and the voltages are known to a few hundredths of a millivolt. The line misses this point by a hundred times its uncertainty.

Nothing scatters here. The bow is the message: the voltage does not fall evenly, it falls faster when it is warm. The 3.8 mV would matter in a measurement of pH. At 0 °C one unit of pH is 54 mV, so 3.8 mV are an error of 0.07.

Whether the line is good depends on what you need. To know the voltage to 5 mV, take the line. To know it to 0.1 mV, take a curve, or a line over ten degrees only.

## The gas standards in the order of work {#sec:fit-in-order}

Now we go back to the cylinders of NIST. Each of the five standards was read ten times. The best line goes through the five means, and @fig:fit-residuals-in-order has the residuals of all 50 single ratios.

::: figure fig:fit-residuals-in-order {fig=f3-09-residuals-in-order width=1}
Fifty residuals of the gas standards, in thousandths of the ratio. The runs of one cylinder stand in the order of the table. A bar marks the mean of each group. Data: [@possolo2015, example E18].
:::

Go through the list. *A bow?* The means go down, up, down, near zero, near zero. No. *A fan?* The groups are about equally wide, with standard deviations from 0.0015 to 0.0024. No. *A rogue?* The lowest point is the last run of S113, at $-4.6$. With a standard deviation of 2 among 50 readings, one such point is no surprise. *An order in time?* Some groups seem to fall for a few runs, but the others do not. The table does not say in which order the cylinders took their turns, so we cannot look further.

And the mean of S097, at $+1.0$: is it too high? The mean of ten readings with a standard deviation of 2 scatters by $2/\sqrt{10} = 0.6$. So S097 lies 1.6 such steps from the line, and among five cylinders this is nothing special.

We found nothing. That is a result, and a good one: the line may be used.

::: pitfall pit:fit-looking-for-shapes
If you look long enough, you find a shape in every cloud. Two high points beside each other are not a bow, and one far point among fifty is not a rogue. Before you believe a shape, ask what you would see if there were none, and think of the first picture in @fig:fit-residuals-four-shapes. And do not throw a point out because it spoils the picture.
:::

::: check chk:look-at-what-is-left
1. The residuals of eight points, from left to right, are $+3$, $+1$, $-1$, $-3$, $-2$, $-1$, $+1$, $+2$. Which shape is it? What would you do?
2. Why can the residuals of a best line never all be positive?
3. In set 4 of Anscombe, what is the residual of the far point at $x = 19$? Explain without a calculation.
4. A student measures ten standards in the order of rising concentration. The residuals form a bow. She says that the instrument is not linear. What else could it be, and how should she have worked?
:::

The line of the gas standards has passed. Now it can do the work for which it was made.
