---
title: Butane, computed and measured
---

Butane is the smallest chain in which the turn of a bond makes different shapes. It has one angle that matters, and this angle has a measured curve. So it is the right place to ask what a method does to a shape. Later you will have ten angles and no measured curve.

## One angle held, the rest free {#sec:cnf-held}

How does a program make such a curve? You choose an angle for the middle bond, and the program holds it. All other lengths and angles may move until their forces are zero (Chapter 4). You write down the energy, turn on by 15 degrees and do it again.

::: figure fig:cnf-turns {fig=q2-07-butane-turns interactive=butane-turns width=1}
Butane and its place on the curve. On the screen you can turn the bond with the slider. The line is the curve that was fitted to measurements in the gas [@cccbdbrotation2022]. The open circles are GFN2-xTB, a fast quantum method with fitted numbers. Computed here.
:::

Only the points at the bottom of the three valleys are shapes that the molecule rests in. The others are held by hand. If you let go at 90 degrees, the molecule slides to gauche.

::: figure fig:cnf-two-methods {fig=q2-07-butane-by-two-methods width=1}
The energy of butane against the angle of its middle bond. Black line: the curve fitted to measurements in the gas [@cccbdbrotation2022]. Orange squares: the force field MMFF94. Teal circles: GFN2-xTB. All points computed here. Each method has its own zero at 180°.
:::

The three curves have the same form: hills at 0° and 120°, and a valley near 60°. In this valley they agree to about 1 kJ/mol. On the hills they do not. At 0° the force field is too high by 5 kJ/mol, and GFN2-xTB by 4. At 120° the force field is too high by 1.4 kJ/mol, and GFN2-xTB is too *low* by 4.4. A program prints all these numbers with the same number of digits. It does not say which of them are the good ones.

::: example ex:cnf-one-curve (One curve, three methods, two questions)
*The gauche valley lies at 3.27 kJ/mol by MMFF94, at 2.51 by GFN2-xTB and at 2.76 by a measurement [@balabin2009]. The hill at 120° has 16.6, 10.7 and, in the fitted curve, 15.2 kJ/mol. Which method is better?*

*For the share of anti at 298 K.* Only the valley counts. With $1/(1 + 2\mathrm e^{-E/RT})$ you get 65, 58 and 60 percent. Both methods are near the measurement, and GFN2-xTB is a little nearer.

*For the speed of the turn.* Here the hill counts. The hill of GFN2-xTB is lower by 4.4 kJ/mol than the fitted one. This makes the turn faster by the factor $\mathrm e^{4.4/2.479} = 6$ (@law:pas-eyring). The hill of MMFF94 is higher by 1.4 kJ/mol and makes it slower by the factor 1.7.

*Read it.* The question decides which method is better. A method that is good for valleys need not be good for hills.
:::

## The pull between the two ends {#sec:cnf-far-pull}

In the gauche shape the two $\ce{CH3}$ groups lie near each other. They push each other where their clouds overlap. But they also pull each other a little, as two atoms of argon do. This far pull is the part that many functionals leave out. The "D4" at the end of a name is a formula that adds it.

::: remark rem:cnf-to-come (Numbers that are still to come)
Some of our own runs for this chapter have not ended. For butane they are HF, B3LYP with and without D4, and MP2. For the shapes of alanine they are B3LYP-D4 and MP2. A picture will then show here what the far pull does to the gauche shape. We leave its place open and put no number into it.
:::

The error of one gauche bond is about one kJ/mol, and this looks small. But it has the same sign at every bend of a long chain. It makes stretched chains too common and curled chains too rare. A study of 2009 compared many functionals with good reference energies for alkanes of four to eight carbon atoms. It found this for B3LYP and other popular functionals without the far pull. It also found that the corrections of that time pulled *too much* and changed the order of the shapes [@gruzman2009]. So the letters at the end of a name are no decoration. They can change which shape wins.

## Three terms make the curve {#sec:cnf-three-terms}

A force field has no electrons. How does it know the curve? Somebody fitted a formula. The usual one is a sum of cosines:
$$ E(\varphi) = \frac{V_1}{2}(1 + \cos\varphi) + \frac{V_2}{2}(1 - \cos 2\varphi) + \frac{V_3}{2}(1 + \cos 3\varphi). $$ {#eq:cnf-terms}

::: figure fig:cnf-three-terms {fig=q2-07-three-terms-of-a-turn width=1}
The measured curve of butane as a sum. The term with three hills has 13.7 kJ/mol, the one with one hill 2.9, and the one with two hills 0.5. Three more small terms of the fit are left out here.
:::

The third term makes the three hills of every bond between two $\ce{CH2}$ groups. The first one is low at 180° and high at 0°: it says that the two ends rather stay apart. What the terms stand for in the molecule is a question of its own, and O3 asks it (@sec:eth-pizza). For a search you need one thing only. The formula costs almost nothing, so a program can compute it for a thousand shapes while a functional does one.

::: check chk:cnf-curves
1. @fig:cnf-check-method has three curves for the same angle of butane, without names. One is the force field MMFF94 without its term for the turn, one is the curve that was fitted to measurements, and one is @eq:cnf-terms with only the third term. Which is which?
2. Which two points of a curve do you need for the shares at 298 K? Which third one tells you how fast the shapes change into each other?
3. A colleague holds the angle at 60° and calls the result "the gauche shape". What is wrong, and how large is the mistake in degrees?
:::

::: figure fig:cnf-check-method {fig=q2-07-check-which-method width=1}
For question 1 of @chk:cnf-curves. Three curves without names.
:::
