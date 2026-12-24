---
title: Graphs
---

::: figure fig:gph-opening {fig=f5-11-opening-line-and-rings width=1}
Cholesterol as a line of 47 characters and as a drawing. The four rings are easy to see in the drawing. Can you find them in the line?
:::

Here is cholesterol, as a program gets it from a database:

```text
CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C
```

There are letters, brackets, eight digits and one sign for a double bond. No two letters stand in a ring. They cannot, since they stand in a line. Yet you give this line to a small program, and at once it answers: four rings.

It has no eyes, and nobody drew a picture for it. If you ask how it found out, you get one subtraction. The program took two whole numbers from the line, 28 and 31, and subtracted the first from the second. Then it added 1.

What are the 28 things and the 31 things? And why does their difference know anything about rings?

::: figure fig:gph-three-views {fig=f5-11-three-views-caffeine width=1}
Caffeine in three views. The white powder stays in its closed jar. The program gets only the two lists on the right, and no shape at all.
:::

In this chapter you write a molecule in the way in which a program holds it: as two lists. You read a line of SMILES into the lists, sign by sign. You fill in the hydrogens that nobody wrote, count the rings and find the bonds that are in them. At the end two lines lie before you, and you ask whether they are one molecule or two. That last question sounds like the easiest one. It is the hardest.

As always in this volume, a pencil comes first and the program second. Each output is printed on the page, so you can follow without a computer.

## Goals

After this chapter you can:

- write any line drawing as two lists, and draw it again from the lists;
- read a line of SMILES into the lists, with a pile for the brackets and a waiting place for the digits;
- fill in the hydrogens, and get the formula from the line;
- count rings with one subtraction, prove that it is right, and say which bonds are in a ring;
- prove that two graphs are different, and say why it takes more work to prove that they are the same.

## Are you ready?

1. In a line drawing no letter stands at the corners. What is at a corner, and how many hydrogens does it have?
2. Read `CC(C)O` aloud. What does the bracket say?
3. In `C1CCCCC1` the digit 1 stands two times. What does it do?
4. Three sheets lie on a pile, and you may use only the top. Which one was put down first?

The answers. In question 1 a corner is a carbon atom, and it has as many hydrogens as it needs for four bonds (@def:ske-skeletal-formula). In question 2 you read: a carbon, joined to a carbon, on which a third carbon hangs as a branch, and then the walk goes on from the second carbon to an oxygen (@sec:smi-branch). It is propan-2-ol. In question 3 the two atoms with the same digit are joined, so this is a ring of six (@def:smi-ring-number). In question 4 it is the one at the bottom. What was put down last is taken away first (@def:hlo-stack).

## Predict

Draw naphthalene: two rings of six carbon atoms that share one side. It has ten atoms and eleven bonds. Now take out one bond after the other with an eraser. There is one rule: the drawing must never fall into two parts, and no atom may lose its last bond. How many bonds can you erase before you must stop?

Write down a number. Then try it with another order of the bonds. Do you get the same number? @sec:gph-take-away has the answer, and the reason why no order can beat another.
