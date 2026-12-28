---
title: Notes
---

## Sources and numbers

The search for the shapes of alanine, the curves of butane and the fifteen gaps of alkanes are our own runs. They lie in the folders `alanine-shapes` and `butane-turn` of Q2, each with the program that made them. Starts by chance and the force field MMFF94 [@halgren1996] are from RDKit 2026.09.3. It makes a first shape from distances and corrects it with what is known about the turns of bonds [@riniker2015]. GFN2-xTB [@bannwarth2019] is from the program xtb 6.7.1. The runs that are still to come (@rem:cnf-to-come) use B3LYP and MP2 from PySCF 2.15.1 [@sun2026] and the far pull D4 of Caldeweyher and others [@caldeweyher2019]. No number of these runs stands in the chapter.

We typed the molecules in by hand, atom by atom, and the angles of the 36 starts too. The search by chance used one fixed series of random numbers. Another series gives other counts for the valleys.

The energy of the gauche shape of butane, $2.76 \pm 0.09$ kJ/mol, is from the abstract of Balabin [@balabin2009]. The curve that was fitted to measurements is from the database of the National Institute of Standards and Technology [@cccbdbrotation2022]. The reference values of the fifteen gaps are computed and not measured. They were published by Gruzman, Karton and Martin [@gruzman2009], and we took them and the places of the atoms from the collection GMTKN55 [@goerigk2017].

For alanine we read the abstract of Blanco and others [@blanco2004]. The measured constants and lengths, the energies of the twelve shapes, and the explanation why only two of them are left are from the open paper of Barone and others [@barone2023]. We read its part on alanine with the Tables 3 and 4. The name IIa of the first paper and the name II− of the second one mean the same shape. That our shapes 5 and 7 belong to the family III′ is our own reading of their angles.

## History

::: note {for=history}
The two shapes of alanine in the gas were found with a laser that heats a small spot of the solid for a short time [@blanco2004]. A slower heating would break the molecule. A search that pushes the molecule out of each valley that it knows was described in 2020 by Pracht, Bohle and Grimme [@pracht2020]. It finds shapes of long molecules that neither a grid nor a simple lottery reaches.
:::

## For teachers

::: note {for=teachers}
@lab:cnf-nine-chains needs no computer. Give each group two or three of the nine chains, and put all of them on one table at the end. The sorting into four groups is the point of the lesson, and it takes a discussion: is the mirror image the same? No class has tried it yet.

Let the class guess the 60 percent of butane before any formula. Many different numbers on the board are a good start for @sec:cnf-one-kilojoule.
:::

## One open question

How does one know that a list of shapes is complete, if the chain is long? There is no proof for it, only better ways to search. For a molecule with two or three flexible bonds a fine grid comes near to certainty. For one with twenty nobody has it, and two programs can return two different lists.

## Where to read on

- Chapter 4 has the way down into one valley.
- Chapter 6 has the Gibbs energy of one shape.
- Chapter 8 puts the molecule into water.
- O1 has the names and the drawings of the shapes (@sec:trn-butane).
- O3 asks which shape reacts.
- Q5 moves a molecule through its shapes in time.
