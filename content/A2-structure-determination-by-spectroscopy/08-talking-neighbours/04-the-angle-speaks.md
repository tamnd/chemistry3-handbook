---
title: The Angle Speaks
---

## Three bonds and one angle {#sec:cpl-angle}

An ethyl group has a step of 7.5 Hz. The two hydrogens across the double bond of linalool have 17.4 Hz. In both cases the message goes through three bonds, H-C-C-H. Why is the step more than twice as large?

Look along the middle bond, as you did with ethane (@sec:trn-ethane). The first C-H bond points to one direction, and the second one to another. Between them is the dihedral angle $\varphi$. In an ethyl group it changes all the time. At a double bond it is held at 180° or at 0°.

The news goes from the electron pair of the first C-H bond to that of the second one. This works best when the two bonds lie in *one plane*, on the same side or on opposite sides. When the second bond stands at a right angle to the first one, hardly anything gets across. So $J$ is large near 0°, falls to almost nothing near 90°, and rises again up to 180°.

In 1959 Martin Karplus computed the steps of such pairs, with a small number of electrons at a time [@karplus1959]. We read only the summary of his paper. The curve of step and angle carries his name [@wikipediakarplus2026]. Chemists use a curve with three numbers, which are fitted to measured steps:

::: definition def:cpl-karplus-curve (Karplus curve) {lean="none: a fitted curve"}
The **Karplus curve** gives the step $J$ between two hydrogens on neighbouring carbon atoms as a function of the dihedral angle $\varphi$ between their bonds:
$$ J(\varphi) = A\cos^2\varphi + B\cos\varphi + C . $$ {#eq:cpl-karplus}
The numbers $A$, $B$ and $C$ depend on the other atoms at the two carbon atoms.
:::

In this book we use $A = 7.76$, $B = -1.10$ and $C = 1.40$ Hz. A group in Jena took these values for the rings of sugars [@koth2006]. Do not treat them as constants of nature. Another set that you find often is 12, −1 and 2 Hz, fitted to ethane and its relatives [@wikipediakarplus2026]. @fig:cpl-karplus has both.

::: figure fig:cpl-karplus {fig=a2-08-karplus-curve width=1}
Two Karplus curves with the numbers of two sources. The form is the same, and the height is not. The marks on the lower curve are the angles in a chair. Computed from @eq:cpl-karplus.
:::

::: example ex:cpl-karplus (Four angles and a mean)
*With 7.76, −1.10 and 1.40.*

- At 0° the cosine is 1, and $J = 7.76 - 1.10 + 1.40 = 8.1$ Hz.
- At 60° it is 0.5, and $J = 1.94 - 0.55 + 1.40 = 2.8$ Hz.
- At 90° it is 0, and $J = 1.4$ Hz.
- At 180° it is −1, and $J = 7.76 + 1.10 + 1.40 = 10.3$ Hz.

*A group that turns.* In the ethyl group the $\ce{CH3}$ turns from one staggered form to the next, billions of times in a second. The spectrum sees only the mean. One hydrogen of the $\ce{CH2}$ has the angles 60°, 180° and 60° to the three of the $\ce{CH3}$. So the mean is $(2.8 + 10.3 + 2.8)/3 = 5.3$ Hz.

*Against the measurement.* The ethyl group of @ex:cpl-ethyl has 7.5 Hz. That is much more than 5.3. Take the other set of numbers: 4.5, 15 and 4.5 Hz, with the mean 8.0 Hz. The measured value lies between the two. So the *form* of the curve helps you, and its *numbers* are only as good as the likeness of your molecule to those of the fit.
:::

Turn the bond yourself in @fig:cpl-angle-turner, and look at which angles the number changes fast.

::: figure fig:cpl-angle-turner {fig=a2-08-angle-turner width=1 interactive=angle-turner}
Two C-H bonds, seen along the C-C bond, and the step that belongs to the angle. The page shows four angles. On the screen you turn the front carbon. Computed with 7.76, −1.10 and 1.40 Hz.
:::

## A step is a clue about an angle {#sec:cpl-backwards}

Now read the curve backwards. Somebody measures 10 Hz. On the lower curve only angles above 170° give so much. On the upper curve angles near 31° and 141° do it, too. So which of them is it? Two C-H bonds in a chain mostly stand staggered, at 60° or at 180°. For 60° the curves give 2.8 and 4.5 Hz, and that is far too small. So 10 Hz excludes the 60° form on both curves, and the form with opposite bonds is still on the list. A step of 2 Hz strikes out everything near 0° and near 180°, also on both curves.

And what if somebody measures 5.3 Hz? The lower curve has two angles for it, near 38° and near 130°. And there is a third answer: a bond that turns freely has this step as its mean. The curve does not decide among the three. A step in the middle of the range tells you little. The large ones and the small ones tell you more.

## In a chair {#sec:cpl-chair}

Rings like that of cyclohexane sit in a chair (O1, Chapter 5). Each carbon atom has one bond that stands upright, the axial one, and one that points outward, the equatorial one. Look along a C-C bond of the ring (@fig:cpl-chair).

- Two *axial* neighbours stand on opposite sides, at about 180°. Large step.
- One *axial* and one *equatorial* neighbour are at about 60°. Small step.
- Two *equatorial* neighbours are at about 60°, too. Small step.

::: figure fig:cpl-chair {fig=a2-08-chair-couplings width=1}
Neighbours on a chair. Left, two axial hydrogens on opposite sides, about 180°. Right, one equatorial and one axial, about 60°. The numbers are those of glucose.
:::

Glucose in water is a fine test. Its ring exists in two forms that differ at one carbon atom only, the first one. In the beta form the hydrogen there is axial, and so is that of the next carbon. In the alpha form the first hydrogen is equatorial. The record 15 of the BMRB has both in one tube. In the measured curve one doublet stands at 4.64 ppm with a step of 7.9 Hz, and the other one at 5.22 ppm with 3.75 Hz [@bmrb2026]. The large step belongs to the axial pair, and the small one to the other pair. A pair of dividers tells you which form of the sugar you have.

But look at the numbers, too. Our curve says 10.3 and 2.8 Hz, and nature says 7.9 and 3.75. The oxygen atoms at the first carbon change the step. "Large or small" is safe. "This angle is 148 degrees" would not be.

## Sixteen hertz {#sec:cpl-sixteen}

At a double bond the angle has only two values. Two hydrogens on the same side are *cis*, with 0°. On opposite sides they are *trans*, with 180°. The numbers of the curve do not hold here, because the bond is shorter, the angles are wider, and there is a second pair of electrons. All steps are larger. But the order is the same as before: *trans is larger than cis*. The summary of Karplus's paper says so for hydrogen and for fluorine [@karplus1959].

::: example ex:cpl-sixteen (Which side?)
4-Coumaric acid is found in many plants. Two hydrogens sit on its double bond, and each gives a doublet. *The list, at 500 MHz:* 7.513 and 7.481 ppm, and 6.306 and 6.274 ppm [@bmrb2026].

*The step.* $(6.306 - 6.274) \times 500 = 16.0$ Hz, and $(7.513 - 7.481) \times 500 = 16.0$ Hz. The two are partners.

*Compare.*

| Double bond | cis | trans |
| --- | ---: | ---: |
| linalool, $\ce{-CH=CH2}$ [@bmrb2026] | 10.8 | 17.4 |
| 4-coumaric acid, quoted by [@acostaortiz2024] | 12.8 | 15.9 |
| an amide of this acid [@acostaortiz2024] | 12.9 | 15.4 |

*What we say.* 16.0 Hz fits the trans form and excludes the cis form. This is a clue that no shift could give you with the same safety.
:::

::: figure fig:cpl-trans-sixteen {fig=a2-08-trans-is-sixteen width=1}
Above, the double bond of 4-coumaric acid, measured. Below, its cis twin, computed from two shifts and a step of 12.8 Hz that [@acostaortiz2024] quote from an older paper. The twin has the narrower doublets. Measured: record 591 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley, 500 MHz, in DMSO [@bmrb2026]; we cut out two ranges.
:::

The method needs *two* hydrogens at the double bond, one on each carbon. If one of the carbon atoms has none, there is no pair and no step. Then this clue is silent, and you need another one.

::: check chk:cpl-cis-trans
@fig:cpl-check-cis-trans has the signals of two double bonds, P and Q.

1. Measure the step of each pair. Which one is trans?
2. A third substance has no hydrogen on one of its two carbon atoms of the double bond. What does this test say about it?
3. Two hydrogens on neighbouring carbon atoms of a ring show a step of 10 Hz. Which of the three positions in a chair can they have?
:::

::: figure fig:cpl-check-cis-trans {fig=a2-08-check-cis-trans width=1}
For the check. Two pairs of doublets with their places in hertz. Invented for this page.
:::
