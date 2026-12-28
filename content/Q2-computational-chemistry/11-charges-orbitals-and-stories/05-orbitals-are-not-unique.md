---
title: Orbitals are not unique
---

So far we cut a cloud into atoms. A program also cuts it in another way, into orbitals. It prints pictures of them with lobes in two colours, and next to each picture an energy. Do these belong to the numbers of nature, or to the numbers with a rule?

## The same water, twice {#sec:chg-same-water}

@fig:chg-levels has the four outer orbitals of water as the program finds them. Each of them spreads over the whole molecule. There is no O-H bond in the row, and no pair of rabbit ears.

::: figure fig:chg-levels {fig=q2-11-levels-of-water width=1}
The four outer filled orbitals of water by Hartree-Fock/STO-3G, with their levels in eV. The two colours are the two signs of the function.
:::

::: figure fig:chg-pairs {fig=q2-11-same-pairs-other-picture width=1}
The same eight electrons after a turn of the orbitals: two bonds and two lone pairs. Hartree-Fock/STO-3G, turned by the rule of Boys.
:::

Now look at @fig:chg-pairs. It has what a chemist would draw: two bonds and two lone pairs. Both rows come from the same run. No new calculation was done. The orbitals of the first row were only mixed with each other, as you turn the axes of a map and leave the country where it is.

You know why this is allowed. A determinant does not care about a turn of its filled columns (Q1, @der:mis-turn). In P1 the same was done with the four orbitals of carbon (@fig:mag-same-total-density).

::: law law:chg-turn (A turn of the filled orbitals) {lean="none: rules of determinants, recalled from Q1"}
Mix the *filled* orbitals of a determinant with each other, so that they keep the length 1 and stay at right angles. Then the density, the energy, the dipole moment and every other number of the whole determinant stay as they were.
:::

::: example ex:chg-turn (One place in the molecule)
*At one place two filled orbitals have the values 0.30 and −0.10. Turn them by 30°. What happens to the density there?*

*Before.* Two electrons in each give $2\,(0.30^2 + 0.10^2) = 0.200$.

