---
title: A metal ion in a circle
---

Some helpers do more than sit beside a molecule. They *change*, and change back.

Iron can do it. An iron ion with three charges, $\ce{Fe^{3+}}$, can take an electron from something and become $\ce{Fe^{2+}}$. Then it can give the electron to something else, and it is $\ce{Fe^{3+}}$ again. It is like a boat between two banks. The people who want to cross do not have to swim, and at the end the boat is there for the next ones.

## Why a boat is needed {#sec:hel-boat}

Here is a real one. Iodide ions can give electrons, and persulfate ions $\ce{S2O8^{2-}}$ want them badly:
$$ \ce{S2O8^{2-} + 2I- -> 2SO4^{2-} + I2}. $$
The map of free energy says yes, loudly. But the two are both negative. They push each other away before they can touch, and the reaction takes its time. Put in a trace of an iron salt, and it runs much faster:
$$ \ce{2Fe^{3+} + 2I- -> 2Fe^{2+} + I2} $$
$$ \ce{2Fe^{2+} + S2O8^{2-} -> 2Fe^{3+} + 2SO4^{2-}} $$
Now a plus meets a minus in each step. No step has to bring two equal charges together. Add both lines: the iron cancels, and the first equation is left.

(The two lines are not the smallest steps. Each has more than one meeting in it, and a persulfate ion that takes one electron falls into a sulfate ion and a radical. The circle of the iron stays the same.)

## Does the circle close? {#sec:hel-does-it-close}

People propose circles all the time, in papers and in exams. Before you believe one, count. @fig:hel-circle-must-close has the three things to count.

::: figure fig:hel-circle-must-close {fig=p4-11-circle-must-close width=1}
Three tests for a circle. The electrons that come on must go off. The metal must be at the end what it was at the start. The sum of all steps must be the equation that you wanted. The third column is the invented circle of this section.
:::

A circle that does not close is no small slip. If the metal ends in another form than it began, it is not a helper. It is a partner, and it gets used up. Then one gram of it makes some product and stops.

## Where does the ion wait? {#sec:hel-who-waits}

Now a circle with numbers, and with invented substances. An ion M goes between $\ce{M^{3+}}$ and $\ce{M^{2+}}$. It takes an electron from X, and it gives the electron to Y (@fig:hel-metal-circle).

::: figure fig:hel-metal-circle {fig=p4-11-metal-circle width=0.8}
The circle of an invented ion M. The two forms stand on the rim. What comes in and what goes out crosses the rim, and nothing else does. Each arrow is one elementary step.
:::

How fast does it go? You could write two rates and a balance. There is a simpler way, and we shall use it three times in this chapter. *Follow one ion, and take the time.*

::: derivation der:hel-one-turn (The time of one turn) {lean="none: a sum of two mean waiting times"}
*Line 1.* As $\ce{M^{3+}}$ the ion waits for an X. Its chance to meet and react in one second is $k_\mathrm{a}[\mathrm{X}]$, so its mean wait is $1/(k_\mathrm{a}[\mathrm{X}])$.

*Line 2.* As $\ce{M^{2+}}$ it waits for a Y, on average $1/(k_\mathrm{b}[\mathrm{Y}])$.

*Line 3.* One after the other, so the times add:
$$ t_\mathrm{turn} = \frac{1}{k_\mathrm{a}[\mathrm{X}]} + \frac{1}{k_\mathrm{b}[\mathrm{Y}]}. $$ {#eq:hel-turn}

*Line 4.* Each ion makes $1/t_\mathrm{turn}$ turns in a second, and there are $[\mathrm{M}]_0$ of them, in both forms together:
$$ r = \frac{[\mathrm{M}]_0}{t_\mathrm{turn}} = \frac{k_\mathrm{a}[\mathrm{X}]\,k_\mathrm{b}[\mathrm{Y}]}{k_\mathrm{a}[\mathrm{X}] + k_\mathrm{b}[\mathrm{Y}]}\,[\mathrm{M}]_0. $$ {#eq:hel-circle-rate}
:::

Ways that lie side by side add their *rates*. Waits that come one after the other add their *times*. If you keep only one sentence of this chapter, keep this one.

::: example ex:hel-circle (Half a second and two seconds)
Let $k_\mathrm{a}$ = 20 and $k_\mathrm{b}$ = 5.0 L/(mol s), $[\mathrm{X}] = [\mathrm{Y}]$ = 0.10 mol/L and $[\mathrm{M}]_0 = \qty{1.0e-3}{mol/L}$.

*The waits.* For X: $1/(20 \times 0.10)$ = 0.50 s. For Y: $1/(5.0 \times 0.10)$ = 2.0 s. One turn takes 2.5 s.

*The rate.* $1.0 \times 10^{-3}/2.5 = \qty{4.0e-4}{mol/(L.s)}$.

*Where are the ions?* An ion spends 2.0 of its 2.5 seconds as $\ce{M^{2+}}$. So if you look at any moment, 80 percent of all the metal is $\ce{M^{2+}}$. The form that you *see* in the flask is the form that waits.

*Double X.* Its wait falls to 0.25 s, the turn to 2.25 s, and the rate goes up by the factor 1.11. *Double Y.* The turn falls to 1.5 s, and the rate goes up by 1.67. *Double both:* 2.0.
:::

::: figure fig:hel-who-waits {fig=p4-11-who-waits width=1}
One turn of the ion as a strip of time, for four mixtures. The rate is one over the length of the strip. It pays to shorten the long piece.
:::

Look at @fig:hel-who-waits and think of the word "order". Double X and the rate goes up by only 11 percent, so the order in X is small. How small? The order is the part of the turn that is spent waiting for this partner. Here it is 0.2 for X and 0.8 for Y, and the two add up to one.

*The order in a partner is the share of its time that the helper waits for this partner.* This is worth a second look. In Chapter 2 the order was the share of the empty places (@eq:fad-empty-places). It is the same thing: an empty place is a helper that waits.

And the order in the metal? Twice as many boats carry twice as many people, whatever each of them waits for (@fig:hel-order-in-the-metal). So it is one, for a circle in which each round has one ion in it. If you measure something else, you have learnt something. An order of two says that two ions must work together. An order under one says that some of the metal sits in pairs, or as rust on the bottom, and does nothing.

::: figure fig:hel-order-in-the-metal {fig=p4-11-order-in-the-metal width=0.8}
The rate against the metal, both axes in powers of ten. A circle with one ion has the slope one. If two ions must meet, the slope is two. If the metal hides in pairs, the slope falls to a half. Computed with invented constants.
:::

"But the metal takes no part, it is not in the equation." It takes a part in each turn. It is not in the equation because it comes back (@pit:cat-no-part in P2).

::: check chk:a-metal-ion-in-a-circle
1. In @ex:hel-circle you make X ten times as large. How long is one turn now? What is the most you can reach with more X?
2. Which colour does the solution have if $\ce{M^{3+}}$ is yellow and $\ce{M^{2+}}$ has no colour? Use the numbers of @ex:hel-circle.
3. In @fig:hel-check-circle somebody proposes a circle. Does it close? What is missing?
4. The rate goes with the metal to the power one half. Give one reason.
:::

::: figure fig:hel-check-circle {fig=p4-11-check-circle width=0.8}
For check question 3. A circle that somebody drew on the back of an envelope.
:::
