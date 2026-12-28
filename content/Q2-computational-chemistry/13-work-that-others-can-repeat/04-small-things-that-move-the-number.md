---
title: Small things that move the number
---

A program prints the energy of a water molecule as −76.46290355576 hartree. Which of these digits would a stranger get? In this section one small thing changes at a time: the grid, the start, the number of threads, the version. For each one you learn how it can move a number, and for the last one you see how far.

::: remark rem:aga-to-come (Numbers that are still to come)
We planned to turn all these screws on one shape of alanine, with one program. Our runs have not ended. So you find no number of ours for the grid, the start and the threads. In the study of alanine our runs with the better methods are missing too. We leave these places open and put nothing into them. The numbers that you do find are those of other people, with their source, and those of our cheap methods from Chapter 7.
:::

## The grid {#sec:aga-grid}

A density functional has an integral in it that nobody can solve on paper. So the program puts points into the room around the atoms, works out the functional at each point, and adds up. More points give a better sum and cost more time. Most programs have a few ready grids. In PySCF they are called levels [@sun2026]. If you say nothing, you get the usual one, and the usual one is not the same in every program.

There is a neat test for a grid, and you need no better one for it. Turn the molecule. In nature nothing happens to the energy of a molecule when you turn it. On the computer the points of the grid now lie in other places, and the sum changes a little. If it changes by more than you want to print, take the next grid.

What about the *gap* between two shapes? You may hope that the error goes away, because the two shapes have the same atoms. A part of it does. But the points move with the atoms, and in a folded shape two clouds of points overlap that are far apart in an open one. So do the test with the gap too, and not only with one energy.

## The start {#sec:aga-start}

Each run begins with a guess of the density and makes it better step by step (Chapter 2). Does the end depend on the guess? For a small molecule with all its electrons in pairs, a poor guess mostly costs some more steps and leads to the same end. People get used to that.

But think of two hydrogen atoms that are pulled apart. Hartree and Fock's method may give each electron its own room. If both electrons start in the same way, they stay so. If one starts at the left atom and the other one at the right atom, they find a lower energy as soon as the atoms are far enough apart. The program says "converged" on both ways, and it is right both times. Each end is a place from which it finds no way down by small steps. It is the same thing as two valleys in @def:min-minimum, only that here the density walks and not the atoms.

So write the start into the folder when bonds are stretched, when there are unpaired electrons, or when a metal is there. For a molecule like alanine one line is enough.

## The last digits {#sec:aga-last-digits}

Now take the same input, the same program and the same computer, and only let four threads work in place of one. The last digits of the output may change. They may even change when you run it again with the same four.

How can a machine that only adds and multiplies give two answers? The reason is the rounding. A computer keeps about sixteen digits of each number and drops the rest after each step. If you add a million numbers in another order, other digits are dropped. With several threads the parts of a sum are finished in an order that nobody has fixed, like customers at several tills. F5 has the small sum in which you can see it (@fig:tst-order).

This scatter is harmless as long as it stays far behind the digits that you print. But it has one consequence for your folder. The sum of 64 signs for a *raw output* will be another one after a second run. That is not a sign of a mistake. Compare numbers with a tolerance, and compare files with a sum.

## The version {#sec:aga-two-versions}

Now to your guess from the first page. The largest jump comes from a thing that has no place in most paragraphs.

The functional B3LYP contains, as one of its pieces, a formula for the correlation in a smooth cloud of electrons. There are several forms of that formula, and so there are two B3LYPs in the world. The code of PySCF knows both. Beside one stands the comment "used by Gaussian", and beside the other "VWN5 version". In July 2023 PySCF changed the meaning of the plain name, and its list of changes has one line about it: "Update B3LYP functional to correspond to the original definition" [@pyscfchangelog2026]. The input file did not have to change by a letter. There was "B3LYP" before, and there is "B3LYP" now.

How far apart are the two? The authors of another open program, Psi4, had to find out, because users complained that their energies did not fit those of other programs. They put the answer into a test that runs again after each change [@psi4b3lyp2026]. Here is one water molecule, always with the same places of the atoms and the same basis, def2-TZVP. All energies are in hartree.

