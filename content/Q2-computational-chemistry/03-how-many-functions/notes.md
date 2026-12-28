---
title: Notes
---

## Sources and numbers

The energies, dipole moments, shapes and densities of real molecules are from our own runs, with one exception named below. We used PySCF 2.15.1 [@sun2026]. The numbers lie in the folders `water-ladder` and `set-trials` of Q2, each with the program that made them. The exception is water by MP2 in @ex:bas-limit. Those energies are from the database CCCBDB [@cccbdbenergy2022] and lie in the folder `many-levels`. The runs for the pair of water molecules have not ended yet. @rem:bas-to-come says what will come from them. The exponents and weights of the sets are those that come with PySCF, and the ones that we print lie in the folder `set-trials`. The copies of $\mathrm e^{-r}$ from one, two and three bells were found by a small search of our own.

The measured dipole moment of water, 1.855 D, its measured polarizability, 1.50 Å³, and the measured angle of ammonia are from the database of the National Institute of Standards and Technology [@cccbdb2022; @cccbdbpolarizability2026; @cccbdbammonia2022]. We did not open the collections behind them. The energy that takes water apart into atoms is from the set W4-11 [@karton2011].

The shape of the pair of water molecules is from the set S22, which we took from the collection GMTKN55 [@goerigk2017]. The reference value of 4.989 kcal/mol, or 20.9 kJ/mol, stands in the same file. It belongs to the revised values of Marshall, Burns and Sherrill [@marshall2011]. It is a computed value and no measured one.

Of the papers on sets we opened the abstracts of Weigend and Ahlrichs [@weigend2005], of Marshall and others, and of Helgaker and others [@helgaker1997]. Of the papers of Hehre and others, Dunning, Boys and Bernardi, and Burns and others we saw only the titles. What the letters of a label mean was compared with [@wikipediabasis2026], and the number of functions with our own runs.

## History

::: note {for=history}
Boys proposed bell curves for molecules in 1950 [@boys1950]. The paper on STO-3G and its sisters is from 1969, and it is the first of a long series on orbital methods [@hehre1969]. The one of 1972 is number twelve of this series [@hehre1972]. Dunning's paper of 1989 is about the atoms from boron to neon and hydrogen [@dunning1989]. Three years later he, Kendall and Harrison wrote about the energy that an atom gains with one more electron, the question for which the wide functions of aug are made [@kendall1992].
:::

## For teachers

::: note {for=teachers}
@lab:bas-circle-from-squares works with a whole class and no computer. Let half of the class count the area and the other half the edge, and let both halves say whether "the copy" is good. They will not agree. That is the point of the chapter. No class has tried it yet.

@sec:bas-half can be left out in a first course. Do not leave out @fig:bas-two-errors.
:::

## One open question

Can one do without the ladder? There are methods that put the distance of two electrons straight into the wave function, and with them small sets are more reliable [@marshall2011]. Others use one large set of waves or points in space for all atoms. Each of these ways pays at another place. Which one will be usual in twenty years, nobody knows.

## Where to read on

- Chapter 4 looks for the bottom of a valley, and Chapter 6 for the waves. Both need a set that is good enough.
- Chapter 7 meets the loan inside one folded chain.
- Q4 uses waves in a box in place of functions on atoms.
- Q7 is about the pull between molecules.
