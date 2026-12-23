---
title: Notes
---

## History

::: note {for=history}
The method of the mixture is older than quantum mechanics. In 1787 Ernst Chladni put sand on a metal plate and stroked the edge with the bow of his violin. For each tone the sand ran into a figure. For more than a century nobody could compute these figures for a square plate with free edges. Walther Ritz did it in 1909. He did not solve the equation of the plate. He wrote the motion as a mixture of functions that he knew, the tones of a free bar, and looked for the mixture with the lowest energy, by hand [@gander2012].
:::

::: note {for=history}
Ritz had the general method in print in the same year [@ritz1909]. He had suffered from tuberculosis for a long time and died at the age of 31. The old Lord Rayleigh then claimed that all of it was already in his own work, and so many books say "Rayleigh-Ritz". Gander and Wanner cite a careful comparison of the old papers which finds that the claim is not justified [@gander2012].
:::

::: note {for=history}
That the higher eigenvalues of the matrix are bounds too is the subject of a paper by MacDonald [@macdonald1933]. We read its title and not its text. The short proof in @der:gue-second-level is our own way to write it down.
:::

## Our numbers

All energies of this chapter are our own computations. The sums of bells were tuned by a program, and a second program found the same energies with other steps. For the box with the step we solved the equation itself as well, from two pieces that must fit together at the step. For the lowest level these are a sine on the left and a dying curve on the right. From the second level on both are sines. The matrix with 12 blocks agrees with it to 0.0001 $E_1$. The two bells of @ex:gue-two-bells were computed in both ways of @sec:gue-overlap. The program and the tables are in the data folder `trial-energies`.

## One open question

What is a good family of functions for a molecule with fifty electrons? Until now people have mixed functions that they could integrate. For some years a net that learns has been used as the trial function. One paper reports that such a net is more accurate for several atoms and small molecules than other trial functions of the same method [@pfau2020]. How to get other quantities from such a function with a known error is not settled by the principle. It promises something about the energy, and nothing else.

## Where it goes

Chapter 8 turns one knob for helium. Chapter 9 asks what a small change does to a problem that you have solved, and finds the gain of @exr:gue-no-use again. Chapter 10 mixes two functions on two protons, and this makes a bond. Chapter 12 does the same with rings of carbon. In Chapter 13 the matrix depends on its own answer. Which functions people choose for real molecules is a question for Q2.

## Other books

The lectures of Robert Field at MIT are free, with notes for the matrix, for helium and for the mixing with overlap [@field2017]. The article of Gander and Wanner tells the history with many old drawings, and you can read most of it without the formulas [@gander2012]. For the 2×2 matrix itself go back to F1, Chapter 9.

## Talk about it

1. The principle says "not higher than this". In which other fields would you be glad about a statement that is one-sided and certain?
2. A program finds a function that no person can read, with an excellent energy. Has somebody *understood* the molecule?
3. Somebody says: "Nature solves the variational principle, so the electron tries all functions and takes the cheapest." Which part of this sentence is right, and which part is a story?

And one thing to show. Give a friend a sheet with a box and ask for any curve from wall to wall. Compute its energy with the eleven heights of @lab:gue-your-own-line. Then tell your friend, before you have looked at the curve of anybody else, that nobody in the room will get below one.
