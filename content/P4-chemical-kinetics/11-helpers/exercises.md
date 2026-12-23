---
title: Problems
---

One star is a first step. Two stars need two ideas, or a graph. Three stars can take an evening, and each of them has a hint in the solutions. Guess before you compute, and write the guess down. Numbers without a source are made up. Where a problem has another temperature than 25 °C, it says so.

## First steps

::: exercise exr:hel-share {level=1 kind=computation}
A reaction has $k_0 = \qty{2.0e-6}{s^{-1}}$ by itself and $k_\mathrm{c} = \qty{0.40}{L/(mol.s)}$ with a helper. Which share takes the new way at $\qty{5.0e-6}{mol/L}$ of the helper, and which at $\qty{1.0e-4}{mol/L}$? What are the two half-lives?
:::

::: exercise exr:hel-order-in-the-metal {level=1 kind=context views=true}
A flask has ten ions of a metal in view. Two are $\ce{M^{3+}}$ and eight are $\ce{M^{2+}}$. In the circle $\ce{M^{3+}}$ takes an electron from X, and $\ce{M^{2+}}$ gives one to Y.

- *Particles:* which partner is an ion waiting for, most of the time?
- *Symbols:* what are the orders in X, in Y and in the metal?
- *What you see:* somebody adds much more X. How do the ten ions look now, and is the reaction much faster?
:::

::: exercise exr:hel-filled-places {level=1 kind=computation}
A gas holds on to a metal with $K$ = 0.020 per kPa. What share of the places is full at 5, 50 and 500 kPa? At which pressure are 80 percent full? At which pressure is the order in the gas one half?
:::

::: exercise exr:hel-same-end {level=1 kind=computation views=true}
In $\ce{A <=> B}$ the way forward has 0.010 per second, and $K$ = 4. A helper makes the way forward twenty times as fast.

- *Symbols:* what are the two constants of the way back, without and with the helper?
- *What you see:* you start with A only. How long does it take to come half way to the end, without and with the helper? Where is the end?
- *Particles:* you start with B only, and ten molecules are in view. How many of them are A at the end, with the helper?
:::

## Two ideas at once

::: exercise exr:hel-longest-life {level=2 kind=context}
An invented medicine Z falls apart in water. It has $k_0 = \qty{1.0e-7}{s^{-1}}$, $k_\mathrm{H} = \qty{2.0e-3}{L/(mol.s)}$ and $k_\mathrm{OH} = \qty{20}{L/(mol.s)}$. Its curve is in @fig:hel-problem-longest-life. Take $K_\mathrm{w} = 1.0 \times 10^{-14}$.

- *(a)* At which pH does it last longest? What is $k'$ there?
- *(b)* How long does it take until 10 percent are gone, at this pH and at pH 8?
- *(c)* A factory adds a buffer for this pH and prints a date on the bottle. Somebody has your result from (b), keeps the bottle in a warm car, and says "I can compute how long it is good". Name two things that this sum does not know.

(For a real medicine only the date on the package counts, and no sum of yours makes it longer.)
:::

::: figure fig:hel-problem-longest-life {fig=p4-11-problem-aspirin-and-ph width=0.8}
The rate constant of the invented substance Z against the pH. The three thin lines are its three ways.
:::

::: exercise exr:hel-two-constants {level=2 kind=data}
Six rates of an enzyme, in µmol/(L s), at six amounts of S, in mmol/L:

| S | 2.0 | 5.0 | 10 | 20 | 50 | 100 |
| --- | --- | --- | --- | --- | --- | --- |
| $r_0$ | 1.72 | 3.31 | 5.05 | 6.60 | 8.35 | 9.10 |

Find $r_\mathrm{max}$ and $K_\mathrm{M}$ with a ruler and with $[\mathrm{S}]/r_0$ against $[\mathrm{S}]$. Then say which *two* points you would measure again if you had time for two more runs, and why.
:::

::: exercise exr:hel-does-it-close {level=2 kind=derivation}
The wanted reaction is $\ce{X + Y -> X^+ + Y^-}$. Three people propose circles with a metal. Which ones close? What is wrong with the others?

<!-- chb:allow Q003 the problem asks the reader to find the fault in the charge -->
- *(a)* $\ce{M^{2+} + X -> M^{+} + X^+}$, then $\ce{M^{+} + Y -> M^{3+} + Y^-}$.
- *(b)* $\ce{M^{3+} + X -> M^{2+} + X^+}$, then $\ce{M^{2+} + Y -> M^{3+} + Y^-}$.
- *(c)* $\ce{M^{3+} + X -> M^{2+} + X^+}$, then $\ce{M^{2+} + X -> M^{+} + X^+}$, then $\ce{M^{+} + 2Y -> M^{3+} + 2Y^-}$.

For *(c)* write the time of one turn, with the constants $k_1$, $k_2$ and $k_3$. Let the last step have the rate $k_3[\mathrm{M^+}][\mathrm{Y}]$. How many X does one turn use?
:::

