---
title: What best means
---

Before we use a line for the label of a cylinder, let us practise on a smaller set, with numbers that fit on one sheet of paper. It is a set of times.

Two clear liquids are mixed in a glass. For a minute or longer nothing is seen. Then the whole glass turns dark blue at once. This is a clock reaction, and one of them runs on vitamin C. As long as there is vitamin C in the glass, no blue can stay. When it is used up, the blue comes. R. Kerr and two colleagues made this clock in 2019 from things of a pharmacy and a kitchen. They took five amounts of vitamin C, ran each of them twice, and wrote down the time until the blue [@kerr2019, Table 1].

| Vitamin C (mg) | 41.7 | 55.6 | 83.3 | 111.1 | 166.7 |
| --- | --- | --- | --- | --- | --- |
| First run (s) | 48.12 | 68.72 | 116.86 | 153.03 | 243.67 |
| Second run (s) | 43.56 | 74.32 | 122.34 | 168.08 | 210.94 |
| Mean (s) | 45.8 | 71.5 | 119.6 | 160.6 | 227.3 |

@fig:fit-clock-points shows these times.

::: figure fig:fit-clock-points {fig=f3-09-clock-points width=0.9}
More vitamin C, more time. The small rings are the two runs of each mixture, and the filled dot is their mean. Data: [@kerr2019, Table 1].
:::

They rise, and they lie nearly on a line, but not exactly. Lay a ruler on them and you can choose: through these two, or between those two. How many seconds does the clock gain for one milligram of vitamin C? Each position of the ruler gives another answer.

## Three candidates {#sec:fit-three-candidates}

For work by hand we round to whole numbers. We call the milligrams $x$ and the seconds $y$:

| $x$ | 42 | 56 | 83 | 111 | 167 |
| --- | --- | --- | --- | --- | --- |
| $y$ | 46 | 72 | 120 | 161 | 227 |

@fig:fit-three-lines has three lines. Vote before you look at its lower part.

- *Line (a)* goes exactly through the first and the last point. Its slope is $(227 - 46)/(167 - 42) = 1.448$.
- *Line (b)* starts at zero, because with no vitamin C there is nothing to wait for. It has the slope 1.4.
- *Line (c)* goes through none of the points.

::: figure fig:fit-three-lines {fig=f3-09-three-lines width=1}
Three lines for the same five points. The bars below show how far each point lies above or below its line, in seconds. The numbers under the bars are explained in the text. Data: [@kerr2019, Table 1], rounded.
:::

Many people like line (a), since a line that hits points looks more right than one that misses them all. Stephanie Casey asked 33 students of about fourteen years to lay a straight wire on such dots and to say why they laid it there. The most common reason, from 13 of them, was to go through as many points as possible [@casey2015, Table 1].

But look at the bars. Line (a) is perfect at two points and pays for it at the three others. All of them lie above it, two of them by 15 seconds. The points have scatter in them. The first one happened to be 46 s, and with another pair of runs it might have been 43 or 49. There is no reason to trust this point fully and the middle one not at all.

A good line should treat all five alike. So we need a rule that looks at all the bars together.

## What a line leaves over {#sec:fit-residual}

First a name for the bars.

