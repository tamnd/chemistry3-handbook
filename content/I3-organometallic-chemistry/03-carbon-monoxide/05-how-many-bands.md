---
title: How Many Bands
---

Until now each complex had one number. But look into a spectrum of a carbonyl, and you may see one band, or two, or five. Six carbon monoxide round chromium give a single one. Three round molybdenum give two. So the number of bands is not the number of molecules. What is it then?

## Six that breathe together {#sec:cbo-six}

::: figure fig:cbo-breathe {fig=i3-03-six-that-breathe width=1}
Six carbon monoxide on one metal have six ways to swing. Each arrow shows a carbon monoxide that gets longer (outward) or shorter (inward) at the same moment. Below each group, what the arrows add up to.
:::

Six equal springs are fixed to one metal, and each feels the others a little. So none of them swings by itself. They swing in patterns, all six at one pace, some in step and some against each other. Six springs have six patterns. That is no accident: the patterns are only new combinations of the six old motions, and the number stays.

Now the light. Infrared light can only take hold of a motion in which the dipole of the whole molecule changes (@prop:see-one-way-only). Each carbon monoxide that gets longer makes its own dipole larger, along its own line. So draw an arrow for each and add. In the first pattern all six get longer at once. Two arrows up and down cancel, left and right cancel, front and back cancel. The sum is nothing, and infrared light does not see this motion. The same happens in two more patterns. Three patterns are left, one along each axis, in which one end gets longer while the other gets shorter. Here the arrows add. The three have the same pace, since the octahedron looks the same along each axis. So there is *one* band.

The motion that the infrared does not see can be seen by another light. In the Raman spectrum $\ce{Cr(CO)6}$ has its breathing motion at 2110 [@bohnenberger2020], more than a hundred above the band at 2000. That such a motion shows there and only there is a rule for molecules with a centre (@prop:see-raman).

## The count for each shape {#sec:cbo-count}

::: figure fig:cbo-cis-trans {fig=i3-03-cis-and-trans-in-motion width=1 interactive=cis-and-trans-in-motion}
Four carbon monoxide and two other neighbours L, in the two shapes. In the moving form you go through the motions of each shape one by one, with the sum of the arrows beside them.
:::

Replace two of the six by other neighbours, and the arrows can no longer cancel so well. With the two L across from each other, *trans*, the four carbon monoxide lie in one plane with a centre, and the sum is not zero for two of the four patterns only. They have the same pace: one band. With the two L side by side, *cis*, each of the four patterns has a sum. Four bands. The same atoms, the same formula, and one shape shows one band while the other can show four.

::: figure fig:cbo-count {fig=i3-03-count-of-bands width=1}
How many bands of carbon monoxide each shape can show. The rows come from the table of the symmetry (@sec:see-carbonyls). A small program with springs and arrows gives the same numbers.
:::

F7 gets these numbers from the symmetry in a few lines (@fig:see-carbonyls). You can also get them with paper arrows and patience, and in the lab of this chapter you will (@lab:cbo-two-bands-or-three).

## Strength is a second witness {#sec:cbo-strength}

The number of bands is one witness. There is another one, and people forget it: how *strong* each band is.

::: figure fig:cbo-two-arrows {fig=i3-03-two-arrows-add width=1}
Two carbon monoxide at an angle. In step, their two arrows add to a long one. Against each other, they add to another one, at a right angle to the first.
:::

::: proposition prop:cbo-even-and-odd (Two carbon monoxide and their angle) {lean="none: it holds in the model of two equal arrows, and a real dipole need not lie along the bond"}
Two equal carbon monoxide on one metal have the angle $\theta$ between them. The strength of the band in which they swing in step, divided by the strength of the band in which they swing against each other, is

