---
title: One reaction, one rate
---

Look at three things at once: the cup, the particles, the page. In the cup you see bubbles. Among the particles, hydrogen ions of the acid meet hydrogencarbonate ions of the soda, and carbon dioxide and water come out. On the page stands one line. For the acid and the soda of such a tablet it is this one.

::: reaction rxn:rat-tablet (Citric acid and baking soda)
$$
\ce{C6H8O7 + 3NaHCO3 -> Na3C6H5O7 + 3CO2 + 3H2O}
$$
:::

::: figure fig:rat-three-views-tablet {fig=p4-01-three-views-tablet width=1}
One reaction in three views: the cup on its scale, the particles near the tablet, and the curve of the mass. The particles are not to scale, and most of the water is left out.
:::

The tablet has more in it, for example vitamin C, which is an acid too. For this chapter we count all of its gas with @rxn:rat-tablet. Now, which speed is the rate? The soda goes three times as fast as the acid. The gas comes three times as fast as the citrate. And the scale counts grams.

P2 has an answer (@def:fas-rate): take the slope of a concentration and divide it by the number in front, with a minus sign for what is used up. This works well, and there were two warnings beside it. The volume must be constant, and the equation must be known. Here we go one step deeper, to a definition that does not need the first warning.

## Count the turns {#sec:rat-count-the-turns}

Think of a machine that packs boxes. Each time the lever goes round, one lid, four screws and one box come together. You can watch the lids or the screws. But the simplest is a counter on the lever.

A reaction has such a counter. We met it in P2: the [extent of reaction]{.idx} $\xi$, the amount in moles by which the reaction *as written* has gone forward (@def:eqp-extent). It counts turns of the equation and not molecules of one kind. One mole of turns of @rxn:rat-tablet uses 1 mol of acid and 3 mol of soda, and it gives 3 mol of gas.

::: figure fig:rat-extent-as-a-counter {fig=p4-01-extent-as-a-counter width=1}
A counter for the turns of the equation. After four turns 4 units of acid and 12 of soda are gone and 12 molecules of carbon dioxide are there. Each substance has its own number, the counter has one.
:::

