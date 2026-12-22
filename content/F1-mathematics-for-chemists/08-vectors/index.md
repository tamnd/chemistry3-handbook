---
title: Vectors
---

::: figure fig:vec-crystal-file {fig=f1-08-crystal-file width=1}
Part of a real crystal file, the one of ice, and what its lines say. How far is it from one oxygen to the next?
:::

Send X-rays through a single crystal of ice, and they leave a pattern of spots behind it. In 1990 three physicists computed from such a pattern where the atoms sit [@goto1990]. Their result is a short text file. Everybody may read it, and no program is needed for that.

@fig:vec-crystal-file has the lines that matter for the oxygen atoms. An ice crystal is one small box, repeated in three directions. The file gives the edges of the box in angstrom, with $\qty{1}{Å} = \qty{1e-10}{m}$. It then gives the place of one oxygen atom: 0.3333, 0.6667, 0.0618. These numbers are shares of the three edges. Another line of the file, which we leave out here, says how to get all the other oxygen atoms from this one.

Two of them sit close by. One is at (0.6667, 0.3333, −0.0618), the other at (−0.3333, 0.3333, −0.0618). How far away are they?

You try the first one. Take the differences of the shares, multiply each by its edge, and you have three lengths: 1.50, −1.50 and −0.91 Å. The theorem of Pythagoras makes 2.31 Å out of them. A friend does the same with the second one and finds 3.48 Å.

::: figure fig:vec-ice-cell {fig=f1-08-ice-cell width=0.85}
The box of ice, with the oxygen atoms only. The full lines go from one oxygen atom to its four neighbours. Two of these neighbours are the atoms of the question.
:::

Now look at the crystal itself, in @fig:vec-ice-cell. The oxygen in the middle has four neighbours, and none of them looks much closer than the others. So take a vote:

1. One neighbour is at 2.31 Å and the other at 3.48 Å. The drawing is not good enough to show it.
2. Both are equally far away, and one of you has made a mistake with the calculator.
3. Both are equally far away, and 2.31 and 3.48 are both wrong.

Perhaps it helps to know that the calculator is all right. Look at the lines of the file again. One of them has not been used.

Section 8.4 gives the answer. The way there is a list of three numbers that you can add, turn and measure. Such a list describes a bond, a dipole, a force or a step in a crystal. You have drawn it as an arrow before. In this chapter you compute with it.

## Goals

After this chapter you can:

- add bond dipoles as arrows, on paper and with numbers;
- get the length of a bond and the angle between two bonds from a list of coordinates;
- prove the angle of methane, 109.47°;
- compute the twist of a chain from four atoms;
- compute a distance in a crystal, also when its axes are not at right angles;
- turn a molecule and mirror it on paper, and tell by a sign which of the two was done.

## Are you ready?

1. A triangle has a right angle, and the two sides at this angle are 3 cm and 4 cm long. How long is the third side?
2. What are the cosines of 0°, 90° and 180°?
3. A stick is 2.0 cm long and rises at 30° from the table. How far does it go to the right, and how far up?
4. What is $(-3) \times (-2)$, and what is $-0.5 + 0.3$?
5. Which shape does a molecule of carbon dioxide have, and which shape does a molecule of water have? @sec:arrows-that-add has both.

The answers are 5 cm; 1, 0 and −1; 1.7 cm and 1.0 cm; 6 and −0.2; a straight line, and a bent shape with an angle of 104.5°.

## Predict

Put four sticks into a ball of clay. All four go out from the centre of the ball, and they point as far away from each other as they can. What is the angle between two neighbouring sticks: 90°, 109.5° or 120°? Write down your answer and a reason. @sec:length-and-angle comes back to it, and it shows more than the angle: it shows that no other arrangement does better.