::: exercise exr:hel-order-one-half {level=2 kind=derivation}
A gas $\ce{A2}$ splits on a metal, and each atom takes one place. It lands on *two* empty places, and it leaves when *two* atoms meet. The balance is $k_\mathrm{on}\,p\,(1-\theta)^2 = k_\mathrm{off}\,\theta^2$. Find $\theta$. What is the order in $\ce{A2}$ at low pressure, if the rate goes with the atoms, $r = k\theta$? And if it needs two atoms, $r = k\theta^2$?
:::

::: exercise exr:hel-too-much {level=2 kind=computation}
Two guests share a surface as in @eq:hel-two-on-one, with $b$ = 1. Compute $ab/(1+a+b)^2$ for $a$ = 0.5, 1, 2, 5, 10, 20 and 50, and draw the curve. A plant runs at $a$ = 20. By which factor does the rate change if somebody halves A? And if somebody makes $b$ three times as large and finds the best $a$ for it?
:::

::: exercise exr:hel-how-much-enzyme {level=2 kind=estimation}
You have a solution with 0.10 mol/L of S, and 99 percent of it should be gone in ten minutes. The enzyme has $K_\mathrm{M}$ = 0.010 mol/L and $k_\mathrm{cat}$ = 1,000 per second, and its molar mass is 50,000 g/mol. How many milligrams do you need for a litre? Guess first: a gram, a milligram, or a microgram? What part of the ten minutes goes for the first 90 percent?
:::

::: exercise exr:hel-which-is-dead {level=2 kind=context}
On paper: four cups got the same peroxide and "the same" enzyme. Cup A foams and stops, and fresh peroxide makes it foam again. Cup B foams and stops, and fresh peroxide does nothing. Cup C never foams. Cup D foams slowly, and it gets four times as fast when you add water to it. What may have happened in each cup? For which cup do you have two stories, and which test decides?
:::

## A long evening

::: exercise exr:hel-product-in-the-pocket {level=3 kind=derivation}
The product P likes the pocket too. It sits in it and does nothing: $\ce{E + P <=> EP}$ with the constant $K_\mathrm{P} = [\mathrm{E}][\mathrm{P}]/[\mathrm{EP}]$.

- *(a)* Derive the rate. The enzyme is now empty, busy or blocked.
- *(b)* You start with $[\mathrm{S}]_0$ and no product. Take the special case $K_\mathrm{P} = K_\mathrm{M}$. Show that the *whole run* looks like order one, whatever $[\mathrm{S}]_0$ is.
- *(c)* What is the measured constant $k'$? You double $[\mathrm{S}]_0$. What does $k'$ do? Compare with a real reaction of order one.
:::

::: exercise exr:hel-noise {level=3 kind=data}
An enzyme has $r_\mathrm{max}$ = 10 and $K_\mathrm{M}$ = 5. You measure at S = 1, 2, 5, 10 and 20. Without any error the rates would be 1.67, 2.86, 5.00, 6.67 and 8.00. Now the first reading comes out as 1.50 and all others are exact. Get both constants from $1/r$ against $1/[\mathrm{S}]$ and from $[\mathrm{S}]/r$ against $[\mathrm{S}]$, with a line of least squares or with a careful ruler. Which way is hurt more, and why? Now make the *last* reading 7.83 in place of 8.00, and the first one exact. Guess first which way is hurt.
:::

::: exercise exr:hel-two-barriers {level=3 kind=computation}
The old way has $A = 1.0 \times 10^{13}$ per second and 100 kJ/mol. The new way, with the amount of helper that you use, has $\qty{1.0e4}{s^{-1}}$ and 50 kJ/mol.

- *(a)* At which temperature do both carry the same?
- *(b)* Which share takes the new way at 0, 20, 40, 60 and 100 °C?
- *(c)* Somebody measures the slope of $\ln k'$ against $1/T$ from 0 to 10 °C and from 90 to 100 °C. About which activation energy comes out each time?
- *(d)* "Catalysts are for hot reactors." What do you say?
:::

::: exercise exr:hel-general-acid {level=3 kind=derivation}
A buffer has the acid HA and its base $\ce{A-}$ in equal parts. Now the acid HA itself can help too, with $k_\mathrm{HA}$, beside water, $\ce{H+}$ and $\ce{OH-}$.

- *(a)* Write $k'$ as a sum of four ways.
- *(b)* You keep the pH the same and change the amount of the buffer, $c = [\mathrm{HA}] + [\ce{A-}]$. What do you get when you draw $k'$ against $c$? What are the slope and the start?
- *(c)* You measure 3.0, 4.0 and 6.0 (in $10^{-5}$ per second) at $c$ = 0.05, 0.10 and 0.20 mol/L. Find $k_\mathrm{HA}$ and the rate without buffer. Somebody measured only at 0.20 mol/L and published "the rate at this pH". How wrong is it?
- *(d)* How would you find out if it is HA or $\ce{A-}$ that helps?
:::

::: exercise exr:hel-next-with-yeast {level=3 kind=context}
You did @lab:hel-yeast-and-peroxide on paper, and your curve bends. Four stories fit: the enzyme is full; strong peroxide kills the enzyme; the peroxide gets into the cells too slowly; the foam holds gas back. You may have three more runs, with the same bottle, the same limits and the same safety box. Plan them. For each run write what each of the four stories says will happen. Which story stays untested?
:::
