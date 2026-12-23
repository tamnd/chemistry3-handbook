---
title: Slope and area
---

In a laboratory a net of platinum hangs in a blue solution of copper sulfate, and a current brings electrons to it. The copper ions take the electrons, and a red coat of copper grows on the net. An instrument holds the voltage steady. The current gets smaller and smaller, because fewer and fewer copper ions are left. After ten minutes the meter shows 0.18 A.

How much copper is on the net now?

The meter cannot tell you. It says how many electrons come *in this second*. The copper on the net comes from all the electrons since the start. In a short time $\Delta t$ the charge that passes is $I\,\Delta t$, a strip under the curve of the current. All of them together are the area. So you need the current of the past ten minutes, and 600 strips of one second would do it.

Or somebody finds a shorter way. For that, let us look at how an area grows.

## Let the end move {#sec:are-end-moves}

Go back to the ice. The heat from 20 K to 270 K is an area. So is the heat from 20 K to 170 K, or to any other temperature. Let the end move to the right. The area gets larger, and you can draw it as a curve of its own, as in @fig:are-area-function. We call it the *area function*. It says how much there is up to here.

::: figure fig:are-area-function {fig=f1-05-area-function width=1 interactive=area-grows}
Left: the heat capacity of one mole of ice, with the area from 20 K to 170 K. Right: this area for each end temperature. To 170 K it is 2.17 kJ, one point of the new curve.
:::

Compare the two curves. On the left the height is small at first, so a step to the right adds a low strip, and the curve on the right climbs slowly. Later the height is large. The same step adds a high strip, and the curve on the right gets steep. The *height* on the left is the *steepness* on the right.

