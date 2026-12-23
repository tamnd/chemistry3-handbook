---
title: The Variational Principle
---

A friend sits down with a pencil and draws a curve from one wall of a box to the other. She has not studied any of this. She draws a hill, because she feels like drawing a hill. You take her curve, and with two areas you compute the energy that an electron would have on average if its wave function looked like this. You find 0.40 eV.

The floor of this box is uneven, and nobody at the table can solve its equation. So you do not know the right lowest energy. Your friend does not know it either. And still, from this moment on, you know something about it *for sure*. What is it?

Is it nothing, because a curve drawn at random gives a number at random? Does the right energy lie somewhere near 0.40 eV, on one side or the other? Or is the right lowest energy 0.40 eV or lower, and never higher? Choose one answer now.

::: figure fig:gue-opening {fig=q1-07-opening-five-hands width=1}
Five curves by five hands for one box with a flat floor, and the energy that belongs to each. The unit is the lowest level of the box. The drawings have nothing in common, but all five energies stand on the same side of the line.
:::

@fig:gue-opening is a test with a box that we *can* solve. Look at the numbers before you choose. One of the curves is a tent, one is a table, one leans to the side like a fin. None of them is right. The best one misses by a little more than one percent, and the worst one by 42 percent. Nobody got below the line.

This chapter shows that nobody ever will. That is worth more than it sounds. An atom with one electron has a formula for an answer (Chapter 5). An atom with two electrons has none, and a molecule has none either. If each guess lies too high, then you need no formula. You guess, you compute, you turn the guess a little, and each step down is a step toward the truth. Nearly every number that a program gives you for a molecule was found in a way that grew out of this one sentence, and in this chapter you do it by hand. You will bring hydrogen down with bell curves, and a box with a step in its floor with two sines. At the end you solve a problem with a matrix whose functions overlap.

::: figure fig:gue-three-views {fig=q1-07-three-views-guess width=1}
A guess in three views. A hand draws a curve. For the electron the curve is a cloud. On the page it becomes a bar that stands on a line and never dips below it.
:::

## Goals

After this chapter you can:

- compute the energy of any curve in a box from its slope and its height;
- say why no guess lies below the lowest level, and what a low energy does *not* tell you;
- say how a wrong curve can give a nearly right energy;
- find the best guess of a family with one number to turn;
- find the best mixture of two functions with a 2×2 matrix, also when the two overlap;
- read a matrix of any size as a table of areas, and say what one more function can do.

## Are you ready?

1. A state is a sum of the states 1 and 2 of a box, with the shares $c_1 = 0.8$ and $c_2 = 0.6$. How often does a measurement of the energy give $E_2$?
2. A curve is $y = 3x + 12/x$. Where is its lowest point for $x > 0$?
3. The rows of a table are (2, −1) and (−1, 2). Which two eigenvalues does it have?
4. What is the area under $\mathrm{e}^{-x^2/2}$, from far left to far right?
5. How deep does the electron of a hydrogen atom lie, in hartree and in eV?

The answers: in 0.6² = 36 percent of all measurements (Chapter 3). The slope $3 - 12/x^2$ is zero at $x = 2$ (@sec:slo-flat). They are 1 and 3 (@sec:eig-way). It is $\sqrt{2\pi} = 2.507$ (@eq:are-gauss). It lies at −0.5 hartree, or −13.6 eV (Chapter 5). If question 3 gave you trouble, go back to F1, Chapter 9, before Section 7.3.

Two units come from Chapter 5. One hartree is 27.2114 eV, and one bohr is 52.918 pm. We write $E_\mathrm{h}$ and $a_0$ for them.

## Predict

You draw a curve for a box. It is right except for a small part: another function is mixed in, with a tenth of the size. So your curve has an error of 10 percent. How large is the error of the energy?

- about 10 percent;
- about 1 percent;
- you cannot say before you know what was mixed in.

Write down your answer and a reason. @sec:gue-square has a figure with three such curves, and it surprises most people twice. Then take a sheet of squared paper and draw a curve of your own, from zero to zero. Keep the sheet. In the paper lab at the end of the chapter you will compute its energy.
