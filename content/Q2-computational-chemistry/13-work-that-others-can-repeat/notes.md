---
title: Notes
---

## Sources and numbers

The volumes, the stiffness and the shape of the curves are from the public folder of the comparison [@deltacodes2020]. We took one entry for each program, and the folder `fifteen-programs` of Q2 holds them with the rule by which we chose them. The gaps $\Delta$ are our own sums from these numbers, and so are all tables of pairs. We tested our program on two values that the authors gave in 2014 [@lejaeghere2014].

Of the paper with the fifteen programs [@lejaeghere2016] we read the abstract. Our table is therefore not the table of that paper, and a few entries in the folder are younger. The article of 2023 on the settings of such calculations is open, and we read the parts that we use [@bosoni2023].

The study of the 108 balls is our own, made with the programs of Chapter 9. The folders in `examples/Q2/folder/testdata` are the real ones that the text shows. The paragraph with nine holes, the folder with one file missing, the four runs in @exr:aga-digits, the two versions in @exr:aga-old-version and the two tables in @exr:aga-two-tables are invented, and it says so beside each of them.

The energies of water with the two forms of B3LYP are from a test of the program Psi4 [@psi4b3lyp2026]. Its authors collected them from users and from other programs, and they note where the settings were not the same. We took only the pairs with one molecule and one basis. The helium atom is from a test of PySCF [@pyscfhelium2026]. The step for each electron and the estimate for alanine are ours. The energies of the shapes of alanine are from Tables 3 and 4 of an open paper [@barone2023], and we turned them into kJ/mol and into shares. The shares by GFN2-xTB are from the folder `alanine-shapes` of Chapter 7.

Our own runs with PySCF [@sun2026], for the grid, the start, the threads, the better energies of the shapes of alanine and alanine in water, have not ended. @rem:aga-to-come says so in the text, and no number stands in the chapter for them.

## History

::: note {for=history}
In 2014 a group in Ghent brought $\Delta$ into use [@lejaeghere2014], so that two programs could be compared with one number for a whole list of crystals. Two years later many authors of programs had worked on one list together [@lejaeghere2016]. That is not a small thing, because the list shows whose program is far off. In the public folder old and new sets of potentials stand side by side, and one can see how some gaps became smaller (@fig:aga-old-and-new).
:::

## For teachers

::: note {for=teachers}
The activity of @lab:aga-swap-the-folders is the heart of this chapter, and it needs no computer. Do it with a result that the class already has. The students will say that their folder is complete. Do not argue. Let them swap.

In @lab:aga-one-page-of-2016 divide the 36 products among six groups, one crystal for each. The groups with magnesium and aluminium will name another program as the odd one than the groups with copper and gold. Then you have the best discussion of the lesson, about what a test can find. No class has tried either of them yet, so tell us how it went.

Expect the sentence "but all programs agree". @fig:aga-check-agreement was made for it. Ask who has *looked at the silver*.
:::

## One open question

How do you compare programs when nobody has the exact answer of the equations? For small crystals several programs without potentials agree closely, and one takes them as the judge. For large and mixed things, a drop of water at a surface or a protein, there is no such judge, and every program stands there with its own answer. A comparison in the manner of the fifteen programs, for energies of molecules in water, would need a common starting structure, a common force field to the last digit and long walks.

## Where to read on

- F5, Chapter 13, has the history of a folder and the way back to an older state (@sec:onc-same-or-true).
- F3 has the words for a measurement that is repeated by the same person and by others (@def:tru-conditions).
- F10 tells how data bases keep structures and numbers, and how to read them with a program.
- Q4 begins where the crystals of this chapter stop.
