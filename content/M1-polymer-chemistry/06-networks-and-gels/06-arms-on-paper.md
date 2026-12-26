---
title: Arms on paper
---

**A lab on paper.** You need two sheets of paper, a pencil and three quarters of an hour. The digits are printed in this book. Nothing is mixed.

## The question {#sec:gel-lab-question}

At which chance does a tree stop ending? You grow twenty small trees with a low chance and twenty with a high one, and you count.

::: lab lab:gel-arms-on-paper (Arms on paper) {kind=activity kit=kitchen materials="paper 2 pieces"}

You need the digits of @fig:flr-lab-digits-sheet. Each digit answers one question: does this arm have a link? In Part A the digits 0, 1 and 2 mean *yes*, so $p = 0.3$. In Part B the digits 0 to 6 mean *yes*, so $p = 0.7$.

The first dot is generation 1. A tree *ends within three generations* when it has no dot in generation 4.

1. *Guess first.* How many of 20 trees will end within three generations in Part A? How many in Part B? Write both numbers down.
2. *One tree.* Draw a dot with three arms. Read three digits, one for each arm. A *yes* gives a new dot at the end of the arm. A *no* closes the arm with a short bar.
3. Each new dot has two arms. Read one digit for each of them, from left to right. This is generation 3.
4. Do it once more for the dots of generation 3, and you have generation 4. Stop there, also when the tree is still growing.
5. Write down the number of dots in the generations 1 to 4. For example 1, 1, 2, 2.
6. *Part A.* Begin with the first digit of the sheet. Grow 20 trees, one after the other, without leaving out a digit.
7. *Part B.* Begin with the first digit of the fourth row. Grow 20 trees again. You may write numbers instead of dots when the paper gets full.

:::

::: figure fig:gel-lab-one-tree {fig=m1-06-lab-one-tree width=1}
The third tree of Part A with its digits. An arm with 0, 1 or 2 goes on, and each other digit closes it. The tree has 1, 1, 2 and 2 dots, and it has not ended.
:::

A test for Part A: the first tree reads the digits 3, 4 and 6, and it ends at once. The second one reads 0, 3, 3, 6 and 9.

## The analysis {#sec:gel-lab-analysis}

8. In each part, how many trees ended within three generations? Compare with your guess.
9. Add the dots of generation 2 over all 20 trees, and do the same for the generations 3 and 4. By which factor does the sum change from one to the next? What does the count say, $2p$?
10. Which part is below the gel point, and which one is above it?
11. In Part B some trees will still end if you let them grow. How can you recognize a tree that is in danger?
12. Write three sentences: what the paper shows, what you assumed, and what the paper cannot show.

## What we found {#sec:gel-lab-found}

Do your own work first. This is ours, counted by a program. No person has done this lab yet.

| | Part A, $p = 0.3$ | Expected | Part B, $p = 0.7$ | Expected |
| ---------------------------- | ------ | ------ | ------ | ------ |
| trees that ended | 16 | 15.3 | 1 | 1.2 |
| dots in generation 1 | 20 | 20 | 20 | 20 |
| dots in generation 2 | 17 | 18 | 42 | 42 |
| dots in generation 3 | 10 | 10.8 | 57 | 58.8 |
| dots in generation 4 | 7 | 6.5 | 77 | 82.3 |

Table: Twenty trees with each chance, from the digits of @fig:flr-lab-digits-sheet, and the mean that the count gives for endless trials.

::: figure fig:gel-lab-twenty-trees {fig=m1-06-lab-twenty-trees width=1}
The dots in each generation for all 20 trees together. Bars: from the digits. Marks: by the count. Left $p = 0.3$, right $p = 0.7$.
:::

*Part A.* The sum falls. As a mean the count promises a factor of 0.6 in each step. With so few dots the factors jump: ours were 0.59 and 0.7.

*Part B.* The sum grows, by 1.36 and 1.35, and the count promises 1.4.

*The chance to end.* An arm ends within the generations that are allowed. For the last step it is $1 - p$. One step earlier it is $(1-p) + p(1-p)^2$, and so on. For a tree with three arms this gives 77 percent in Part A and 6 percent in Part B.

*All generations.* Let the trees of Part B grow for ever. By @eq:gel-loose $(0.3/0.7)^3 = 0.079$ of them end, so one or two of 20. If a tree has got through the first steps, it has many free arms, and then it hardly ever ends.

*What the paper cannot show.* On paper no arm meets another arm of its own tree. In a glass this happens, and @sec:gel-ring-wastes says what it does.
