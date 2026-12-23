---
title: The Hartree-Fock Method
---

::: figure fig:scf-opening {fig=q1-13-opening-sofa width=1}
Two people move a sofa in a dark room. Neither of them sees the other. Each takes a step, feels where the sofa has gone, and steps again.
:::

Two people carry a sofa through a dark room. The first one would go to the right place at once if she knew where the second one stands. The second one waits for the same news about her. So nobody can begin.

And still they do it. One of them takes a step that is surely wrong. The sofa pushes the other one, who moves too. After five or six steps nothing pushes any more, and both stand still.

The electrons of a molecule set the same puzzle. To know where electron 1 goes, you must know where electron 2 is, because it pushes. To know where electron 2 goes, you must know where electron 1 is. **How does a computer begin?**

It takes a step that is surely wrong. That is the whole idea of this chapter, and most of the numbers that chemists compute for molecules start from it. You will not need a computer. You take a molecule with two electrons and a card with ten numbers, and you go round five times with a pencil. The molecule is a famous one.

::: figure fig:scf-three-views {fig=q1-13-three-views-heh width=1}
The helium hydride ion in three views. You would see a glowing cloud of gas in the sky with one line of its light in the far infrared. The two electrons sit close to the helium and reach over to the hydrogen. And for a calculation the molecule is a card with a few numbers.
:::

The first chemical bond of the universe was between a helium atom and a proton. Astronomers had looked for the ion $\ce{HeH+}$ in the sky for decades. In 2019 a group of them reported it, in a glowing shell of gas around an old star, from one line at 0.149 mm [@gusten2019]. In the laboratory the ion was known since 1925. It has two electrons and no symmetry that would help you. So it is the smallest molecule that shows the method at work.

## Goals

After this chapter you can:

- say what "self-consistent" means, and when to stop a calculation that goes in circles;
- write the energy of an atom as a sum of three kinds of terms;
- compute an overlap, a cost of motion, a pull and a push for two bell curves;
- do all rounds for $\ce{HeH+}$ and for $\ce{H2}$ with a pencil;
- read a level as the price of an electron, and say when this fails;
- read a short program for a molecule line by line.

## Are you ready?

1. Two electrons with equal spin sit in two orbitals. Which term does the energy have that two electrons with opposite spins do not have?
2. You mix two functions that overlap. Which equation gives the best mixture?
3. In helium each electron moves in the cloud of the other one. What does this do to the pull that it feels?
4. Both electrons of $\ce{H2}$ are in one orbital, the sum of two functions. How does the energy come together?

The answers are these. It has the exchange term $-K_{ab}$, which comes from the sign change when two electrons are exchanged (Chapter 6 of this volume). The equation is $\mathsf{HC} = \mathsf{SCE}$, with the table of energies on the left and the table of overlaps on the right (Chapter 7). The pull gets weaker, and the best single function acts as if the charge was 1.69 and not 2 (Chapter 8). And for $\ce{H2}$ you add twice the energy of one electron by itself, then the push of the two electrons, then the push of the two nuclei (Chapter 11). If the second answer is new to you, read Chapter 7 first. A small mathematical start is in @sec:eig-levels.

## Predict

You begin the calculation for $\ce{HeH+}$ with an absurd guess: both electrons sit at the hydrogen, and none is at the helium. Then you go round after round. What will the end look like?

- A: other numbers than with a good guess, since the start was wrong.
- B: the same numbers as with a good guess.
- C: no end, because the numbers run away.

Write down your letter and one reason. @sec:scf-another-start has the answer, and it has a surprise about the number of rounds.
