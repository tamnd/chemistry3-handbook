---
title: Two kinds of missing
---

Two people share a small kitchen. Each of them cooks where the other one is not standing at the moment. Nobody has to plan that. Now two people share one bicycle, and one of them has to go north and the other one south. They cannot settle this by stepping aside. They have to decide.

Electrons know both situations. What a determinant leaves out comes in two kinds, and they need two different cures.

## Electrons that dodge {#sec:mis-dodge}

Take helium in its lowest state and find one electron 0.6 bohr above the nucleus. Where is the other one at this moment? @fig:mis-they-dodge has the answer twice.

::: figure fig:mis-they-dodge {fig=q1-14-they-dodge width=1}
The chance for the second electron of helium on a line through the nucleus, when the first one is found at the mark. Broken line: one determinant. Full line: all configurations of a large set. Computed.
:::

The best determinant does not care about the mark. Its curve is as high on the one side of the nucleus as on the other. The better curve is lower on the side of the first electron and higher on the far side. At the mark itself more than a third of the chance is gone. At the same distance on the far side the chance is 14 percent larger. Yet it is the same hill at nearly the same place.

This is dodging. It goes on in each atom and each molecule at every moment, between all pairs. The picture of the determinant is right in outline, and a huge number of tiny changes makes it better. Its cost is what @sec:mis-count-pairs has counted, 1 to 2 eV for each pair.

## Electrons that must decide {#sec:mis-must-decide}

Now pull a hydrogen molecule apart to 6 bohr, four times its length. You find one electron at the left nucleus. Where is the other one?

::: figure fig:mis-they-must-decide {fig=q1-14-they-must-decide width=1}
The same question for $\ce{H2}$ with the nuclei at 6 bohr. One electron is found at the left nucleus. The determinant has the other one here and there with equal chances. In truth it is at the right nucleus.
:::

You know the answer without any calculation: at the *other* nucleus. The determinant says: half here, half there (@fig:mis-they-must-decide). This is not a small fault in a good picture. The picture itself is wrong. In half of all looks it has two electrons at one proton and none at the other, and that costs many electronvolts (@sec:pic-far-away).

The cure is another one, too. It needs no large number of small changes. It needs *one* large change, a second determinant with about the same weight as the first. "Left and right" and "right and left" have to stand in the function side by side.

::: definition def:mis-static-and-dynamic (Dynamic and static correlation) {concept=static-correlation lean="none: names for two situations, with no sharp border"}
What one determinant misses is called

- *dynamic correlation* when one determinant is right in outline, and the rest is made of many configurations with small weights: the electrons dodge;
- **static correlation** when two or more configurations have large weights, because their energies are close together: the electrons have to decide.
:::

The names are not good. Nothing stands still in the second case. But everybody uses them, and you will meet them in every volume that follows.

When does the second kind come? When an empty orbital lies *close above* a filled one. Then a second configuration costs little, and a small coupling mixes much of it in. That happens

- when a bond is pulled, because the bonding and the antibonding orbital approach each other;
- in atoms with nearly equal levels: in beryllium 2p lies close above 2s, and we found that $2\mathrm{s}^2$ has a weight of only about 0.9 and $2\mathrm{p}^2$ about 0.1;
- in many compounds of metals with several d electrons;
- in some excited states, and at the top of some hills in reactions.

So the promise of Chapter 13 is kept. Beryllium misses 1.35 eV more than lithium, for its outer pair, more than an ordinary pair by itself, because two of its configurations lie close together. The outer pair has a comfortable way to keep apart, and the average cloud does not know it.

## You pull the bond {#sec:mis-pull-three}

Between dodging and deciding lies one molecule and one distance. Go from one to the other in @fig:mis-pull-h2-again.

::: figure fig:mis-pull-h2-again {fig=q1-14-pull-h2-again width=1 interactive=pull-h2-again}
You pull $\ce{H2}$ from 1 to 10 bohr. Three energies: one determinant, two configurations with the best orbitals for them, and all configurations of the set. On the right the two shares of the second curve. The set is aug-cc-pVTZ. The printed page shows 3 bohr.
:::

