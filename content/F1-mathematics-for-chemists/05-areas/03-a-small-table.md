---
title: A small table
---

A gas is shut in a cylinder under a piston, and weights lie on the piston. The gas has 25 °C and takes 10 L. Now the weights are taken off until the gas has 20 L. It pushes the piston up, so it does work. How much?

It depends on *how* the weights are taken off. That is a strange answer, and @fig:are-piston-steps shows why it is right. Take away all the surplus weight at once, and the gas lifts only the little that is left. Take it away in two parts, and on the first half of the way the gas lifts more.

::: figure fig:are-piston-steps {fig=f1-05-piston-steps width=1}
The same start and the same end. Left: the surplus weight goes at once, and the gas lifts only what is left. Right: it goes in two parts. A drawing on paper, with a piston that has no weight and no friction, and with no air above it.
:::

In each step the gas pushes with the pressure that rests on it from outside. P2 has the work of such a step: pressure times gain in volume (@sec:hea-constant-pressure). So each step is a strip under the curve of the gas, with the height at its *right* end, because the gas moves until its own pressure has come down to that of the weights. @fig:are-steps-of-work has the strips.

::: figure fig:are-steps-of-work {fig=f1-05-steps-of-work width=1}
The pressure of one mole of gas at 25 °C against its volume, and the work that it does in one step, in two and in ten.
:::

One step gives 1239 J, two give 1446 J, and ten give 1658 J. You know this picture. The more often you stop, the nearer you come to the area under the curve, from below. What is this area? For a table you would add strips. But here we have a formula, $p = nRT/V$. @sec:slope-and-area says what to do: find a formula whose slope is this one.

## Reading backwards {#sec:are-backwards}

Take the card of slopes of @sec:slo-card and turn it round. The slope of $x^2$ is $2x$, so the slope of $x^2/2$ is $x$. The slope of $x^3$ is $3x^2$, so the slope of $x^3/3$ is $x^2$. You see the rule: raise the power by one, and divide by the new power.

