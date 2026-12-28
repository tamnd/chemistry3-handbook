---
title: Who is the judge?
---

You have a computed number and a number from a table, and there is a gap between them. In this section you learn to ask four questions before you blame the program.

## Four ways to disagree {#sec:err-four-ways}

Lea takes the temperature of the soup and finds 61 °C. The cook says that it is 74 °C. Four things can have happened. Lea's thermometer is bad. The cook's is bad. Lea put hers into the soup, and the cook put his into the oven. Or they measured two different pots.

All four happen in this trade, and @fig:err-judge has one case of each.

::: figure fig:err-judge {fig=q2-12-who-is-the-judge width=1}
Four reasons for a gap between a computed and a tabulated number: a poor method, a poor reference, two different quantities, and two different molecules. Only the first one is an error of the method.
:::

- *A poor method.* The program answers the question that you asked, and answers it badly. This is what everybody expects.
- *A poor reference.* The number in the table is wrong. The line of @fig:err-opening is such a case.
- *Another quantity.* The two numbers have the same unit and nearly the same name, but they do not mean the same thing.
- *Another molecule.* The program had one shape of the molecule in the gas, and the measurement had all shapes at once, or a liquid.

We need a word for the number that sits in the judge's chair. It is the *reference*. The *error* of a calculation is then

