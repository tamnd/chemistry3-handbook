---
title: Moves as Matrices
---

::: figure fig:mtx-opening {fig=f7-05-opening-four-numbers width=1}
A photograph, and what a phone makes of it with four numbers. The first two sets are easy to read from the picture. What does the third one do to the face?
:::

You took a photograph and the head lies on its side. One touch, and the picture stands upright. A photograph of 4000 by 3000 points has twelve million points, and each of them went to a new place. How did the phone know where?

For this it need not know what a head is. It has four numbers. For a point that lies $x$ to the right and $y$ above the middle, it does two small sums: the new $x$ is the first number times $x$ plus the second times $y$, and the new $y$ is the third times $x$ plus the fourth times $y$. Then it takes the next point and does the same with the same four numbers, twelve million times.

For a quarter turn the four numbers are 0, −1, 1, 0. For a mirror that exchanges above and below they are 1, 0, 0, −1. Now somebody gives you 0.8, −0.6, 0.6, 0.8. Does the face turn? Is it mirrored? Does it get longer or thinner? You could take a pencil and try a few points. At the end of the first section you will see the answer by looking at the four numbers.

::: figure fig:mtx-three-views {fig=f7-05-three-views-water-matrices width=1}
A glass of water, one molecule of it, and its four moves as squares of numbers. The moves of Chapter 4 were something for the hand. These here are something for a pencil or a computer.
:::

A square of numbers is called a matrix, and you know it from Volume F1. There a matrix aged a sugar solution and turned a molecule. In this chapter each move of a molecule gets one. Then "do one move, then the other" becomes "multiply two matrices", and the table of Chapter 4 comes out by arithmetic.

But why should you want this? You have the card, and the card makes no mistake with a sign. There are two reasons. A molecule can be asked more than one question. Where do its atoms go? Where do the arrows go that show how each atom shakes? What becomes of an orbital? For each question the same six moves have other matrices, some with four numbers and some with eighty-one, and a card does not show them. And the second reason is a surprise. Of all these numbers you will need only a few in the end: one sum for each class of moves. You can find it without writing the matrix at all.

## Goals

After this chapter you can:

- write the matrix of a turn, a mirror and an improper turn, by asking where three arrows go;
- check a box of a table of moves with numbers;
- write the matrices of a move for atoms that change places, and for arrows on the atoms;
- find the sum of the diagonal of a large matrix without writing it;
- say why this sum is the same for all moves of a class;
- say what it means that a set of matrices falls apart into blocks, and find the blocks for the atoms of ammonia.

## Are you ready?

1. What does the matrix with the rows (2, 0) and (0, 1) do to the arrows (1, 0) and (0, 1)?
2. The rows (0, −1) and (1, 0) stand beside the arrow (3, 1). What is the result?
3. $\mathsf{N}\mathsf{M}$ is a product of two matrices. Which one works first?
4. Which move of ammonia is $\sigma_1C_3$? And $C_3\sigma_1$?
5. Which moves of ammonia are in one class?

The answers: In question 1 the first arrow becomes (2, 0) and the second stays. The columns tell it (@def:eig-matrix). In question 2 the result is (−1, 3). In question 3 it is $\mathsf{M}$, which stands next to the arrow (@def:eig-product). In question 4 they are $\sigma_2$ and $\sigma_3$ (@ex:mtb-turn-then-mirror). In question 5 $E$ is by itself, the two turns are a class, and the three mirrors are a class (@ex:mtb-classes-of-ammonia).

## Predict

Three hydrogen atoms lie on the places 1, 2 and 3. One move exchanges the atoms on 2 and 3 and leaves the atom on 1 where it is. This move can be written as a square with three rows and three columns, nine numbers in all. How many of the nine are zero? Write down your guess before you go on. The answer is in @ex:mtx-three-atoms.
