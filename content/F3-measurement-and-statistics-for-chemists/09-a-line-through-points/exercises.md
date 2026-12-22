---
title: Problems
---

The stars count the steps. One star needs one idea of this chapter in a new case. Two stars need two ideas, or one idea and some data. With three stars you have to find the way yourself, and there is a hint in the solutions. Before you compute a slope, lay a ruler on the points and guess it. Afterwards, add up the residuals. If they do not give zero, look for the slip first.

## First steps

::: exercise exr:fit-four-points {level=1 kind=computation}
A cup of water stands on a small heater. After 1, 2, 4 and 5 minutes it is warmer by 3, 4, 9 and 10 °C. @fig:fit-problem-four-points has the points. Lay a ruler on them and write down your slope. Then find the best line by hand, with its residuals. How warm does the water get in one minute, and how sure is the number?
:::

::: figure fig:fit-problem-four-points {fig=f3-09-problem-four-points width=0.72}
For @exr:fit-four-points. The numbers are made up.
:::

::: exercise exr:fit-four-stories {level=1 kind=context views=true}
@fig:fit-problem-four-stories has the residuals of four calibrations. In each, the signal is the colour of a dye in water. Which picture belongs to which story? For each story, say what happens in the glass, to the particles of the dye or to the light.

- *First story.* The strongest solutions are so dark that hardly any light gets through, and the signal cannot grow any more.
- *Second story.* One flask was filled above its mark.
- *Third story.* Each standard was made with a pipette that is good to 3 percent of the amount.
- *Fourth story.* The standards are good, and the last digit of the display jumps up and down.
:::

::: figure fig:fit-problem-four-stories {fig=f3-09-problem-four-stories width=1}
For @exr:fit-four-stories. Residuals against the concentration, simulated.
:::

::: exercise exr:fit-dispenser {level=1 kind=computation}
A bottle with a pump lets out a set volume of water. Somebody sets twelve volumes, weighs the water each time, and fits a line of mass against volume. The slope is $0.9920 \pm 0.0021$ g/mL and the constant $0.004 \pm 0.012$ g. One millilitre of water at this temperature has a mass of 0.9982 g. Is the pump right? Say what the slope tells you and what the constant tells you.
:::

## Two ideas at once

::: exercise exr:fit-rogue-out {level=2 kind=data}
Leave the rogue out of the third set of Anscombe. The other ten points are in @fig:fit-problem-rogue-out. At $x = 4$ to 12 the $y$ are 5.39, 5.73, 6.08, 6.42, 6.77, 7.11, 7.46, 7.81 and 8.15, and at 14 it is 8.84. Find the best line, by hand or with a spreadsheet. How many times the new scatter $u$ does the rogue at (13, 12.74) lie above it? May you leave it out for good?
:::

::: figure fig:fit-problem-rogue-out {fig=f3-09-problem-rogue-out width=0.76}
For @exr:fit-rogue-out. The third set of Anscombe without its rogue, whose place is marked with a ring. Dashed: the best line of all eleven points. Data: [@nisteda2012].
:::

::: exercise exr:fit-read-a-colour {level=2 kind=computation}
Five standards with 0, 2, 4, 6 and 8 mg of a dye in a litre give the signals 0.003, 0.119, 0.246, 0.360 and 0.482 (@fig:fit-problem-read-a-colour). An unknown gives 0.301, 0.305 and 0.299. How much dye is in it, and how sure are you? Which would help more, two more standards or three more readings of the unknown?
:::

::: figure fig:fit-problem-read-a-colour {fig=f3-09-problem-read-a-colour width=0.8}
For @exr:fit-read-a-colour. Five standards and, dashed, the mean signal of the unknown. The numbers are made up.
:::

::: exercise exr:fit-five-cups {level=2 kind=data views=true}
@fig:fit-problem-five-cups shows the same cup on the same scale, five times, with more and more of a clear liquid in it. Read the pictures, make a table, and find the density of the liquid. Is it water? The best line has a constant that is far from zero. What does it mean, and how can you check it?
:::

::: figure fig:fit-problem-five-cups {fig=f3-09-problem-five-cups width=1}
For @exr:fit-five-cups. The volume stands above each cup, and the display shows what the scale says. The numbers are made up.
:::

::: exercise exr:fit-perfect-report {level=2 kind=context}
A report says: "The calibration was perfect, with $r^2 = 1.000$." In its table you find two standards. How large are the residuals, the degrees of freedom and the scatter $u$? What do you ask the laboratory to do, and what is the smallest thing that would help?
:::

::: exercise exr:fit-line-through-zero {level=2 kind=derivation}
Sometimes you know that a line goes through zero. Then it is $y = bx$, with one unknown. Complete one square, and show that the best slope is $b = \sum x_i y_i/\sum x_i^2$. Compute it for the five points of the clock (@ex:fit-by-hand), with its uncertainty $u/\sqrt{\sum x_i^2}$. What do you divide by in $u$, $N - 1$ or $N - 2$? The new uncertainty is less than half of the old one. Is this a gift?
:::

::: exercise exr:fit-keep-the-constant {level=2 kind=context}
Five standards with 2, 4, 6, 8 and 10 mg/L give the line $y = 0.02 + 0.250\,x$, and the constant is $0.02 \pm 0.03$. A colleague says: "It agrees with zero, so I leave it out." The line through zero for the same points has the slope 0.2527. Read back the signals 1.50 and 0.10 with both lines. What do you say to your colleague?
:::

