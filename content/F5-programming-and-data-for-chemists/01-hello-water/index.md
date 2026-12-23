---
title: Hello, Water
---

::: figure fig:hlo-opening {fig=f5-01-opening-strip width=1}
A formula on a strip of paper, and a sheet with one slit. You pull the strip and see one character at a time. The sheet tells you nothing about what comes next.
:::

A jar on a shelf has the label $\ce{Ca(OH)2}$. You look at it for less than a second, and you know that there are two hydrogen atoms for each calcium ion. Now write the same label on a strip of paper, one character in each box: `C`, `a`, `(`, `O`, `H`, `)`, `2`. Put a sheet with a small slit over it and pull the strip slowly to the left. At some moment the slit shows an `H`. How many H are there?

You cannot say. Not yet. The answer lies two boxes further on, and it is not even printed beside the H. A bracket stands between them.

This is how a program reads. It never has the whole formula before its eyes, as you do. It has seven characters in a row, it takes one after the other, and it knows only what it wrote down on the way. So how does it find out that the H counts two?

::: figure fig:hlo-three-views {fig=f5-01-three-views-lime width=1}
Calcium hydroxide in three views. The powder stays in its closed jar. The strip on the right is all that a program gets.
:::

In this chapter you build a program that turns the text of a formula into a list of atoms, and the list into a molar mass. It starts with five lines about water. At the end it reads brackets, brackets in brackets and the water in a crystal, and it answers a wrong formula with a sentence that helps. We do each step first by hand, with a pencil. Then we look at how the same step is said in Go, the language of this book. You can follow it all without a computer, because every output is printed on the page. With a computer it is more fun.

## Goals

After this chapter you can:

- write, run and change a small program, and say what will come out before you run it;
- turn a formula into a list of atoms, step by step, in the way of a program;
- use a pile of lists for brackets, also for brackets inside brackets;
- say why a character and a byte are two things;
- make a program refuse a bad input with a sentence that a person can use.

## Are you ready?

You need no program for these questions, only some chemistry.

1. What is the molar mass of water, if one mole of hydrogen atoms has 1.008 g and one mole of oxygen atoms 15.999 g?
2. How many atoms of each kind does the formula $\ce{Al2(SO4)3}$ count?
3. What does the dot in $\ce{CuSO4.5H2O}$ say, and what does it not say?
4. Why is `co` no symbol of an element?

Here are the answers. In question 1 it is $2 \times 1.008 + 15.999 = \qty{18.015}{g/mol}$ (@def:mol-molar-mass). In question 2 there are 2 aluminium, 3 sulfur and 12 oxygen, because the 3 counts everything in the bracket (@sec:sym-brackets). In question 3 the dot says that five water molecules belong to each unit of the salt. It is no sign for times (@sec:sal-dot). In question 4 a symbol begins with a capital letter and goes on with a small one, if there is a second letter at all (@def:sym-symbol).

## Predict

A program reads two texts, `CO` and `Co`. In one of them it should find two atoms, and in the other only one. Which one is it? Write down the rule that you would give to somebody who has never heard of chemistry, and who sees one character at a time. Compare your rule with @sec:hlo-one-or-two.
