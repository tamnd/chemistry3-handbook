---
title: Notes
---

## History

::: note {for=history}
The name *correlation energy* was in use long before anybody could compute it for a molecule. A paper by Löwdin from 1955 on the correlation problem is often cited for the definition of @def:mis-correlation-energy [@lowdin1955]. We know its title and have not read it.
:::

::: note {for=history}
Heitler and London began in 1927 at the other end: with two atoms and one electron at each (Chapter 11). Their function has the full amount of "deciding" and none of "dodging". One determinant has neither. So the two old pictures of $\ce{H2}$ are the two sides of @fig:mis-two-by-two-for-h2, and one mixing joins them.
:::

## Our numbers

All calculations of this chapter were made for this book with the program PySCF, and most of them are in `data/Q1/bonds-hf`. A program compares the printed numbers with the tables, and no person has done so yet.

- *One determinant* means equal orbitals for both spins in a molecule, and orbitals that may differ in an atom. The energy of an atom has no correction for the spin that is not quite pure then.
- *Coupled clusters* means single and double changes and an estimate of the triple ones, called CCSD(T). For the bonds the inner electrons do not take part. For the rest of an atom they do.
- *All configurations* are all that the named set can make. For two electrons this is easy. For water the set 6-31G is small, and its energy is far from the exact one.
- The *measured depths* are the heats of formation at 25 °C [@cox1989], brought to 0 K, plus the lowest vibration [@huberherzberg2026]. The separate atoms of oxygen, fluorine, carbon and chlorine have several levels close together because of their spins. We did not correct for them. This changes a depth by some hundredths of an electronvolt.
- The numbers for $\ce{H2}$ with two functions were done by hand from the card of Chapter 13, and by a program.

## One open question

Which configurations count can be guessed for many molecules, and for others not. Compounds with several metal atoms, some states after the light was absorbed, and bonds that break in pairs have dozens or thousands of large weights. For them there is no method yet that is right, fast and easy to use. Whether quantum computers will help here, and when, nobody knows today.

## Where it goes

Volume Q2 takes one determinant into daily work: which set, which shape, which error. Volume Q3 puts the configurations back in a clever order. Volume Q4 works with the density. Volume Q7 has the case in which the rest is *all* there is: two molecules that hold each other without any bond.

## Other books

To go on from here, look for a text that treats the methods of wave functions one after the other and begins with the Hartree-Fock method. Take one with problems, and do the hydrogen molecule in the smallest set again. If you like pictures and doubts more than programs, begin with the article on orbitals and measurements [@truhlar2019].

## Talk about it

1. A method gives a perfect length for a wrong reason. Is it a good method for this molecule?
2. "An orbital is only mathematics." Is the average age of a class only mathematics, too?
3. Nobody can compute benzene exactly, not even in a small set. In what sense do we know the energy of benzene?

And one thing to show. Give two friends a table with ten numbered chairs, a sheet of paper each, and a wall between them. Each writes down a chair, many times. Count how often both choose the same one. Then take the wall away and let them avoid each other. The first game is one determinant.
