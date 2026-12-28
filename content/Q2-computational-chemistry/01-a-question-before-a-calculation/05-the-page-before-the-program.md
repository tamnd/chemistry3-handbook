---
title: The page before the program
---

Everything in this chapter fits on one sheet of paper. You fill it in before you start a program. It takes a quarter of an hour, and it is the cheapest part of the whole work.

## Seven parts {#sec:pln-seven-parts}

::: figure fig:pln-page {fig=q2-01-plan-of-one-page width=1}
The plan of a calculation on one page, with seven parts. You can copy it by hand.
:::

1. **Question.** One sentence with a question mark, about the substance and not about the program.
2. **Difference.** The two sides, with the same atoms and electrons on both. Write them as an equation or as two pictures.
3. **Model.** Which phase, which shape or shapes, which temperature. Then the list of what falls away, and why this may be left out.
4. **Method.** Method and functions, the same for both sides. One reason for the choice, and a source for its usual error.
5. **Allowed error.** The size at which your answer would change. Compare it with the usual error of part 4. If it is smaller, stop here.
6. **Test.** A case of the same kind whose answer is known from a measurement. Write down the measured value *before* you run it.
7. **End.** The result that makes you stop, and the place where the files will lie.

Bursch and others, who give advice to people who compute every day, begin at the same place: with the model of the chemical question, and only then with the method [@bursch2022]. Most of these parts you know by now. Two are new, the sixth and the seventh.

## A known answer first {#sec:pln-known-answer}

In a laboratory nobody measures an unknown sample first. You run a blank and a standard, a sample whose content you know. If the standard comes out wrong, you do not look at the unknown.

::: figure fig:pln-known {fig=q2-01-known-answer-first width=1}
Blank, standard, unknown. The same three stand on both sides, on the bench and at the computer.
:::

::: law law:pln-known-first (A known answer first) {lean="none: a rule of good practice and no statement of mathematics"}
Before you compute a molecule with an unknown answer, compute one of the same kind with a known answer, in the same way. Report both.
:::

There are two standards, and they test different things. The first tests whether you use the *program* rightly. For this take a number that somebody else got from the same model, like the −74.942079928192 $E_\mathrm{h}$ of @sec:pln-same-digits. If your number differs in the third decimal, you have typed something wrong. The second tests whether the *model* is good enough. For this take a molecule of the same kind, with the same kind of difference, that was measured. For the bent ethanol this could be the bent butane, because its gap is known to 0.1 kJ/mol [@balabin2009].

And the blank? At a computer it is a calculation whose answer must be zero. Compute the left bent shape of ethanol and the right one. They are mirror images, so the difference has to be 0.0. If it is not, your method has a noise, and now you know how large it is.

## When do you stop? {#sec:pln-stop}

A number that you do not like is a great temptation. You take another method, a larger set, another start, and after the fifth try a number comes that fits. Then you stop, and you write down the fifth try. Without any lie you have made a result that says nothing. You have chosen it.

::: figure fig:pln-stop {fig=q2-01-stop-rule width=1}
A gate on the road. Which numbers open it and which close it was written down before the walk.
:::

There is only one protection: write down *before* the first run what will make you stop, and what you will do then. For example: "If the test on butane misses the measured gap by more than 1 kJ/mol, I do not compute the unknown molecule by this method. If two methods give different signs, I report that the question is open." And if you do try something else afterwards, say so and give all tries. This is allowed. To hide them is not.

The place of the files belongs into the same part. A calculation that you cannot find again in half a year has not been made. F5 has the rules for a folder (@def:onc-provenance), and Chapter 13 uses them.

::: remark rem:pln-programs (Which program?)
This volume prints what a program gave, and it gives the method and the set beside it. You need no program to read it. If you would like to have one, these four are free, and their source code is open to everyone.

- PySCF computes energies of molecules from electrons. It is a library for the language Python. Licence Apache 2.0 [@pyscfprogram2026].
- Psi4 does the same kind of work and reads input files of its own. Licence LGPL 3.0 [@psi4program2026].
- xtb is a fast and coarser method with fitted numbers, for larger molecules. Licence LGPL 3.0 [@xtbprogram2026].
- RDKit builds shapes of molecules from a written formula. Licence BSD [@rdkit2026].

Each project has a page that says how to install it, and it is more up to date than any book. Write down the version that you get. The numbers of this chapter come from PySCF 2.15.1.
:::

