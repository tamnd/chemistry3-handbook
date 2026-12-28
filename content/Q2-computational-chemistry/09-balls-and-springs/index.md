---
title: Balls and Springs
---

You put 108 balls into a box, in good order, and give each of them a small push. No ball has a brain, and no rule says "be a liquid". There is only one rule: each pair pulls when it is a little apart, and pushes when it is too near. You wait ten picoseconds. In this time light goes three millimetres. What do you find in the box?

::: figure fig:spr-opening {fig=q2-09-opening-108-balls width=1}
The same 108 balls, computed. Left: the start, on the places of a crystal. Right: ten picoseconds later. Between the two pictures there is nothing but the rule for a pair, asked again and again.
:::

The good order of @fig:spr-opening is gone. If you count the neighbours of a ball, you find about twelve near it, then a gap, then a second shell. Chapter 11 of P6 had a curve like this from *measured* argon. So a rule with two numbers in it has made something that looks like a liquid.

There are no electrons in this box. In the chapters before this one a program looked for the energy of the electrons at each shape. Here somebody has drawn the curve beforehand, and the balls follow it. This makes the computation about a million times cheaper. It also takes something away, and a good part of this chapter is about what is lost.

::: figure fig:spr-three-views {fig=q2-09-three-views-liquid-argon width=1}
Three views of the same thing. Left: a cold liquid in a glass vessel, drawn. Middle: some of its atoms as balls at one moment, drawn. Right: the energy of two balls against their distance, the pair curve of argon from P6, Chapter 10.
:::

What you see in the glass, what the balls do and what the rule says are three things (@fig:spr-three-views). The computer works only with the third one. It gives you the second, and you compare it with the first. Do not mix them up: *a ball is not an atom, and a spring is not a bond.* Both are fits, and a fit is good where it was fitted.

## Goals

After this chapter you can:

- name the terms of a force field, and say what each of them costs in a shape;
- fit the twist of a bond to a computed curve;
- say why a spring between two atoms can never show a reaction;
- move two balls by hand, one step at a time;
- choose a time step, and show that it is short enough;
- compare a small box with a measured liquid, and say why this is only a beginning.

## Are you ready?

1. You know the energy of a ball at each place. How do you get the force on it?
2. How does the energy of two argon atoms depend on their distance?
3. What does it mean that $g(r)$ of a liquid is 3 at some distance?
4. A program goes forward in time by short steps. What happens when the steps are too long?
5. A program uses random numbers and a seed. What do you get when you run it again with the same seed?
6. In which two shapes does butane rest, and which one is lower?

The answers: the force is the slope with a minus sign, so it points downhill (Chapter 4). A steep wall, then a valley, then nearly zero (@def:vir-pair-potential, @eq:vir-smooth). There are three times as many atoms as chance would put there (@def:rdf-g, @sec:rdf-read). A small error is thrown back larger each time, until the run breaks (@der:mny-longest-step). The same numbers again (@def:rnd-seed). Anti and gauche, and anti is lower (@fig:trn-butane-curve).

## Predict

The balls move in short steps. After each step a program adds up the energy of the pairs and the energy of the motion. Nobody touches the box, so the sum should stay the same. It does not stay the same to the last digit, because each step makes a small error. Now you make the step twice as long. Does the error of the sum stay, become twice as large, or four times as large? Write down your answer with a reason. Section 5 has the count.
