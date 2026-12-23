---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess the answer before you compute it, and write the guess down. Numbers without a source are made up.

## First steps

::: exercise exr:rat-four-slopes {level=1 kind=computation}
Ammonia burns on a hot metal net in a factory: $\ce{4NH3 + 5O2 -> 4NO + 6H2O}$. At one place in the gas the water grows by 0.090 mol/(L s). How fast do the other three change? What is the rate for this equation?
:::

::: exercise exr:rat-which-signal {level=1 kind=context}
Which of these signals is a sum over the substances, so that you may use @eq:rat-linear-signal as it stands? Say for the others what you must do first.

- *(a)* The mass of an open flask that gives off one gas.
- *(b)* The pH of a solution.
- *(c)* The part of the light that comes through a coloured solution.
- *(d)* The volume of gas in a syringe at a constant pressure.
- *(e)* The number that a phone gives for the brightness of a picture.
:::

::: exercise exr:rat-five-hundredths {level=1 kind=estimation}
The scale falls by 0.05 g while carbon dioxide leaves the cup. How many moles is this, how many molecules, and how large a bubble would it make at 25 °C and 1 bar? Guess the bubble first: a pea, a table tennis ball or a bucket?
:::

::: exercise exr:rat-chord-eight {level=1 kind=computation}
A student measures the initial rate from the first point and the point where 8 percent have reacted. By how much is the number too low for order one, and for order two? The student repeats the run ten times and takes the mean. What does this change?
:::

::: exercise exr:rat-battery {level=1 kind=context}
A lamp takes a constant current from a cell in which zinc goes into solution, $\ce{Zn -> Zn^2+ + 2e-}$ (@fig:rat-problem-battery-discharge). Read the current from the figure. How many moles of zinc go in one second? How many grams go in an hour? Why do you need no slope here, although this is a rate?
:::

::: figure fig:rat-problem-battery-discharge {fig=p4-01-problem-battery-discharge width=0.8}
For @exr:rat-battery. The current of a small cell against the time. Invented.
:::

## Two ideas at once

::: exercise exr:rat-steady-drop {level=2 kind=derivation}
A solution of A with 0.50 mol/L runs into a vessel at 10 mL in a minute. A reacts there. At the moment when the vessel holds 1.00 L, the concentration of A in it is 0.020 mol/L and does not change. Write down what comes in, what reacts and what @eq:rat-volume-term adds. How large is the rate of the reaction $\ce{A -> P}$? Which mistake would someone make who says "the concentration does not change, so nothing reacts"?
:::

::: exercise exr:rat-noise-and-distance {level=2 kind=derivation}
Show with @eq:rat-noise-of-slope how far apart two readings must be for a slope with a wanted uncertainty $u_\mathrm{slope}$. Then use it on the film. The scale has $u$ = 8.5 mg, and the cup loses 5 mg/s. How far must the points be from the middle for an uncertainty of 1 percent? Is this possible in our run? If not, what would you change?
:::

::: exercise exr:rat-run-11 {level=2 kind=data views=true}
In run 11 of 1921, at 35 °C, this much $\ce{N2O5}$ was left [@daniels1921, Table II].

| Time, min | 40 | 60 | 80 | 100 | 120 | 140 | 160 | 180 | 200 | 240 | 280 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Pressure, mmHg | 218.2 | 186.8 | 159.4 | 137.2 | 117.8 | 101.4 | 86.9 | 74.4 | 63.6 | 47.3 | 36.2 |

Take the slope at 60, 120 and 180 minutes from the points 20 minutes to each side, and at 240 minutes from the points 40 minutes away. Then change the view: draw the *slope* against the *pressure*. What kind of graph do you get, which law does it say, and what is $k$? Last, say in one sentence what the molecules do.
:::

::: exercise exr:rat-pressure-falls {level=2 kind=computation}
Ethene and hydrogen react over a metal, $\ce{C2H4 + H2 -> C2H6}$. In a closed vessel at a constant temperature each of them has 40.0 kPa at the start. After 10 minutes the gauge shows 68.0 kPa. What are the three pressures now? What is the mean rate in kPa/min? At which number will the gauge stop, and what does @eq:rat-linear-signal say about the part that is still to come?
:::

::: exercise exr:rat-how-much-hides {level=2 kind=estimation}
A tablet gives 0.50 g of carbon dioxide. Up to 0.034 mol/L of it can stay in the water. Compute how much the scale can see at the end if the cup holds 20, 100 or 200 mL of water. Someone says: "With water that is already full of the gas nothing would hide." Think it through on paper only. What is right about this, and which new trouble would it bring?
:::

::: exercise exr:rat-shared-colour {level=2 kind=context views=true}
A becomes B, one for one. Both take away light of the same colour: one mole of A counts 1.0 and one mole of B counts 0.4. Draw the signal against the time for a decay with a half-life of 10 minutes, and mark $S_0$, $S_\infty$ and the moment when half has reacted. Under it, draw a box with eight molecules for each of the times 0, 10 and 20 minutes. Now B slowly turns into a substance C without colour. Which step of the derivation of @eq:rat-linear-signal fails, and how does your curve change?
:::

## A long evening

::: exercise exr:rat-best-distance {level=3 kind=derivation}
The signal is $S = S_0e^{-kt}$, and each reading has the relative uncertainty $a$. Write the relative error of the slope from the jumps and from the bend as functions of $x = kh$. Add their squares and find the smallest value. Show @eq:rat-best-distance. How large is the total error at the best place, as a formula in $a$? What must you do to the readings to make the slope twice as good?
:::

::: exercise exr:rat-late-exchange {level=3 kind=derivation}
A product grows as $c = 1 - e^{-kt}$, and a sensor with the response time $\tau$ starts at zero. Solve @eq:rat-late-sensor and show @eq:rat-product-late. Then show that the formula stays the same when $k$ and $1/\tau$ change places. Now a substance *falls*, $c = e^{-kt}$, and the sensor comes out of pure water and starts at zero. Is the formula symmetric there too? What could tell you the difference?
:::

::: exercise exr:rat-correct-the-sensor {level=3 kind=computation}
A sensor has the response time 5.0 s. It showed these values in percent of the start.

| Time, s | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 | 40 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Reading | 100.0 | 96.4 | 89.5 | 81.8 | 74.3 | 67.3 | 61.0 | 55.2 | 49.9 |

Turn @eq:rat-late-sensor round and find the true value at 10, 20 and 30 s. Which $k$ do you get? What would happen to your answer if each reading jumped by 1 percent? And if $\tau$ were 20 s?
:::

::: exercise exr:rat-both-ions-leave {level=3 kind=data}
A positive and a negative ion join to a neutral molecule in water, one for one, and both start with the same concentration $c_0$. Other ions stay and do nothing. The conductivity $\kappa$ falls like this.

| Time, min | 0 | 5 | 10 | 20 | 30 | 60 |
| --- | --- | --- | --- | --- | --- | --- |
| $\kappa$, mS/cm | 1.200 | 0.867 | 0.700 | 0.533 | 0.450 | 0.343 |

The ions that stay have 0.200 mS/cm. Is the signal a sum? Find what is proportional to the concentration, and test the orders one and two. A friend did not know about the 0.200 and stopped at 60 minutes, with 0.343 as the end. What does the friend find for the time in which half of the reaction is done? You may do one more experiment. Which one, and what will it decide?
:::
