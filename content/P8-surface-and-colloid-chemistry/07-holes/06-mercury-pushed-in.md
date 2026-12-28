---
title: Mercury Pushed In
---

Nitrogen finds holes up to about 50 nm. Above this all steps crowd together near $x = 1$. A brick has holes of a micrometre and more. *For them one takes a liquid that does not want to go in.*

## A liquid at the door {#sec:por-at-the-door}

This section has no lab for the home, and there is a reason. Mercury gives off a poisonous vapour. It is used here only in closed instruments, by trained people in a laboratory with its own air. You work with their numbers.

Mercury does not wet a brick. Its angle is 128° on a cement and 155° on a carbon, and if nobody has measured it, one takes 140° [@klobes2006]. In a hole its face is not hollow, it bulges. The curve pushes it back out. So the mercury stands before the door and stays there, until somebody pushes.

::: figure fig:por-does-not-wet {fig=p8-07-does-not-wet width=1}
Mercury before three doors at one pressure. The curve that would let it through the wide door is flat enough. At the narrow doors the push is too weak.
:::

::: theorem thm:por-washburn-pressure (The pressure that opens a door) {lean="none: it is the pressure of Laplace with the contact angle"}
A liquid with the tension $\gamma$ and a contact angle $\theta_\mathrm{c}$ above 90° goes into a round door of the width $d$ when its pressure is higher than that of the empty hole by
$$ p = -\frac{4\,\gamma\cos\theta_\mathrm{c}}{d}. $$ {#eq:por-washburn-pressure}
:::

::: proof
*First way.* In the tube the face is a piece of a ball with the radius $R = d/(2\,|\cos\theta_\mathrm{c}|)$ (@sec:crv-other-sign). By @thm:crv-laplace the pressure behind it must be $2\gamma/R$.

*Second way, by a bill.* Push the mercury in by a length $L$. The work of the push is $p\,\tfrac{\pi}{4}d^2L$. For this the wall $\pi dL$ changes from "bare" to "covered by mercury". Each square metre of this costs $-\gamma\cos\theta_\mathrm{c}$ (@eq:wtn-young). Set the two equal, and $L$ drops out.
:::

For mercury one takes $\gamma = \qty{0.484}{N/m}$ and 140° [@klobes2006]. Then all constants go into one, and it is easy to keep:

$$ d = \frac{\qty{1.48}{\micro m\,MPa}}{p}. $$ {#eq:por-mercury-rule}

::: example ex:por-mercury (From one bar to two thousand)
*Question.* Which doors does mercury open at 1 bar, and which at 2000 bar?

*Work.* 1 bar is 0.10 MPa, so $d = 1.48/0.10 = \qty{14.8}{\micro m}$. 2000 bar are 200 MPa, so $d = 1.48/200 = \qty{0.0074}{\micro m}$, or 7.4 nm.

*Check.* Instruments go to about 400 MPa [@klobes2006]. That gives 3.7 nm.

*What it means.* The pressure of the air is enough for each empty crack wider than 15 µm, a fifth of a hair. A hole of 7 nm needs the weight of a heavy car on the nail of a finger.
:::

One method ends where the other begins. From 4 nm to 50 nm both work, and there one can compare them.

## Two steps in one curve {#sec:por-two-steps-in-one-curve}

Here is an open measurement [@bazaikin2026]. The record does not name the solid. Let us see how much the curve tells us about a stranger.

::: figure fig:por-porogram {fig=p8-07-porogram width=1}
The volume of mercury in one gram of a porous solid while the pressure goes up. Above, the same axis as a width, from @eq:por-mercury-rule. Data: Bazaikin and others [@bazaikin2026], CC BY 4.0. The widths are ours.
:::

Such a measurement is called **mercury porosimetry**. Read it from the left to the right.

::: example ex:por-porogram (A stranger with two steps)
*First step.* Between 0.11 and 0.27 MPa the solid takes about 0.42 mL/g. The middle lies near 0.14 to 0.17 MPa, so the doors are about 10 µm wide.

*Flat.* From 1 to 40 MPa nearly nothing goes in. There are hardly any doors between 1.5 µm and 40 nm.

*Second step.* Between 73 and 172 MPa another 0.44 mL/g goes in, with the middle at 106 MPa. That is $1.48/106 = \qty{0.014}{\micro m}$, or 14 nm.

*A picture that fits.* The solid may be a powder of grains. The gaps between the grains are 10 µm wide, and each grain is full of holes of 14 nm. We say "may be", because the curve cannot show it.

*How much wall?* The narrow holes have $4\times0.44\times10^{-6}/(14\times10^{-9}) \approx \qty{130}{m^2/g}$. The wide gaps have the same room and 0.2 m²/g.
:::

With each number goes a warning. The angle is not known better than some degrees. With 130° in place of 140° all widths would be smaller by a sixth. And a pressure of 400 MPa can crush a soft solid. Then the curve shows the crushing and not the holes.

## The door and not the room {#sec:por-door-not-room}

Now think of a cave behind a neck once more. Mercury comes from outside. It cannot go into the cave before it is through the neck. When the pressure is high enough for the neck, it shoots into the cave, for the cave would have opened at a much lower pressure.

::: figure fig:por-ink-bottle {fig=p8-07-ink-bottle width=1}
A wide cave behind a narrow neck. The instrument writes the whole volume of the cave under the width of the neck.
:::

So the curve has the volume of the *room* at the width of the *door*. A sponge with rooms of 1 µm and doors of 14 nm would give the step of @fig:por-porogram too. It is the same trouble as on the way down with nitrogen, and for the same reason: the outside must reach the inside through the neck.

## What stays inside {#sec:por-what-stays}

What happens when the push gets weaker again?

::: figure fig:por-mercury-stays {fig=p8-07-mercury-stays width=1}
In and out. The way out runs far above the way in. At 0.115 MPa, where the file ends, about half of the mercury is still in the solid. Data: [@bazaikin2026], CC BY 4.0.
:::

The mercury in the narrow holes stays until the pressure is down at 35 MPa, a third of what was needed to push it in. Then it comes out, nearly all of it. The rest, 0.55 mL/g, is still there when the file ends.

Two stories can explain the late way out. *The angle.* A liquid that draws back often has a smaller angle than one that goes forward (@def:wtn-hysteresis). To explain a factor of three, the angle would have to fall from 140° to 104°. That is much. *The neck.* When mercury draws back, its thread breaks in the necks, and what is in the cave is cut off. The people who measured this curve worked with both [@bazaikin2026].

And the half that stays? Do not call it "caught for ever" too soon. The wide gaps took it in between 0.11 and 0.27 MPa. If they too let go at a third of that, they would empty at 0.04 to 0.09 MPa. The file ends at 0.115. *Nobody asked them.* What we can say is: at the pressure of the air half of it stays. Either way the piece is full of mercury afterwards, so the method destroys the sample [@klobes2006].

::: check chk:por-mercury
1. Which pressure opens a door of 1.0 µm?
2. Water has an angle of 110° on a wax. Which pressure pushes it into a hole of 10 µm? ($\gamma = \qty{0.072}{N/m}$.)
3. Why does the method give no width for a cave?
4. Nitrogen gave 14 nm on the way up and mercury 6 nm for the same solid. What could its holes look like?
:::