## The plan for alanine {#sec:pln-alanine}

At the end of this volume you hand in a study of your own. Its molecule is alanine, an amino acid with 13 atoms. It is small enough for good methods, and it is large enough to be a nuisance.

::: figure fig:pln-alanine {fig=q2-01-alanine-in-two-worlds width=1}
Alanine in the gas and in water. In the gas the molecule has an acid group and an amine group. In water a proton has moved from the one to the other, and the molecule has two charges.
:::

@fig:pln-alanine shows why it is a good choice. The same name stands for two different molecules, and the surroundings decide which one you have. "Compute alanine" is no order that anybody could carry out. So here is the page, filled in (@fig:pln-alanine-plan). Read part 3 twice.

::: figure fig:pln-alanine-plan {fig=q2-01-plan-for-alanine width=1}
The plan for the study of alanine. Chapters 4 to 8 do its parts, Chapter 12 gives it an error bar, and Chapter 13 hands it in.
:::

- *Question.* Which shape does alanine have in the gas, and how far does water pull the shape with two charges down?
- *Difference.* Shape against shape in the gas. Then the neutral molecule against the one with two charges, once in the gas and once in water. All have $\ce{C3H7NO2}$ and 48 electrons.
- *Model.* First the gas at 0 K, all shapes that a search finds. Then water as a smooth medium around the molecule.
- *Method.* B3LYP-D4 with a set of medium size for the shapes, and one better method for the last energies.
- *Allowed error.* The lowest shapes lie only a few kJ/mol apart. So 1 to 2 kJ/mol would be needed, and that is less than most methods promise. This is a warning, and it stands on the page before the first run.
- *Test.* The constants of turning, which were measured for two shapes of the gas [@barone2023]. They depend only on the shape, so they test the model without any energy.
- *End.* If two good methods put different shapes at the bottom, the study says so and gives no winner.

The whole way, with the places where people fall, is in @fig:pln-flow.

::: figure fig:pln-flow {fig=q2-01-flow-of-a-calculation width=1}
From a question to a number that you can defend. Beside each step stands its most common mistake. A copy of this page belongs on the wall beside the computer.
:::

::: check chk:pln-find-the-hole
1. One of the seven parts is missing in the plan of @fig:pln-hole. Which one, and what can go wrong now?
2. Someone writes in part 1, "Do a B3LYP calculation of acetone." (Acetone is a liquid that catches fire easily [@pubchemacetone2026].) What is wrong with this as a question?
3. The allowed error of a plan is 2 kJ/mol, and the usual error of the method is 8. Name two honest ways to go on.
4. Why does the measured value of the test have to stand on the page *before* the test is run?
:::

::: figure fig:pln-hole {fig=q2-01-check-find-the-hole width=1}
For question 1 of @chk:pln-find-the-hole. The question is whether propane is harder to turn about a $\ce{C-C}$ bond than ethane.
:::

## How far to trust it {#sec:pln-trust}

This chapter has no method of its own, but it has printed total energies, so here is their error. The best line of our table for water, Hartree-Fock with 201 functions, lies about 0.4 $E_\mathrm{h}$ or 1000 kJ/mol above the true value. More functions do not mend this. The last step of the set, from 115 to 201 functions, still brought 6 kJ/mol, and what is left after that belongs to the method. A total energy in this volume is therefore never a statement about nature. Only the differences are, and each has an error of its own.

For our two gaps the errors are these. The heat between ether and ethanol came out 8.4 kJ/mol too low by B3LYP in cc-pVTZ (@ex:pln-ethanol-and-ether). The measured 49.9 kJ/mol has a band of ±2.1. For the bent shape of ethanol the same database has three levels, and they put it 0.3, 0.4 and 0.7 kJ/mol above the straight one [@cccbdbenergy2022]. All three have the right sign, and the measured gap is 0.5. But they differ from each other by almost as much as the gap itself. If you had only one of them and no measurement, you could not be sure of the sign. The 0.5 kJ/mol for the shapes of ethanol was measured with microwaves and infrared light. We took it from the introduction of a later paper [@nandi2022] and did not open the older ones.

One more limit. The rule of @law:pln-factor speaks about an error in $\Delta G$. An error in $E$ is only a part of it. The motion of the nuclei and the neighbours bring errors of their own, and they can be larger. A calculation with an excellent $E$ and no solvent can miss a constant in water by twenty powers of ten.
