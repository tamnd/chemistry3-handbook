---
title: Heat or Freedom
---

A constant is one number, and two different things are hidden in it. It is time to take it apart. What comes out is a surprise for most people: many of the strong partners in our table do not give any heat.

## Two shares of one number {#sec:hsb-two-shares}

Measure the heat of the step $\ce{M + X -> MX}$ in water, with a good thermometer. For aluminium(III) with fluoride you find that the water gets *colder*. The step takes in 4.6 kJ/mol. All the same its constant is ten million.

::: derivation der:hsb-from-heat-and-entropy (From a constant and a heat to an entropy) {lean="none: one definition of the Gibbs energy, solved for the entropy"}
We know $\log K_1$ and the heat $\Delta H^\circ$ of the step at $T = 298.15$ K, both for the same ionic strength.

*First* the Gibbs energy from the constant: $\Delta G^\circ = -RT \ln K_1 = -5.708 \times \log K_1$ kJ/mol.

*Then* the definition $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$, solved for the last term:

$$T\Delta S^\circ = \Delta H^\circ - \Delta G^\circ$$

*What is assumed.* The heat and the constant belong to the same step, the same temperature and the same water. If one of them comes from another ionic strength, the error lands in the entropy, and nobody sees it there.
:::

So the push of a reaction, $-\Delta G^\circ$, has two shares. One is the heat that is given, $-\Delta H^\circ$. The other is the freedom that is won, $T\Delta S^\circ$. They add up.

::: example ex:hsb-aluminium-gets-cold (Aluminium with fluoride, in two shares)
<!-- chb:allow N007 the heat and the constant come from the file minteq.v4.dat, which the example names -->
*The question.* $\log K_1 = 7.00$ and $\Delta H^\circ = +4.6$ kJ/mol. How much does each share push?

*Gibbs energy.* $-5.708 \times 7.00 = -40.0$ kJ/mol.

<!-- chb:allow N007 the heat and the constant come from the file minteq.v4.dat, which the example names -->
*Freedom.* $T\Delta S^\circ = 4.6 - (-40.0) = 44.6$ kJ/mol. Divided by 298.15 K this is an entropy of $+149$ J/(K mol).

*Test, the other way round.* $4.6 - 298.15 \times 0.1494 = -39.9$ kJ/mol, and $39.9/5.708 = 7.0$.

*What does it say?* The heat pulls backwards, by 4.6. The freedom pushes forwards, by 44.6. Aluminium holds fluoride strongly, and the reason is not a bond that gives heat.
:::

::: figure fig:hsb-shares {fig=i2-09-heat-and-freedom-bars width=1}
The two shares of the push for five pairs, in kJ/mol. To the right is forwards. The heat (H) of the three fluorides goes backwards, and the freedom (S) does all the work. For mercury with iodide it is the heat that works.
:::

The same holds for each fluoride for which our table has a heat that we trust, from sodium to mercury. All of them take in heat, between 4 and 14 kJ/mol, and all go by the entropy. (Two we do not trust. For chromium the heats of the table contradict each other. For silver the first table says that fluoride takes in heat, and the two others say that it gives some.)

## Why a cold step can go {#sec:hsb-cold-bond}

Where does the freedom come from? Two ions join and become one. This should cost freedom.

Count the water as well. An aluminium ion holds six water molecules, and water turns its oxygen to the ion and stays. A small fluoride ion holds water round itself, too, by the hydrogen atoms. When the two meet, water becomes superfluous on both sides. The charge that is left, 2+ in place of 3+ and 1−, pulls less on the water further out. So a crowd of molecules that stood in rows may move again.

::: figure fig:hsb-water-leaves {fig=i2-09-water-leaves-aluminium width=1}
Before: aluminium(III) with six water molecules, and a fluoride ion with water round it. After: the two touch, and water is free again. Drawn as a model. How many molecules become free in the outer layers, no number here says.
:::

How many molecules become free? We do not know, and the entropy does not say it. It is one sum over everything that moves. But the size fits. Aluminium and iron(III), with charge 3+, win about 150 J/(K mol) with fluoride. The ions with charge 2+ win between 40 and 83, and sodium with charge 1+ wins 36. The higher the charges that disappear, the more freedom comes back.