Follow the three curves.

- *At 1.4 bohr* the first curve is 1.1 eV above the third. The second one takes away about 0.5 eV, not even a half. What is left is dodging of other kinds.
- *At 3 bohr* the first curve has gone wrong. The gap is 1.8 eV.
- *At 10 bohr* the second curve and the third are the same, at two atoms. The first one is 6 eV too high.

So two configurations cure the second kind *completely*, and of the first kind they cure a part. The shares say the same (@fig:mis-two-natural-shares). At the length of the bond the second configuration has a share of 1 percent. At 10 bohr both have one half.

::: figure fig:mis-two-natural-shares {fig=q1-14-two-natural-shares width=0.95}
The shares of the two configurations in $\ce{H2}$ against the distance. Below 2 bohr one of them has nearly all. Far away they are equal.
:::

::: example ex:mis-h2-far-apart (Ten bohr)
*The question.* What do one determinant and two configurations give at 10 bohr, with a large set?

*The numbers.* One determinant gives $-0.7676\ E_\mathrm{h}$, and two configurations give $-0.9996\ E_\mathrm{h}$. The set is aug-cc-pVTZ.

*Check them.* Two free hydrogen atoms have $2 \times (-\tfrac12) = -1$. The second number is right to 0.01 eV, and this rest is the fault of the set. The first is too high by $0.2324\ E_\mathrm{h}$, or 6.3 eV. That is more than the whole bond, 4.75 eV.

*Why is it not as bad as in Chapter 11?* There the clouds of the atoms kept their size, and the end was at $-0.71$. In a large set the orbital may choose its form, and it becomes wider, which helps the ions a little. But no form of one orbital makes the ions go away.
:::

## The case of fluorine {#sec:mis-fluorine}

Now the odd line of the table in @sec:mis-does-not-cancel. $\ce{F2}$ has one new pair and misses 3 eV and not 1 or 2. Both kinds are at work.

The bond of fluorine is long and weak, and its antibonding orbital lies low. So the second configuration has a larger share than in $\ce{H2}$ at its length. This is a first touch of deciding. And round the bond sit six lone pairs, three on each atom, crowded together. When the two electrons of the bond are both at one atom for a moment, all the lone pairs there have to make room at once. This is dodging, many times over.

So neither of the cures is enough by itself for this molecule. Two configurations bind it, and too weakly. Many small ones upon a single determinant bind it only when the method is a good one. Many a new method is tested on $\ce{F2}$ first, for this reason.

## Which kind is it? {#sec:mis-which-kind}

@fig:mis-two-kinds-table has the two kinds side by side.

::: figure fig:mis-two-kinds-table {fig=q1-14-two-kinds-table width=1}
The two kinds of what is missing: where you find them, how you see them, and what repairs them.
:::

There is a simple look at a curve that tells much. Pull a bond and compare the calculation with the truth. If the two curves stay side by side, with a gap that hardly changes, the electrons dodge. If they part, the electrons have to decide.

And there is a look at the function: ask the program for the largest weight. If one configuration has 0.9 or more, the determinant was a good start. If the largest has 0.6, no small repair will do.

::: check chk:mis-kind
1. @fig:mis-check-kind has four pairs of curves. For which of them do the electrons have to decide?
2. The ion $\ce{HeH+}$ far apart is He and H⁺. Why does one determinant do well for $\ce{HeH+}$ at every distance?
3. Two electrons of *equal* spin are in two hydrogen atoms far apart. Does one determinant do well here?
4. A program says: largest weight 0.52, next one 0.47. The user goes on with a method that adds many small weights to one determinant. What do you tell him?
:::

::: figure fig:mis-check-kind {fig=q1-14-check-kind width=1}
For question 1. The energy against the distance: full line, all configurations; broken line, one determinant. The zero is the energy of the two pieces far apart. For $\ce{F2}$ the full line is made with coupled clusters. It ends at 3.8 bohr, because farther out this method fails as well. Computed for this book.
:::