$$\frac{I_\text{in step}}{I_\text{against}} = \cot^2\frac{\theta}{2}$$ {#eq:cbo-cot}
:::

::: derivation der:cbo-even-and-odd (Adding two arrows) {lean="none: the sum of two arrows, checked with numbers in the data folder f7-band-counts"}
Let $\mathbf{a}$ and $\mathbf{b}$ be arrows of length 1 along the two bonds. In both patterns the two swing equally far. For the same energy in the pattern each has the share $1/\sqrt2$. So the dipole changes by $(\mathbf{a}+\mathbf{b})/\sqrt2$ in step and by $(\mathbf{a}-\mathbf{b})/\sqrt2$ against each other.

The strength of a band is the square of this length. With $\mathbf{a}\cdot\mathbf{b} = \cos\theta$:

$$I_\text{in step} = \tfrac12\,(1 + 1 + 2\cos\theta) = 1 + \cos\theta, \qquad I_\text{against} = 1 - \cos\theta$$

The two have the sum 2, whatever the angle: light is shared out between the bands and none is lost. With $1+\cos\theta = 2\cos^2(\theta/2)$ and $1-\cos\theta = 2\sin^2(\theta/2)$ the share is $\cot^2(\theta/2)$.

*Test it at the ends.* At $\theta = 180°$ the two arrows in step cancel, and the share is zero. At 90° both bands are equal. At a small angle nearly all the strength is in the band in step. Each of the three is what the arrows show.
:::

::: figure fig:cbo-angle {fig=i3-03-strength-tells-the-angle width=1}
The share of the two strengths against the angle. Between 80° and 110° the curve is steep enough to read an angle from it.
:::

::: example ex:cbo-angle-from-two-bands (An angle from two heights)
A complex with two carbon monoxide has two bands. The one at the higher number has 0.70 of the strength of the other. What is the angle?

*Work it out.* As a rule the motion in step has the higher number. So $\cot^2(\theta/2) = 0.70$, $\cot(\theta/2) = 0.837$, $\theta/2 = 50.1°$ and $\theta = 100°$.

*How sure is that?* If the strengths can be read to a tenth, the share lies between 0.63 and 0.77, and the angle between 97° and 103°.

*Look back.* A spectrum has given us an angle, and nobody has grown a crystal. But the model says that each dipole lies along its bond and that both carbon monoxide are alike. If one of them sits across from another neighbour than the other one, the sum is wrong.
:::

For three carbon monoxide in the shape *fac* the same thought works without a new formula. Three arrows at right angles to each other have the total strength 3. In step they add to the diagonal of a cube. Its length is $\sqrt3$, and with the share $1/\sqrt3$ for each the strength is 1. The other two patterns have the rest, 2, and they have the same pace. So *fac* shows two bands, and the lower one is twice as strong.

## Seven that are fac {#sec:cbo-seven}

::: figure fig:cbo-seven {fig=i3-03-fac-in-the-real-world width=1}
Seven complexes of molybdenum, each with three carbon monoxide on one face and three equal neighbours on the other. The positions are from a table [@eliasmetalcarbonyls]. The heights 1 to 2 are those of the model, and the widths are drawn.
:::

Two bands each, as the count says. Now read the picture from top to bottom. The neighbours change, the carbon monoxide does not, and both bands walk down together. With $\ce{PF3}$ they stand at 2090 and 2055, with pyridine at 1888 and 1746. So the band of carbon monoxide tells about the *other* neighbours. $\ce{PF3}$ takes electrons itself, and little is left. Pyridine takes hardly any. The metal has more to give, and carbon monoxide gets it.

::: example ex:cbo-mean-of-three (One number for two bands)
$\ce{Mo(CO)3(PPh3)3}$ has bands at 1934 and 1835 cm⁻¹. How stiff is the spring of one carbon monoxide?

*Which number?* Neither of the two. Both are pushed apart because the three pull at each other. The upper band is one pattern and the lower band is two, so take the lower one twice: $(1934 + 2 \times 1835)/3 = 1868$ cm⁻¹.

*Work it out.* The stiffness goes with the square, so the mean of the squares is a little better: $k = 1410$ N/m, or 0.76 of the free molecule. With pyridine it is 1301 N/m, 0.70.

*Look back.* With $\ce{PF3}$ the two bands are 35 apart and with pyridine 142. The softer the springs, the more the three feel each other: more electrons are shared through the metal. We say this as a picture and not as a result.
:::

This is the beginning of a ruler. If one neighbour is changed and everything else stays, the band says how much this neighbour gives. In Chapter 6 it becomes the way to put phosphines in order.

## Three bands, and still fac {#sec:cbo-three-bands}

A new complex: molybdenum with three carbon monoxide and three molecules of dimethyl sulfoxide. Its spectrum as a solid has three bands: 1890, 1750 and 1724, and all three are strong [@elvers2021]. Look at the table. *Fac* has two. *Mer* has three. So it is *mer*?

::: figure fig:cbo-still-fac {fig=i3-03-three-bands-and-still-fac width=1}
The three bands of $\ce{Mo(CO)3(OS(CH3)2)3}$ as a solid, with the two gaps between them. Positions and "strong" from the paper [@elvers2021]; heights and widths are drawn.
:::

The people who made it grew a crystal, and the crystal says *fac*. In it the molecule does not sit in regular surroundings. Its three carbon monoxide are no longer equal, and the two patterns that had one pace now have two. The lower band has split.

Could one have seen it without the crystal? Look at the two gaps. The two lower bands are 26 apart, and the upper one is 140 above them. That looks like *fac* with one band broken in two. And look at the strengths. In *mer* two carbon monoxide stand across from each other. When all three swing in step, their arrows cancel, and what is left is weak. So in *mer* the highest band is weak. Here it is strong. Two witnesses say *fac* and one says *mer*, and the one can be explained.

What may you say, then, from bands? F7 has the sentence, and it holds here word for word:

> A band that *is* there refutes every shape in which it is forbidden, if no leak explains it. A band that is *missing* refutes nothing by itself, because "allowed" does not promise any strength.

The solid with its uneven surroundings is such a leak. The weak high band of *mer* is such a band without a promise: it is allowed, and if you do not see it, it may be there all the same.

::: figure fig:cbo-check-fac {fig=i3-03-check-fac-or-mer width=1}
For @chk:cbo-fac-or-mer. Two spectra of complexes with three carbon monoxide. P is drawn from measured positions. Q was computed with springs for a *mer* complex or a *fac* complex, and which of the two is the question.
:::

::: check chk:cbo-fac-or-mer
1. Both spectra in @fig:cbo-check-fac show two bands at the first look. How many can each shape have at most?
2. Which one is *fac* and which one is *mer*? Use the strengths.
3. Where is the third band of the *mer* complex?
4. Which measurement would you do next to be sure? Name one that uses light and one that does not.
:::
