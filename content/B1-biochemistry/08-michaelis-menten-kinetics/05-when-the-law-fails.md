---
title: When the law fails
---

@thm:mmk-law comes with three conditions: much more substrate than enzyme, a steady state, and the start of a run. Behind these stands a fourth one that nobody writes down: the enzyme stays what it is. Break one, and the data go another way. This section is about seeing *which one* it was (@fig:mmk-four).

::: figure fig:mmk-four {fig=b1-08-four-ways-to-fail width=0.97}
Four ways to fail, each beside the law as a dashed line (computed with invented numbers). *a* As many enzymes as substrates. *b* The first milliseconds. *c* Several seats that work together. *d* An enzyme that dies during the run.
:::

## Too little substrate {#sec:mmk-tight}

In a test tube there is a molecule of enzyme for a thousand or a million of substrate. If a few of these sit in pockets, nobody notices. In a cell some enzymes are as numerous as their substrate, and then it matters. Take equal amounts of both, each equal to $K_\mathrm{M}$. The law, with all the substrate in it, says that half of the pockets are full. But the substrates in the pockets are missing in the water. The exact count gives only 38 percent.

*The mark:* the rate does not grow in step with the enzyme. Twice the enzyme gives less than twice the rate. @eq:hel-error tells you when to worry: compare the enzyme with the *sum* of $K_\mathrm{M}$ and the substrate.

## A slow start {#sec:mmk-slow-start}

In the first moment all pockets are empty, and no product comes. They have to fill first. That takes a time of about
$$ \tau = \frac{1}{k_1[\mathrm{S}] + k_{-1} + k_\mathrm{cat}} = \frac{1}{k_1([\mathrm{S}] + K_\mathrm{M})}. $$ {#eq:mmk-first-moment}

::: figure fig:mmk-slow-start {fig=b1-08-slow-start width=0.95}
The first three milliseconds, computed from the scheme without a steady state (invented constants). The pockets fill, and then the product grows along a straight line. That line, followed back, meets the axis at the time $\tau$.
:::

In @fig:mmk-slow-start the numbers are $k_1 = 10^7$ L/(mol s), $k_{-1}$ = 990 and $k_\mathrm{cat}$ = 10 per second, so $K_\mathrm{M}$ is 0.1 mmol/L. With as much substrate the first moment lasts 0.5 ms. Your hand with a pipette is ten thousand times slower. So you will not see this moment unless you have an instrument for it. For people who have one, it is a present: this short piece of the curve shows $k_1$, and the steady state hides it.

*The mark:* a run that begins flat and gets steeper.

## Not a hyperbola but an S {#sec:mmk-s-curve}

Some enzymes have several seats that open together, as haemoglobin has. Their curve begins flat, rises steeply and then bends, like an S. Then @eq:mmk-law does not fit, whatever numbers you take, and "the $K_\mathrm{M}$" is only a name for the half-way point. You need a third number, for example the Hill number of @eq:hbn-hill.

An enzyme in your liver is a famous case. *Glucokinase* puts a phosphate on glucose. It has one seat, and its curve is nevertheless a weak S, probably because the enzyme changes its shape slowly between two acts [@wikipediaglucokinase2026].

*The mark:* in the thin end, twice the substrate gives *more* than twice the rate. The law of Michaelis and Menten never allows that.

## A dying enzyme {#sec:mmk-dying}

Enzymes unfold, stick together or are cut by others while you measure. Then a run bends for a reason that has nothing to do with its substrate.

How do you see it? Compare two runs that have the same substrate and different amounts of enzyme, say one part and two parts. If nothing dies, the second run is the first one played at double speed. So plot the product not against the time but against *time multiplied by enzyme*. The two runs fall on one curve. Now let the enzyme die, with the same half-life in both tubes. The run with little enzyme needs longer for the same product, and in this longer time more of its enzyme dies. It falls behind (@fig:mmk-dying).

::: figure fig:mmk-dying {fig=b1-08-dying-enzyme width=0.97}
The product against time multiplied by enzyme, for one part and two parts of enzyme (computed). *Left:* a stable enzyme that bends because its substrate goes and its products come. The two runs are one curve. *Right:* a dying enzyme. The two runs part.
:::

This is a strong test, because it does not need the law at all. The substrate that is used up and the products that come back depend only on *how much* has reacted. A dying enzyme also depends on *how long* it took.

## Three reasons for a bend {#sec:mmk-three-bends}

A line that bends is the most common thing in a laboratory, and three reasons for it are common.

| Reason | What you change | What you see |
| ------------------- | ------------------------------ | ------------------------------ |
| the substrate gets less | begin with much more substrate | the line stays straight for longer |
| the products take the seats | add product at the start | the run is slow from the first minute |
| the enzyme dies | two amounts of enzyme, time multiplied by enzyme | two curves and not one |

Table: One experiment for each reason. All three can be true at the same time.

In the runs of 1913 the first two are at work, and both are in @eq:mmk-integrated. The third one, as far as we can see, is not: in the run with 83 mmol/L the last sample, after 208 minutes, gives the same $r_\mathrm{max}$ as the first one, after 50 minutes.

::: figure fig:mmk-check-failure {fig=b1-08-check-which-failure width=0.97}
For the check below. Three sets of data (invented).
:::

::: check chk:when-the-law-fails
1. Which failure do you see in *a*, in *b* and in *c* of @fig:mmk-check-failure? Say each time what the mark is.
2. In a tube there is 1 µmol/L of enzyme, $K_\mathrm{M}$ is 100 µmol/L, and the substrate is 1 µmol/L. Is the law fair? Compute the error with @eq:hel-error.
3. Somebody finds a bent run and writes: "The enzyme is inhibited by its product." Which two experiments do you ask for?
:::
