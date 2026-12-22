---
title: Nine numbers from a lamp
---

**A lab on paper.** You need the table, a calculator and squared paper. A program compared our numbers with the pages of the source. No person has done the lab yet.

## The question

A lamp takes one electron out of a molecule. The energy tells you from how deep it came. What is left is an ion, and other people have measured how long the bond is in *this* ion. Put the two numbers side by side, and you can ask each electron what it did for the molecule while it was there. Did it hold the atoms together? Did it push them apart?

::: lab lab:mag-spectra (Nine numbers from a lamp) {kind=data data=ion-lengths}

**The table.** The first column of numbers is the energy that frees one electron. The second is the length of the bond in the ion that is left, when it is at rest. The nitrogen molecule has 109.77 pm before, and the oxygen molecule 120.75 pm. All of them are single values from the collection of the NIST [@huberherzberg2026; @linstrom2026]. The two values of methane have no length, because we found none. The deeper one is from another source [@grell2020].

| Molecule | Line | Energy, eV | Length in the ion, pm |
| --- | --- | --- | --- |
| $\ce{N2}$ | *a* | 15.58 | 111.64 |
| | *b* | 16.70 | 117.49 |
| | *c* | 18.75 | 107.42 |
| $\ce{O2}$ | *d* | 12.07 | 111.64 |
| | *e* | 16.10 | 138.14 |
| | *f* | 17.05 | 140.91 |
| | *g* | 18.17 | 127.96 |
| $\ce{CH4}$ | *h* | 13.6 | |
| | *i* | 22.9 | |

**Your work.**

1. **The change.** For the seven lines with a length, compute by how much the bond gets longer or shorter. Draw a graph: the energy to the right, the change upwards.
2. **Who held, who pushed?** Mark each point: this electron held the atoms together, it pushed them apart, or it did little.
3. **Give the names.** Use @fig:mag-n2-and-o2. Which of the seven electrons came from $\pi^*$, which ones from $\pi$, and which from $\sigma$?
4. **One too many.** The diagram of $\ce{O2}$ has three levels that come from 2p. The table has four numbers. Which two belong together, and how do you see it? Can you think of a reason? (After the electron has left, how many single electrons are there, and how can their spins stand?)
5. **What the bond order does not say.** Write the bond order beside each ion of oxygen. Compare *e* with *g*.
6. **The lamp has an end.** A helium lamp gives 21.2 eV for each photon. How fast can the electrons of each line leave, counted in eV? Which line does the lamp never show?

:::

## Compare

Do the six steps first. Then look at @fig:mag-lab-spectra.

::: figure fig:mag-lab-spectra {fig=p1-12-lab-spectra width=1}
Seven electrons, asked one by one. Upwards: how much longer the bond is after the electron has left.
:::

- **The change.** *a* +1.87, *b* +7.72, *c* −2.35 pm. *d* −9.11, *e* +17.39, *f* +20.16, *g* +7.21 pm.
- **Who held?** *b*, *e*, *f* and *g* held the atoms together. *d* pushed them apart, more than any other. *a* and *c* did little: one held a bit and the other pushed a bit.
- **The names.** *d* is a $\pi^*$ electron. *b*, *e* and *f* are $\pi$ electrons, with the largest growth. *a* and *g* are $\sigma$ electrons from 2p. *c* lies deeper. It comes from the upper of the two orbitals of 2s, which is antibonding, and so the bond gets shorter without it. In our diagram we left the levels of 2s out.
- **One too many.** *e* and *f* belong together. Their lengths are close to each other and far from the rest. Both come from the level $\pi$. The reason is the magnet. $\ce{O2}$ has two single electrons in $\pi^*$, with spins that point the same way. When a $\pi$ electron leaves, its partner is single too. Its spin can stand with the two others or against them, and that makes two ions with two energies. In $\ce{N2}$ no other electron is single, and each level gives one group. So the lamp sees the same thing as the magnet, in a different way. (The $\sigma$ electron splits in two as well. The second number is 20.30 eV, and we left it out.)
- **The bond order.** After *e* or *f* it is 1½. After *g* it is 1½ too. The lengths are 138.1, 140.9 and 128.0 pm. So the count gives the direction, and it does not give the size. A $\pi$ electron does more for this bond than a $\sigma$ electron. The count treats them as equal.
- **The end of the lamp.** The electrons leave with 5.6, 4.5, 2.5, 9.1, 5.1, 4.2, 3.0 and 7.6 eV. For *i* the lamp is 1.7 eV short. Somebody who has only this lamp sees one group of methane, and could believe that the four equal bonds have one energy. To see the second group, you need photons with more energy.

**What have you found?** A diagram is a drawing, and you have tested it with sixteen numbers. It passed when it said *which side*: longer or shorter, single or in pairs. It did not say *how much*. Keep that in mind when you use a bond order.
