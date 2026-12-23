---
title: The other curve and the true one
---

The difference has been waiting. Two functions went in, so two came out, and the second one has a curve too. In this section we draw it, and then we put the exact curves on top of ours. No other molecule in this volume will let us do that.

## The curve that only rises {#sec:ion-the-other-curve}

::: figure fig:ion-both-curves {fig=q1-10-curve-that-only-rises width=1}
Both states along the distance. Full lines: exact. Dashed lines: two unchanged functions. The upper curve has no valley, so an ion in this state falls apart.
:::

An ion on the upper curve of @fig:ion-both-curves is in trouble. Wherever the protons stand, the curve goes down to the outside. So they fly apart, and one of them takes the electron along.

How does an ion get there? With light. The electron answers so fast that the protons stand still meanwhile, and on the paper the ion jumps straight up. At 2 bohr the step is 0.435 hartree or 11.8 eV. This is light of 105 nm, far in the ultraviolet. The ion is taken apart by it, although 2.65 eV would have been enough. The rest goes into the speed of the two parts.

::: figure fig:ion-up-and-down {fig=q1-10-more-up-than-down width=0.95}
Shifts against the separate atom and proton, at 2 bohr. Left: two unchanged functions. Right: exact. In both cases the upper level is farther from the line than the lower one.
:::

Now to @rem:ion-antibonding. It came out of a guess, so let the exact numbers judge it. At 2 bohr the lower level is 0.103 hartree *below* the free atom and the upper one 0.332 *above* it (@fig:ion-up-and-down). Up is three times as much as down. The remark holds, and it was more than an accident of our two functions.

For those who like to look closely: the upper exact curve is not free of every valley. Near 12.5 bohr it lies 0.0017 eV below its end on the right. The proton far away makes the atom lean over a little (Chapter 9), and this pulls. The pull is there in the lower state as well. It is more than a thousand times smaller than the bond, and you do not see it at the scale of the drawing.

## What the guess misses {#sec:ion-what-is-missing}

Where does the exact curve come from? Nobody can write it as one short formula. But with one electron and two centres the wave equation falls apart into two equations with one unknown each, along the ellipses and across them. Øyvind Burrau solved it in 1927, a year after Schrödinger's equation [@burrau1927]. The program in our data folder does the same sum in a second (@lab:ion-the-true-curve).

| | Best distance, pm | Depth, eV |
| --- | --: | --: |
| two unchanged functions | 131.9 | 1.76 |
| both with their best size | 106.0 | 2.35 |
| the same, and each may lean (at 2 bohr) | | 2.73 |
| exact | 105.7 | 2.79 |

The size repairs the distance. What is still missing in the depth? @fig:ion-missing answers with a map.

::: figure fig:ion-missing {fig=q1-10-what-the-guess-misses width=1}
Exact density minus the density of the sum with its best size, at 2 bohr. Full lines, purple: the exact cloud has more. Dashed lines, grey: it has less.
:::

The exact cloud has more *between* the protons, and it has less at each proton and behind it. Our atoms are round, whatever size we give them. In the molecule they are not. Each of them leans towards the other proton.

You know from Chapter 9 how a round function learns to lean: mix in some 2p. We give each atom one p function that points along the line and let the variational principle choose how much. It takes about an eighth as much of the p pair as of the s pair, and the depth goes to 2.73 eV. *That is the last piece.* The difference to the exact 2.79 eV is two percent, and more functions would close it.

So the guess with two atoms was not wrong in its idea. It gave us the bond, the second state and the reason. It had two faults: the wrong size, and no way to lean. Larger molecules are computed like this every day. You start with functions of atoms, and you add more of them until nothing changes (Chapter 14).

## One electron can hold carbon too {#sec:ion-one-electron-bonds}

Is $\ce{H2+}$ a freak, or can a bond with *one* electron hold larger things together? For most pairs of atoms there is no reason against it. But one electron saves less than two, and the molecule usually finds a better partner before anybody can look at it.

::: figure fig:ion-carbon-one-electron {fig=q1-10-one-electron-between-carbons width=1}
Three distances between two carbon atoms, in one scale: an ordinary bond with two electrons, the bond with one electron from 2024, and two layers of graphite that only touch. The dots are electrons of the bond. The rest of the molecule is left out.
:::

In 2024 a group in Sapporo published a crystal in which two carbon atoms are held by one electron [@shimajiri2024]. They began with a molecule whose carbon-carbon bond was already stretched, and took one electron out of it. X-rays found the two atoms 292.1 pm apart, at 100 K. An ordinary single bond has 154 pm. In graphite the layers do not share electrons, and they lie 335 pm apart [@handbookgraphite] (@fig:ion-carbon-one-electron). So 292 pm could be a weak bond or a tight squeeze. That is why the distance was not enough. The group also looked at how the pair swings, by the light that it scatters, and compared it with a calculation. According to their summary such a bond had been postulated nearly a hundred years before. (We could read the summary of the paper and not the paper itself.)

::: figure fig:ion-check-exact {fig=q1-10-check-exact width=1}
For question 1 of the check. Three curves of one ion, without names.
:::

::: check chk:the-other-curve-and-the-true-one
1. In @fig:ion-check-exact one curve is exact, one belongs to two unchanged functions, and one was drawn by somebody who made a mistake. Which is which, and how do you know without computing anything?
2. Light lifts an ion at 2 bohr to the upper curve. The upper level there is 0.332 hartree above the separate parts. How many electronvolts do the two parts carry away together?
3. Our best sum has the right distance to a third of a picometre, and it still misses 0.44 eV. What does it say about judging a guess by *one* number?
4. Why did the carbon atoms of 2024 need a molecule around them, and not a tube with thin gas?
:::

One electron, and we know it all. The next chapter adds a second electron, and with it a quarrel that lasted for decades.