$$ \int_a^b x^n\,\mathrm{d}x = \frac{b^{n+1} - a^{n+1}}{n+1} $$ {#eq:are-power}

Never trust such a rule before you have taken the slope of the result. The slope of $x^{n+1}$ is $(n+1)\,x^n$, and the factor cancels. This test takes ten seconds, and it works for every integral that you will ever find in a book.

It holds for negative powers as well, and it is of use there. For $1/x^2$, which is $x^{-2}$, it gives $-1/x$. But put $n = -1$ into @eq:are-power. You divide by zero. For $1/x$ the rule has a hole, and $1/x$ is the pressure of our gas. @fig:are-inverse-table has the whole list, with the hole filled.

::: figure fig:are-inverse-table {fig=f1-05-inverse-table width=1}
The card of Chapter 4, read backwards. Test each line: the slope of the middle column is the left column.
:::

## The hole has a name {#sec:are-log}

Look at the card once more. Which formula has the slope $1/x$? The natural logarithm has it.

::: derivation der:are-log (The area under $1/x$) {lean="none: a rule of calculus that the library Mathlib has, and the proofs of this volume use it"}
The slope of $\ln x$ is $1/x$ for each positive $x$. So by @eq:are-ends, for $a$ and $b$ that are both positive,
$$ \int_a^b \frac{\mathrm{d}x}{x} = \ln b - \ln a. $$
A difference of logarithms is the logarithm of the quotient:
$$ \int_a^b \frac{\mathrm{d}x}{x} = \ln\frac{b}{a}. $$ {#eq:are-log}
:::

Something odd stands here. The area does not depend on where you are, only on the *ratio* of the two ends. From 1 to 2 it is $\ln 2$. From 2 to 4 it is $\ln 2$ again, and so it is from 100 to 200. @fig:are-log-as-area shows how this can be. The second piece is twice as wide as the first one, and at each place it is half as high.

::: figure fig:are-log-as-area {fig=f1-05-log-as-area width=0.85}
Two areas under $1/x$, from 1 to 2 and from 2 to 4. Both are 0.693. The curve of the second is the first one, stretched to twice the width and pressed to half the height.
:::

So each doubling costs the same. This is why logarithms are all over chemistry. Wherever a small change counts in proportion to what is there, $\mathrm{d}c/c$ or $\mathrm{d}V/V$ or $\mathrm{d}p/p$, the whole way gives the logarithm of a ratio.

Is the number right? Check it with strips. Between 1 and 2, ten strips give 0.669 with the low ends and 0.719 with the high ones. $\ln 2 = 0.693$ lies between.

## The work of the gas {#sec:are-work}

Now the piston. This derivation needs three assumptions, so watch where each of them enters.

::: derivation der:are-work (The work of a gas at one temperature)
We count the work $w$ as positive when it goes *into* the gas, as in P2. Here the gas gives work away, so $w$ will be negative.

1. In a small step the gas gains the volume $\mathrm{d}V$ against the pressure outside, $p_\text{out}$. The work of the step is $-p_\text{out}\,\mathrm{d}V$.
2. Take the weights off grain by grain. Then the pressure outside is always the pressure $p$ of the gas itself, up to a grain. So the step is $-p\,\mathrm{d}V$, and all steps together are
$$ w = -\int_{V_1}^{V_2} p\,\mathrm{d}V. $$ {#eq:are-pv}
3. The gas is ideal, so $p = nRT/V$:
$$ w = -\int_{V_1}^{V_2} \frac{nRT}{V}\,\mathrm{d}V. $$
4. The temperature stays the same, because the cylinder stands in a large bath of water. Then $nRT$ is a fixed number. It is in every strip, and we take it out of the sum:
$$ w = -nRT \int_{V_1}^{V_2} \frac{\mathrm{d}V}{V}. $$
5. The rest is @eq:are-log:
$$ w = -nRT \ln\frac{V_2}{V_1}. $$ {#eq:are-work}
:::

::: lean der:are-work
**A computer checked this.** Lean checked steps 3 to 5. If $pV = nRT$ at each volume on the way, then the integral has the value of @eq:are-work, also when the gas is pressed together. Steps 1 and 2 went in as they are. If you take the weights off all at once, the pressure outside is not that of the gas, and the statement says nothing about the work.
:::

::: example ex:are-work (From 10 L to 20 L)
One mole of gas, $n = \qty{1}{mol}$, doubles its volume at $T = \qty{298.15}{K}$. With @eq:are-work
$$ w = -n\,\const[4]{R}\,T\,\ln 2 = \qty{-1718}{J}. $$
The gas gives away 1.72 kJ. This is the area in @fig:are-isotherm-work. Hold it against the two rectangles. The pressure is 2.48 bar at the start and 1.24 bar at the end, and one bar times one litre is 100 J. So the area lies between 1239 J and 2479 J. It does.

At 25 °C this holds for every doubling: from 10 to 20 L, or from 1 to 2 L, or from 1 to 2 $\mathrm{m^3}$. Only the ratio counts.
:::

::: figure fig:are-isotherm-work {fig=f1-05-isotherm-work width=0.85}
The work of @ex:are-work as an area. The two lines at 1.24 and 2.48 bar are the rectangles that hold it between them.
:::

These 1718 J are the most work that the gas can give on this way. Every real piston gives less, since the weights come off in steps, and the piston rubs. And if any of the three assumptions fails, @eq:are-work fails with it. A gas that blows out fast into the open air lifts only the air, and the work is $-p_\text{out}\,(V_2 - V_1)$. A gas with no bath gets colder while it works, so its pressure falls faster than $1/V$. And at high pressure no gas is ideal.

Where does the energy come from? Not out of the ideal gas, because its energy depends only on its temperature. It comes as heat out of the bath of water, 1.72 kJ of it.

## The same area on another axis {#sec:are-substitution}

One line of @fig:are-inverse-table is left, the exponential. The slope of $\mathrm{e}^{kx}$ is $k\,\mathrm{e}^{kx}$, so
$$ \int_a^b \mathrm{e}^{kx}\,\mathrm{d}x = \frac{\mathrm{e}^{kb} - \mathrm{e}^{ka}}{k}. $$ {#eq:are-exp}

Where does the $k$ below the line come from? You used it in @ex:are-charge already, with $k = -1/\tau$. But there is a way to *see* it, and it will help you with many other integrals.

The copper of @sec:slope-and-area grew with a current that fell as $\mathrm{e}^{-t/\tau}$, with $\tau = \qty{600}{s}$. Why count its time in seconds? Take $\tau$ itself as the unit, and call the time in this unit $x = t/\tau$. After 600 s, $x$ is 1. After 1200 s it is 2. @fig:are-substitution has one curve above both scales. The heights are the same. Only the number for the width of a strip has changed: a step $\mathrm{d}x$ stands for $\tau\,\mathrm{d}x$ seconds.

::: figure fig:are-substitution {fig=f1-05-substitution width=0.85}
The current of @ex:are-charge above two scales. The strip that is marked is 120 s wide on the upper scale and 0.2 wide on the lower one.
:::

So write $\tau\,\mathrm{d}x$ for $\mathrm{d}t$, and $x$ for $t/\tau$:
$$ \int_0^{t} I_0\,\mathrm{e}^{-t'/\tau}\,\mathrm{d}t' = I_0\,\tau \int_0^{t/\tau} \mathrm{e}^{-x}\,\mathrm{d}x. $$ {#eq:are-substitution}
All the numbers of this experiment stand in front now, and their product is a charge, 0.50 A times 600 s. Behind them is an area that has no unit and belongs to nobody. It is the same for a current, for a drug in the blood and for a nucleus that decays. Compute it once, and you have it for all of them.

This is called a [substitution]{.idx}. It has three parts, and people forget the second and the third:

1. Give the inside a new letter, here $x = t/\tau$.
2. Change the width of the strips too, here $\mathrm{d}t = \tau\,\mathrm{d}x$.
3. Change the two ends, here from 0 and $t$ to 0 and $t/\tau$.

For a new axis that is a fixed number times the old one, this is all. If the strips are stretched differently at each place, the same three steps work with $\mathrm{d}t = (\mathrm{d}t/\mathrm{d}x)\,\mathrm{d}x$, the chain rule read backwards.

::: remark rem:are-no-formula (When there is no formula)
A slope can be found for every formula, with the rules of the card. An area cannot. For $\mathrm{e}^{-x^2}$ nobody will ever write down a formula built from powers, exponentials and logarithms, because there is none. The area under it is still a number, and you can hold it between two sums as in @sec:strips. So a missing formula is no failure of yours. Most areas in a laboratory have none, and the next section is about them.
:::

::: check chk:a-small-table
1. Find $\int_1^3 x^2\,\mathrm{d}x$. Then hold your answer between two rectangles.
2. A gas is pressed from 20 L back to 10 L at 25 °C, slowly. What is $w$ now for one mole? What does its sign say?
3. The gas of @ex:are-work grows from 10 L to 40 L. How much work does it give? You need no calculator if you use the number for the doubling.
4. Somebody writes $\int_1^2 \mathrm{d}x/x = \left[x^0/0\right]_1^2$. What went wrong?
5. The area under $\mathrm{e}^{-t/\tau}$ from 0 to $\tau$ is 0.632 $\tau$. How much is it for a current that starts at 2.0 A, with $\tau$ = 30 s, after 30 s?
:::