::: definition def:fit-residual (Residual) {lean="none: a definition, with nothing to prove"}
A line $y = A + Bx$ has the slope $B$ and the constant $A$. The **residual** of the point $(x_i, y_i)$ is what the line leaves over:
$$ d_i = y_i - (A + B x_i). $$ {#eq:fit-residual}
It is positive when the point lies above the line and negative when it lies below. It has the unit of $y$.
:::

Now add up the five residuals of line (b): $-12.8 - 6.4 + 3.8 + 5.6 - 6.8 = -16.6$. The sum of residuals is no good as a measure, for the reason that you know from @sec:sca-distances. Plus and minus cancel. A line that misses badly on both sides can have the sum zero.

So we do what we did there. We square each residual, and add the squares.

| Line | Residuals (s) | Sum of squares (s²) |
| --- | --- | --- |
| (a) | $0,\ +5.7,\ +14.6,\ +15.1,\ 0$ | 475 |
| (b) | $-12.8,\ -6.4,\ +3.8,\ +5.6,\ -6.8$ | 297 |
| (c) | $-7.3,\ -1.5,\ +7.5,\ +8.1,\ -6.8$ | 223 |

By this measure (c) wins, and the line that hits two points comes last. We now take it as the meaning of the word.

::: definition def:fit-best-line (The line of least squares) {lean="none: a definition, with nothing to prove"}
The best line through $N$ points is the one for which the sum of the squared residuals
$$ \sum_{i=1}^{N} d_i^2 = \sum_{i=1}^{N} (y_i - A - B x_i)^2 $$ {#eq:fit-sum-of-squares}
is as small as it can be. This rule is called **least squares**.
:::

Is this a law of nature? It is a choice, and there are others. You could add the residuals without their signs. That works too, and it is less upset by a single wild point. Here is why chemists start with the squares.

- One large miss counts more than several small ones. Two residuals of 5 give 50, but one of 10 gives 100. When all points are equally good, a line that misses one of them by far is suspicious.
- The rule agrees with what you do already. Suppose that all five points have the same $x$. Then the line can only choose a height, and the height with the smallest sum of squares is the mean, as you saw in @fig:sca-sample-mean-is-too-near. The best line is a mean that is allowed to tilt.
- There is exactly one best line, and you can compute it with a pencil. The next section does it.

@fig:fit-squares-on-a-line shows the sum as an area. Each residual is the side of a square, and the best line is the one with the least violet paint.

::: figure fig:fit-squares-on-a-line {fig=f3-09-squares-on-a-line width=1 interactive=squares-on-a-line}
Each square has a residual as its side. Left: a line close to the best one. Right: the same line turned about its middle until its slope is 1.65. The square of the last point grows to almost ten times its area, and all five areas add to nearly three times as much. Data: [@kerr2019, Table 1], rounded.
:::

You can do the search with these pictures. Turn the line a little, add the areas, turn again. @fig:fit-sum-against-slope shows what comes out if you try all slopes. The sum is a valley, and the best slope lies at its lowest place, at 1.44 s for each milligram.

::: figure fig:fit-sum-against-slope {fig=f3-09-sum-against-slope width=0.8}
The sum of squares for lines of many slopes. Each line has the height that is best for its slope. The floor of the valley is not at zero: even the best line leaves 223 s². Data: [@kerr2019, Table 1], rounded.
:::

## Why the distance is vertical {#sec:fit-why-vertical}

The shortest way from a point to a line is not the vertical one. So why did we measure up and down? There are two reasons.

The first is about the chemistry. The amount of vitamin C is known well: it was a tablet with a stated mass, and a measured volume of water. The time is not known well. The two runs with the most vitamin C are 33 seconds apart. So if a point is off the line, it is mostly the time that is off, and the time is drawn upwards. The residual is a guess at the error of $y$.

The second is about the paper. Seconds and milligrams are different things. A shortest way that goes a bit in one direction and a bit in the other mixes both. Draw the graph half as high, and the shortest way ends at another point of the line, as in @fig:fit-why-vertical. The answer would depend on the shape of the paper.

::: figure fig:fit-why-vertical {fig=f3-09-why-vertical width=0.9}
One point and one line, drawn high and drawn flat. The violet distance, straight down, meets the line at the same $x$ in both. The dashed one is the shortest way on the paper, and it meets the line at $x = 71$ in the first drawing and at 64 in the second.
:::

This gives a rule for the work. Put the quantity that you know well on the $x$ axis, and the one that scatters on the $y$ axis. If both scatter by much, this method is no longer right, and the slope comes out too small. There are methods for that case, and NIST used one of them for its cylinders. We come back to it in the data lab (@lab:fit-sulfur-dioxide).

::: check chk:what-best-means
1. A line has the residuals $+2$, $-2$, $+2$ and $-2$. Another has $0$, $0$, $0$ and $+4$. Which one is better by least squares?
2. Can the sum of the squared residuals be zero? What would it mean?
3. You measure the volume of a gas at five temperatures. The thermometer is good to 0.1 °C and the volume to 2 percent. What goes on which axis?
4. Someone moves the whole line (c) up by 1 s and leaves its slope as it is. The residuals of (c) are $-7.3$, $-1.5$, $+7.5$, $+8.1$ and $-6.8$. Does the sum of squares grow or shrink, and by about how much?
:::

To try all slopes takes a computer or much patience. But the valley in @fig:fit-sum-against-slope has the shape of a parabola, and you know how to find the lowest point of a parabola.