For writing this down you need two letters, one for the end and one for the way to the end. If the end is $x$, call the way $u$:
$$ A(x) = \int_a^x f(u)\,\mathrm{d}u. $$ {#eq:are-area-function}
Say it as "A of x is the sum of all strips from a up to x". The letter $u$ is used up inside the sum. After the adding it is gone, and any other letter would do as well.

## The last strip {#sec:are-last-strip}

How steep is the curve of the area? Take a step $\Delta x$ at the end. The old area stays as it was, and one strip is new. @fig:are-last-strip has nothing but this strip.

::: figure fig:are-last-strip {fig=f1-05-last-strip width=0.8}
The end moves from $x$ to $x + \Delta x$. The new strip is larger than the green box and smaller than the box with the dashed top.
:::

::: theorem thm:are-fundamental (The slope of an area is the height) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
Let $A(x)$ be the area under $f$ from a fixed start to $x$, and let $f$ make no jump at $x$. Then
$$ \frac{\mathrm{d}A}{\mathrm{d}x} = f(x). $$ {#eq:are-fundamental}
:::

::: proof
We do it for a curve that rises. The new strip is $\Delta x$ wide. It is at least as high as its left end and at most as high as its right end:
$$ f(x)\,\Delta x \;\le\; \Delta A \;\le\; f(x + \Delta x)\,\Delta x. $$
Divide by the step. It is positive, so the signs stay as they are:
$$ f(x) \;\le\; \frac{\Delta A}{\Delta x} \;\le\; f(x + \Delta x). $$
Now make the step smaller. The number on the right comes down to $f(x)$, because the curve makes no jump. The mean slope of the area is shut in between the two and has to go to $f(x)$ too. For a falling curve the two signs turn round. For a step to the left the same strip is taken away, and the same quotient comes out.
:::

Test it with the ice. From 260 K to 270 K the heat is 367 J, so the area function has the mean slope 36.7 J/K there. The heights at the two ends are 36.03 and 37.35 J/K, and 36.7 lies between them.

This theorem is the bridge between Chapter 4 and this one. Volume math3:N1 has the proof for every curve without jumps. Here it is one line about one strip.

## Strips that you never have to add {#sec:are-no-strips}

What is it good for? You have a table of slopes in @sec:slo-card. Read backwards, it is a table of areas.

::: derivation der:are-ends (An area from its two ends) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
You want the area under $f$ from $a$ to $b$. Suppose that you know some formula $F$ whose slope is $f$. The area function $A$ has the slope $f$ as well, by @thm:are-fundamental. So the difference $A - F$ has the slope zero everywhere, and it never changes. At the start no strip is there yet, so $A(a) = 0$, and the difference is $-F(a)$. At the end it is still the same:
<!-- chb:allow U003 F is any formula with the slope f here, not the Faraday constant -->
$$ A(b) - F(b) = -F(a). $$
Bring $F(b)$ to the other side. $A(b)$ is the area from $a$ to $b$, so
<!-- chb:allow U003 F is any formula with the slope f here, not the Faraday constant -->
$$ \int_a^b f\,\mathrm{d}x = F(b) - F(a). $$ {#eq:are-ends}
Two values of $F$ are enough. The strips are gone.
:::

People often write the right side as $\bigl[F\bigr]_a^b$. Say "F at b minus F at a".

Try it on an area that you know already. The line $f = 2x$ from 0 to 3 makes a triangle, 3 wide and 6 high, and its area is 9. The slope of $x^2$ is $2x$, so $F = x^2$, and @eq:are-ends gives $3^2 - 0^2 = 9$.

::: example ex:are-charge (Copper on the net)
The current starts at 0.50 A and falls as $I = I_0\,\mathrm{e}^{-t/\tau}$ with $\tau = \qty{600}{s}$. ($\tau$ is the Greek letter tau.) These numbers are invented, but such currents do fall in this way as long as the solution is stirred well.

We look for a formula whose slope is this current. The slope of $\mathrm{e}^{-t/\tau}$ is the same thing times $-1/\tau$. So multiply by $-\tau$, and the factor goes away:
$$ -I_0\,\tau\,\mathrm{e}^{-t/\tau} \qquad\text{has the slope}\qquad I_0\,\mathrm{e}^{-t/\tau}. $$
Now the two ends, from 0 to $t$. At the start the power of e is 1, and minus minus is plus:
$$ Q = -I_0\,\tau\,\mathrm{e}^{-t/\tau} + I_0\,\tau = I_0\,\tau\,\bigl(1 - \mathrm{e}^{-t/\tau}\bigr). $$ {#eq:are-charge}
After ten minutes $t/\tau = 1$, and
$$ Q = \qty{0.50}{A} \times \qty{600}{s} \times (1 - \qty{0.368}{}) = \qty{190}{C}. $$
Two electrons make one atom of copper, and one mole of electrons has the charge $\const[4]{F}$ (@law:cor-faraday). With $\qty{63.55}{g/mol}$ this gives 62 mg of copper.
:::

Is 190 C a sensible number? The current was at most 0.50 A, so in 600 s at most 300 C could pass. It was never below 0.18 A, so at least 110 C did. The answer lies between the two. @fig:are-current-and-charge shows the current and the charge one above the other.

::: figure fig:are-current-and-charge {fig=f1-05-current-and-charge width=0.85}
Above: the current of @ex:are-charge, with the area of the first ten minutes. Below: the charge that has passed. Its slope at ten minutes is 0.18 C in each second, and this is the current there.
:::

The lower curve has one more message. The charge never gets past 300 C, however long you wait. That would be 99 mg of copper, all the copper of this solution. At the end the current is nearly zero, and the lower curve is nearly level.

And the way back? Some instruments count the charge and do not show the current. Then take the slope of what they count, and you have the current.

## Below the axis {#sec:are-below}

A rechargeable cell drives a small lamp for 30 minutes with 0.40 A. Then the lamp is switched off for ten minutes. After that a charger sends 0.30 A back into the cell for 20 minutes. The charger's current counts backwards. How much charge has gone through the cell on balance? In @fig:are-below the current that runs out is above the axis, and the current that runs in is below it.

::: figure fig:are-below {fig=f1-05-below-the-axis width=1}
The current out of the cell. While it is charged, the current runs the other way, and its curve lies below the axis. The strips there count with a minus.
:::

A height below the axis is a negative number. Times a width it is a negative strip, and the sum counts it so:

$$ Q = \qty{0.40}{A} \times \qty{1800}{s} - \qty{0.30}{A} \times \qty{1200}{s} = \qty{720}{C} - \qty{360}{C} = \qty{360}{C}. $$

On balance 360 C have gone through the cell, and this much is missing before it is full again. The cell has not lost any charge: what goes out at one end comes in at the other. Another question has another answer. If you ask how much charge has moved through the wire in one way or the other, then you must add the two areas without their signs, and it is 1080 C. The integral answers the first question. For the second one you cut the way at the axis and turn the lower part up.

There is a second place where a minus comes from. Let the ice cool from 273 K to 20 K. All steps go to the left now, so each $\Delta T$ is negative, and so is the sum:
$$ \int_b^a f\,\mathrm{d}x = -\int_a^b f\,\mathrm{d}x. $$ {#eq:are-turned}
The heat is −5.4 kJ. The ice gives away what it had taken in.

## The number that the slope does not know {#sec:are-constant}

Two instruments count the charge in the same wire. One was set to zero this morning, and the other has been running since last week. They show different numbers. But they climb side by side, and their slopes are the same (@fig:are-two-counters).

::: figure fig:are-two-counters {fig=f1-05-two-counters width=0.85}
Two counters in one wire, with the current of @ex:are-charge. At each moment both have the same slope, because the slope is the current. Only the height is different, here by 200 C.
:::

So from a slope you get back a curve, but not its height. $x^2$ and $x^2 + 5$ have the same slope $2x$. This is why tables of integrals write "+ C" behind each line. This C is what the counter showed when you came in. It has to come from somewhere else: a first reading, a full tank, a weighing before the start. In an area between two ends you do not need it, because it stands in both ends and cancels.

Chemistry lives with an unknown C all the time. No instrument reads the whole enthalpy of a glass of water, only its changes, and so the tables choose a zero (@sec:hea-the-table).

::: check chk:slope-and-area
1. The area under a rate, from 0 to $t$, is the concentration that has reacted. What is the slope of this area function at the time $t$?
2. A current is 0.50 A for 100 s, and then somebody opens the switch. Draw the charge that has passed, from 0 to 200 s. At which moment can you not say what its slope is, and which condition of @thm:are-fundamental does not hold there?
3. Find the area under $2x$ from 1 to 4 with @eq:are-ends. Then find it again as a figure with straight sides.
4. Somebody says: "The current is zero now, so no copper is on the net." What has been mixed up?
:::

You have one table that you can read in both directions. Which lines of it does chemistry use most? There are only a few, and one of them has a gap in the middle.
