---
title: Strips
---

The block of ice is at 260 K now and gets ten kelvin warmer. How much heat goes in on this short piece of the way?

Here the two friends of the opening nearly agree. The table gives 36.03 J/K at 260 K and 37.35 J/K at 270 K. With the first number the heat is 360 J, with the second it is 374 J. Somewhere between the two lies the truth, and the quarrel is about 13 J.

So the trouble is not the multiplication. It is the length of the way. Over 253 K the heat capacity grows to nineteen times its value, and over ten kelvin it hardly moves. @fig:are-heat-capacity shows the whole table.

::: figure fig:are-heat-capacity {fig=f1-05-heat-capacity width=0.85}
The heat that warms one mole of ice by one kelvin, against its temperature. The points are values of a formula that was fitted to many measurements, and not single measurements [@iapws2009].
:::

## Why cold ice takes so little {#sec:are-cold-ice}

What do the molecules do with the heat? They stay in their places in the crystal and swing about them. Heat makes them swing more. But they take energy only in packets of a fixed size, as P2 tells in @sec:why-adding-up. In ice near 20 K there is hardly ever enough energy in one place for a whole packet. So most molecules cannot take part, and a little heat already makes the ice a kelvin warmer. In warmer ice more and more of them join in. @fig:are-ice-three-views has the step from 260 K to 270 K as you see it, as the molecules do it, and as a sum.

::: figure fig:are-ice-three-views {fig=f1-05-ice-three-views width=1}
One step of the way in three views. The full circles show how far each molecule swings at 260 K, the dashed ones at 270 K. The difference is drawn much too large, and real molecules swing in three directions.
:::

The sum is a product with units: J/K times K gives J.

## One strip {#sec:are-one-strip}

Now look at the same product on the graph. The height of the curve is the heat capacity, in J/K. The step to the right is a change of temperature, in K. Height times width is the area of a strip. So the *area* of the strip stands for the heat, as in @fig:are-one-strip.

::: figure fig:are-one-strip {fig=f1-05-one-strip width=0.85}
Two strips of ten kelvin. With the heights at their left ends the first one has 112 J and the second one 360 J. The same step costs three times as much heat when the ice is warmer.
:::

The friend who found 9.6 kJ also drew a strip. It was one single strip, 253 K wide and as high as the *end* of the curve. @fig:are-rectangle shows what is wrong with it. All the area above the curve is heat that never went in.

::: figure fig:are-rectangle {fig=f1-05-rectangle-too-big width=0.85}
The rectangle with the last value is 9.6 kJ. The area under the curve is 5.4 kJ, and the rest does not exist.
:::

And the mean of the two values, the third vote? The mean of 2.0 and 37.8 is 19.9 J/K, and times 253 K this gives 5.0 kJ. That is much nearer. It still misses, because the curve is not a straight line. It bulges upward.

## Too small, too large {#sec:are-too-small}

So cut the way into short pieces and add up their strips. But which height does a strip get? The heat capacity grows inside each strip as well. Take both ways and see how far they are apart.

::: example ex:are-five-strips (Five strips with pencil and paper)
Go from 20 K to 270 K in five steps of 50 K. The table gives 2.01, 11.24, 18.40, 24.52, 30.81 and 37.35 J/K at the six ends.

First give each strip the height at its *left* end. Every strip is too low, since the curve goes up inside it. The heights add up to 86.98 J/K, and
$$ \qty{50}{K} \times \qty{86.98}{J/K} = \qty{4349}{J}. $$
Now give each strip the height at its *right* end. Every strip is too high. The heights add up to 122.32 J/K, and
$$ \qty{50}{K} \times \qty{122.32}{J/K} = \qty{6116}{J}. $$
The heat is more than 4.3 kJ and less than 6.1 kJ.
:::

The gap is wide, but look at what we have. No formula was used, and no trust. The true heat *must* lie between the two numbers. @fig:are-left-and-right shows why.

::: figure fig:are-left-and-right {fig=f1-05-left-and-right width=1}
Five strips from 20 K to 270 K. Left: each strip has the height at its left end, and the sum is too small. Right: each has the height at its right end, and the sum is too large.
:::

How do you bring the two numbers closer together? Take more strips. The table has a value every 10 K, so make 25 strips. The low sum is 5074 J, and the high sum is 5427 J. The gap was 1767 J, and now it is 353 J. It is five times smaller for strips that are five times thinner. Is this an accident?

::: derivation der:are-bounds (The gap between the two sums)
Let a curve $f$ rise from $f(a)$ to $f(b)$. Cut the way from $a$ to $b$ into strips of the same width $\Delta x$. In each strip the high sum has a small box more than the low sum. The box is $\Delta x$ wide, and its height is the rise of the curve inside this strip.

