---
title: The rules
---

A hospital has a vial with a salt of technetium-99m, which it needs for scans of patients. The vial holds one nanogram of the metal. You cannot see that, and no kitchen scale will ever feel it. A detector next to the vial does notice it. Each nucleus drops once to a lower state, and most of them send out a gamma ray when they do.

Half of the nuclei have dropped after 6.0067 hours [@lnhb]. How many do it in the *first second*?

You have a formula for what is left. With $N_0$ nuclei at the start there are

$$ N = N_0\,\mathrm{e}^{-kt} $$ {#eq:slo-decay}

at the time $t$ (Chapter 2). The question asks for its slope at $t = 0$. You could multiply out and let the step shrink, as in @sec:the-slope-at-a-point. But the next formula would ask for the same work again. Look at what the formulas of chemistry are made of. They have a few simple pieces, such as $1/V$ and $\mathrm{e}^x$. The pieces are added, multiplied, or put one inside the other. So you need the slopes of the pieces, and a rule for each of the three ways to join them.

## Two changes at once: the sum {#sec:slo-sum}

The air of Mauna Loa does two things at the same time. From year to year it gains $\ce{CO2}$, and with the seasons it goes up and down. @fig:slo-sum-rule takes the measured curve apart. The straight line rises by 2.8 ppm per year, the mean of the two yearly gains 3.04 and 2.51 of @sec:slo-two-friends. What is left when you take the line away is the season.

::: figure fig:slo-sum-rule {fig=f1-04-sum-rule width=1}
The air of Mauna Loa as a trend plus a season. The heights add in each month, and so do the slopes. Data: [@scripps2026].
:::

From May to September 2025 the season by itself falls at 19.3 ppm per year. The trend rises at 2.8 in the same months. Together that is $-19.3 + 2.8 = -16.5$ ppm per year, the slope of the first friend. The two slopes add.

::: derivation der:slo-sum (The slope of a sum) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
Let a quantity $s$ be the sum of $f$ and $g$. In a step $\Delta x$ the first part changes by $\Delta f$ and the second by $\Delta g$. The sum changes by both:
<!-- chb:allow U003 f, g, x and n are any quantities here, not the symbols of physics -->
$$ \Delta s = \Delta f + \Delta g. $$
Divide by the step and let it get small:
<!-- chb:allow U003 f, g, x and n are any quantities here, not the symbols of physics -->
$$ \frac{\mathrm{d}s}{\mathrm{d}x} = \frac{\mathrm{d}f}{\mathrm{d}x} + \frac{\mathrm{d}g}{\mathrm{d}x}. $$ {#eq:slo-sum}
A fixed number $a$ in front of $f$ makes each change $a$ times as large, so the slope of $a\,f$ is $a$ times the slope of $f$. A fixed number that stands by itself does not change. Its slope is 0.
:::

You have used the second part already. In the gas law $nRT$ was a fixed number, and we carried it along. The third part says why it does not matter for a rate whether the zero of the scale is right. A display that shows 5 g too much all the time still gives the right slope.

## Both sides grow: the product {#sec:slo-product}

A bowl of salt water stands in the sun. The water leaves, and the salt stays. The volume $V$ falls while the concentration $c$ rises. What happens to the amount of salt $n = c\,V$? Nothing, since no salt goes anywhere. How do the two changes manage to cancel?

Draw the amount as the area of a rectangle, with $V$ along the ground and $c$ as the height, as in @fig:slo-product-rule. Let both grow a little. You know the picture from the square: two strips and a corner. Only the strips are now different from each other.

::: figure fig:slo-product-rule {fig=f1-04-product-rule width=0.85}
The amount of a dissolved substance is an area. It grows by a strip for the new volume, by a strip for the higher concentration, and by a corner that is much smaller than both when the steps are small.
:::

::: derivation der:slo-product (The slope of a product) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
The new area minus the old one is
$$ \Delta n = c\,\Delta V + V\,\Delta c + \Delta c\,\Delta V. $$
Divide by the step of the time, $\Delta t$:
$$ \frac{\Delta n}{\Delta t} = c\,\frac{\Delta V}{\Delta t} + V\,\frac{\Delta c}{\Delta t} + \Delta c\,\frac{\Delta V}{\Delta t}. $$
Let the step get small. The first two terms go to slopes. In the last term $\Delta V/\Delta t$ goes to a slope as well, but it is multiplied by $\Delta c$, which goes to zero. The corner drops out:
$$ \frac{\mathrm{d}n}{\mathrm{d}t} = c\,\frac{\mathrm{d}V}{\mathrm{d}t} + V\,\frac{\mathrm{d}c}{\mathrm{d}t}. $$ {#eq:slo-product}
:::

In words: each factor takes its turn to change while the other one holds still, and the two results are added. The slope of a product is *not* the product of the slopes. The units say so at once. The product of the slopes would have minutes times minutes below the line.

::: example ex:slo-salt-bowl (Salt water in the sun)
A bowl holds $V = \qty{1.00}{L}$ of salt water with $c = \qty{0.60}{mol/L}$. The sun takes 10 mL of water in a day, so the volume changes by $-0.010$ L per day. How fast does the concentration rise?

No salt leaves, so $\mathrm{d}n/\mathrm{d}t = 0$. @eq:slo-product then says
$$ V\,\frac{\mathrm{d}c}{\mathrm{d}t} = -c\,\frac{\mathrm{d}V}{\mathrm{d}t}, \qquad \frac{\mathrm{d}c}{\mathrm{d}t} = -\frac{c}{V}\,\frac{\mathrm{d}V}{\mathrm{d}t}. $$
With the numbers of the bowl,
$$ \frac{\qty{0.60}{mol/L}}{\qty{1.00}{L}} \times \qty{0.010}{L/d} = \qty{0.0060}{mol/(L d)}. $$
Test it: after one day the same 0.60 mol is in 0.99 L, and $0.60/0.99 = 0.6061$ mol/L. The rise is 0.0061. The slope says 0.0060, because the corner is missing in it.
:::

The product rule also gives you all powers. $x^3$ is $x^2$ times $x$, so its slope is $2x \cdot x + x^2 \cdot 1 = 3x^2$. The next one is $4x^3$. And $1/x^2$ is $1/x$ times $1/x$, so its slope is two times $\frac{1}{x} \cdot \left(-\frac{1}{x^2}\right)$, which is $-2/x^3$. One line covers them all:

<!-- chb:allow U003, U004 f, g, x and n are any quantities here, not the symbols of physics -->
$$ \text{the slope of } x^n \text{ is } n\,x^{n-1}. $$ {#eq:slo-power}

It holds for $n = -1$ too, since $1/x$ is $x^{-1}$, and @der:slo-inverse gave $-x^{-2}$. In a real gas the molecules pull on each other, and this lowers the pressure by a term $a/V^2$. Its slope against the volume is $-2a/V^3$. Press the gas to half of its volume: the term gets 4 times as large, and its slope 8 times.

## One inside the other: the chain {#sec:slo-chain}

Wilhelmy did not want degrees. He wanted sugar. At 60 minutes the angle changed by about $-0.17$ degrees per minute. How much sugar is that?

By his own reckoning the angle would go from 46.75° to $-18.54$° when all the sugar has reacted [@leicester1952]. These 65.29 degrees stand for all of it, so one degree stands for $100/65.29 = 1.53$ percent of the sugar. Now follow @fig:slo-chain-rule from left to right.

::: figure fig:slo-chain-rule {fig=f1-04-chain-rule width=0.9}
One minute moves the angle, and the angle stands for sugar. The two slopes are multiplied: $-0.17$ times 1.53 is $-0.26$ percent of the sugar for each minute.
:::

For each minute there are $-0.17$ degrees, and for each degree 1.53 percent. So for each minute there are $-0.17 \times 1.53 = -0.26$ percent of the sugar that was there at the start. The degrees cancel. You do the same when you change money twice.

::: derivation der:slo-chain (A function inside a function) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
Let $y$ depend on $u$, and let $u$ depend on $x$. For a small step in $x$, write the mean slope with $\Delta u$ below and above the line:
$$ \frac{\Delta y}{\Delta x} = \frac{\Delta y}{\Delta u} \cdot \frac{\Delta u}{\Delta x}. $$
This is only a fraction that has been extended. When $\Delta x$ gets small, $\Delta u$ gets small as well, and each factor goes to its own slope:
$$ \frac{\mathrm{d}y}{\mathrm{d}x} = \frac{\mathrm{d}y}{\mathrm{d}u} \cdot \frac{\mathrm{d}u}{\mathrm{d}x}. $$ {#eq:slo-chain}
One gap is left: $\Delta u$ could be zero for some steps, and then we may not divide by it. Volume math3:N1, Chapter 7, closes the gap, and the rule stays as it is.
:::

This is called the *chain rule*. The slopes along a chain are multiplied: outer slope times inner slope. For $\mathrm{e}^{-kt}$ the inner part is $u = -kt$, a straight line with the slope $-k$. The outer part is $\mathrm{e}^u$, and its slope is the one that is still missing.

## The curve whose height is its slope {#sec:slo-exp}

Take a power with the unknown upstairs, such as $2^x$. For a step $\Delta x$, the new height $2^{x+\Delta x}$ is $2^x$ times $2^{\Delta x}$. So the mean slope is

$$ \frac{2^{x+\Delta x} - 2^x}{\Delta x} = 2^x \cdot \frac{2^{\Delta x} - 1}{\Delta x}. $$

Look at the last factor. There is no $x$ in it. It is one number for the whole curve, and it says how the slope compares with the height. Which number? Let the step shrink:

| Step $\Delta x$ | Factor for $2^x$ | Factor for $\mathrm{e}^x$ | Factor for $3^x$ |
| --- | --- | --- | --- |
| 0.1 | 0.7177 | 1.0517 | 1.1612 |
| 0.01 | 0.6956 | 1.0050 | 1.1047 |
| 0.001 | 0.6934 | 1.0005 | 1.0992 |

With 2 the slope is about 0.69 times the height, and with 3 it is about 1.10 times. @fig:slo-three-bases shows it at $x = 0$, where all three curves have the height 1. Somewhere between 2 and 3 there must be a base for which it is exactly 1 times. This base is $\mathrm{e} = 2.71828\ldots$, and this is the reason why science uses such an odd number.

::: figure fig:slo-three-bases {fig=f1-04-three-bases width=1}
Three powers with their tangents at the height 1. The dashed line has the slope 1. The curve of $2^x$ is flatter there, the curve of $3^x$ is steeper, and for $\mathrm{e}^x$ the dashed line is the tangent.
:::

::: derivation der:slo-exp (The slope of $\mathrm{e}^x$) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
Write the mean slope and take the common factor out:
$$ \frac{\mathrm{e}^{x+\Delta x} - \mathrm{e}^x}{\Delta x} = \mathrm{e}^x \cdot \frac{\mathrm{e}^{\Delta x} - 1}{\Delta x}. $$
The number $\mathrm{e}$ is chosen so that the last factor goes to 1 when $\Delta x$ goes to 0. What stays is
$$ \frac{\mathrm{d}\,\mathrm{e}^x}{\mathrm{d}x} = \mathrm{e}^x. $$ {#eq:slo-exp}
The slope of the curve at each point is its height there.
:::

@fig:slo-exp-slope shows it at two points. When the slope of a line is the height of its point, the line meets the ground exactly one step to the left. That is a quick test for any curve that somebody calls exponential.

::: figure fig:slo-exp-slope {fig=f1-04-exp-slope width=0.7}
The curve $\mathrm{e}^x$ with its tangents at 0 and at 1. At the height 1 the slope is 1, and at the height 2.72 it is 2.72.
:::

Now put the chain on it. The outer slope is $\mathrm{e}^{-kt}$ again, and the inner slope is $-k$. The number $N_0$ in front is carried along:

$$ \frac{\mathrm{d}N}{\mathrm{d}t} = -k\,N_0\,\mathrm{e}^{-kt} = -k\,N. $$ {#eq:slo-decay-rate}

Read the last part aloud: the loss in each second is a fixed share of what is there. Half as many nuclei, half as many drops in a second. The same line holds for the concentration in a first-order reaction, $\mathrm{d}c/\mathrm{d}t = -k\,c$.

::: example ex:slo-technetium (The first second)
First the constant. After the half-life $t_{1/2} = \qty{6.0067}{h}$ the factor $\mathrm{e}^{-kt}$ is one half, so $k\,t_{1/2} = \ln 2$ and
$$ k = \frac{\ln 2}{\qty{6.0067}{h}} = \qty{3.205e-5}{1/s}. $$
In each second one nucleus out of 31,200 drops. How many are there? One mole of technetium-99m has a mass of 98.9 g, so
$$ N_0 = \frac{\qty{1.00e-9}{g}}{\qty{98.9}{g/mol}}\,\const[4]{N_A} = \qty{6.09e12}{}. $$
The slope at the start is
$$ -k\,N_0 = -\qty{3.205e-5}{1/s} \times \qty{6.09e12}{} = \qty{-1.95e8}{1/s}. $$
In the first second 195 million nuclei drop.
:::

A quick answer would be: half of them in 6 hours, so divide. That gives 141 million per second. It is the *mean* rate of the first six hours, a chord. At the start the rate is higher and at the end lower. @fig:slo-decay-and-rate shows both curves. They have the same form, and they halve at the same times, because one is $k$ times the other. For this reason the count of a detector tells how much is left.

::: figure fig:slo-decay-and-rate {fig=f1-04-decay-and-rate width=0.85}
One nanogram of technetium-99m for a day. Above: the nuclei that are left. Below: the size of the slope of the upper curve. The points are one half-life apart.
:::

::: pitfall pit:slo-power-or-exponential (Where is the unknown?)
In $x^3$ the unknown is below, and the slope is $3x^2$. In $\mathrm{e}^{3x}$ it is upstairs, and the slope is $3\,\mathrm{e}^{3x}$. If you write $3x\,\mathrm{e}^{3x-1}$ you have used the rule for powers on something that is no power. Look first where the unknown stands, and choose the rule after that.
:::

## Turn the graph over: the logarithm {#sec:slo-ln}

The logarithm is $\mathrm{e}^x$ read backward. If $y = \ln x$, then $x = \mathrm{e}^y$. It is the same curve with the axes exchanged, as @fig:slo-ln-slope shows. Rise and run change places, so the slope is turned over as well.

::: figure fig:slo-ln-slope {fig=f1-04-ln-slope width=1}
Left: $x = \mathrm{e}^y$ has the slope 2.72 at the height 2.72. Right: the axes are exchanged. The same triangle lies on its side, and the slope of $\ln x$ at 2.72 is $1/2.72$.
:::

::: derivation der:slo-ln (The slope of $\ln x$) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
For $x = \mathrm{e}^y$ the slope against $y$ is the height, by @eq:slo-exp:
$$ \frac{\mathrm{d}x}{\mathrm{d}y} = \mathrm{e}^y = x. $$
Exchange the axes, and rise over run becomes run over rise:
$$ \frac{\mathrm{d}\ln x}{\mathrm{d}x} = \frac{1}{x}. $$ {#eq:slo-ln}
:::

What is that good for? Put a concentration in place of $x$ and let it change in time.

::: derivation der:slo-relative (The relative rate)
The outer slope is $1/c$, and the inner one is the rate of change of $c$. The chain gives
<!-- chb:allow U004 the logarithm takes the pure number of c; the text says why the unit does not matter for the slope -->
$$ \frac{\mathrm{d}\ln c}{\mathrm{d}t} = \frac{1}{c}\,\frac{\mathrm{d}c}{\mathrm{d}t}. $$ {#eq:slo-relative}
Inside the logarithm stands the pure number of the concentration, divided by its unit. The unit is a fixed factor. It adds a fixed number to the logarithm and nothing to the slope.
:::

::: lean der:slo-relative
**A computer checked this.** Lean checked @eq:slo-relative for each concentration that is above zero and has a slope at the time $t$. It divided the concentration by a unit first, and the unit is gone from the result. At the concentration zero there is no logarithm, and the statement says nothing.
:::

The right side is the change divided by what is there: the *share* that is lost in each second. So the slope of a logarithm is a relative rate. For the technetium it is $-k$ at all times. The curve of $N$ gets flatter and flatter, while $\ln N$ is a straight line. This is why chemists plot logarithms.

## What ten degrees do {#sec:slo-ten-degrees}

Now a formula in which everything comes together. The rate constant of a reaction grows with the temperature as

$$ k = A\,\mathrm{e}^{-E_\mathrm{a}/RT}, $$

and P2, Chapter 6, tells why. $E_\mathrm{a}$ is the activation energy, an energy for each mole that belongs to the reaction. $A$ is a fixed factor with the same unit as $k$. How much faster is a reaction when it gets one kelvin warmer? Take the logarithm first. It turns the product into a sum, $\ln k = \ln A - E_\mathrm{a}/RT$. The first term is fixed. In the second the unknown stands in $1/T$, whose slope is $-1/T^2$. Minus times minus is plus:

<!-- chb:allow U004 the logarithm takes the pure number of k; the text says why the unit does not matter for the slope -->
$$ \frac{\mathrm{d}\ln k}{\mathrm{d}T} = \frac{E_\mathrm{a}}{R\,T^2}. $$ {#eq:slo-arrhenius}

::: example ex:slo-arrhenius (Is it twice as fast?)
A reaction has $E_\mathrm{a} = \qty{50}{kJ/mol}$, and the room has $T = \qty{298.15}{K}$. The relative slope is
$$ \frac{E_\mathrm{a}}{\const[4]{R}\,T^2} = \qty{0.0676}{1/K}. $$
Each kelvin makes the reaction 6.8 percent faster. For ten kelvin the slope of the logarithm gives a rise of 0.676, and $\mathrm{e}^{0.676} = 1.97$. The formula itself, from 25 to 35 °C, gives 1.92.
:::

"Ten degrees more, twice as fast" is a rule that you will hear often. You see now for whom it holds: for reactions near room temperature with an activation energy of about 50 kJ/mol. With 103 kJ/mol, as in the decay of $\ce{N2O5}$, the relative slope is 0.139 per kelvin, and the measured rate constant grows to four times its value in ten degrees [@daniels1921].

@fig:slo-arrhenius-slope shows a trick of the trade. The tangent on $k$ itself misses the true value at 35 °C widely, 1.68 against 1.92. The tangent on $\ln k$ hardly misses. A slope is a good guide as long as the curve is nearly straight, so chemists look for the scale on which it is.

::: figure fig:slo-arrhenius-slope {fig=f1-04-arrhenius-slope width=1}
The rate constant for 50 kJ/mol, compared with its value at 25 °C. Left: the number itself and its tangent. Right: its logarithm and its tangent.
:::

## The card {#sec:slo-card}

@fig:slo-rules-map has all of it. The first four lines are pieces, and the last four are ways to join them. Copy the card by hand, cover the middle column, and fill it in. Do it again tomorrow, and once more next week.

::: figure fig:slo-rules-map {fig=f1-04-rules-map width=1}
The slopes of this chapter. A formula of the first years of chemistry that is not here can nearly always be built from these lines.
:::

::: check chk:the-rules
1. What is the slope of $5x^2 - 3x + 7$ at $x = 2$?
2. Twelve hours after the start, how many nuclei in the vial drop in each second? You need no new formula.
3. The angle of a sugar solution falls by 0.10 degrees per minute, and 40 degrees stand for all the sugar. What percentage of the sugar reacts in each minute? Which unit cancels?
4. The concentration of a drug in the blood falls by 8 percent in each hour. What is the slope of $\ln c$ at this moment, roughly, with its unit?
5. Somebody gives the slope of $\mathrm{e}^{-kt}$ as $-kt\,\mathrm{e}^{-kt-1}$. Test the unit of this answer, and find the mistake.
:::

All this needs a formula. A tube on a table does not give you one. It gave Wilhelmy twenty numbers, each a little wrong. Can you take a slope from numbers that are a little wrong?
