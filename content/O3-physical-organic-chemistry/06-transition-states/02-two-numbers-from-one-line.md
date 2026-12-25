---
title: Two numbers from one line
---

You warm the flask in five steps and measure five rate constants. One of them would give you the height of the pass. Why five? Because five points have a *slope*, and the slope knows something that no single point knows.

## The line of a chloride {#sec:tsx-the-line}

Volume P4 has drawn the line of Eyring for a gas (@eq:pas-line). Plot $\ln(k/T)$ against $1/T$. The slope is $-\Delta H^\ddagger/R$. The height at $1/T = 0$ is $23.76 + \Delta S^\ddagger/R$. Here the same line serves an old friend.

::: example ex:tsx-chloride (*tert*-Butyl chloride in ethanol with water)
*What we want.* The enthalpy and the entropy of the pass, on the way to the cation. (*tert*-Butyl chloride and ethanol are liquids that catch fire easily [@pubchem2026]. We only read a table.)

*What we have.* Five constants in ethanol with water, 80 percent ethanol [@nbs1951]. The one at 25 °C stands on another page and comes from another paper.

| $t$, °C | 8 | 16 | 25 | 35 | 45 |
| --- | --- | --- | --- | --- | --- |
| $k$, 1/s | $8.62 \times 10^{-7}$ | $2.72 \times 10^{-6}$ | $9.24 \times 10^{-6}$ | $3.15 \times 10^{-5}$ | $1.04 \times 10^{-4}$ |
| $\ln(k/T)$ | −19.603 | −18.482 | −17.290 | −16.096 | −14.934 |

*First with two points.* The slope from the first to the last is $(-14.934 + 19.603)/(0.0031432 - 0.0035568) = -11{,}290$ K. So $\Delta H^\ddagger = 11{,}290 \times 8.314 = \qty{93.9}{kJ/mol}$.

*Then with all five.* The best line has the slope $-11{,}266$ K and the height 20.479. This gives $\Delta H^\ddagger = 93.7 \pm 0.4$ kJ/mol and $\Delta S^\ddagger = 8.314 \times (20.479 - 23.760) = -27 \pm 1$ J/(mol K).

*Together.* At 25 °C the height is $93.7 + 298.15 \times 0.0273 = \qty{101.8}{kJ/mol}$.

*Look back.* One molecule is on its way to become two, and the entropy *falls*. That is not what we expected. We come back to this in @sec:tsx-sign-with-care.
:::

::: figure fig:tsx-eyring-line-of-the-chloride {fig=o3-06-eyring-line-of-the-chloride width=1}
Five constants of *tert*-butyl chloride and their line. The slope gives the enthalpy. The entropy comes from the height at $1/T = 0$, far outside the picture on the left and high above it. Data from the Bureau of Standards [@nbs1951], our fit.
:::

## Tight and loose {#sec:tsx-loose-tight}

What does an entropy say about how a pass looks? Think of two dancers in a hall. Before the dance each of them may stand anywhere and face any way. When they hold hands, they move as one. There are far fewer ways to do that. A pass at which two partners must hold each other at the right distance and at the right angle is called *tight*. Its entropy of activation is strongly negative. A pass at which something is about to come off has more freedom, for its parts begin to swing and to turn. It is called *loose*, and its entropy is near zero or positive.

::: figure fig:tsx-loose-and-tight {fig=o3-06-loose-and-tight width=1}
Two passes. On the left two partners share one carbon atom, and all must fit. On the right a bond grows long, and the group at its end turns with little hindrance.
:::

::: example ex:tsx-ester (What the entropy costs)
Ethyl benzoate reacts with hydroxide in acetone with water. (Sodium hydroxide burns the skin and the eyes badly, and acetone catches fire easily [@pubchem2026].) The constants are $3.02 \times 10^{-4}$, $1.27 \times 10^{-3}$, $2.87 \times 10^{-3}$ and $9.56 \times 10^{-3}$ L/(mol s) at 0, 15, 25 and 40 °C [@nbs1951].

*The line* gives $\Delta H^\ddagger = 58.8 \pm 0.6$ kJ/mol and $\Delta S^\ddagger = -96 \pm 2$ J/(mol K), with 1 mol/L as the standard.

*What does −96 mean?* In the rate constant the entropy stands as a factor $\mathrm{e}^{\Delta S^\ddagger/R} = \mathrm{e}^{-96.2/8.314} = 9.5 \times 10^{-6}$. A step with the same enthalpy and no loss of entropy, counted at 1 mol/L, would be about 100,000 times faster.

*In the height.* At 25 °C the entropy adds $298 \times 0.0962 = \qty{28.7}{kJ/mol}$ to the 58.8. The pass is 87.5 kJ/mol high, and a third of this is order.
:::

::: figure fig:tsx-tight-pass-turn {fig=o3-06-tight-pass-turn interactive=tight-pass-turn width=1}
The pass of an S~N~2 step. **Turn it.** Look along the line of the two half bonds. How much room is left for a partner that comes a little from the side?
:::

::: figure fig:tsx-two-become-one-in-numbers {fig=o3-06-two-become-one-in-numbers width=1}
Entropies of activation from six sets of rate constants. Two molecules that become one stand far on the left. Data from the Bureau of Standards [@nbs1951] and from Kiselev [@kiselev2013], our fits, standard 1 mol/L.
:::

## Read the sign with care {#sec:tsx-sign-with-care}

