---
title: Draw the chart yourself
---

**Not yet tested by a person.**

In @fig:pum-friction-chart the curve bends all the time, but over a short part it looks straight. A straight line on such paper is a power. A power is easy to compute with. How far can one trust it?

::: lab lab:pum-draw-the-chart (A power that works until it does not) {kind=data data=T2/pipe-friction}

**The numbers.** These eight points were measured in polished pipes, in two laboratories [@josephyang2008].

| Re | 8162 | 18,990 | 41,440 | 98,460 | 408,100 | 1,342,000 | 6,103,000 | 35,540,000 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $f$ | 0.0336 | 0.0267 | 0.0222 | 0.0182 | 0.0138 | 0.0113 | 0.0090 | 0.0071 |

1. Take the logarithm (base 10) of all sixteen numbers. Three digits after the point are enough.
2. Draw $\log f$ against $\log\mathrm{Re}$ on squared paper. Take 1 cm for 0.5 on the axis along and 1 cm for 0.1 on the axis up.
3. Lay a ruler through the *first four* points. Read its slope $n$. The line is $f = A\,\mathrm{Re}^n$. Get $A$ from one place on the line.
4. By how many percent does your line miss each of the first four points?
5. Now use the line for the other four points. This is a forecast. Compute it, and then compare it with the measured numbers.
6. Compute $f$ for the last point with @eq:pum-smooth, too. Three rounds are enough. Which of the two formulas is nearer?
7. Write one sentence for a friend who would like to use your power. Say where he may use it.

If you like computers, take all 85 points of the data set and let the program find the line.

:::

## What the numbers say {#sec:pum-chart-find}

Cover this part until you have your own line.

The first four points lie on a line with the slope −0.25, and $A$ is about 0.31. With them the line is off by only 1 %. So far it looks like a law. Many books print it as $f = 0.316\,\mathrm{Re}^{-1/4}$.

| Re | 408,100 | 1,342,000 | 6,103,000 | 35,540,000 |
| --- | ---: | ---: | ---: | ---: |
| measured | 0.0138 | 0.0113 | 0.0090 | 0.0071 |
| the line | 0.0127 | 0.0094 | 0.0065 | 0.0042 |
| line against measured | −8 % | −16 % | −28 % | −41 % |

The forecast gets worse with each step, always to the same side. Nothing in the first four points warned you. The formula with the logarithm gives 0.0068 for the last point, 4 % too little. It bends as the points bend.

This is what a correlation is. *Inside its range it is a good servant. Outside it is a stranger.* So write the range beside each formula that was fitted, as we did beside ours.

## Change one thing {#sec:pum-chart-change}

The same data set has the pipes of Nikuradse with sand on the wall. Take the row with 30 grains across the pipe and draw it on the same paper. Where does it leave your line? And can any power of Re describe its right half?