This has a consequence that one can test: for fluoride the *charge* of the metal should decide. It does. The mean of $\log K_1$ is 0.1 for the two ions with charge 1+, 1.5 for ten ions with charge 2+, and 6.1 for the three with charge 3+. (Tin(II) does not fit. It has 4.49.)

::: figure fig:hsb-cold {fig=i2-09-cold-and-still-strong width=1}
Aluminium with fluoride and mercury with iodide on two scales. The heat scale goes up for aluminium. The scale of the Gibbs energy goes down for both. It is the second one that tells where a reaction goes.
:::

::: check chk:hsb-heat-or-freedom
Look at @fig:hsb-check-bars. Two pairs, P and Q, have nearly the same constant.

1. Read the two shares of P and of Q.
2. Which of the two makes the water warmer?
3. Compute $\log K_1$ for both.
4. One of them is a metal with iodide, the other a metal with fluoride. Which is which, and how sure are you?
:::

::: figure fig:hsb-check-bars {fig=i2-09-check-heat-or-freedom width=1}
For @chk:hsb-heat-or-freedom. Two pairs with the shares of their push, in kJ/mol.
:::

## Mercury pays in heat {#sec:hsb-mercury-heat}

Now go along the row of mercury.

::: figure fig:hsb-four-heats {fig=i2-09-four-heats-of-mercury width=1}
Mercury(II) with four halides: the push $-\Delta G^\circ$ and its two shares, in kJ/mol. The freedom becomes smaller from chloride to iodide. The heat grows from below zero to 71.5.
:::

| Halide | $\Delta H^\circ$ | $T\Delta S^\circ$ | $\Delta G^\circ$ |
| --- | --- | --- | --- |
| fluoride | +4.0 | 13.0 | −9.0 |
| chloride | −23.0 | 18.7 | −41.7 |
| bromide | −42.2 | 12.7 | −54.9 |
| iodide | −71.5 | 5.0 | −76.5 |

From fluoride to iodide the push grows by 67.6 kJ/mol. The heat brings 75.5, and the freedom loses 8. So the rising line of mercury in @fig:hsb-cross is a line of *heat*. It is no longer a story about water that goes free. Between mercury and iodide there is a bond that gives much more than water gave. The usual picture is that the two share electrons, and that a loose cloud next to a loose cloud makes this easy. The heat does not show the electrons. It says that something holds, and it does not say what.

::: example ex:hsb-mercury-exchange (Iodide in place of chloride)
*The question.* Mercury(II) holds a chloride. How far does the exchange $\ce{HgCl+ + I^- <=> HgI+ + Cl^-}$ go?

*Two rows of one table.* $\log K = 13.41 - 7.30 = 6.11$. Both numbers are for the ionic strength 0, so one may subtract.

*In energy.* $5.708 \times 6.11 = 34.9$ kJ/mol. The two heats give $-71.5 + 23.0 = -48.5$ kJ/mol. So the freedom costs 13.6.

*What does it say?* The charges are the same before and after: an ion with 1+ and an ion with 1−. So the strength of the other ions hardly matters for this reaction, and the difference between two rows is safer than each row by itself. That is a good habit: *look for an exchange in which most of what you do not know falls out.*
:::

## Warmer water {#sec:hsb-warmer}

Two pairs, both strong, one by heat and one by freedom. Nobody who sees only the constants at 25 °C can tell them apart. Is there a way to see it from outside?

There is, and it needs a heater. A step that gives heat becomes weaker in warm water, and a step that takes in heat becomes stronger. If the heat stays the same between 0 and 60 °C, the constants change like this:

| Pair | 0 °C | 25 °C | 60 °C |
| --- | --- | --- | --- |
| aluminium(III), fluoride | 6.93 | 7.00 | 7.08 |
| iron(III), chloride | 1.11 | 1.48 | 1.90 |
| mercury(II), chloride | 7.67 | 7.30 | 6.88 |
| mercury(II), iodide | 14.56 | 13.41 | 12.09 |

In this table the two hard pairs get a little better when it is warm, and the two soft pairs get worse. Four pairs are not a law. And these are computed numbers. That the heat stays the same is an assumption, and over 35 degrees it is not a bad one.
