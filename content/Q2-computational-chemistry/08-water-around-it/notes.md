---
title: Notes
---

## Sources and numbers

The measured Gibbs energies of hydration are from FreeSolv, a collection with an open licence [@freesolvfile2017; @mobley2014]. The computed ones in @sec:sur-table are from the same file. It names the force field GAFF for them, and the box is full of moving water. The folder `hydration-12` of Q2 holds the 24 numbers that we took, in kJ/mol. Our own runs with PySCF [@sun2026] for smooth bodies, clusters, the reaction and alanine have not ended, and @rem:sur-to-come says what will come from them. The radii of SMD and the number of points on a ball are read from the source text of this program.

The file does not name the standard state of its energies. We found it with the row of benzene and a constant from another collection [@sander2023], as the text shows.

The published values for ions come from one paper that prints two collections side by side [@joung2008]. We did not have the two collections themselves. Radii of ions are those of Shannon, from a file that goes with an open program [@shannon1976; @shannonpymatgen2023].

What we say about the model SMD, its 2821 values and its errors is from the short text at the front of the paper [@marenich2009]. We have not read the rest. The hill of the reaction in water, the box of 740 molecules and its price are from an open paper of 2019 [@tiradorives2019], and the hill in the gas is from a paper of 2001 [@parthiban2001].

The methods paragraph of @exr:sur-methods-paragraph and the solvent model of @exr:sur-never-met are invented.

## History

::: note {for=history}
In 1920 nobody had a good picture of a water molecule. Max Born needed the energy of ions in water, and he took what he had: the law of Coulomb and one number for the whole liquid. We have not seen his paper, and it is a gap in this chapter. His ball is still inside the programs of today. They cut a better hole, and they compute the charges in place of guessing them. But they take the same half and the same $1 - 1/\varepsilon_\mathrm{r}$, or something close to it.
:::

## For teachers

::: note {for=teachers}
Take the prediction as a vote and write the three numbers on the board. We expect that most choose A. Do not correct it. Let the class compute the gain for 2, 10 and 78 in @ex:sur-chloride, and the vote answers itself.

The lab @lab:sur-ball-with-a-calculator is made for pairs: one makes the rule, and the other holds the published values and gives them out only when the forecast is on paper. That small ceremony is the point. No class has tried it yet, so tell us how it went.

A common trouble is the sign. "Water lifts the pass" sounds right and leads nowhere. Draw both curves from the same zero, the free partners in the gas, and ask which end fell more.
:::

## One open question

How far down does a smooth body hold? One water molecule is not smooth, and a glass is. Somewhere between, a number for the whole liquid begins to make sense. We know no simple rule for the place where this happens that a program could use for all molecules. The programs of today put the border at the wall itself and repair the rest with fitted numbers.

## Where to read on

- Chapter 9 gives water molecules fixed charges and springs, so that a computer can move a box full of them.
- Chapter 12 takes the measured values of hydration apart and shows how to put an honest interval on the next one.
- O3, Chapter 11, has the clocks that show a solvent at work (@sec:ipr-eight-clocks).
- Q5 fills the box and takes the averages.
