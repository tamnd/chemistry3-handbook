---
title: What Is Missing
---

Fluorine is a gas of a pale yellow colour. Its molecules have two atoms, 141 pm apart. The bond is weak for a bond, and it takes only 1.6 eV to break it. But it is there. No sample of the gas is made of single atoms.

Now ask the best calculation that you have. In Chapter 13 you let the program find the best orbitals, all of them at once, until nothing changed any more. Give it both nuclei, 18 electrons and a good set of functions. Its answer is that two separate atoms lie 1.6 eV *lower* than the molecule. If the calculation were right, no fluorine molecule would hold together (@fig:mis-opening-four-bars).

::: figure fig:mis-opening-four-bars {fig=q1-14-opening-four-bars width=0.9}
The bond of four molecules, measured, and beside each the answer of one determinant with the set cc-pVTZ. The last bar points down.
:::

It is not a slip of the pen. The program is right, the set is good, and the circle has closed. For $\ce{N2}$, $\ce{CO}$ and $\ce{HF}$ the same program finds a bond, but a much too weak one. Something is missing, and it is missing in all four.

You know what it is. In Chapter 8 two electrons of helium kept out of each other's way, and a product of two orbitals could not say so. In Chapter 13 each electron felt only the average cloud of the others. The part that was left out looked small. This chapter weighs it, finds that it is as large as a bond (@fig:mis-three-views-rest), and begins to put it back.

::: figure fig:mis-three-views-rest {fig=q1-14-three-views-rest width=1}
What is missing, in three ways. A flame, which lives on the energy of bonds. Two electrons that keep apart. A tall bar of energy with a thin strip at its top.
:::

## Goals

After this chapter you can:

- say what the correlation energy is, and estimate it from the number of pairs;
- tell which results of one determinant you can trust, and which you cannot;
- tell apart electrons that dodge each other and electrons that have to decide;
- mix a second configuration into the function of $\ce{H2}$ with a pencil, and follow it to two separate atoms;
- compute how fast the number of configurations grows, and say why nobody can take them all;
- say what an orbital is after all this, and which volume to open for which question.

## Are you ready?

1. A table of two by two has 0 and 2 on its diagonal and 1 in the two other places. What is its lower root?
2. In the best determinant, what does an electron know about the place of an electron with the other spin?
3. You find one electron of helium on the left of the nucleus. Where is the other one, by the best product of two orbitals? And in a real atom?
4. What does the antibonding orbital of $\ce{H2}$ look like, and how many electrons does it hold in the best determinant?

These are the answers. In question 1 the root is $1 - \sqrt{1 + 1} = -0.41$, so mixing pushes the lower one down (@der:pic-one-mixing has such a mixing). In question 2 it knows only the average cloud (@def:scf-self-consistent). In question 3 the product says left and right equally often, and in a real atom the right side is more likely (@def:hli-correlation). In question 4 it is the difference of the two atomic functions, with a node in the middle, and it is empty.

## Predict

Take the energy that the best determinant leaves out in one molecule of $\ce{N2}$. Is it smaller than the bond between the two atoms, about as large, or larger? Write down your guess and one reason. @sec:mis-one-percent has the number.
