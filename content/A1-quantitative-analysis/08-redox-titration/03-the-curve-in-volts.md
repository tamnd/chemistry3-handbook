---
title: The Curve in Volts
---

Put a platinum wire into the flask, and a second electrode with a fixed potential beside it. Between the two hangs a voltmeter. The platinum itself takes no part. It only touches the ions, and electrons can go in and out of it. While the burette runs, the number on the meter climbs, slowly at first. Then it leaps.

Volume P2 has the equation behind this number (@law:ele-nernst). Here it draws a curve.

## Four ions and one number {#sec:rdx-one-number}

The burette holds cerium(IV), and the flask holds iron(II), both in strong acid. This is again work for a supervised laboratory, and here it is a drawing. One electron goes from each iron to each cerium:
$$ \ce{Fe^2+ + Ce^4+ -> Fe^3+ + Ce^3+} $$ {#eq:rdx-iron-cerium}

Soon there are four kinds of ion in the flask, and they form two pairs (@fig:rdx-two-pairs). The iron pair has a potential, and so has the cerium pair. Which of them does the meter show?

::: figure fig:rdx-two-pairs {fig=a1-08-two-pairs-one-solution width=1}
A corner of the flask halfway to the end. As many iron ions have given their electron as have not. All the cerium has taken one, up to a trace that no drawing can show. Water and the ions of the acid are left out.
:::

Both, because the two are equal. If the potential of cerium were the higher one, then cerium would still take electrons from iron. That goes on until the two potentials meet. In a stirred flask this takes a moment, and then there is one number for the whole liquid. It is like two clocks in one room that show the same time. You may read the one that is easier to read.

And which one is easier? Each pair follows Nernst. For a pair with one electron at 25 °C this is
$$ E = E^{\circ\prime} + \qty{0.05916}{V}\, \log\frac{[\text{the form that takes}]}{[\text{the form that gives}]}. $$ {#eq:rdx-nernst}

Before the end you know both forms of the iron: what has reacted, and what is left. After the end you know both forms of the cerium. So read the iron clock before the end and the cerium clock after it.

::: definition def:rdx-formal-potential (Formal potential) {lean="none: a definition of a measured quantity, with nothing to prove"}
The **formal potential** $E^{\circ\prime}$ of a pair is its potential when both forms have the same total concentration, in a solution whose other contents are stated.
:::

Why a new word, when there is a standard potential already? Because the ions in the flask are not free. They stand in 1 mol/L of acid, they hold on to other ions, and they feel each other's charge. The standard potential belongs to a tidy solution that nobody has. The formal one is measured in the real mixture and swallows all of this. In perchloric acid of 1 mol/L, iron has 0.767 V, close to its 0.769 V in the table, and cerium has 1.70 V [@harvey94]. In another acid the numbers are different ones. So a formal potential without the name of its acid is worth nothing.

## Seven points and a leap {#sec:rdx-leap}

::: example ex:rdx-curve (Iron with cerium)
The flask holds 50.0 mL of iron(II) with 0.100 mol/L, and the burette holds cerium(IV) with 0.100 mol/L. The end is at 50.0 mL. In the ratio of @eq:rdx-nernst the volume of the flask cancels, so millilitres are enough.

- **10.0 mL,** a fifth of the way: 10 parts of the iron have reacted and 40 have not. $E = 0.767 + 0.05916 \log(10/40) = \qty{0.731}{V}$.
- **25.0 mL,** half of the way: the ratio is one, its logarithm is zero, and $E = \qty{0.767}{V}$.
- **49.9 mL:** $E = 0.767 + 0.05916 \log(49.9/0.1) = \qty{0.927}{V}$.
- **50.0 mL,** the equivalence point: each pair has only a trace of one form, and nobody knows it directly. But for one electron on each side the potential is the mean of the two, $(0.767+1.70)/2 = \qty{1.234}{V}$. @exr:rdx-equivalence-potential asks you why.
- **50.1 mL:** now there is 0.1 part of cerium(IV) too much, beside 50 parts of cerium(III). $E = 1.70 + 0.05916 \log(0.1/50) = \qty{1.540}{V}$.
- **100.0 mL:** the ratio is one again, now for cerium, and $E = \qty{1.70}{V}$.
:::

From 49.9 to 50.1 mL, two tenths of a millilitre, the potential jumps by 0.61 V. In the forty millilitres before that it moved by 0.2 V. @fig:rdx-curve has the whole curve.

::: figure fig:rdx-curve {fig=a1-08-volts-against-volume width=1}
The potential of 50.0 mL of iron(II) while cerium(IV) comes from the burette, both 0.100 mol/L, in perchloric acid of 1 mol/L. Computed, not measured. The dashed lines are the two formal potentials.
:::

You know this form. Turn back to the titration of a weak acid with a strong base in Chapter 5. There the pH at half the way is the $\mathrm{p}K_\mathrm{a}$ of the acid. Here the potential at half the way is the formal potential of the analyte (@fig:rdx-half-way). In both cases two forms of one thing stand one to one, and a logarithm is zero. Only here the second pair gives you its number as well, at twice the volume.

::: figure fig:rdx-half-way {fig=a1-08-same-half-way-point width=1}
Two curves that are one idea. On the left ethanoic acid gives protons, and on the right iron(II) gives electrons. The marked points have as much of one form as of the other. Both are computed.
:::

## How far apart must they be? {#sec:rdx-distance}

Slide the two pairs of @fig:rdx-jump towards each other and look at the leap. With 0.93 V between them it is 0.61 V. With 0.60 V it is 0.28 V. With 0.30 V there is no cliff any more, only a slope, and the reaction does not even finish: at the equivalence point 3 of 1000 iron ions still have their electron.

::: figure fig:rdx-jump {fig=a1-08-jump-by-distance interactive=jump-by-distance width=1}
The jump grows with the distance between the two pairs. In print you see four distances, and on a screen you move the upper pair. Computed for one electron on each side.
:::

So before you titrate anything, take the two potentials and subtract. If less than about 0.4 V is left, look for another titrant.

## A dye that loses electrons {#sec:rdx-dye}

Without a meter you need a colour. A redox indicator is a dye with a pair of its own: with its electron it has one colour, and without it another. It changes near its own potential, over about 0.06 V to each side if one electron is moved. So the dye must have its potential on the cliff.

::: figure fig:rdx-dye {fig=a1-08-dye-that-loses-electrons width=1}
Two dyes on the curve of iron and cerium. Ferroin, with 1.147 V, changes from red to pale blue on the cliff. Diphenylamine sulfonic acid, with 0.85 V, changes before it. The bands are real colours, about.
:::

Ferroin has 1.147 V [@harvey94], and in @fig:rdx-dye its whole change falls inside the cliff. The error is far smaller than a drop. The other dye has 0.85 V. At this potential, by @eq:rdx-nernst, 96 of 100 iron ions have reacted, and that is at 48.1 mL. Its change begins much earlier still. In this titration you would stop two millilitres early or more.

Is starch such a dye? No. It does not care about the potential. It answers to iodine itself, and only where iodine is. For this reason it works in each titration with iodine, and in no other.

::: check chk:rdx-read-volts
@fig:rdx-check-volts is a curve without names. The analyte and the titrant each move one electron.

1. Where is the equivalence point?
2. What are the formal potentials of the two pairs?
3. One of the pairs is iron in perchloric acid. Is it in the flask or in the burette?
4. Would a dye with 1.05 V do?
:::

::: figure fig:rdx-check-volts {fig=a1-08-check-read-volts width=1}
For the check. A computed curve, with potentials that are partly invented.
:::
