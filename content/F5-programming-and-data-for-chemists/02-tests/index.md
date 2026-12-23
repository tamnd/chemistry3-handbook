---
title: Tests
---

::: figure fig:tst-opening {fig=f5-02-opening-green-lamps width=1}
Eight copies of one program get the same formula, and each prints the right mass. A green lamp says: this answer is the one that I wanted.
:::

On a table stand eight copies of the parser from @sec:hlo-pile-in-go. Somebody has gone through them at night. In each copy one small thing was changed, and each change is a mistake. One copy takes only the first letter of a symbol. One ignores the number behind a bracket. One reads only the last digit of a number. You do not know which copy has which mistake.

You are careful, and so you test each copy before you use it. You type `H2O`, because you know the answer: 18.015 g/mol. How many of the eight copies pass?

Take a moment before you look at @fig:tst-opening once more. Water has two symbols, and each has one letter. It has one number with one digit. It has no bracket and no dot. And nothing in it comes twice. Whatever was broken in those copies, water does not touch it. All eight pass.

::: figure fig:tst-three-views {fig=f5-02-three-views-wrong-mass width=1}
What a green lamp can hide. One of the eight copies planned this portion of slaked lime. The jar and the balance look as they should.
:::

Now think of the copy that counts only the last atom before a bracket. Somebody asks it for the mass of 0.100 mol of $\ce{Ca(OH)2}$. It says 5.81 g, and the balance shows 5.81 g. In the jar are 78 units for every 100 that were planned (@fig:tst-three-views). No message came. The balance is right, the powder is pure, and the number is wrong.

How would you have found it? You cannot test every formula, since there are more formulas than hours. So you must choose, and this chapter is about the choice. You will see that six small tests can do what sixty do not. You will learn what to do when nobody knows the right answer. And at the end you will put mistakes into a good program yourself, to find out what your tests are worth.

## Goals

After this chapter you can:

- choose an input by the mistake that it would show;
- compare two computed numbers with a tolerance, and give a reason for the tolerance;
- test a program for which there is no table of answers, with something that must stay the same;
- put a mistake into a program on purpose, and say what a set of tests is worth;
- read a report about a wrong number and name the test that would have found it.

## Are you ready?

1. How many atoms of each element does $\ce{CuSO4.5H2O}$ count?
2. The rules of our parser have a word for the opening and for the closing bracket. What do they do with the pile?
3. How many significant digits has 18.015?
4. This line stands in a round: `sum = sum + 0.1`. What does it do?

The answers: in question 1 there are one Cu, one S, nine O and ten H (@sec:hlo-number-in-front). In question 2 an opening bracket puts an empty list on top, and a closing bracket takes the top list off, multiplies it by the number behind the bracket and adds it to the list below (@alg:hlo-parse). In question 3 there are five (@def:rep-significant-digits). In question 4 it takes the number out of the box `sum`, adds 0.1 and puts the result back (@sec:hlo-box).

## Predict

Three boxes are filled with the line `a, b, c := 0.1, 0.2, 0.3`. Then the program is asked whether `a+b` and `c` are equal. In Go this question is written `a+b == c`, and the answer is `true` or `false`. What does the program say? Write down your answer, and also how sure you are. We come back to it in @sec:tst-equal.
