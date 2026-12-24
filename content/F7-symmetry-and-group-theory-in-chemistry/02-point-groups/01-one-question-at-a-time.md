---
title: One question at a time
---

Take a model of water and one of sulfur tetrafluoride out of the drawer. Water has three atoms and is flat. Sulfur tetrafluoride has five and looks like a seesaw. What have they in common? Make the lists. Both have "do nothing", one half turn and two mirrors that contain the axis. There is nothing else in either list.

## A box is a list of moves {#sec:knd-box}

Hold the two models so that their axes point up and their mirrors stand in the same directions. Now each move of the first is a move of the second, and the other way round. This is what we mean by "the same list". It is more than the same number. The *kinds* must agree, and so must the way in which the axes and mirrors stand to each other.

::: definition def:knd-point-group (Point group) {lean="none: a definition, with nothing to prove"}
All moves of a molecule together are its **point group**. Two molecules have the same point group when you can hold them so that each move of one is also a move of the other.
:::

We go on to say "box" when we sort, and "group" when we use the name. The word "point" is there because one point stays where it is in every move. Which one? A move only exchanges atoms of one kind. So the middle of all atoms, the mean of their places, is the same before and after. All axes, all mirrors and the centre of a molecule go through this point. That is a help when you search: hold the model at its middle, and every axis runs through your fingers.

Why "group"? The word belongs to mathematics. It says that two moves of the list, one after the other, are again a move of the list. Chapter 4 begins with that.

## The path {#sec:knd-path}

::: figure fig:knd-path {fig=f7-02-one-question-at-a-time width=1}
The six questions. You begin at the top and stop when an arrow leaves the path. At each end stands one molecule from the drawer.
:::

::: proposition prop:knd-questions (Six questions, in this order) {lean="none: that no other box exists is a longer proof, which this volume states and does not give"}
1. *A line?* Do all atoms lie on one line?
2. *A cube?* Are there two or more axes of order three or higher?
3. *Which main axis?* What is the highest order of an axis? If there is no axis at all, look for a mirror, then for a centre, and stop.
4. *Axes across?* Is there a half-turn axis at a right angle to the main axis?
5. *A mirror across?* Is there a mirror at a right angle to the main axis?
6. *A mirror along?* Is there a mirror that contains the main axis?

Every molecule leaves this path at exactly one end.
:::

We state the last sentence and do not prove it. What you can check is that the questions are fair: each has the answer yes or no for each model, or a number that you can find with your fingers. The letters of the name come out on the way. Questions 1 and 2 give special names. Question 3 gives the number, question 4 the capital letter, and questions 5 and 6 the small one.

A path of this kind was printed for chemists in 1968 [@carter1968]. Books draw it in many ways, and the order of the questions is not the same in all of them. The boxes are.

## Questions 1 and 2: send the special ones away {#sec:knd-first}

::: figure fig:knd-line-or-cube {fig=f7-02-line-or-cube-first width=1}
The first two questions. A line fits onto itself after a turn by any angle. A cube has several axes of order three. All other molecules go on to question 3.
:::

*A line.* In $\ce{CO2}$ all atoms lie on one line. You can turn it about this line by any angle, by 1° or by 77°, and nobody can tell. No other molecule can do that. So a line has a list without an end, and it gets a box for itself. One more look is needed: are the two ends alike? @sec:knd-lines has the two names.

*A cube.* Look for two different axes of order three or higher. Methane has four of them, one through each hydrogen atom. If you find two, you will find more, and the molecule fits into a cube, or into a ball of twelve five-sided faces. In the drawer only methane, silane, tetrachloromethane and sulfur hexafluoride are of this kind. They have so many moves that a search for each one would take you all afternoon. So the path sends them away first. @sec:knd-cube counts them.

Why not begin with the main axis? Try it with methane. You find an axis of order three. Then you look for half-turn axes across it, find none, find three mirrors along it, and write down the box of ammonia. Every single step was right, and the result is wrong, because you never asked whether there was a second axis like the first.

## Question 3: the main axis {#sec:knd-main}

::: definition def:knd-main-axis (Main axis) {lean="none: a definition, with nothing to prove"}
The *main axis* of a molecule is its axis of the highest order. The name in most books is **principal axis**. If three half-turn axes stand at right angles and nothing has a higher order, look whether two of them are alike. Then the third one is the main axis. If no two are alike, or all three are, choose any.
:::

Two hints for the hand. An axis goes through an atom, through the middle of a bond, through the middle of a ring, or through the empty middle between atoms. And the order of the axis must divide the number of equal atoms that stand around it. Three equal atoms around a line: try 120°. Six: try 60°, then 120°.

::: figure fig:knd-main-axis {fig=f7-02-find-the-main-axis width=1 interactive=find-the-main-axis}
Five molecules, each with its main axis. The filled sign at the end shows the order. In the last one three half-turn axes compete, and the one along the carbon atoms is different.
:::

The last molecule in @fig:knd-main-axis is allene, $\ce{C3H4}$. It has three carbon atoms in a row, and the two $\ce{CH2}$ groups at its ends stand crosswise. It has three half-turn axes. One runs along the carbon atoms, and an $S_4$ lies on the same line. The other two are across it, and they are like each other. So the first one is the main axis. We come back to allene, because its two other axes are easy to miss.

What if there is no axis? Then ask for a mirror, and then for a centre. Whatever you find, the path ends there. The next section begins with these poor boxes.

::: figure fig:knd-first-question {fig=f7-02-check-first-question width=1}
For the check: six molecules. Which of them leave the path at question 1 or 2?
:::

::: check chk:one-question
1. Which of the molecules in @fig:knd-first-question leave the path at the first question, and which at the second?
2. What is the main axis of $\ce{PF5}$, and what is its order? How many half-turn axes has the molecule?
3. Ethene, $\ce{C2H4}$, is flat. It has three half-turn axes. Where are they? Does it matter which one you call the main axis?
4. A friend finds that ethyne, $\ce{C2H2}$, has the main axis of order 6, "because 60° fits". What would you say?
:::
