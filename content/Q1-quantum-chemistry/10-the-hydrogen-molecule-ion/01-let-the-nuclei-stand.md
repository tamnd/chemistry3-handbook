---
title: Let the nuclei stand
---

Three particles, and all of them move. That is one too many for a pencil. The way out is as old as quantum mechanics, and it starts with the scales.

## A fly between two oxen {#sec:ion-fast-and-slow}

A proton weighs as much as 1836 electrons. Both pull at each other with the same force. So the electron answers this force 1836 times as fast as the proton does.

::: figure fig:ion-fast-and-slow {fig=q1-10-fast-and-slow width=1}
A fly between two slow oxen. While an ox makes one step, the fly has been everywhere between them many times. Below, the same with numbers: one shake of the two protons takes as long as 100 turns of an electron.
:::

Take a fly that buzzes between two oxen on a road (@fig:ion-fast-and-slow). The oxen do not feel where the fly is at this moment. They feel, if anything, how it is spread around them. The fly notices the oxen at every turn, but for the fly they stand still.

Now with numbers. An electron needs about $1.5 \times 10^{-16}$ s for one turn round a proton (Chapter 1). The two protons of $\ce{H2+}$ shake against each other, and the first step of this shaking is 2192 cm⁻¹ by our own calculation. That is a frequency of $6.57 \times 10^{13}$ per second, so one shake takes $1.52 \times 10^{-14}$ s. In this time the electron has made 100 turns.

So we split the work in two.

1. *Nail the protons down* at some distance $R$. Then only the electron moves. Find its lowest energy.
2. *Add the push* of the two protons, which is $1/R$ in hartree when $R$ is in bohr. The sum is one number, $E(R)$.

Then pull out the nails, change $R$ a little, and do it again.

::: definition def:ion-born-oppenheimer (Nuclei that stand) {lean="none: a definition, with nothing to prove"}
In the **Born-Oppenheimer approximation** the nuclei stand still while the wave equation of the electrons is solved. The energy that comes out, together with the push of the nuclei, is a function of the places of the nuclei. For two nuclei it is the **potential energy curve** $E(R)$.
:::

## One curve from many problems {#sec:ion-one-curve}

@fig:ion-curve-from-problems shows how the curve grows. Each point is a problem of its own, solved from the beginning. The molecule itself never stands at one of these points. They are questions that *we* ask: what would it cost to stand here?

::: figure fig:ion-curve-from-problems {fig=q1-10-curve-from-many-problems width=1}
Seven distances, seven problems, seven energies. The line through them is the potential energy curve of $\ce{H2+}$. It has a lowest place at 105.7 pm. On the right it runs to −0.5 hartree, the energy of a hydrogen atom with a bare proton far away.
:::

Read the curve from the right. Far away there is a hydrogen atom and a bare proton: −0.5 $E_\mathrm{h}$. Come closer, and the energy falls. It is lowest at 2.00 bohr, or 105.7 pm. The *depth* there is 2.79 eV, counted from the separate parts. Closer still, the push of the protons wins and the curve goes up like a wall.

For step 2 of our recipe the nuclei are allowed to move again. They move *on* the curve, as a ball rolls in a valley. All that they feel of the electron is the height of $E(R)$. In Chapter 4 a spring stood in the place of this curve. Now you know where the spring comes from.

::: example ex:ion-three-ions (One curve for three ions)
*Does it work?* There is a test. The electron does not feel how heavy a nucleus is. So $\ce{H2+}$, $\ce{HD+}$ and $\ce{D2+}$ must have the *same* curve. What differs is the shaking on it. Heavier nuclei have a smaller zero-point energy (Chapter 4), so more of the depth is left.

*The calculation.* The exact curve has the depth 2.7928 eV. We let the three pairs of nuclei shake on it. A measurement breaks a molecule that shakes, so it finds the depth without the zero-point energy.

| Ion | Zero-point energy, eV | Depth that is left, eV | Value in the NIST WebBook, eV |
| --- | --: | --: | --: |
| $\ce{H2+}$ | 0.1426 | 2.6503 | 2.6507 |
| $\ce{HD+}$ | 0.1236 | 2.6692 | 2.6677 |
| $\ce{D2+}$ | 0.1011 | 2.6917 | 2.6919 |

One curve serves three ions, and it is right to one or two thousandths of an electronvolt [@linstrom2026].
:::

That is also the answer to a question which you may have brought from Volume P1. There the ion had a depth of 2.65 eV and a length of 105.2 pm, and here it has 2.79 eV. Both are right. The 2.65 eV are what you must pay for a molecule that shakes, and the 2.79 eV are the depth of the curve. The lengths, 105.2 pm from the light of the ion and 105.7 pm from the wave equation, differ by half a percent.

What does the picture leave out? Three things, and each has its size.

- *The nuclei drag the electron a little.* That is the thousandth of an electronvolt in the table.
- *Speed and size.* The equation knows no relativity, and the proton is a point.
- *A second curve.* When two curves come close to each other, a slow nucleus can go from one to the other. Then "the" curve has lost its meaning. Volume P5 has such cases, and they are what happens when light breaks a molecule.

::: check chk:let-the-nuclei-stand
1. In a molecule of iodine the nuclei are 126 times as heavy as in $\ce{H2+}$. Is it a better or a worse case for nuclei that stand?
2. The curve of $\ce{H2+}$ goes to −0.5 hartree on the right. What stands at this end, in words?
3. A friend says: "At 200 pm the molecule has the energy −0.55 hartree." In which sense is that right, and what is wrong with it?
4. Why is the depth that a measurement finds for $\ce{D2+}$ larger than for $\ce{H2+}$, although both have one curve?
:::

We have a recipe, and it needs the electron's energy at each distance. Before we ask the exact answer for it, we make a guess with two atoms.
