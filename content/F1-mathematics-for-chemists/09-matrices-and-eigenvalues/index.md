---
title: Matrices and Eigenvalues
---

::: figure fig:eig-two-tones {fig=f1-09-two-tones width=1}
Carbon dioxide has two bonds of the same length. For the stretching of its bonds the tables give two numbers.
:::

When infrared light goes through a tube with your breath in it, some parts of the light come out much weaker. One of them is the part with about 2,349 waves in each centimetre. Carbon dioxide has taken it. The number of waves in a centimetre is called the [wavenumber]{.idx}. It grows in step with the frequency of the light, so chemists use it as a frequency. The light with this wavenumber swings as fast as the atoms of $\ce{CO2}$ do when a bond gets longer and shorter, and so it can shake them.

A bond that gets longer and shorter behaves like a spring between two balls. How fast it swings depends on two things only, the stiffness of the spring and the masses of the balls. A given spring with given balls has *one* frequency. Now look at @fig:eig-two-tones. The two bonds of carbon dioxide are equal: both are 1.16 Å long [@nistgeometry2022], and both join a carbon to an oxygen. Yet a table of vibrations lists *two* wavenumbers for the stretching of these bonds, 1,333 and 2,349 cm⁻¹ [@nistco2vib2026]. Where does the second one come from? Take a vote:

1. The bonds are not equal after all. One is stiffer than the other, and each has its own number.
2. The second number is an overtone. A string of a guitar can also swing twice as fast.
3. The bonds are equal, and neither of the two numbers belongs to a bond.

Before you choose, double 1,333. Then ask yourself which of the two equal bonds should be the stiff one.

Section 9.3 gives the answer, with two pendulums on a string and one line of algebra. The way there goes through a table of numbers. You have used such tables already. In Chapter 3 a table counted the atoms of a reaction, and in Chapter 8 a table turned a molecule. In this chapter we ask a table a new question. It takes an arrow and makes another one out of it. *Is there an arrow that keeps its direction?*

This sounds like a game for a rainy afternoon. But the two motions of carbon dioxide are such arrows. So is a mixture that has stopped changing. The two half-lives in a chain of reactions come out of this question, and also the two energy levels that form when two atoms meet. One small calculation answers all of them, and at the end of the chapter you will do it on the back of an envelope.

## Goals

After this chapter you can:

- use a matrix as a machine for arrows, and read from its columns what it does;
- multiply two matrices, and say why the order counts;
- find the directions that a matrix keeps, and check them by hand;
- find the two motions of coupled pendulums, and compute how far apart the two stretches of $\ce{CO2}$ should be;
- solve A → B → C without an integral;
- mix two orbitals, and say how much of each atom is in the result;
- say what a symmetric matrix guarantees.

## Are you ready?

1. The row (2, 0, 1) of a table meets the column (3, 5, −4). What is the product? @sec:bal-machine has the rule.
2. What is the scalar product of (1, 1) and (1, −1), and what does it say about the two arrows? @sec:length-and-angle has it.
3. For which two numbers is $x^2 - 4x + 3 = 0$?
4. An amount obeys $\mathrm{d}N/\mathrm{d}t = -kN$ and starts at $N_0$. What is $N$ at the time $t$?
5. Turn a sheet by 90° against the clock. Where does the arrow (1, 0) go, and where does (0, 1) go?

The answers are 2; zero, so they stand at a right angle; 1 and 3; $N_0\,\mathrm{e}^{-kt}$; to (0, 1) and to (−1, 0).

## Predict

Picture a slack string between two chairs, with two equal pendulums on it, a hand apart. Somebody pulls one of them to the side and lets it go. The other one hangs still. Which one swings after half a minute: the first, the second, or both? Write down your answer, and what you think happens after one more half minute. You can also see it: the home lab at the end of the chapter does it with string and two bags of coins.
