---
title: An axis that is a clock
---

Look at the axis at the bottom of the duck. It says "potential". That is true, and it is only half of the truth.

## The recipe {#sec:duk-recipe}

An instrument holds the metal at a potential $E$ and changes it at a steady pace. It begins at $E_1$. After some seconds it reaches $E_2$ and turns. Then it goes back to $E_1$ with the same pace.

::: figure fig:duk-triangle-of-volts {fig=p7-10-triangle-of-volts width=1}
What the instrument does: the potential goes up and comes back. The slope of the lines is the scan speed, here 0.1 V in each second. The zero of this scale is the place where the two forms of our couple are equal at the metal.
:::

The pace is called the *scan speed* $v$. Its unit is a volt in a second, V/s. The time of the turn is $t_\mathrm{turn} = (E_2 - E_1)/v$. So
$$ E = E_1 + vt \quad\text{on the way there}, \qquad E = E_2 - v\,(t - t_\mathrm{turn}) \quad\text{on the way back}. $$ {#eq:duk-ramp}

Read this equation from right to left. If you know $E$ and the branch of the curve, you know the *time*. The axis is a clock. On the way there it runs to the right, and on the way back it runs to the left.

::: example ex:duk-clock (What time is it on the curve?)
A scan starts 200 mV below the middle, goes to 200 mV above it and comes back, with 0.1 V/s. When does it pass 50 mV above the middle?

*There.* From −200 to +50 mV are 0.25 V. At 0.1 V/s that takes 2.5 s.

*Turn.* 0.40 V take 4.0 s.

*Back.* From +200 to +50 mV are 0.15 V, so 1.5 s more. The time is 5.5 s.

*Result.* One place on the axis has two times, 2.5 s and 5.5 s. Between them lie three seconds in which the metal has used up its partner and made a product. No wonder that the current is not the same.
:::

::: definition def:duk-voltammogram (Cyclic voltammogram) {lean="none: a definition"}
A **cyclic voltammogram** is the current of an electrode in a still liquid, plotted against its potential, while the potential goes at a steady pace to a turning point and back. The way there and the way back are drawn on the same axis.
:::

The word has "volt", "ampere" and "write" in it. "Cyclic" says that the potential comes back to where it began.

## Unfold it {#sec:duk-unfold}

If the axis is a clock that turns round, then we can open it. Take the way back and lay it to the right of the way there. The duck becomes a line of time.

::: figure fig:duk-unfold-the-duck {fig=p7-10-unfold-the-duck width=1 interactive=p7-unfold-the-duck}
The same curve twice. Left: folded, against the potential. Right: opened, against the time. In the moving picture you pull the curve open with your own hand. Computed for the partner of this chapter at 0.1 V/s.
:::

In the opened picture the story is easy to read. Nothing happens for a second. The current climbs to a peak and falls, as it did after a step in Chapter 9. Then the instrument turns. The current goes on falling, passes through zero, makes a peak of the other sign and dies away.

One look at the opened curve answers half of our question. Where the curve is folded, two moments lie on top of each other. The second one has a past that the first one does not have.

## Three electrodes, again {#sec:duk-three}

One metal in a glass has no potential that you could read. You need a second one that keeps its potential, and a third one that carries the current. This is the set of three from @sec:sit-three-electrodes. Books call the electrode under study the *working electrode*.

::: figure fig:duk-three-electrodes-again {fig=p7-10-three-electrodes-again width=1}
The cell in which the cobalt curves of @sec:duk-cobalt were measured, drawn from the words of the paper [@sheng2024]. The current runs between the disc and the platinum wire. The potential of the disc is read against the silver electrode. The drawing is not to scale.
:::

The disc in this cell is small, 3 mm across, so its current is some hundredths of a milliampere. The liquid is full of a salt that does not react (@sec:way-extra-salt). Nobody stirs. All of this has a reason that you know from Chapter 9: without a field and without a flow, only the walk is left.

## Which way is up? {#sec:duk-which-way}

Chemists do not agree on how to draw a duck. In our book a current of oxidation is positive and points up, and the potential grows to the right. Many papers draw both the other way round. Then the duck stands on its head and looks to the other side.

::: figure fig:duk-which-way-is-up {fig=p7-10-which-way-is-up width=1}
Two habits of drawing the same measurement. Look at the numbers on the axes before you read a curve.
:::

There is a second reason for a turned duck. In our examples the partner in the glass is the *reduced* form, and it gives an electron. If the glass holds the *oxidized* form, the scan starts at the positive end and goes to the left. The first peak then points down. @sec:duk-cobalt has such a curve.

So you ask three questions before you look at any detail. Which sign is an oxidation? In which direction do the numbers grow? Where did the scan begin?

::: figure fig:duk-check-fold-it {fig=p7-10-check-fold-it width=1}
For question 1. Five moments on the line of time, and five places on the folded curve.
:::

::: check chk:an-axis-that-is-a-clock
1. Which letter of @fig:duk-check-fold-it belongs to which number?
2. A scan goes from 0.10 V to 0.70 V and back with 0.05 V/s. How long does it take? At which two times is the potential 0.60 V?
3. You double the scan speed. What happens to the triangle of @fig:duk-triangle-of-volts?
4. In a paper the first peak points down, and the numbers on the axis grow to the left. A friend says: "So this is a reduction." Is he right?
:::
