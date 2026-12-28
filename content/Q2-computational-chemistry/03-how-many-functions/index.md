---
title: How Many Functions?
---

::: figure fig:bas-opening {fig=q2-03-opening-cup-from-squares width=1}
One cup in four pictures, made from 7, 24, 58 and 115 squares. Under each picture stand the energy and the dipole moment of one water molecule, computed with the same number of functions. The method is HF, the sets are STO-3G, cc-pVDZ, cc-pVTZ and cc-pVQZ. Computed here.
:::

A photograph of a cup was cut into 7 squares, and each square got one shade of grey. Would you know that it is a cup? With 24 squares, perhaps. With 58 you are sure. There is also a word on the cup. **From how many squares on can you read it?**

You cannot read it in any of the four pictures of @fig:bas-opening. And this is not because the last picture is bad. If the question is "cup or plate?", it is good enough. If the question is "which word?", it is not. A picture is not good or bad by itself. It is good enough *for a question*.

A molecule in a computer is also a picture made of pieces. The pieces are functions around the atoms, and their number stands behind the slash in the name of the method. Under the four pictures you see two results for water. The energy goes down with every step, and it seems to come to rest. The dipole moment does something else.

::: figure fig:bas-three-views {fig=q2-03-three-views-water width=1}
Water in three views. You see a drop. It is made of molecules with three atoms. And in the computer one electron pair of such a molecule is a sum of functions that sit on the atoms.
:::

## Goals

After this chapter you can:

- count the functions of a molecule in five named sets;
- say what each letter, number and star in the name of a set adds;
- say which functions an ion, a dipole moment or a pair of molecules needs;
- show with a small table that a set is large enough for your question;
- find the energy that two molecules borrow from each other, and take it off;
- take two steps of a ladder and estimate where it ends.

## Are you ready?

1. You mix two given functions and look for the best mixture. What does "best" mean, and can the best mixture have an energy that is too low?
2. You add a third function to the two. Can the best energy go up?
3. Why do programs use bell curves and not the functions of the hydrogen atom?
4. In "MP2/cc-pVTZ", which part is about the electrons, and which part is about the functions?

The answers are these. The best mixture has the lowest energy, and it never lies under the true one (@law:gue-variational). It cannot go up, because the old mixture is still allowed (@thm:gue-more-functions). The product of two bell curves on two atoms is one bell curve again, and so each integral has a short formula (@sec:scf-three-bells). MP2 says how the electrons feel each other, and cc-pVTZ names the functions (@def:lev-level). If the second answer is new to you, read @sec:gue-more-functions first.

## Predict

You compute water with 7 functions, then with 13, 18, 24, 58 and 115. The energy falls at every step. What does the dipole moment do?

- A: it rises at every step;
- B: it falls at every step;
- C: it goes up and down before it comes to rest.

And where does it come to rest: at the measured value of 1.855 D, or somewhere else? Write down your letter and your guess. @sec:bas-ladder-dipole has the answer.
