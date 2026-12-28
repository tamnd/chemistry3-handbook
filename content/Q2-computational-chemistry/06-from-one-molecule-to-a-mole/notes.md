---
title: Notes
---

## Our numbers

Our own runs for this chapter have not ended, and @rem:ens-to-come says what will come from them. No number here is from them, and none is an estimate of one.

The entropies, the heats and the constant in this version are sums. Their inputs are measured constants of turning, measured bands and one measured heat. We did the sums twice, with a program in Python and with the Go package of the examples. For the sums each band stands in the place of the wave of a spring. This makes the zero-point energy a little too low: for water it gives 53.9 kJ/mol, and the true value lies between this and 56.4.

The entropy of the twist of ethane, 6.92 J/(mol K), comes from the levels of a turning group in a curve with three equal hills of 1024 cm⁻¹ [@cccbdbrotation2022]. For the constant of the turning group we took 10.7 cm⁻¹ from the places of the hydrogen atoms. The page for ethane says that its constants of turning come from a structure [@cccbdb2022]. Four times its constant for the long axis is 10.08 cm⁻¹, and this gives 7.14 J/(mol K). The same page prints the places of the atoms from another structure. We did the sum over them again, with 1.0078 u for hydrogen and 12 u for carbon: 2.684, 0.664 and 0.664 cm⁻¹, and four times the first is 10.73. The page was read again on 2026-12-28. Two readers of the chapter found this.

The masses are those of the most common atoms for one kind of molecule, 28.0061 u for $\ce{N2}$, or the mean masses of the elements where the text says "gas". The difference is far below the digits that we print.

The noise of 300 cm⁻² in @sec:ens-soft, the constants of the calculation in @exr:ens-three-temperatures, the waves in the first question of @chk:the-soft-ones, the reaction in @fig:ens-two-become-one and the paragraph in @exr:ens-methods-paragraph are invented, and the text says so. The mistake in @exr:ens-odd-wave is ours, too.

The free turn in the mixing rule needs a moment of inertia. We take the one that belongs to the wave and hold it under $10^{-44}$ kg m², as GoodVibes does [@goodvibes2026]. The program `xtb` takes a value from the molecule, so its free turn differs from ours by less than 0.02 kJ/mol in the example of its page [@xtbhessian2026].

## What we did not open

We read only the summaries of the papers of Grimme and of Ribeiro and others [@grimme2012; @ribeiro2011]. The formula of the mixing rule with its fourth power we took from the program text of GoodVibes [@goodvibes2026]. We did not open the papers from which the tables take the measured entropies, unless the text says so. We did not find a study of how learners understand computed Gibbs energies. If you know one, please tell us.

## A word about words

::: note {for=teachers}
*Wave* in this chapter is short for the wavenumber of a vibration in cm⁻¹. Programs call it "frequency", and it is none, because its unit is not one over a second. Say it once and then let it go.

*Turning* is rotation and *flight* is translation. An output has the words "rotational" and "translational", or only ROT and TR.

*Error* is always computed minus reference here. Ask your students for the sign each time. It is easy to lose.

*Free energy* is $G$ in most papers about solutions, and it can be $A$ in papers about simulations. We write the letter.

In a class the two labs fit into a double lesson, if half the class does the calculator sheet and the other half the six gases. The best question for the end is: "Which number would you not have believed?"
:::

## Where it goes {#sec:ens-notes-forward}

Chapter 7 takes the promise about one shape apart. Butane has several valleys, and each of them has its own staircase. Chapter 8 puts molecules into water and needs the four arrows of @fig:ens-gas-to-water-arrow. Chapter 10 comes back to the waves and multiplies them with a factor. And Q6 stands on a pass with one imaginary wave and asks how fast a mole goes over it.

## Talk about it

1. A program lifts all waves under 100 cm⁻¹ to 100 without telling you. Is this a service or a fault?
2. Two groups compute the same $\Delta G$ with two honest rules and differ by 5 kJ/mol. What should a journal ask of them?
3. The table with "measured" entropies was computed from measured spectra. Is it fair to call it measured?

*Something to show:* print the output of one small molecule on a large sheet. Let visitors put a coloured dot on the line that they think is "the result". Count the dots.