::: exercise exr:fit-lever {level=2 kind=estimation}
Five points lie on a line, at $x = 1$, 2, 3, 4 and 5. Now somebody makes a mistake, and the last one comes out too high by 10 (@fig:fit-problem-lever). Guess first: where does the new best line pass at $x = 5$? Draw it in the figure. Then compute it. How large is the residual of the wrong point, and what does this mean for somebody who hunts for mistakes?
:::

::: figure fig:fit-problem-lever {fig=f3-09-problem-lever width=0.69}
For @exr:fit-lever. The old line, and the last point after the mistake.
:::

::: exercise exr:fit-two-methods {level=2 kind=data}
Two laboratories measure the same substance, each with its own method (@fig:fit-problem-two-methods). Method 1 has standards from 0 to 20 mg/L, the slope 0.050 L/mg, the scatter $u = 0.0144$ and $r^2 = 0.999$. Method 2 has standards from 0 to 2 mg/L, the slope 1.20 L/mg, $u = 0.156$ and $r^2 = 0.98$. Which method do you take for a sample with about 1 mg/L, and which for one with about 15 mg/L?
:::

::: figure fig:fit-problem-two-methods {fig=f3-09-problem-two-methods width=1}
For @exr:fit-two-methods. The two calibrations, simulated. The signals have no unit.
:::

## An evening's work

::: exercise exr:fit-coffee {level=3 kind=derivation}
Somebody spilled coffee on a laboratory notebook. Five standards stood at $x = 1$, 2, 3, 4 and 5. The residuals of the first three can still be read: $+2$, $-1$ and $-3$. The last two are gone. Show that the residuals of a best line obey two rules, $\sum d_i = 0$ and $\sum X_i d_i = 0$, and find the two that are missing. What does this say about the $N - 2$ in @eq:fit-scatter?
:::

::: exercise exr:fit-twice-as-wide {level=3 kind=derivation}
The band in @fig:fit-constant-far-away is narrowest at the mean of the $x$. Show this from the formula for the height of a line. Then find how far you may go from the mean until the band is twice as wide as at its narrowest. Do it for five points at 1, 2, 3, 4 and 5, and for a million points spread evenly from 0 to $L$. (For these, $S_{xx} = NL^2/12$.) What do you notice?
:::

::: exercise exr:fit-root-three {level=3 kind=derivation}
You have $N$ readings between 0 and $L$, and $N$ is even. Plan 1 spreads them evenly, from 0 to $L$. Plan 2 puts half at each end. Show that plan 2 makes $u_B$ smaller by the factor $\sqrt{3(N-1)/(N+1)}$. How large is it for ten readings, and what is it for a million? (The squares of the first $n$ whole numbers add up to $n(n+1)(2n+1)/6$.)
:::

::: exercise exr:fit-short-enough {level=3 kind=data}
The silver electrode has a bow, but a short piece of a bow is nearly straight. Here are its voltages round 25 °C [@bates1954, Table 1].

| $t$ (°C) | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 | 45 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E^\circ$ (mV) | 234.13 | 231.42 | 228.57 | 225.57 | 222.34 | 219.04 | 215.65 | 212.08 | 208.35 |

Fit a line to all nine, and find the largest residual. Foretell the largest residual for the five temperatures from 15 to 35 °C, and then fit them. Over which range is a line good to 0.1 mV?
:::

::: exercise exr:fit-hidden-order {level=3 kind=data}
Eight standards were read one after the other. The number beside each point in @fig:fit-problem-hidden-order says when it was read.

| Run | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ | 5 | 2 | 3 | 8 | 4 | 7 | 6 | 1 |
| $y$ | 12.7 | 6.9 | 9.4 | 19.9 | 12.1 | 18.6 | 17.1 | 7.3 |

The residuals against $x$ show no shape. Find the shape that hides in them, and take it out. What happens to the slope and to the scatter? And what would have happened if the same instrument had read the standards from the weakest to the strongest?
:::

::: figure fig:fit-problem-hidden-order {fig=f3-09-problem-hidden-order width=0.8}
For @exr:fit-hidden-order. Eight residuals against $x$, each with the number of its run. The numbers are made up.
:::

::: exercise exr:fit-slope-of-a-log {level=3 kind=derivation}
A substance is used up, and every ten minutes half of it is gone. Its amount is read at 0, 10, 20, 30 and 40 minutes, as 100, 50, 25, 12.5 and 6.25, and each reading is good to $\pm 1$. To get a line you draw $\ln y$ against the time. Show that the bar of $\ln y$ is $1/y$. Which share of $u_B^2$ comes from the last point, if all points have the same vote? What are the right weights, and how much better does $u_B$ get?
:::

::: exercise exr:fit-one-hour {level=3 kind=context}
How fast does a wet cloth dry? You may use a kitchen scale for one hour and read it ten times. First trials say that the cloth loses about 12 g in an hour and that a reading scatters by 0.2 g. Plan the ten readings: when do you take them, how sure will the slope be, and how will you see if the drying slows down? One rule of @sec:fit-ends-hide cannot be kept here. Which one, and what do you do about it?
:::
