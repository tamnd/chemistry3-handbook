---
title: A Question Before a Calculation
---

::: figure fig:pln-opening {fig=q2-01-opening-one-line-of-output width=1}
One line of output, and seven boxes that nobody has filled in. Cover the page and say what you would write into each of them.
:::

A friend works in another town. One evening she sends you a message with one line from her computer: "water, −76.02677". And below it: "Is that good?"

You would like to help her. So you look for something to compare it with. You know that a water molecule has a bond length and an angle, that water boils at 100 °C, and that ice floats. None of this is a number near −76. You could tell her that the number is negative. **What do you have to ask her before you can answer?**

Take a pencil and write down your questions. Most people find three or four. There are at least seven, and @fig:pln-opening has a box for each of them. Which molecule, water in a glass or one molecule? In which shape? By which method, and with which functions? In which unit, and at which temperature? And the last one is the one that people forget: *what do you need it for?*

The number is no riddle. A program made it in about a second, and it is right to the last digit. This chapter is about the odd fact that a number can be right to the last digit and still answer nothing.

::: figure fig:pln-three-views {fig=q2-01-three-views-ethanol width=1}
Ethanol in three views. You see a clear liquid in a glass. The molecules in it touch, push and turn all the time. And the input file of a program has nine atoms with three numbers each.
:::

The molecule of this chapter is ethanol, a liquid that catches fire easily [@cameoethanol2026]. @fig:pln-three-views has it three times. Between the glass on the left and the nine lines on the right lies a long way, and on this way things get lost. The program sees only the right side. Whoever types those nine lines has decided a great deal, and most of it without noticing.

## Goals

After this chapter you can:

- say what a total energy counts, from which zero, and why it is useless by itself;
- turn a question of chemistry into a difference between two calculations;
- say which phase, shape and temperature a question has, and which the calculation has;
- say how large an error may be before the answer changes;
- write a plan of one page, with a test whose answer is known and a rule for stopping.

## Are you ready?

1. What is a potential energy surface, and what does one point on it stand for?
2. A program says that a Hartree-Fock calculation has converged. What has come to rest, and what is still missing?
3. $\Delta G^\circ$ of a reaction goes up by 5.7 kJ/mol at 25 °C. What happens to the equilibrium constant?
4. A folder has a table, and nobody knows where its numbers came from. What is missing in it?

The answers are these. Each point stands for one arrangement of the nuclei, and its height is the energy with the nuclei held still (@def:dyn-surface). The orbitals and their push have come to rest, and the way in which electrons avoid each other is still missing (@sec:scf-never). The constant becomes ten times smaller (@eq:ext-factor). And the folder lacks the way of its numbers from the first file to the last digit (@def:onc-provenance). If the third answer is new to you, read @sec:ext-factor first, because @sec:pln-factor stands on it.

## Predict

Two shapes of a small molecule differ by 4 kJ/mol. This is a normal size for a question of chemistry, and with 4 kJ/mol one shape is five times as common as the other at room temperature. Which part of the total energy of a water molecule are these 4 kJ/mol?

- A: about a tenth;
- B: about a thousandth;
- C: less than a ten-thousandth.

Write down your letter and one reason. @ex:pln-how-large has the answer.
