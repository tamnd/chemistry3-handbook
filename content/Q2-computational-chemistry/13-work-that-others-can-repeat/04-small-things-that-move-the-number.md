---
title: Small things that move the number
---

A program prints the energy of alanine as {{ENERGY12}} hartree. Which of these digits would a stranger get? We took one shape of the molecule and changed one small thing at a time. Then we looked where the number began to move. All runs in this section are ours, with B3LYP and the small basis def2-SVP unless we say something else, and with version 2.15.1 of PySCF [@sun2026]. To save time, every run fits the products of two basis functions with a second, larger basis, which is called *density fitting*.

## The grid {#sec:aga-grid}

A density functional has an integral in it that nobody can solve on paper. So the program puts points into the room around the atoms, works out the functional at each point, and adds up. More points give a better sum and cost more time. Most programs have a few ready grids. In PySCF they are called levels.

::: figure fig:aga-grid {fig=q2-13-grid-moves-the-energy width=1}
{{GRIDCAP}}
:::

{{GRIDREAD}}

There is a neat test for a grid, and you need no better one for it. Turn the molecule. In nature nothing happens to the energy of a molecule when you turn it. On the computer the points of the grid now lie in other places, and the sum changes a little. {{TURNREAD}}

What about the *gap* between two shapes? You may hope that the error goes away, because the two shapes have the same atoms. {{GAPREAD}}

## The start {#sec:aga-start}

Each run begins with a guess of the density and makes it better step by step (Chapter 2). Does the end depend on the guess? We gave alanine four starts. In one the atoms bring small ready densities along. In the worst one the electrons do not feel each other at all.

::: figure fig:aga-start {fig=q2-13-start-guess-moves-nothing-or-all width=1}
{{STARTCAP}}
:::

{{STARTREAD}} So the start costs time and does not change the answer. That is the normal case, and people get used to it.

Now look at the right side. Two hydrogen atoms are pulled apart, and Hartree and Fock's method may give each electron its own room. If both electrons start in the same way, they stay so. If one starts at the left atom and the other one at the right atom, they find a lower energy as soon as the atoms are far enough apart. {{TWOREAD}} The program said "converged" on both ways, and it was right both times. Each end is a place from which no small step leads down. It is the same thing as two valleys in @def:min-minimum, only that here the density walks and not the atoms.

So write the start into the folder when bonds are stretched, when there are unpaired electrons, or when a metal is there. For a molecule like alanine one line is enough.

## The last digits {#sec:aga-last-digits}

Here is the experiment that surprises people most. Same input, same program, same computer.

::: figure fig:aga-threads {fig=q2-13-threads-and-the-last-digit width=1}
{{THREADCAP}}
:::

How can a machine that only adds and multiplies give two answers? The reason is the rounding. A computer keeps about sixteen digits of each number and drops the rest after each step. If you add a million numbers in another order, other digits are dropped. With several threads the parts of a sum are finished in an order that nobody has fixed, like customers at several tills. F5 has the small sum in which you can see it (@fig:tst-order).

This scatter is harmless. {{THREADREAD}} But it has one consequence for your folder. The sum of 64 signs for a *raw output* will be another one after a second run. That is not a sign of a mistake. Compare numbers with a tolerance, and compare files with a sum.

## The version {#sec:aga-two-versions}

Now to your guess from the first page. The largest jump comes from a thing that has no place in most paragraphs.

The functional B3LYP contains, as one of its pieces, a formula for the correlation in a smooth cloud of electrons. There are several forms of that formula, and so there are two B3LYPs in the world. The code of PySCF knows both. Beside one stands the comment "used by Gaussian", and beside the other "VWN5 version". In July 2023 PySCF changed the meaning of the plain name, and its list of changes has one line about it: "Update B3LYP functional to correspond to the original definition" [@pyscfchangelog2026]. The input file did not have to change by a letter. There was "B3LYP" before, and there is "B3LYP" now.

{{VERSIONREAD}}

So the answer to the question on the first page is {{LETTER}}. This does not mean that one of the two was wrong. Each is a functional that somebody has tested. The accident happens when you subtract: one energy from the old version, one from the new one, and the difference is off by {{VERSIONKJ}} kJ/mol. No warning comes.

::: law law:aga-one-version (One version for one difference) {lean="none: a rule for work and not a statement of mathematics"}
Energies that are subtracted from each other come from the same version of the same program, with the same functional, basis, grid and corrections.
:::

And the gap between two shapes, if both come from the same version? {{VERSIONGAP}}

## How many decimals {#sec:aga-how-many}

Put all this on one line, and the ten decimals sort themselves.

::: figure fig:aga-digits {fig=q2-13-digits-you-may-print width=1}
{{DIGITSCAP}}
:::

There are three kinds of digits. Some would be the same for everybody who uses the same method and a good grid. Some belong to your grid, your rule for stopping and your machine. And none of them is the energy of real alanine, because the basis is small and the functional is not exact. The basis alone would move the energy by more than all things in this section together, except the version.

::: example ex:aga-print-it (From twelve digits to one)
*Guess first: how many decimals of the gap between two shapes would you print, in kJ/mol?*

{{EXAMPLE}}
:::

So we print total energies with five decimals in hartree, and gaps with one decimal in kJ/mol. Five decimals are 0.03 kJ/mol. That is enough to make the gap from the total energies without a visible rounding. It is a rule for *printing*. In the folder all digits stay, since nobody has to print the raw output.

And the error bar? It comes from Chapter 12, and it is much larger than all that. A gap of 3.4 kJ/mol with an error of 2 kJ/mol has a repeatable decimal that says nothing about nature. Print it, if you like, so that others can compare their run with yours. Then write "± 2" behind it for everybody else.

::: check chk:aga-decimals
1. For each of the three cards in @fig:aga-check-decimals: how would you print the number?
2. Your friend gets another tenth decimal on her machine, and another second decimal after an update. Which one do you look into?
3. A paper compares the energy of a molecule with a value from an older paper. Both used "B3LYP/def2-SVP". What do you ask?
4. The program says "converged". Name two things that you know now, and one that you do not know.
:::

::: figure fig:aga-check-decimals {fig=q2-13-check-how-many-decimals width=1}
For the check: three numbers as a program prints them, and how far each of them moves. They are invented.
:::
