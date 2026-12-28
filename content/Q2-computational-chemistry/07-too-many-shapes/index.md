---
title: Too Many Shapes
---

::: figure fig:cnf-opening {fig=q2-07-opening-two-of-twelve width=1}
A thin beam of cold gas with single molecules of alanine. The microwaves find two shapes. Twelve places stand on the list of the calculation, and ten of them stay empty. Drawing.
:::

Alanine is a small molecule with thirteen atoms. In 2004 a group in Spain wanted to know which shape it has when no neighbour touches it. They shot at the solid with short flashes of a laser, let the vapour run into a cold beam, and listened with microwaves [@blanco2004]. They found lines of two shapes.

A calculation of 2023 has twelve valleys for the same molecule [@barone2023]. In each of them all forces are zero, and each is a proper shape. **Two were seen, and twelve were computed. Where are the other ten?**

There are three possible answers. The calculation can be wrong. The ten can be there, but so rare that nobody hears them. Or something happens to them on the way. You can already guess that a list of energies does not decide this. And there is a question before it: how does anybody know that there are twelve, and not thirteen?

::: figure fig:cnf-three-views {fig=q2-07-three-views-alanine width=1}
Alanine in three views. You see a white powder. In the thin gas each molecule has thirteen atoms and bonds that turn. And in the computer it is a table: one line for each shape, with an energy and a share.
:::

## Goals

After this chapter you can:

- count the shapes that a chain can have, and say which of them are equal;
- plan a search by rule and a search by chance;
- say how probable it is that a shape was missed;
- turn energies into shares, with mirror shapes counted;
- give a property as a mean over shapes;
- say when a difference of 1 kJ/mol decides nothing.

## Are you ready?

1. What do anti and gauche mean for butane, and how many gauche shapes are there?
2. Two states differ by 2.5 kJ/mol. How many molecules are in the upper one at 298 K, for each molecule in the lower one?
3. An optimizer has stopped, and all vibrations are real. What do you know about the shape, and what do you not know?

The answers are these. In anti the two ends of the chain point away from each other, at 180°, and in gauche they are near 60°. There are two gauche shapes, a left one and a right one (@def:trn-conformer). The factor is $\mathrm e^{-2.5/2.479} = 0.36$ (@law:bol-ratio). And you know that it is a valley. You do not know that it is the deepest one, or how many others there are (Chapter 4). If the second answer is new to you, read @sec:trn-shares first.

## Predict

Butane has one anti shape. It has two gauche shapes that are mirror images, and each lies about 2.8 kJ/mol higher. Look at a flask of butane gas at 298 K. Is *more* or *less* than half of it anti?

Write down a number for the share. Then write down how far your number would move if the 2.8 were wrong by 1 kJ/mol. @sec:cnf-sixty has both answers.
