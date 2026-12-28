---
title: Finding the Minimum
---

::: figure fig:min-opening {fig=q2-04-opening-hill-in-fog width=1}
A slope at night, in fog. The lamp shows one metre of ground, and somewhere below lies a village.
:::

Think of a hiker on a mountain at night. The fog is thick, and her lamp lights one metre of ground. The village where she sleeps lies at the lowest point of the land. On a real mountain she would sit down, wait for the morning and call for help. In a story she may walk. **How does she find the village, and how does she know in the morning that she is there?**

She can feel two things. One is how high she stands, because she carries an instrument for that. The other is how the ground tilts under her shoes. She cannot see the valley, and she does not know if there is a second one behind the hill.

A program that looks for the shape of a molecule is in the same place. It has the nuclei somewhere, and it can compute the energy there and the push on each nucleus. That is all. It has no map. The picture of a surface with valleys and passes that you know from O3 is drawn by people who have computed ten thousand points. The program gets by with ten or twenty.

::: figure fig:min-three-views {fig=q2-04-three-views-forces width=1}
One bent water molecule in three views. You see a model that is pressed together in a hand, and you feel how it pushes back. The atoms have an arrow each. And the program prints nine numbers.
:::

@fig:min-three-views shows what the lamp lights up. A molecule in a wrong shape pushes, as a spring pushes your fingers. The push tells you where each atom should go. How far, it does not tell you, and this small gap is the whole chapter.

## Goals

After this chapter you can:

- take a step downhill by hand from a printed slope;
- say why a fixed step is slow in a narrow valley, and why a longer one jumps to and fro;
- say what a curvature adds, and how a program learns it from its own steps;
- choose coordinates in which the way is short;
- test whether the end is a minimum, and shake a molecule off a ridge;
- say to which start and to which method a structure belongs, and how wrong its bond lengths are.

## Are you ready?

1. A function of two numbers has both slopes zero at some place. Which two kinds of place can it be, apart from the top of a hill?
2. What is an eigenvector of a symmetric table of numbers, and how many of them does a table with nine rows have?
3. A program fits a curve to points and ends in a wrong valley. What did the person do wrong, and what helps?
4. What does the height of a potential energy surface count?

The answers are these. The bottom of a bowl or a pass (@thm:var-bowl-or-pass). A direction that the table only makes longer or shorter, and there are nine of them (@def:eig-value, @thm:eig-spectral). It was one start only, and ten starts help (@sec:cur-ten-starts). The height is the energy with the atoms at rest (@def:dyn-surface). If the first answer is new to you, read the end of Chapter 6 of F1 before you go on. This chapter stands on it.

## Predict

You give the program a water molecule that is wrong: H, O and H stand on one straight line. Then you let it look for the best shape. What comes out?

- A: a bent molecule, as in every book;
- B: a straight molecule;
- C: an error message.

Write down your letter and one reason. @sec:min-straight-water has the answer.