Push all these boxes sideways until they stand on top of each other, as in @fig:are-more-strips. They have the same width, so they make one column. Its height is the sum of all the rises. This is the rise of the curve from one end to the other:
$$ \text{gap} = \Delta x\,\bigl(f(b) - f(a)\bigr). $$ {#eq:are-gap}
The height of the column does not depend on the strips. Its width does. Thin strips make a thin column.
:::

::: lean der:are-bounds
**A computer checked this.** Lean checked @eq:are-gap for any curve and any number of strips. For a curve that never falls between $a$ and $b$ it also checked that the area is at least the low sum and at most the high sum. The curve may be bent, and it may even jump.
:::

::: figure fig:are-more-strips {fig=f1-05-more-strips width=1 interactive=ice-strips}
The same way with 5, 10 and 25 strips. The dark boxes are the gap between the low sum and the high sum. On the right of each picture they stand in one column. It keeps its height and gets thinner.
:::

Test it. The curve rises by 37.35 − 2.01 = 35.34 J/K. Times 50 K this is 1767 J, and times 10 K it is 353 J, as we found. Do you want to know the heat to 1 J? Then the strips must be about 1/35 of a kelvin wide. That is much work, but nothing in it is new, and you know beforehand that it will be enough. For a curve that falls the same holds, with the two sums exchanged. A curve that goes up and down is cut at its tops and its valleys first, so that each piece only climbs or only falls.

## A sign for the sum {#sec:are-integral}

The low sums climb, the high sums come down, and the gap goes away. Only one number lies between them all. This number gets a name.

::: definition def:are-integral (The area as a number) {lean="none: a definition, with nothing to prove"}
Let $f$ be a quantity that depends on $x$. Cut the way from $a$ to $b$ into strips of the width $\Delta x$ and add up height times width. The **integral** of $f$ from $a$ to $b$ is the number to which this sum comes as near as you like when the strips are thin enough. It is written
$$ \int_a^b f\,\mathrm{d}x. $$ {#eq:are-integral}
:::

Read it from the left to the right. The sign $\int$ is a long S, for "sum". Below it stands where you begin, and above it where you stop. Then comes the height of a strip, $f$, and its width, $\mathrm{d}x$. Say "the sum of f times d x, from a to b". The upright d means the same as in a slope: a step, but one that has become as small as you like.

For the block of ice the height is $C_p$, the heat capacity at constant pressure, and the width is a step of temperature:

$$ q = \int_{T_1}^{T_2} C_p\,\mathrm{d}T. $$ {#eq:are-heat}

::: example ex:are-ice (The answer to the opening)
The 25 strips from 20 K to 270 K leave the heat between 5074 J and 5427 J. The middle is 5250 J. The last strip is only 3.15 K wide. Its two heights are 37.35 and 37.77 J/K, so it has between 117.7 and 119.0 J. Together:
$$ q = \qty{5250}{J} + \qty{118}{J} = \qty{5368}{J}. $$
The true value for this curve lies between 5191 and 5546 J, and close to the middle.
:::

So the answer is 5.4 kJ. The rectangle of the first friend was 78 percent too large. And here is a surprise. To *melt* the same block at 0 °C takes 6.0 kJ [@feistel2006, table 19]. The step from ice to water, at one temperature, costs more heat than the whole way up from 20 K.

::: remark rem:are-new (If this is new to you)
Perhaps you have learned that $\int$ is an order to look for a formula. Forget that for one section. There is no formula in @ex:are-ice. There is a table with 27 lines, a multiplication for each line, and a sum. An instrument that measures heat does the same. The formulas come in @sec:a-small-table. They save work, and the meaning does not change.
:::

## What an area is {#sec:are-units}

An area on a page has square centimetres. The area under the curve of the ice has joules. Which one is right? You could count squares on the paper, but a paper with larger squares would give another number for the same heat. What counts is what the axes say: *unit of the height times unit of the width*. @fig:are-units-of-areas has six pairs that you will meet.

::: figure fig:are-units-of-areas {fig=f1-05-units-of-areas width=1}
Six graphs of chemistry and what the area under each one is.
:::

Read the third line. A rate has the unit mol/(L s). Times seconds, the seconds cancel, and mol/L is left: the concentration that has reacted. You can often guess in this way what an area means before you have understood the graph. And if the product of the units makes no sense, the area makes none. The area under a graph of pH against time has the unit of a time, and nothing in the solution corresponds to it.

::: check chk:strips
1. The heat capacity of the block is 28.25 J/K at 200 K and 29.52 J/K at 210 K. Between which two numbers lies the heat for this step?
2. You want the heat from 20 K to 270 K, and the gap should be less than 100 J. How many strips do you need? Use @eq:are-gap.
3. A battery gives a current that falls from 2.0 A to 0.5 A during 3 hours. What is the largest charge that can have passed, and what is the smallest? What does the area under the curve stand for?
4. A friend draws the curve of the ice on paper twice as large in both directions. What happens to the area in square centimetres? What happens to the heat?
:::

You can go from a height to an area now, strip by strip. And from the area back to the height? That way is short, and it makes most of the strips unnecessary.