$$ d = \text{computed} - \text{reference} . $$ {#eq:err-d}

The order matters. With it, a positive $d$ always means "computed too high". You will meet papers that use the other order, so look at it first. The definition is also modest. In F3 the error was the distance from the true value, which nobody knows (@def:val-error). Here it is the distance from a number that somebody has chosen.

## The same thing on both sides {#sec:err-same-thing}

The third of the four ways is the most common one, and it hides well. Take the shake of carbon monoxide. This gas is toxic to breathe [@nhscarbonmonoxide2025], and here it is a pair of balls on a spring. A handbook has two numbers for it: 2143 cm⁻¹ and 2170 cm⁻¹. Which one do you put beside your calculation?

Both are measured. The first is the band in the spectrum, the step from the lowest level to the next one. The second is what the step would be if the spring were perfect. It comes from several bands together [@huberherzberg2026]:

$$ \tilde\nu_\text{band} = \tilde\nu_\mathrm{e} - 2\,\tilde\nu_\mathrm{e}x_\mathrm{e} = \qty{2169.81}{} - 2 \times \qty{13.288}{} = \qty{2143.23}{}\ \mathrm{cm^{-1}} . $$

Your program computes the curvature at the bottom of the valley and treats the bond as a perfect spring. So its number belongs beside 2170, and beside 2143 it looks worse, or better, than it is. The gap between the two judges is 27 cm⁻¹, and no method has caused it.

::: figure fig:err-band-or-wave {fig=q2-12-band-or-wave width=1}
One bond, two references, and four methods in the set cc-pVTZ. The full line is the band of the spectrum, the dashed line the wave of the perfect spring. The two columns are computed minus reference in cm⁻¹.
:::

See what the wrong judge does (@fig:err-band-or-wave). The four computed waves are from a public database [@cccbdbenergy2022]. Beside the band, PBE looks four times better than B3LYP, −16 against +69. Beside the right number the two are equally far off, one too low by 43 and one too high by 42. So the wrong judge has named a winner where there is none.

CCSD(T), the most expensive of the four, misses the band by 10 and the right number by 17. In the larger set cc-pVQZ it gives 2165. That is 5 below the perfect spring, and 22 above the band. The better calculation comes closer to the right judge and moves away from the wrong one.

You have seen other pairs of this kind. The energy $E$ with the nuclei at rest is not the heat of a reaction at 298 K. The length at the lowest point is not the mean length of a turning molecule. A Gibbs energy in the gas is not one in water. Each time the two have the same unit, and nothing in the output warns you.

::: law law:err-same-thing (Compare like with like) {lean="none: a rule for work and not a statement of mathematics"}
A gap between a computed and a reference number is an error of the method only if both numbers are about the same molecule in the same state, at the same temperature, and are the same quantity. If one of the four is different, correct it first, or say that you did not.
:::

## Two kinds of judge {#sec:err-two-judges}

A *measurement* knows nature. It has all the electrons, all the shakes and all the shapes in it, whether you wanted them or not. To compare, you must add these things to your calculation or take them off the measurement. And a measurement has its own uncertainty.

A *better calculation* has no such trouble. It can have the same frozen molecule, the same structure and the same quantity. The gap is then the error of the cheaper method and nothing else. This is how most of the large tests of today are made. One set, named W4-11, has the energies that take small molecules apart into atoms, from a long and expensive recipe [@karton2011]. We use it in @sec:err-three-ways. But this judge has never seen nature. If the recipe leaves something out, everybody who is tested against it inherits the hole.

So use the calculation to find out how good a method is, and the measurement to find out if the whole chain holds.

## The judge has an error bar {#sec:err-judges-bar}

From now on we need a list with real numbers in it. We take 74 molecules out of the table of the opening. They are of six kinds: alkanes, alkenes, benzene with a chain, alcohols, ketones and esters. For each one the file has the measured Gibbs energy for the step from the gas into water, and the same energy computed with balls, springs and charges, by the kind of model of Chapter 9 [@freesolvfile2017]. The program did not know the measured values. We changed the unit to kJ/mol.

For ethanol the file has −20.9 measured and −14.2 computed. Ethanol is a flammable liquid with a flammable vapour [@cameoethanol2026], and we need only its number here. The error is $d = -14.2 - (-20.9) = +6.7$ kJ/mol. For ethane it is $10.3 - 7.7 = +2.6$ kJ/mol. Are these two errors of the program?

::: figure fig:err-reference-bar {fig=q2-12-reference-with-its-own-bar width=1}
Four molecules with their measured and computed energies. The bar is the uncertainty in the file. For methanol the computed value lies far outside the bar. For acetone it lies inside, and nobody can say whether the program or the table is off.
:::

The file gives 0.6 kcal/mol, or 2.5 kJ/mol, as the uncertainty of the measurement for 67 of our 74 molecules. With the usual factor of two, only a gap of more than 5 kJ/mol can be seen for a single molecule. Ethanol passes this mark, and ethane does not. In @fig:err-reference-bar the molecules with small errors are those about which the figure says nothing.

::: example ex:err-default (An uncertainty that nobody measured)
*Beside 62 of the 74 molecules the file has the same note: no uncertainty was available, so a default value was put in. Is 2.5 kJ/mol too large or too small?*

*Ask the list.* The ten alkenes have the errors 4.4, 4.2, 4.1, 3.6, 4.4, 4.4, 4.6, 4.6, 4.1 and 3.9 kJ/mol. They scatter around their mean, 4.24, with $s = 0.32$ kJ/mol.

*Think.* An error of the program and an error of the measurement both go into $d$. If each measurement had its own error of about 2.5, then the ten values of $d$ would scatter by at least 2.5, whatever the program does. They scatter by 0.32.

*So* the measurements of these ten do not have separate errors of this size. The default is too large for the scatter. It may still be right for an error that all ten share, for example one from the same apparatus. The list cannot see that.

*Compare.* A ± in a table is a claim like any other. Here a pencil was enough to test it.
:::

Remember this trick. When many errors agree better than the bars allow, then the bars are not what they seem.

::: check chk:err-judge
1. In @fig:err-fair-check there are six comparisons. Which ones are fair? For the others, name what is different.
2. A colleague defines the error as "measured minus computed" and finds +3. What is $d$ in this chapter?
3. The band of nitrogen in the spectrum lies at 2329.9 cm⁻¹, and the corrected value for a perfect spring is 2358.6 cm⁻¹. A program gives 2450 cm⁻¹ for the perfect spring. What is its error?
4. Give one thing that a measured reference can do and a computed one cannot, and one the other way round.
:::

::: figure fig:err-fair-check {fig=q2-12-check-is-it-fair width=1}
Six comparisons. On the left a computed number, on the right the reference that somebody has put beside it.
:::
