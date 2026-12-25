---
title: The old equation explained
---

In P3 you met the equation of van der Waals with its $a$ and $b$ (@eq:gas-van-der-waals). He put them in to repair the gas law, and he found their values from measurements. Now you can say what they are.

## The hole is *b*, the hill is *a* {#sec:vir-old-equation}

At low pressure his equation has the second virial coefficient $b - a/(RT)$ (@eq:fug-b-waals). Ours is @eq:vir-square-well. When are the two the same?

::: derivation der:vir-van-der-waals (The hot gas) {lean="none: the first term of a series for a small number"}
1. In a hot gas $\varepsilon/(kT)$ is small. For a small $x$ the number $\mathrm{e}^x - 1$ is nearly $x$. So @eq:vir-square-well becomes
$$ B(T) = b - b\,(\lambda^3 - 1)\,\frac{\varepsilon}{kT}. $$
2. Go over to the mole: $\varepsilon/(kT)$ is the same as $N_\mathrm{A}\varepsilon/(RT)$.
3. Compare with $b - a/(RT)$. The two are equal if
$$ a = b\,(\lambda^3 - 1)\,N_\mathrm{A}\varepsilon. $$ {#eq:vir-a-from-well}

For a valley of any other shape the hill is $-u(r)/(kT)$ at each distance, and the sum over the shells takes the place of $(\lambda^3-1)\varepsilon$. The hole and its $b$ stay the same.
:::

::: law law:vir-van-der-waals (What $a$ and $b$ are) {lean="none: the derivation before it, for a hot and thin gas"}
In a hot, thin gas
$$ B(T) = b - \frac{a}{RT}. $$ {#eq:vir-van-der-waals}
Here $b$ is the hole: four times the volume of the molecules. And $a$ is the hill: the depth of the valley, added up over the room of the valley.
:::

::: figure fig:vir-a-and-b {fig=p6-10-a-and-b-from-the-well width=1}
Where the two numbers of van der Waals come from. The room inside gives $b$, and the room of the valley times its depth gives $a$.
:::

With the numbers for argon $a = 1.10$ L² bar/mol² and $b = 0.0365$ L/mol. Tables often give 1.36 and 0.0322. Those come from the critical point, where argon is hot in no sense and thin in no sense. Neither pair is wrong. *They answer two different questions with one equation.*

How hot is hot? @fig:vir-waals-line shows $B(T)$ against $1/T$. Van der Waals has a straight line. The well has a curve that bends down, and the two touch only at the left end. At 700 K the line gives 17.5 and the well 16.2. At 300 K the line gives −7.8 and the well −15.4. There $\varepsilon/(kT)$ is 0.31, and this is not small.

::: figure fig:vir-waals-line {fig=p6-10-van-der-waals-line width=1}
$B(T)$ of argon against $1/T$. The straight line has the $a$ and $b$ that follow from the well. The points are from [@nistgas2026].
:::

## Nine gases on one curve {#sec:vir-one-curve}

Suppose that all simple gases had valleys of the same shape, only larger or smaller, deeper or flatter. Then the size would only stretch $B(T)$ upwards, and the depth would only stretch the temperature. With the right two units, all gases would lie on one curve.

The critical point gives such units. The volume $RT_\mathrm{c}/p_\mathrm{c}$ goes with the size of the molecules, and $T_\mathrm{c}$ goes with the depth. @fig:vir-one-curve shows ten gases in these units.

::: figure fig:vir-one-curve {fig=p6-10-nine-gases-one-curve width=1}
The second virial coefficient of ten gases, each divided by $RT_\mathrm{c}/p_\mathrm{c}$, against $T/T_\mathrm{c}$. The values come from volumes in [@nistgas2026]. The dashed line is van der Waals.
:::

Nine of them fall together: neon, argon, krypton, xenon, nitrogen, oxygen, carbon monoxide, methane and ethene. At $T = T_\mathrm{c}$ all nine lie between −0.330 and −0.337. The equation of van der Waals has −0.297 for every gas. And the sign changes near $2.7\,T_\mathrm{c}$, not at his 3.4.

One gas goes its own way, and it is helium. It changes its sign at 4.5 times its critical temperature. Its atoms are so light that the wavelength $\Lambda$ is as long as the atom is wide: at 5 K it is 0.39 nm. We counted places as if the atoms were points of known position. For cold helium this is not allowed.

## When pairs are not enough {#sec:vir-not-enough}

How far does all this reach? @fig:vir-not-enough has argon at 300 K up to 1000 bar. The line with one term follows the points only at the left end. At 100 bar it is 2 % too low, and at 200 bar 9 %.

::: figure fig:vir-not-enough {fig=p6-10-when-pairs-are-not-enough width=1}
Argon at 300 K. The points are measured values, smoothed [@nistgas2026]. The first line has the pairs. The second one has groups of three as well, with 1090 cm⁶/mol², which we read from the points themselves.
:::

At 100 bar an argon atom has 0.4 nm³ for itself. The valley of a neighbour, from 0.31 to 0.52 nm, has the volume 0.47 nm³. The bonus of 1.36 brings in still more. So on average 1.6 other atoms sit in it. Then the pairs are not independent. Three atoms are together all the time, and the sum over triples must come in (@der:vir-pairs). At 1 bar the same count gives 0.016, one atom in sixty.

Each next term needs a larger group, and each sum is much harder than the one before. In a liquid every atom has about twelve neighbours, and no number of terms will help. *A liquid needs another question.* Chapter 11 asks it: not how the count of places changes, but where the neighbours are.
