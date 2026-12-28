---
title: The line meets the curve
---

The adiabatic line of our gas ends at 420 °C, where all of the CO has reacted. The gas never gets there. It stops at 415 °C, and no longer bed moves it one degree further. Who holds it?

## The other line in the map {#sec:wrm-other-line}

So far the map has only one line. It says what the *heat* allows. The equilibrium has something to say, too. For each temperature there is a largest share of CO that can react, and beyond it the reaction runs back (@def:far-equilibrium). The shift gives heat, so this share gets smaller when it gets warmer.

::: figure fig:wrm-equilibrium-of-the-shift {fig=t6-04-equilibrium-of-the-shift width=1}
The largest conversion of our gas at each temperature. The axis begins at 0.86, so that you can see the fall. Computed with ideal gases from the tables of Volume T4.
:::

::: example ex:wrm-point-of-the-curve (One point of the curve)
*The question.* At 415 °C the constant of the shift is $K = 10.5$. Our gas begins with 0.1 mol of CO and 0.3 mol of steam in one mole. How much of the CO has reacted at equilibrium?

*The law of mass action.* The reaction has as many molecules on the left as on the right, so the pressure drops out:
$$ K = \frac{(0.1X)(0.1X)}{0.1(1-X)\,(0.3 - 0.1X)} = \frac{X^2}{(1-X)(3-X)} . $$ {#eq:wrm-shift-equilibrium}

*A try.* With $X = 0.957$ the upper part is 0.916, and the lower part is $0.043\times2.043 = 0.0878$. The quotient is 10.4. That fits, for the last digit of $X$ is rounded.

*Look back.* The small number $1 - X$ stands below the line. A large $K$ does not mean that all has reacted. It means that little is left.
:::

## One bed has an end {#sec:wrm-one-bed}

Lay both lines into one map (@fig:wrm-line-meets-curve). The gas starts at the bottom and climbs along its own line. As long as it is below the dark curve, the reaction runs forward. At the crossing there is no reason to go on. The rate forward and the rate back are the same.

::: figure fig:wrm-line-meets-curve {fig=t6-04-line-meets-curve width=1}
The end of one bed. The thin dashed end of the red line is a road that no gas goes.
:::

::: proposition prop:wrm-one-bed-has-an-end (One bed has one end) {lean="none: it needs the thermodynamics of the falling curve, which stands in no library of ours"}
A reaction that gives heat runs in a bed that keeps its heat. The feed lies below the curve of equilibrium. Then the adiabatic line and the curve cross in exactly one point. The gas comes as close to it as you like in a long bed, and never passes it.
:::

::: derivation der:wrm-one-crossing (Why there is only one crossing) {lean="none: a rising line and a falling curve"}
Walk along the adiabatic line, and watch the distance to the curve, $X_\mathrm{eq}(T) - X$.

At the inlet the distance is positive, because the feed lies below the curve. At the upper end, where $X = 1$, it is negative, because a part of A is always left at equilibrium. The distance has no jumps, so somewhere on the way it is zero. There is at least one crossing.

Each step along the line makes $T$ and $X$ larger. A larger $T$ makes $X_\mathrm{eq}$ smaller, since the reaction gives heat. So the distance gets smaller with every step. A number that always falls is zero only once.

And the gas? Below the crossing the reaction runs forward, and it stops at the crossing. On the other side the reaction would run back. So the gas cannot pass.
:::

::: example ex:wrm-one-bed (In at 300 °C)
*The question.* Where does our gas end when it comes in with 300 °C?

*Two lines.* The first one is $T = 300 + 120X$. The second one is the curve of @fig:wrm-equilibrium-of-the-shift.

*Three tries.* At 400 °C the line says 0.833, and the curve says 0.963. The gas is still below the curve. At 420 °C the line says 1.000, and the curve 0.955. That is too far. At 415 °C the line says 0.958, and the curve 0.957.

*The end.* 415 °C and $X = 0.957$. Of the CO that came in, 4.3 percent is left.

*Look back.* We took one heat and one heat capacity for the whole way. When both follow the temperature and the mixture, and the other gas is nitrogen, the end is at 413 °C and 0.958. The simple line is good to two degrees here.
:::

So the bed can be three times as long, and nothing happens. The last grains sit in a gas that has no reason to react.

## Start colder {#sec:wrm-start-colder}

How do you get more out of the same bed? Warmer gas looks like a good idea, for warmth helped the reaction at the beginning. Before you decide, follow the lines in @fig:wrm-start-colder.

::: figure fig:wrm-start-colder {fig=t6-04-start-colder width=1 interactive=wrm-start-colder}
The top of the map, enlarged. The three red lines come from inlets at 250, 300 and 350 °C. They look steep here, because the axis of the conversion is stretched.
:::

::: example ex:wrm-colder-start (Fifty degrees down, fifty degrees up)
*The question.* How much CO is left when the same gas comes in with 250 °C or with 350 °C?

*Read the crossings.* From 250 °C the bed ends at 367 °C with 0.973. From 350 °C it ends at 463 °C with 0.938.

*What is left.* 2.7 percent from the cold inlet, 4.3 percent from the one in the middle, 6.2 percent from the hot one.

*Look back.* A hundred degrees more at the inlet leave more than twice as much CO. The colder line meets the curve further to the left, where the curve is higher.
:::

## The bed that sleeps {#sec:wrm-sleeping-bed}

Then why not start at 200 °C, or at 100? Ask the second question of every chemist: how fast?

We need a rate, and so far we have none. For the rest of the chapter we take a simple one. The reaction forward has an activation energy of 80 kJ/mol, and the reaction back is as fast as the equilibrium demands. This number is ours, and it belongs to no real catalyst. The speed at 300 °C at the inlet counts as 1. The amount of catalyst has its own unit: one part is enough to bring a gas of 300 °C to the end of its line.

::: figure fig:wrm-cold-bed-sleeps {fig=t6-04-cold-bed-sleeps width=1}
What one part of catalyst makes of the gas, for each inlet temperature. The dashed line is the limit from the equilibrium.
:::

In @fig:wrm-cold-bed-sleeps the bed at 225 °C brings 9 percent, and the bed at 250 °C brings 28. At 275 °C it is suddenly 83. A cold bed does not only run slowly. It also does not get warm, and so it stays slow over its whole length. We say that it sleeps. A few degrees more, and the first grains warm the gas for the next ones. Beyond 300 °C the bed is awake, and now each degree more costs conversion.

So there is a best inlet for a given bed. It lies just above the temperature at which the bed wakes up. A careful engineer does not stand right at the edge of the cliff, for a catalyst gets weaker with the years, and then the cliff moves to the right.

## Two effects on one axis {#sec:wrm-two-effects}

Here is the difficulty of this chapter in one picture.

::: figure fig:wrm-faster-and-less-far {fig=t6-04-faster-and-less-far width=1}
Above: how fast. Below: how far, at most. Both graphs have the same axis of temperature. The speed is that of the model with 80 kJ/mol.
:::

Warmth does two things to a reaction that gives heat. It makes it *faster*, and it makes it *less far*. The two words sound alike when one speaks quickly. In a study with students of engineering, many mixed up what makes a change of heat faster with what makes it larger [@prince2010]. The same authors report that others found this mix-up for reactions.

Which of the two counts? It depends on where you are. Far from the curve only the speed matters, and warm is good. Close to the curve only the limit matters, and cool is good. A bed that keeps its heat does it the wrong way round: it is coolest at the beginning and hottest at the end. The rest of the chapter is about how to turn this round.

::: check chk:the-line-meets-the-curve
1. A bed ends at the curve. Somebody puts in a catalyst that is ten times as fast. What changes at the outlet?
2. Our gas comes in with 400 °C. Does the bed end above or below 0.938? Say it without a sum.
3. A reaction gives heat, but its equilibrium lies so far to the right that you see no curve in the map. Where does its line end?
:::