*The turn.* The new orbitals are
$$ \varphi_1' = \cos\theta\,\varphi_1 + \sin\theta\,\varphi_2, \qquad \varphi_2' = -\sin\theta\,\varphi_1 + \cos\theta\,\varphi_2 . $$ {#eq:chg-turn}
With 30° they have the values $0.866\cdot0.30 - 0.500\cdot0.10 = 0.210$ and $-0.500\cdot0.30 - 0.866\cdot0.10 = -0.237$.

*After.* $2\,(0.210^2 + 0.237^2) = 0.200$. The two shares have changed, and the sum has not.
:::

In @fig:chg-turn-moving you can do this for the whole plane of water.

::: figure fig:chg-turn-moving {fig=q2-11-turn-the-orbitals width=1 interactive=turn-the-orbitals-of-water}
Turn the two lone levels of water into each other. The two pictures on the left change. The third one, the density of both together, stays. Hartree-Fock/STO-3G.
:::

Set the angle to 0°, 45° and 90°. At 45° you have two equal ears. At 90° the first row is back, with the two levels exchanged. Only the third picture could be tested with X-rays, and it is the one that does not move.

## What the light says {#sec:chg-light-says}

If both rows are right, why did P5 say that one of them fits the lines of water better? There, light knocked electrons out, and two lines came at 12.62 and 14.8 eV (@fig:pes-water). Two equal ears should give one line, or not?

::: figure fig:chg-ears {fig=q2-11-rabbit-ears-or-two-kinds width=1}
The two outer levels of water. Left: as the program gives them. Middle: after a turn by 45° both have the mean energy, and a coupling ties them together. Right: the measured lines (P5). The left and the middle column hold the same information.
:::

@fig:chg-ears has the answer in numbers. The program has the two levels at −10.64 and −12.33 eV. After the turn each ear has the mean of the two, −11.49 eV, and a coupling of 0.85 eV stands between them. Take the mean, add the coupling and subtract it, and you are back at the two levels. So the ears give two lines as well. The measured lines lie 2 to 2.5 eV further down than the levels of this small set, but there are two of them.

Look at what has happened. When you turn, you do not lose the difference of the two levels. It moves into the *coupling* between the ears. A single ear has no energy of its own that a lamp could measure, because the missing electron is shared by the two. The set of orbitals in which no such coupling is left is the first row. Therefore it is the handy one when an electron leaves. But "handy for this question" is all that it is. The law of the turn speaks about the molecule with *all* its electrons, and the lamp compares it with an ion.

## The highest level and the first electron {#sec:chg-highest}

Hartree-Fock has a bridge from the levels to a measurement: the highest filled level, with the sign turned, is about the price of the first electron (Q1, @law:scf-koopmans). For water in the set STO-3G the level is at −10.64 eV, and the measured price is 12.62 eV [@linstrom2026]. The sign and the order of size are right, and 2 eV are missing. B3LYP prints levels as well. But the law was worked out for Hartree-Fock, so for B3LYP the bridge needs a test of its own.

::: remark rem:chg-levels-to-come (Numbers that are still to come)
Our runs for the levels of ten small molecules, by Hartree-Fock and by B3LYP in one good set, have not ended yet. The same is true for the first excited states of water, ethene and formaldehyde. When they have ended, this section will test the bridge for both methods, and it will put the gap beside the light. Until then you find no number of ours for them. We leave the places open and put nothing into them.
:::

So "the HOMO of this molecule lies at −7 eV" is a sentence that needs a method next to it. Another method prints another number, and nothing in the molecule has changed.

## The gap is not a colour {#sec:chg-gap}

Often you read that a molecule absorbs light of the energy of its gap, the distance from the highest filled level to the lowest empty one. The light is a measured thing. Ethene has its strongest band at 171 nm [@clark2023], and one photon of this light has 7.25 eV. The gap comes from two levels of a program, and it moves when you change the method.

Why can the gap not be the colour? Light does not take an electron away and give the molecule another one. It lifts one, and the hole that this electron leaves pulls on it. A gap of Hartree-Fock knows nothing about the hole. You have met this warning in Q1 (@sec:scf-levels-do-not-add-up). How to compute light correctly is a chapter of its own in Volume Q3.

::: check chk:chg-which-survives
@fig:chg-check-sentences has six sentences about water. Turn the filled orbitals in your mind. Which sentences survive?
:::

::: figure fig:chg-check-sentences {fig=q2-11-check-which-sentence-survives width=1}
Six sentences from talks about water.
:::

## How to write it {#sec:chg-write}

You need not give up the words. Charges and orbitals are short ways to say long things. But write them so that a colleague with another program can agree with you (@fig:chg-sentences).

::: figure fig:chg-sentences {fig=q2-11-sentences-that-stay-true width=1}
Poor sentences, and what to write in their place.
:::

The recipe is always the same. Say what was computed, by which rule, with which method and set. Compare only what was made by one rule. And if there is a measurable number behind the story, give this number too. "The oxygen atom of water is negative" is a story. "The dipole moment points from the oxygen atom to the side of the hydrogen atoms, and it is 1.86 D" is a fact.

## How far to trust it {#sec:chg-trust}

Sort the numbers of this chapter into two heaps.

*What a measurement can judge.* The dipole moment of water is 0.19 D too small in STO-3G and 0.23 D too large in 6-31G*. Both sets are too small for this number. The levels of water in Hartree-Fock/STO-3G lie 2 to 2.5 eV away from the measured lines. And the maps of the cloud and of the orbitals come from this smallest set. They show the idea, and no more.

*What nothing can judge.* The charge of the oxygen atom in water went from −0.23 to −0.79 with five rules and two sets.

For the charges there is no error to print, since there is no reference. A paper that calls one rule "more accurate" than another must mean something else: a better potential, less change with the set, or a better fit to some trend. Ask which.

What have others found with more molecules? Jorge Vega Martín and co-authors compared six rules for 37 molecules in 2026 [@vegamartin2026]. We read the paper in part. They call their test illustrative, and they used one functional of the simple kind. In their tables the charges from a fit give good dipole moments, but the carbon atoms get charges over a wide range. In propane the middle carbon atom comes out at +0.20 and the outer ones at −0.40 $e$. Between two sets of functions Löwdin's rule moved most, then the fit and Mulliken's rule. Our two runs for water agree in one point: Löwdin's rule moves a lot. In our runs Mulliken's rule moves even more. But our smaller set is smaller than any that you would use for work, and one molecule is not 37.