| Program | First B3LYP | Second B3LYP |
| --- | ---: | ---: |
| Turbomole | −76.46290368 | −76.42582291 |
| Psi4 | −76.46290356 | −76.42582304 |
| NWChem | −76.46290344 | −76.42582292 |

Read the table down first. Three programs from three groups agree to six decimals. Then read it across. The two columns differ in the *second* decimal, by 0.0371 hartree, and that is 97 kJ/mol. In the table both are called B3LYP. (Even the pieces have no common name. The formula that Psi4 calls VWN3 is "vwn_1_rpa" in NWChem.)

And for a larger molecule? Look at three more pairs of numbers: a helium atom, and a water molecule with and without one of its electrons.

::: figure fig:aga-one-word {fig=q2-13-one-word-two-functionals width=1}
The distance between the two functionals with the name B3LYP, against the number of electrons. Filled points are from the tests of two programs. The line goes on with the same step for each electron.
:::

::: example ex:aga-version-of-alanine (How far would alanine jump?)
*Helium has 2 electrons and a jump of 0.0071 hartree* [@pyscfhelium2026]. *The ion* $\ce{H2O+}$ *has 9 and 0.0334, and water has 10 and 0.0371* [@psi4b3lyp2026]. *Alanine has 48. What do you expect?*

*For each electron.* $0.0071/2 = 0.0036$, $0.0334/9 = 0.0037$ and $0.0371/10 = 0.0037$. That is nearly one number.

*For alanine.* $48 \times 0.0037 = 0.18$ hartree, or about 470 kJ/mol. It is an estimate from three small systems and no computed value.
:::

So the answer to the question on the first page is C. For water the jump sits in the second decimal, and for alanine we expect it in the first. This does not mean that one of the two is wrong. Each is a functional that somebody has tested. The accident happens when you subtract: one energy from the old version, one from the new one, and the difference is off by hundreds of kJ/mol. No warning comes.

::: law law:aga-one-version (One version for one difference) {lean="none: a rule for work and not a statement of mathematics"}
Energies that are subtracted from each other come from the same version of the same program, with the same functional, basis, grid and corrections.
:::

And a difference, if both energies come from the same version? Then most of the jump goes away, because it hangs on the number of electrons. Two shapes of one molecule have the same number. But "most" is not "all". Take one electron away from water in the test of Psi4. With the first B3LYP this costs 1235.1 kJ/mol and with the second 1225.5. Nearly 10 kJ/mol are left, although each of the two numbers was made without any mistake.

## How many decimals {#sec:aga-how-many}

Put all this on one line, and the many decimals sort themselves.

::: figure fig:aga-digits {fig=q2-13-digits-you-may-print width=1}
The energy of one water molecule as a program prints it, B3LYP/def2-TZVP. The green digits are the ones to print. The arrows show the first decimal that another version and another program can move.
:::

There are three kinds of digits. Some would be the same for everybody who uses the same method and a good grid. Some belong to your grid, your rule for stopping and your machine. And none of them is the energy of real water, because the basis is not complete and the functional is not exact.

::: example ex:aga-print-it (From eleven decimals to one)
*Guess first: how many decimals of the gap between two shapes would you print, in kJ/mol?*

*The total energy.* The three programs of the table differ by up to $2.4\times10^{-7}$ hartree. So the sixth decimal is good and the seventh is not. We print five.

*In kJ/mol.* $2.4\times10^{-7} \times 2625.5 = \qty{0.0006}{kJ/mol}$. If both energies of a gap are off by that much, the gap is off by 0.0013 at the most. A stranger would get two decimals of it.

*And nature?* A good method is still wrong by some kJ/mol for a gap. So the second decimal can be repeated by everybody and means nothing to anybody. One decimal is enough.
:::

So we print total energies with five decimals in hartree, and gaps with one decimal in kJ/mol. A step in the fifth decimal is 0.03 kJ/mol. That is small enough to make the gap from the total energies without a visible rounding. It is a rule for *printing*. In the folder all digits stay, since nobody has to print the raw output.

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
