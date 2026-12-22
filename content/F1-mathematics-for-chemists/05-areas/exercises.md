---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, a ruler and a calculator with $\mathrm{e}^x$ and $\ln$. Before each sum, say in words what the area is, and guess between which two numbers it must lie.

## First steps

::: exercise exr:are-count-squares {level=1 kind=estimation}
@fig:are-prob-count-squares shows the rate of a reaction during ten minutes. What does one small square stand for? Count the squares under the curve, and take the cut ones by eye. How much of the substance has reacted?
:::

::: figure fig:are-prob-count-squares {fig=f1-05-prob-count-squares width=0.85}
For @exr:are-count-squares. A rate on squared paper. The curve is made up.
:::

::: exercise exr:are-three-powers {level=1 kind=computation}
Find these three areas with @eq:are-power. Check each of the three formulas that you use by taking its slope.

1. $3x^2$ from 0 to 2;
2. $1/\sqrt{x}$ from 1 to 4;
3. $1/x^3$ from 1 to 2.
:::

::: exercise exr:are-which-area {level=1 kind=data}
One block of metal is warmed from 100 K to 200 K by a heater that gives 5.0 W all the time. @fig:are-prob-which-area has three graphs of this one run, each with its area. Which of the areas is the heat that went into the block? Give the unit and the size of all three, as well as you can read them.
:::

::: figure fig:are-prob-which-area {fig=f1-05-prob-which-area width=1}
For @exr:are-which-area. (a) The heat capacity against the temperature. (b) The power of the heater. (c) The temperature. All three belong to the same run, with made-up numbers.
:::

::: exercise exr:are-steps-current {level=1 kind=computation views=true}
@fig:are-prob-steps-current shows the current of a rechargeable cell during 50 minutes. Below the axis the cell is charged. How much charge has gone through it on balance? How much charge has moved in all, in one way or the other?

The graph shows amperes. Tell the same 50 minutes once more for the electrons in the wire. How many pass a point of the wire in one second, in each of the four steps, and which way do they go? One electron has a charge of $1.602 \times 10^{-19}$ C.
:::

::: figure fig:are-prob-steps-current {fig=f1-05-prob-steps-current width=0.85}
For @exr:are-steps-current. A current in four steps.
:::

::: exercise exr:are-sketch-area {level=1 kind=data}
The left graph of @fig:are-prob-sketch-area shows a height $f$. Draw into the empty graph beside it the area from 0 up to $x$, for all $x$ from 0 to 6. Where is this area largest? How do you see that place in the left graph?
:::

::: figure fig:are-prob-sketch-area {fig=f1-05-prob-sketch-area width=1}
For @exr:are-sketch-area. Left: a height that is level at first and then falls through zero. Right: room for your drawing.
:::

::: exercise exr:are-five-points {level=1 kind=data views=true}
A tablet fizzes in a glass, and somebody measures how fast the gas comes, once in each minute.

| Time, min | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Gas, mL/min | 12.0 | 7.3 | 4.4 | 2.7 | 1.6 |

How much gas came in the four minutes? Is your number a little too large or a little too small? The readings are made up.

Now go from the table to the glass. Draw the glass at the start and after 4 minutes, with the bubbles in about the right ratio. All bubbles have the same size. Where in your two drawings is the volume that you have computed?
:::

::: exercise exr:are-unit-rate {level=1 kind=context}
Say for each graph what unit its area has and what the area tells, if it tells anything.

1. a reaction rate in mol/L per second, against the time in seconds;
2. the power of a heater in watts, against the time in seconds;
3. the pressure of a gas in kPa, against its volume in litres;
4. a force in newtons, against a distance in metres;
5. a concentration in mol/L, against the time in seconds.
:::

## Two ideas at once

::: exercise exr:are-work-5-25 {level=2 kind=computation}
One mole of an ideal gas is kept at 25 °C and expands from 5.0 L to 25 L. First it does so slowly, with a load that is always only a little smaller than the push of the gas. Compute $w$. In a second run the load drops at once to the value that belongs to 25 L and stays there. How large is $w$ now? Which part of the work is lost, and where do you see this part in the graph of pressure against volume?
:::

::: exercise exr:are-low-baseline {level=2 kind=data}
Two peaks have the true areas 400 mV s and 40 mV s. Each one is 20 s wide at the foot. Somebody draws the baseline 2.0 mV too low, as in @fig:are-prob-low-baseline. Which areas does he find? In truth the first substance is ten times as much as the second. What does he report? Which of the two results suffers more, and why?
:::

::: figure fig:are-prob-low-baseline {fig=f1-05-prob-low-baseline width=1}
For @exr:are-low-baseline. A large and a small peak on the same scale, with a baseline that lies 2 mV too low.
:::

