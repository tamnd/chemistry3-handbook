---
title: Balancing as Algebra
---

::: figure fig:bal-four-equations {fig=f1-03-four-equations width=1}
Four equations for one reaction. At the right are the atoms on each side of the arrow, and in each line the two sides are equal. A program has counted them.
:::

In a laboratory a chemist lets hydrogen peroxide fall, drop by drop, into a violet solution. The violet is potassium permanganate, and there is sulfuric acid in the flask as well. The drops foam where they fall in. The gas is oxygen. After some time the violet is gone, and the liquid is as clear as water (@fig:bal-oxygen-foam).

::: figure fig:bal-oxygen-foam {fig=f1-03-oxygen-foam width=0.95}
What a chemist sees in the laboratory. (a) Violet permanganate in acid. (b) Hydrogen peroxide goes in, and oxygen comes off. (c) The violet is used up.
:::

She wants to write down what happened. She knows what went in and what is in the flask at the end. She goes to four colleagues for the numbers, and gets the four equations of @fig:bal-four-equations. Every one of them balances. You may check it, with a pencil, for as long as you like. Which one happens in the flask? Take a vote:

1. The first one. It has the smallest numbers, and an equation is written with the smallest whole numbers.
2. One of the others. Somebody has made a mistake in the rest.
3. All four are balanced, and paper cannot tell you which one happens.

This is not a trick with a hidden slip of the pen. All the atoms are there, on both sides, in each line. So a balanced equation can still be the wrong one, and this chapter asks how that is possible, how often it happens, and who decides.

Perhaps you learned to balance by trying: change a number, count, change the next, count again. For the flame of a gas stove this works well. It does not tell you if there is a second answer. For that we need a way that finds all answers at once. It is called linear algebra, and that is a big name for multiplying, adding and keeping a table tidy. If you can say what $3 \cdot 2 - 6$ is, you can do each step of this chapter.

## Goals

After this chapter you can:

- write the atoms of a reaction as a table, with a row for the charge;
- find the numbers of an equation by steps with the rows, with no trying at all;
- say from the table how many different answers there are, before you look for one;
- say what an experiment has to add when the table leaves a choice;
- find the sums that a reaction cannot change, whatever the speed of its steps.

## Are you ready?

1. How many atoms of oxygen are in three molecules of $\ce{H2SO4}$? Volume P1 has the formulas.
2. What is $2 \cdot (-4) + 2 \cdot 3 + 1 \cdot 4$?
3. What is $2 - 8 \cdot \tfrac{1}{3}$, as a fraction?
4. Solve $3x + 6 = 0$.
5. Hydrogen burns with oxygen to water. How many molecules of each go in for two molecules of $\ce{H2O}$?

The answers are $12$; $2$; $-\tfrac{2}{3}$; $x = -2$; two $\ce{H2}$ and one $\ce{O2}$.

## Predict

Seven substances take part in the reaction of the violet flask, and five elements: potassium, manganese, sulfur, hydrogen and oxygen. Suppose that you double an equation, and count this as the same one. How many different balanced equations can be written: one, two, or more than you can count? Give a reason, even a weak one. @sec:how-many-answers settles it.