::: definition def:rat-extent-and-rate (Rate of a reaction, for any volume) {lean="none: a definition, with nothing to prove"}
A reaction with a known equation has gone forward by the extent $\xi$ in a mixture of the volume $V$. The rate of reaction is
$$ r = \frac{1}{V}\,\frac{\mathrm{d}\xi}{\mathrm{d}t}. $$ {#eq:rat-rate}
The amount $n_\mathrm{J}$ of each substance J, with the stoichiometric number $\nu_\mathrm{J}$, then changes as $\mathrm{d}n_\mathrm{J}/\mathrm{d}t = \nu_\mathrm{J}\,V\,r$. The unit of $r$ is mol/(L s).
:::

Read it aloud: turns in each second, for each litre. Why "for each litre"? Two equal cups on one tray make twice as much gas as one. The chemistry in them is the same. A rate should not change when you put a second cup beside the first, so we divide by the volume.

::: example ex:rat-run-26 (Four slopes and one rate)
We take the gas of P2 again, run 26 of 1921 at 55 °C. At the start the bulb held $\ce{N2O5}$ with a pressure of 44.17 kPa (331.3 mmHg). At first it went away at a rate of 9.00 percent per minute [@daniels1921]. What are the slopes at the start?

The $\ce{N2O5}$ falls by $0.0900 \times 44.17 = 3.98$ kPa in a minute. Each molecule gives two $\ce{NO2}$ and half an $\ce{O2}$. So $\ce{NO2}$ rises by 7.95 kPa/min and $\ce{O2}$ by 1.99 kPa/min. A gauge that shows all of them together rises by $-3.98 + 7.95 + 1.99 = 5.96$ kPa/min, if nothing else happens.

Four slopes: 3.98 down, and 7.95, 1.99 and 5.96 up. Divide each by its number in $\ce{N2O5 -> 2NO2 + 1/2 O2}$, which is $-1$, $2$, $\tfrac{1}{2}$, and $\tfrac{3}{2}$ for the sum. Each time you get 3.98 kPa/min. With $p = cRT$ this is $r = \qty{2.43e-5}{mol/(L s)}$.
:::

The gauge has its own number, $\tfrac{3}{2}$, although "the total" is not a substance. Keep this in mind: it is how nearly all instruments work.

::: figure fig:rat-three-slopes-one-rate {fig=p4-01-three-slopes-one-rate width=1}
Run 26 of 1921 at 55 °C. Left, the three substances against time, with their slopes at the start; the curves are computed from $k$ = 0.0900 min⁻¹, and the dots are the $\ce{N2O5}$ of the paper [@daniels1921]. Right, each slope divided by its number.
:::

::: figure fig:rat-coefficient-divider {fig=p4-01-coefficient-divider width=1 interactive=coefficient-divider}
Choose a substance and a way to write the equation. The slope changes with the substance, the number in front changes with it, and the quotient stays. It changes only when you write another equation.
:::

## The same flask, two equations {#sec:rat-two-equations}

One thing in the definition is a matter of choice, and it causes real errors. "One turn" depends on what you wrote. Write $\ce{2N2O5 -> 4NO2 + O2}$, and one turn uses two molecules. The bulb does the same as before, the counter shows half as much, and so does the rate.

| | $\ce{N2O5 -> 2NO2 + 1/2 O2}$ | $\ce{2N2O5 -> 4NO2 + O2}$ |
| ------------------------ | ------------ | ------------ |
| $\ce{N2O5}$ falls by, kPa/min | 3.98 | 3.98 |
| number in front | 1 | 2 |
| rate, kPa/min | 3.98 | 1.99 |
| constant $k$ in $r = kp$, 1/min | 0.0900 | 0.0450 |

::: figure fig:rat-two-equations-one-flask {fig=p4-01-two-equations-one-flask width=1}
One bulb and two people who write about it. The molecules do the same for both. The rate and the constant differ by a factor of two.
:::

So a rate constant without its equation is half a sentence. When you copy one from a table, copy the equation too. In this volume the constant of $\ce{N2O5}$ always belongs to one molecule on the left.

## When the volume grows {#sec:rat-volume-grows}

Now the first warning of P2. A vessel holds 100 mL of a salt solution with 0.100 mol/L, and water runs in, 10 mL in each minute. No reaction happens. The concentration falls all the same. After one minute the 10.0 mmol are in 110 mL, and that is 0.091 mol/L. Somebody who sees only the concentration will report a reaction.

::: figure fig:rat-volume-that-grows {fig=p4-01-volume-that-grows width=1}
Water runs into a salt solution. The amount of salt stays the same, and its concentration falls. No reaction takes place.
:::

::: derivation der:rat-volume-term (The slope of a concentration has two parts) {lean="none: one step, the derivative of a quotient"}
The concentration is $c = n/V$, and both can change with time. The derivative of a quotient has two terms:
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \frac{1}{V}\,\frac{\mathrm{d}n}{\mathrm{d}t} - \frac{n}{V^2}\,\frac{\mathrm{d}V}{\mathrm{d}t}. $$
In the first term stands the reaction, $\mathrm{d}n/\mathrm{d}t = \nu V r$. In the second, $n/V$ is $c$ again. So
$$ \frac{\mathrm{d}c}{\mathrm{d}t} = \nu\,r - \frac{c}{V}\,\frac{\mathrm{d}V}{\mathrm{d}t}. $$ {#eq:rat-volume-term}
When the volume stays, the second term is zero, and we are back at $r = \frac{1}{\nu}\,\mathrm{d}c/\mathrm{d}t$.
:::

Try it on the salt. There $r = 0$, and the slope is $-\frac{0.100}{100} \times 10 = -0.010$ mol/(L min). The sum above gave 0.009 for the first whole minute. The slope is the value at the first moment, and the volume grows on the way.

A gas behind a piston makes the same trap larger. Let $\ce{N2O5}$ fall apart at constant *pressure*, and suppose that all the $\ce{NO2}$ stays single. When half of it is gone, there are $0.5 + 1.25 = 1.75$ times as many molecules as before, and so 1.75 times the volume. The concentration of $\ce{N2O5}$ is $0.5/1.75 = 0.286$ of the first one. Half of the substance is there and less than a third of the concentration.

The tablet is kinder. Its liquid grows by a few cubic centimetres at the most, and the gas goes away. We may keep $V$ at 100 mL.

::: example ex:rat-tablet-mass (From grams in a second to turns in a second)
Between second 20 and second 40 of the film the scale falls from 148.80 to 148.70 g. What does this say in moles?

That is 0.10 g in 20 s, or 5.0 mg/s. With $M = 44.009$ g/mol it is $\qty{0.0050}{g/s} / \qty{44.009}{g/mol} = \qty{1.14e-4}{mol/s}$ of carbon dioxide *that leaves the cup*. Three come from one turn, so the counter would go by $\qty{3.8e-5}{mol/s}$. In 0.100 L this is $r = \qty{3.8e-4}{mol/(L s)}$.

Compare this with the gas of 1921: the tablet is about sixteen times as fast, and its number still cannot be trusted. It is the rate at which gas leaves. @sec:the-first-minutes shows that the tablet makes it faster.
:::

::: check chk:one-reaction-one-rate
1. In ammonia synthesis, $\ce{N2 + 3H2 -> 2NH3}$, hydrogen falls by 0.60 mol/L in an hour. How fast does ammonia grow? What is the rate?
2. Someone writes $\ce{1/2 N2 + 3/2 H2 -> NH3}$ for the same vessel. What is the rate now?
3. @fig:rat-check-which-slope shows three curves for a reaction $\ce{A -> 2B + 3C}$. Which curve belongs to which substance?
4. A solution stands in an open glass and water evaporates. The concentration of a salt in it rises. Which term of @eq:rat-volume-term is at work, and what is its sign?
:::

::: figure fig:rat-check-which-slope {fig=p4-01-check-which-slope width=0.8}
For the check question 3. Three curves without names.
:::

So the rate is the speed of a counter that nobody can see. What you see is a number on an instrument. How do you get from one to the other?
