---
title: Leaning and loose clouds
---

A result is wrong, and the set is to blame. Which functions are missing? There are two usual answers: the cloud cannot lean, or it cannot reach out far enough. The star is for the first, and the plus is for the second.

## A cloud that can lean {#sec:bas-leaning}

Put a hydrogen atom into an electric field. Its cloud moves a little to one side. Can a program show this if the atom has only functions of the kind s? All of them are round, and all have their centre at the nucleus. Any sum of them is round again. The cloud cannot lean.

Now add one function of the kind p, with a small weight. It is positive on one side and negative on the other. On one side it adds to the round function, and on the other side it takes away. The sum has moved.

::: definition def:bas-polarization (Polarization function) {concept=polarization-function lean="none: a word for a kind of function"}
A **polarization function** is a function of a higher kind than the atom needs for its own electrons: p on hydrogen, d on carbon, nitrogen and oxygen. With it the cloud of the atom can lean to one side.
:::

In a molecule every atom sits in a field, the field of its neighbours. A function of the kind p leans in the same way when a little d is mixed in. This is what the star adds.

::: figure fig:bas-without-star {fig=q2-03-cloud-without-a-star width=1}
The density of a water molecule in its own plane, by HF. Left: in 6-31G. Middle: in 6-31G\*\*. Right: the second minus the first. Red places have more of the cloud when the functions can lean, and blue places have less. Computed here.
:::

The first two maps look nearly the same. The difference shows what the stars do. The cloud goes from the outer sides of the hydrogen atoms and from the far side of the oxygen into the space between oxygen and hydrogen. There it lies between two nuclei, and both of them pull at it. The change is small: the darkest patches stand for 1.6 hundredths of an electron per cubic bohr or more. The energy falls all the same, by 39 thousandths of a hartree.

Do not think of the d functions as d orbitals of the oxygen atom that take part in the bond. They are tools for leaning. The program could reach the same thing with more functions of the kinds s and p beside the nucleus.

## An angle that goes wrong {#sec:bas-ammonia}

The leaning is a small effect on the energy, and it can be a large one on a shape. Ammonia, $\ce{NH3}$, is a flat pyramid. Its measured angle between two bonds is 106.7 degrees [@cccbdbammonia2022]. A flat molecule would have 120 degrees.

::: figure fig:bas-ammonia {fig=q2-03-ammonia-goes-flat width=1}
The angle between two bonds of ammonia at the bottom of the valley, by HF in six sets. The black line is the measured angle, and the dashed line is a flat molecule. Computed here.
:::

In 6-31G the angle is 116.1 degrees. That is 9.4 degrees too large, and the molecule is almost flat. The star brings it to 107.2 degrees. The two largest sets agree on 107.6 degrees. The last degree between them and the measured angle belongs to the method, and no set repairs it.

Why does it go wrong in this direction? The pyramid has its lone pair on one side of the nitrogen. For this the cloud must lean strongly. In a flat molecule both sides are equal, and no leaning is needed. In 6-31G the cloud cannot lean well. The pyramid becomes too dear, and the valley moves toward the flat shape.

STO-3G does not follow this story. It cannot lean either, and its angle is too small. With 8 functions many errors come together, and nobody can say in advance which one wins.

## A cloud that reaches far {#sec:bas-loose}

An atom holds its electrons because the nucleus pulls. An ion with one electron too many holds the last one weakly, and the cloud reaches far out. The functions of a usual set were chosen for neutral atoms. In an ion they are too short.

::: definition def:bas-diffuse (Diffuse function) {concept=diffuse-function lean="none: a word for a kind of function"}
A **diffuse function** is a bell curve with a small exponent. It reaches far from the nucleus, and it is needed for electrons that are held weakly.
:::

::: figure fig:bas-chloride {fig=q2-03-loose-electron-of-an-ion width=1}
The outer part of the cloud of the chloride ion, $\ce{Cl-}$, by HF with and without wide functions. The curve is the number of electrons in a thin shell at each distance. Computed here.
:::

Count the electrons farther out than 300 pm. In cc-pVDZ there are 0.002 of them, and in aug-cc-pVDZ 0.040. The largest set, aug-cc-pVQZ, also gives 0.040. So nine wide functions put the edge of the cloud into the right place.

The energy shows the same. We computed what is gained when a chlorine atom takes up one electron. All numbers are HF numbers, so they are a test of the sets and not of the method.

