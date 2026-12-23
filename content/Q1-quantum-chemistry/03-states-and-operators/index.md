---
title: States and Operators
---

In 1989 Akira Tonomura and four colleagues published a film [@tonomura1989]. It shows electrons that arrive on a screen, one at a time, and each of them had two ways to get there.

A dot lights up near the left edge. Then one in the middle. Then one far to the right. You watch ten, twenty, fifty of them, and you see nothing but dirt. Nobody in the room can say where the next dot will fall. Go away and come back when thousands are there. Now the screen has stripes. Run the film again with new electrons. The dots fall in other places, and the stripes are the same.

::: figure fig:ope-opening-dots-of-electrons {fig=q1-03-opening-dots-of-electrons width=1}
The same screen after 10, 200, 3000 and 50 000 electrons. These dots were drawn by a program from the square of a wave behind two slits. They are not the photographs of the experiment.
:::

You saw a run with 6235 electrons in P1 (@fig:orb-one-dot-at-a-time). There we were content with the stripes. Now look at the dots again. A coin behaves in this way, too: nobody knows the next throw, and everybody knows the count after ten thousand. But a coin has two sides that you can look at before you throw it. What does an electron have before its dot?

This chapter says exactly what the theory knows before the first dot, and what it does not know. It is a chapter with few substances and many small calculations. You have solved the box in Chapter 2, so you own a set of functions that you can ask things. Where is the electron on average? How fast is it? What happens to the cloud in the next femtosecond? For each question we first work out one case by hand. Then we look at what we did, and only then it becomes a rule. At the end there are six rules on one page, and the rest of this volume needs no others.

## Goals

After this chapter you can:

- take an average and a spread from a function, and tell the average from the most probable place;
- say what an operator does, and test whether a function is one of its own functions;
- say why a wave that travels needs complex numbers;
- say when a state stands still and when its cloud moves, and how long one swing takes;
- split a state into parts, and give the chance of each energy;
- say which two things have no sharp value together, and why no better instrument helps.

## Are you ready?

1. The matrix with the rows $(2, 1)$ and $(1, 2)$ acts on the arrow $(1, 1)$. What comes out, and what is special about it?
2. How long is the complex number $\cos 40° + \mathrm{i}\sin 40°$?
3. Ten dice throws gave 1, 1, 2, 3, 3, 4, 5, 5, 6 and 6. What is their mean? Did any throw give it?
4. What is the function of level 2 in a box of 1 nm, and where is its node?

These are the answers. In question 1 it is $(3, 3)$. The arrow only got three times as long, so it is an eigenvector with the eigenvalue 3 (@def:eig-value in F1). In question 2 the length is 1, for each angle (@der:wav-euler in F1). In question 3 the mean is 3.6, and no die can show it. In question 4 it is $\sqrt 2\,\sin 2\pi x$, with $x$ in nanometres, and the node is in the middle, at 0.5 nm (@eq:box-height). If question 1 or 2 was hard, open F1 at @sec:eig-shadows or @sec:wav-which-way first. This chapter does with functions what F1 did with arrows.

## Predict

An electron is in level 2 of a box. You prepare 1000 such boxes and look once into each of them, to see where the electron is. Which average do you find? How many of the 1000 electrons do you find near this average, within one twentieth of the box to each side? Write down two numbers. @sec:ope-average-of-nowhere comes back to them.
