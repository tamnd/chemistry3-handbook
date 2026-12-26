---
title: A number for a solvent
---

Is 60 % ethanol "polar"? Is it more polar than methanol? (Methanol is a poison. When it is drunk, it can blind and kill [@pubchemmethanol2026].) Such words do not help much. In 1948 Grunwald and Winstein had a simple idea [@wikipediagrunwaldwinstein2026]. Let one reaction be the judge. How fast it goes in a liquid is the number of the liquid.

## The scale $Y$ {#sec:ipr-scale}

The judge is *tert*-butyl chloride at 25 °C. The liquid that all others are compared with is 80 % ethanol.

::: definition def:ipr-ionizing-power (Ionising power) {lean="none: a definition, with nothing to prove"}
The **ionising power** of a solvent is
$$ Y = \lg\frac{k(\text{\textit{tert}-butyl chloride in this solvent})}{k(\text{\textit{tert}-butyl chloride in 80 \% ethanol})}, $$ {#eq:ipr-y}
both at 25 °C. The scale has no unit, and 80 % ethanol has $Y = 0$.
:::

One step on this scale is a factor of ten in the rate of the judge. A liquid with $Y = 2$ makes ions a hundred times as fast as 80 % ethanol, and one with $Y = -1$ ten times as slowly. You know this kind of number. In Chapter 7 a constant of a substituent comes from one chosen acid in the same way.

::: example ex:ipr-y (Eight numbers from eight clocks)
Compute $Y$ for pure ethanol and for water from the table of @sec:ipr-eight-clocks.

*Solution.* For ethanol it is $\lg(9.70\times 10^{-8}/9.24\times 10^{-6}) = \lg 0.0105 = -1.98$. For water it is $\lg(3.3\times 10^{-2}/9.24\times 10^{-6}) = \lg 3571 = 3.55$.

*All eight.* From 100 % ethanol to water: −1.98, −0.73, 0, 0.64, 1.14, 1.60, 2.14 and 3.55.

*Look back.* Lists from 1956 have −2.03, −0.75, 0, 0.60, 1.12, 1.66, 2.20 and 3.49 for the same liquids [@wikipediagrunwaldwinstein2026]. The two sets differ by up to 0.06. That is 15 % in a rate constant, and it tells you how far to trust the second digit after the point.
:::

::: figure fig:ipr-y-ladder {fig=o3-11-y-ladder width=1}
Some solvents on the ladder of $Y$. Each rung is a factor of ten in the rate of *tert*-butyl chloride. The numbers of 1956 [@wikipediagrunwaldwinstein2026].
:::

@fig:ipr-y-ladder has one surprise. Acetic acid stands *higher* than ethanol. In a list of permittivities it is far lower. Keep this in mind for @sec:ipr-more-than-field.

## A second substance on the line {#sec:ipr-line}

Now take another substance. Does it answer to the solvents as the judge does?

::: law law:ipr-winstein (The line of Grunwald and Winstein) {lean="none: a rule that was found in measurements"}
For many substances that open into ions, the logarithm of the rate constant is a line against $Y$:
$$ \lg\frac{k}{k_0} = mY. $$ {#eq:ipr-winstein}
$k_0$ is the constant in 80 % ethanol. The slope $m$ belongs to the substance and to the temperature. For *tert*-butyl chloride at 25 °C it is 1, because the scale was made with it.
:::

The slope asks how much charge the pass has, compared with the judge. A substance with $m = 1$ answers to a solvent as strongly as the judge. A substance with $m = 0.3$ hardly cares. In this chapter $m$ is a slope, and it has nothing to do with a mass.

::: example ex:ipr-m (Two bromides)
*tert*-Butyl bromide, also a liquid that catches fire easily [@pubchemtertbutylbromide2026], has the constants $0.45\times 10^{-5}$ in ethanol and $37.0\times 10^{-5}$ per second in 80 % ethanol, at 25 °C [@cooper1948]. Find $m$.

*Solution.* The factor is $37.0/0.45 = 82$, and its logarithm is 1.91. $Y$ goes from −1.98 to 0. So $m = 1.91/1.98 = 0.97$.

*The second one.* 2-Bromopropane has two methyl groups in place of three. Its vapour burns easily, and it may damage fertility [@pubchem2bromopropane2026]. At 55 °C it reacts with the solvent with 0.0173, 0.236 and 0.667 in $10^{-5}$ per second, in 100, 80 and 60 % ethanol [@cooper1948]. From 100 to 80 % the slope is $\lg(13.6)/1.98 = 0.57$. From 80 to 60 % it is $\lg(2.83)/1.14 = 0.40$.

*Look back.* The first bromide behaves like the judge. The second one does not, and its slope is not even constant.
:::

::: figure fig:ipr-winstein-line {fig=o3-11-winstein-line width=1 interactive=mix-your-solvent}
*tert*-Butyl chloride in eight liquids at 25 °C [@nbs1951] and *tert*-butyl bromide in two [@cooper1948], against $Y$. The points of the chloride lie on their line because $Y$ was made from them.
:::

Two warnings belong to @fig:ipr-winstein-line. The eight points of the chloride test nothing: they lie on the line by definition. And two points always lie on *some* line. So the bromide gives a slope and no test. A test begins with the third point, and that is what 2-bromopropane brings.

## A slope below one {#sec:ipr-below-one}

::: figure fig:ipr-slope-below-one {fig=o3-11-slope-below-one width=1}
2-Bromopropane with the solvent at 55 °C, beside *tert*-butyl bromide at the same temperature. Both are divided by their constant in 80 % ethanol [@cooper1948].
:::

Why is the line of 2-bromopropane in @fig:ipr-slope-below-one flatter, and why does it bend? Two readings offer themselves.

- *Less charge.* The cation of 2-bromopropane has one methyl group less to help it. Its pass may come at a shorter bond, with less charge on both ends.
- *Help from behind.* A molecule of the solvent already pushes from the back while the bond opens (@fig:ipr-solvent-helps). Then part of the charge has moved over to this molecule. Suppose that alcohol pushes better than water. Then each time you replace alcohol by water, you win holding power and lose some push.

::: figure fig:ipr-solvent-helps {fig=o3-11-solvent-helps-from-behind width=1}
Two passes. On the left the bond opens by itself. On the right a molecule of the solvent helps from the back, and the charge is shared.
:::

The second reading explains the bend as well, and the first does not. Is it right, then? It is *left*, and that is all. For a test you need two liquids with the same $Y$, of which one pushes well and the other badly.

::: figure fig:ipr-lines-that-split {fig=o3-11-lines-that-split width=1}
Model. A substance in two families of mixtures. One family pushes from behind and the other one does not. The same $Y$ gives two rates.
:::

In a test of this kind the points fall on two lines (@fig:ipr-lines-that-split). If they fall on one, there is no push. The general article on the equation says that it does not fit all kinds of mixtures [@wikipediagrunwaldwinstein2026]. That is no shame for the equation. *A line that splits has asked a new question.* A single number cannot tell how well a liquid holds ions and also how well it attacks.

::: check chk:a-number-for-a-solvent
1. A liquid has $Y = -0.30$. How fast does *tert*-butyl chloride react in it, compared with 80 % ethanol? What is its half-life at 25 °C?
2. A substance has $m = 0.50$. By which factor does its rate change from 100 % to 50 % ethanol?
3. @fig:ipr-check-m-says has the lines of three substances, P, Q and R. Order them by the charge of their pass. For which of them would you look for help from behind first?
4. Why do the points of *tert*-butyl chloride not test the law?
:::

::: figure fig:ipr-check-m-says {fig=o3-11-check-m-says width=1}
For check question 3. Three substances against $Y$. Model.
:::