::: exercise exr:are-peak-two-numbers {level=2 kind=computation}
A peak looks like a bell. It is 62 mV high, and at half height it is 4.2 s wide. Find its area and its $\sigma$. For this substance the detector gives an area of 5.0 mV s for each microgram. How much of the substance came through?
:::

::: exercise exr:are-charge-and-back {level=2 kind=derivation}
The charge that has left a small capacitor is $Q = \qty{40}{C} \times (1 - \mathrm{e}^{-t/\tau})$ with $\tau$ = 50 s. Find the current as a function of time. Draw both curves below each other. Then go back: compute the area under your current from 0 to 100 s, and compare it with $Q$ at 100 s.
:::

::: exercise exr:are-overlap {level=2 kind=data}
In @fig:are-prob-overlap two peaks have run into each other, and a program cuts them at the lowest point of the valley. It reports 639 mV s and 263 mV s. Now estimate both areas yourself from the height and the width, with @eq:are-half-width. For the width use the side of each peak that is free. Which peak did the program rob, and of how much?
:::

::: figure fig:are-prob-overlap {fig=f1-05-prob-overlap width=1}
For @exr:are-overlap. Two bells that overlap, and the cut at the valley. The curve is the sum of the two bells.
:::

::: exercise exr:are-mean-range {level=2 kind=computation}
Use the table in @lab:are-ice. Find the mean heat capacity of the ice from 100 K to 200 K, and from 20 K to 70 K. Compare each of them with the mean of the two ends. For which of the two ranges is the short way good enough, and what in the shape of the curve tells you so?
:::

::: exercise exr:are-dose-half-lives {level=2 kind=context}
A drug falls in the blood with a half-life of 4.0 h. The area under its concentration from the start to the end of time is the whole exposure. Which part of this area lies in the first three half-lives? After how many half-lives do you have 99 percent of it, and how many hours are that? A friend says: "After two half-lives it is over, because two halves make a whole." What do you answer? The numbers are made up and are no dose.
:::

## Longer ones

::: exercise exr:are-endless-powers {level=3 kind=derivation}
Two ions with one charge each, plus and minus, pull each other with a force that falls as $1/r^2$.

1. For which powers $n$ is the area under $1/x^n$ from 1 to $\infty$ finite? How large is it then?
2. For one mole of such pairs the force is $B/r^2$ with $B = 1.3894 \times 10^5$ kJ pm/mol. What work does it take to bring the ions of each pair from 282 pm to an endless distance? This is the distance of neighbours in a crystal of table salt, but the sum is for pairs that are far from all others.
3. Which part of the work is done when the distance has grown to ten times its first value?
4. What would be different in a world where the force falls as $1/r$?
:::

::: exercise exr:are-trap-bend {level=3 kind=derivation}
There is another rule for a strip: a flat top with the height that the curve has in the *middle* of the strip. Take the parabola $f = a + bx + cx^2$ and the strip from $-\Delta x/2$ to $\Delta x/2$.

1. Find the true area of the strip.
2. Find the error of the flat top in the middle, and the error of the slanted top. What do you notice about their signs and sizes?
3. Mix the two rules so that the errors cancel. Which rule of the chapter do you get?
4. Test it with $1/x$ from 1 to 3 as one strip.
:::

::: exercise exr:are-tail {level=3 kind=data}
Real peaks often drag a tail behind them. These are the readings of one, every 2 seconds from 0 to 28 s, in mV:

0, 0.9, 10.8, 48.5, 80.0, 53.6, 35.9, 24.1, 16.2, 10.8, 7.3, 4.9, 3.3, 2.2, 1.5.

1. Find the area by strips.
2. Look at the readings after the top. By which factor does each one follow from the last? Which curve is this, and what is its $\tau$?
3. How much area lies behind the last reading?
4. Somebody uses the height and the width at half height, 5.8 s, with @eq:are-half-width. By how much is he wrong?
5. Another one stops the sum at 20 s, "because the peak is over". Which part does he lose?

@fig:are-prob-tail has the peak.
:::

::: figure fig:are-prob-tail {fig=f1-05-prob-tail width=0.85}
For @exr:are-tail. A peak with a tail. The numbers are made up.
:::

::: exercise exr:are-how-many-strips {level=3 kind=estimation}
You want the heat of the ice from 20 K to 270 K to one part in a thousand, so to 5.25 J. How thin must the strips be if their tops are flat and as high as the left edge? How thin may they be if the tops are slanted? For the second question use @eq:are-rule-error and the lines at 20, 30, 260 and 270 K of the table in @lab:are-ice. Test the rule with the five strips of the lab, which missed by 19 J. What do you save with a slanted top?
:::