Now back to the chloride with its −27. One molecule falls apart into two ions. By the picture of the dancers the entropy should be positive. The number says the opposite, and it is more than twenty times larger than its error. So something else gets more ordered.

It is the solvent. At the pass the carbon atom is nearly a cation and the chlorine atom is nearly an anion. The water molecules near them stop their loose turning and line up, each with its proper side to the charge. The molecule loses a little order, the water gains much, and we measure the *sum*.

::: figure fig:tsx-solvent-stands-in-line {fig=o3-06-solvent-stands-in-line width=1}
The solvent has a vote. On the left the chloride before the step, with water that turns freely. On the right the pass, with two charges that grow. The water near them stands in line. A model picture.
:::

> **What an entropy of activation can say.** It counts the freedom of *all* that changes between the start and the pass: the partners, the shape, and the solvent around them. A strongly negative number fits "two become one", and it fits "charges grow in water" as well. The sign is a clue. It is not a photograph.

There is a second trap. For two partners the number changes with the standard state (@sec:pas-standard-state). −96 J/(mol K) for 1 mol/L would be another number for 1 bar. So compare only entropies with the same standard and the same count of partners.

## One error in two coats {#sec:tsx-one-error}

Suppose that one constant came out 2 percent too high. The line turns a little about the middle of its points. The slope gets steeper, and the far end at $1/T = 0$ goes up with it. So a $\Delta H^\ddagger$ that is too large *always* brings a $\Delta S^\ddagger$ that is too large. P4 has shown this with 300 invented copies of a table (@fig:pas-tied). We draw it as a region.

::: figure fig:tsx-errors-lean-together {fig=o3-06-errors-lean-together width=1}
The two esters in the plane of enthalpy and entropy. Each long thin ellipse holds nine of ten results, if each constant has an error of 2 percent. The box around the ellipse is what you would believe from the two errors, if you did not know that they go together.
:::

Look at the ellipse of the plain ester in @fig:tsx-errors-lean-together. Most of its box is empty. The pair "enthalpy too high and entropy too low" lies in the box, and the data exclude it. So write the two numbers with a third one, the height $\Delta G^\ddagger$ in the middle of your temperatures. It is known much better than the other two.

## When is a difference real? {#sec:tsx-is-it-real}

::: example ex:tsx-nitro (Is seven more than nothing?)
Put a nitro group on the far side of the ring of the ester. The reaction with hydroxide becomes 85 times faster at 25 °C [@nbs1951]. Is it the enthalpy or the entropy?

*Two lines.* The plain ester has $58.8 \pm 0.6$ kJ/mol and $-96.2 \pm 1.9$ J/(mol K). The ester with the nitro group has $50.0 \pm 0.4$ kJ/mol and $-89.0 \pm 1.4$ J/(mol K).

*The enthalpy.* It falls by 8.9 kJ/mol, and the error of this difference is $\sqrt{0.55^2 + 0.40^2} = 0.7$. That is thirteen errors. It is real.

*The entropy.* It rises by 7.2 J/(mol K), and the error is $\sqrt{1.9^2 + 1.4^2} = 2.4$. That is three errors, from two lines with only four points each. This is a "perhaps".

*Look back.* We treated the two lines as strangers. But both esters were measured at the same four temperatures. If you use that, you can do much better. You will find out how in the data lab (@lab:tsx-two-esters).
:::

::: figure fig:tsx-check-real-difference {fig=o3-06-check-real-difference width=1}
For the questions. Two pairs of invented results with their regions of error.
:::

## A law out of nothing {#sec:tsx-false-law}

Somebody studies ten similar esters. For each of them he gets $\Delta H^\ddagger$ and $\Delta S^\ddagger$ from three temperatures. He plots one against the other, and the ten points lie on a lovely line. "Where the enthalpy goes up, the entropy makes up for it!" he says. This is called *compensation*. Is it a law?

Here are ten esters that we have invented. All ten have the *same* true enthalpy. Their heights differ a little, by chance. Then we gave each constant an error of 5 percent.

::: figure fig:tsx-false-compensation {fig=o3-06-false-compensation width=1}
Ten invented esters. Left: enthalpy against entropy. A line, and it comes from the errors. Right: the same ten against the height at the middle temperature. Now the pattern is gone.
:::

The left picture looks like chemistry, and it is noise. The errors of both numbers come from one slope, so they walk hand in hand. The right picture is the test that Krug, Hunter and Grieger proposed in 1976 [@krug1976]: plot the enthalpy against the height *in the middle of the temperatures*, for these two do not share an error. If a pattern is left there, it has a cause in the molecules.

> **Before you believe a compensation.** Ask three things. How wide was the range of temperatures? How large is the error of one constant? And does the pattern live on in the picture on the right?

::: check chk:tsx-two-numbers
1. A line of Eyring has the slope $-9000$ K and the height 17.0 at $1/T = 0$. Give $\Delta H^\ddagger$ and $\Delta S^\ddagger$.
2. A step takes two partners into one ring, in a solvent without charges. Another step pulls one neutral molecule apart into two ions in water. Both have a negative entropy of activation. Give the reason for each.
3. In which of the two panels of @fig:tsx-check-real-difference is the difference real? The two boxes overlap in both.
4. Your $\Delta H^\ddagger$ is 5 kJ/mol too high because of a bad point. In which direction is your $\Delta S^\ddagger$ wrong, and by about how much near 300 K?
:::
