---
title: From One Molecule to a Mole
---

::: figure fig:ens-opening {fig=q2-06-opening-one-row-is-wrong width=1}
Six gases with the number of their waves. The third column has entropies from the sums of this chapter, made from masses, constants of turning and measured bands [@cccbdb2022; @huberherzberg2026]. The last column has the values of the tables [@cox1989; @cccbdb2022].
:::

One recipe for all six gases, and nobody chose or bent a number to make it fit. Go down the two columns. In five rows they differ by 0.12 at most. In one row they do not agree so well. It is off by 0.75, six times as much. Find the row before you read on.

What is different in this one molecule? The answer will not be "somebody made a mistake". The sum did what it always does. The question is what *we* put into it. For ethane the harm is small. In a larger molecule the same thing can spoil a result, and a program does the same sums.

This chapter climbs from one molecule to a mole. Up to now you have an energy, a structure and, with Chapter 4, the proof that the structure is a minimum. A chemist wants more: a heat, an entropy, a constant of equilibrium. All of them come from a short list of numbers at the end of an output, by sums that fit on a postcard. P6 has shown why the sums are right. Here you learn to use them on the numbers of an output, to see the one that spoils a result, and to say how far to trust the rest. (Our own runs for this chapter have not ended. @rem:ens-to-come says what will come from them and where.)

::: figure fig:ens-three-views {fig=q2-06-three-views-nitrogen width=1}
Nitrogen in three views: the air in a flask, the molecules that fly, turn and shake, and the three numbers that carry the whole entropy. The molecules are drawn much too large and much too close.
:::

## Goals

After this chapter you can:

- name the four steps from $E$ to $G$ and find them in the output of a program;
- compute the entropy of a small gas from a mass, constants of turning and a list of waves, with a pocket calculator;
- say why a computed harmonic wave lies above the measured band, and split the gap in two;
- compute an equilibrium constant, compare it with the one of the tables, and see from the misfit whether the energy or the entropy is wrong;
- find the wave that spoils a result, repair it, and name the repair in a report;
- change $\Delta G$ from 1 bar to 1 mol/L with the right sign.

## Are you ready?

1. A gas has two states with the energies 0 and $kT$. How large is its sum over states?
2. How many vibrations has a molecule of methane, $\ce{CH4}$?
3. For a reaction $\Delta G^\circ = \qty{-5.7}{kJ/mol}$ at 298 K. Is its constant near 0.1, 1 or 10?

The answers are these. In question 1 it is $1 + \mathrm e^{-1} = 1.37$. In question 2 it is $3\times5 - 6 = 9$. In question 3 it is 10, because $\mathrm e^{5.7/2.479} = 10$. If two of the three came at once, go on. If not, read the boxes.

> **Sum over states.** Each level counts with $\mathrm e^{-E/kT}$, and the sum of these numbers tells how many levels are open. The entropy comes from it and from the mean energy (@eq:prt-entropy).

> **Vibrations.** $N$ atoms move in $3N$ ways. Three are flights of the whole, three are turns, and for a line of atoms two are turns. The rest are vibrations (@law:nmd-count).

> **Constant and Gibbs energy.** $\Delta G^\circ = -RT\ln K$. At room temperature a factor of ten in the constant costs 5.7 kJ/mol. P6 finds the constant from the levels (@eq:keq-ratio).

## Predict

Nitrogen, $\ce{N2}$, at 298 K. Three motions make its entropy. Which one gives the largest part?

- it flies through the flask
- it turns about itself
- its bond shakes

Write down your answer, and a guess of the share in percent. @sec:ens-three-sums has the solution.

## The way through

@sec:ens-one-number climbs the staircase from $E$ to $G$. @sec:ens-curvature looks at the waves, on which all of it rests. @sec:ens-three-sums does the sums by hand. @sec:ens-four-gases computes a constant from four molecules and one heat, and then opens the book. @sec:ens-soft finds the odd row of the first picture. @sec:ens-two-rooms ends with one logarithm that many papers get wrong. Two labs follow, one with a calculator and one with six gases.