| Set | Functions | Gain, kJ/mol | Set with wide functions | Functions | Gain, kJ/mol |
| --- | --- | --- | --- | --- | --- |
| cc-pVDZ | 18 | 186.6 | aug-cc-pVDZ | 27 | 238.6 |
| cc-pVTZ | 34 | 208.0 | aug-cc-pVTZ | 50 | 229.8 |
| cc-pVQZ | 59 | 219.7 | aug-cc-pVQZ | 84 | 228.9 |

Table: The energy that a chlorine atom gives off with one more electron, by HF. Computed here.

Without wide functions the gain is far too small, and it creeps upward from set to set. With 59 functions it is still 9 kJ/mol away from the last value. With wide functions 50 are enough to come within 1 kJ/mol.

The same holds for every number that lives at the edge of the cloud. The dipole moment is one: a small charge far out counts as much as a large one near the middle. This is why 6-31G has 2.63 D and the sets with wide functions give 1.98 to 2.00 D. The answer of a molecule to a field is another one. And the third is the pull between two molecules, which touch with their outer parts.

::: figure fig:bas-field {fig=q2-03-field-pulls-a-cloud width=1}
How the cloud of water moves in a field along its axis, by HF in 6-31G and in aug-cc-pVTZ. The field pulls the electrons downward, away from the hydrogen atoms. Red places gain, and blue places lose. Computed here, for the same field.
:::

::: figure fig:bas-polarizability {fig=q2-03-polarizability-needs-width width=1}
The polarizability of water along its axis, by HF in nine sets. Orange: sets with wide functions. The black line is the measured mean over all directions, 1.50 Å³. Computed here.
:::

The set with wide functions lets the cloud move farther out, below the oxygen in @fig:bas-field. Measured in one number, the difference is large. Go through @fig:bas-polarizability from the top. The star gives 0.07 Å³ more, and the way from cc-pVDZ with 24 functions to cc-pVQZ with 115 gives 0.35. But 17 wide functions on cc-pVDZ give 0.44. So aug-cc-pVDZ with 41 functions is better here than cc-pVQZ with 115.

The best set stays 16 percent below the black line. Two things are mixed in this gap. The black line is a mean over all directions, and our numbers are for one. And HF is a method with an error of its own. No set repairs that.

## Too wide is trouble {#sec:bas-too-wide}

Should you always take all wide functions that you can get? In a large molecule this ends badly. A wide function reaches over its neighbours, and each neighbour has a wide function too. They all look the same.

::: figure fig:bas-too-wide {fig=q2-03-too-wide-is-trouble width=1}
A row of six atoms with one function each. Above, with tight functions: six different pieces. Below, with wide ones: each piece is nearly a copy of the next.
:::

::: example ex:bas-too-wide (How equal are two wide functions?)
*In aug-cc-pVTZ the widest function of a hydrogen atom has the exponent 0.02526. How large is the overlap of the two such functions in a water molecule?*

*The distance.* The two hydrogen atoms are $2 \times 95.78\ \mathrm{pm} \times \sin(52.24^\circ) = 151.4$ pm apart, or 2.862 bohr.

*The formula.* Two equal bells at the distance $R$ have the overlap $S = \mathrm e^{-gR^2/2}$.

*The numbers.* $S = \mathrm e^{-0.02526 \times 8.19/2} = 0.90$. For the function with the exponent 0.3258 on the same atoms it is $\mathrm e^{-0.3258 \times 8.19/2} = 0.26$.

*Read it.* An overlap of 0.90 means that the second function brings little that is new. With many neighbours a function can be written almost completely as a sum of the others. Then the weights are no longer fixed: huge numbers with opposite signs cancel each other, and the rounding errors grow. The rounds of @sec:lev-rounds do not come to rest.
:::

So take wide functions where the question needs them, and leave them out otherwise. Some programs look for such copies and throw them away. They print a line that says so.

::: check chk:bas-star-or-plus
1. For each task in @fig:bas-check-star say what is missing first: functions for leaning, wide functions, or neither.
2. You compute the dipole moment of water in 6-31G and in 6-31G\*. In which direction does the star move it? Look into the table of @sec:bas-ladder-energy.
3. Why does a hydrogen atom far from all others, by HF, gain nothing from functions of the kind p?
:::

::: figure fig:bas-check-star {fig=q2-03-check-star-or-plus width=1}
For question 1 of @chk:bas-star-or-plus. Five tasks.
:::
