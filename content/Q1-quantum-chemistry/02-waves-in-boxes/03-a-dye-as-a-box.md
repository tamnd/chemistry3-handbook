---
title: A dye as a box
---

Now to the four glasses. We need two things: how long the box is, and how many electrons are in it. Both are in the formula of the molecule.

## The chain and its electrons {#sec:box-chain}

Each of the four molecules is an ion with one positive charge. You can draw it with the charge on the left nitrogen, or with the charge on the right one. In one drawing the double bonds are where the single bonds are in the other. Both drawings are equally good, so neither is the truth. Each bond of the chain lies in the middle between a single and a double bond, like the bonds of benzene, and Kuhn gave it the same length, 139 pm [@kuhn1949].

This is why the box has a flat floor. No bond of the chain is better than the next one, and an electron has no reason to prefer one place to another. Remember this when you meet a chain that has two kinds of bonds (@exr:box-gap-that-stays).

::: figure fig:box-chain-of-a-cyanine {fig=q1-02-chain-of-a-cyanine width=1}
The chains of the four dyes, from one nitrogen to the other. Each carbon atom of the chain gives one electron to the common cloud, and the two nitrogens give three together. The sulfur atoms and the rings at the ends are left out. The box reaches one bond farther than the nitrogens on each side.
:::

Count the first dye (@fig:box-chain-of-a-cyanine). Between the nitrogens lie three carbons, each with one electron for the cloud. The two nitrogens give three together, because one electron is missing. That makes $N = 6$. From nitrogen to nitrogen there are four bonds. Kuhn let the box go one bond farther on each side, since the pull on the electron does not stop right at the last nucleus. So the box has six bonds, too. Each longer dye adds two carbons, and so two electrons and two bonds. In each of the four, *the number of electrons is the number of bonds*:
$$ L = N \times 139\ \mathrm{pm}, \qquad N = 6, 8, 10, 12. $$ {#eq:box-dye-length}

## The smallest jump {#sec:box-jump}

Two electrons fit into each level (@sec:orb-two-in-one in P1). $N$ electrons fill the levels 1 to $N/2$. The smallest jump goes from there to the next level (@fig:box-two-in-each-level).

::: figure fig:box-two-in-each-level {fig=q1-02-two-in-each-level width=0.9}
The electrons of the first and of the last dye in the levels of their boxes, on one scale of energy. The arrow is the smallest jump. In the longer box more levels are full, and still the jump is less than half as large.
:::

The squares make this easy. With @eq:box-levels the jump is
$$ \Delta E = \frac{h^2}{8m_\mathrm{e}L^2}\left[\left(\frac N2 + 1\right)^2 - \left(\frac N2\right)^2\right] = \frac{h^2}{8m_\mathrm{e}L^2}\,(N + 1). $$ {#eq:box-gap}

Two things fight here. More electrons climb to higher levels, where the steps are longer. A longer box makes all steps shorter. The length wins, because it is squared. So the longer chain asks for a smaller photon, and that is redder light.

With $L$ from @eq:box-dye-length and the wavelength $\lambda = hc/\Delta E$ of the photon, all constants come together in one length:
$$ \lambda = \frac{8m_\mathrm{e}c\,(139\ \mathrm{pm})^2}{h}\;\frac{N^2}{N + 1} = 63.7\ \mathrm{nm} \times \frac{N^2}{N+1}. $$ {#eq:box-kuhn}

::: example ex:box-four-dyes (Four dyes, no free number)
For the first dye $N = 6$, so
$$ \lambda = \qty{63.7}{nm} \times \frac{6^2}{6 + 1} = \qty{328}{nm}. $$
In the same way the others get 453, 579 and 706 nm. Here they are beside the measured ones [@lakehead2013, Table 7.1].

| Carbons between the nitrogens | $N$ | $L$, nm | Computed, nm | Measured, nm | Missing, nm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 6 | 0.834 | 328 | 423 | 95 |
| 5 | 8 | 1.112 | 453 | 557 | 104 |
| 7 | 10 | 1.390 | 579 | 650 | 71 |
| 9 | 12 | 1.668 | 706 | 758 | 52 |

Nothing was adjusted. The length came from a table of bonds, and $N$ from counting.
:::

::: figure fig:box-gap-against-length {fig=q1-02-gap-against-length width=0.9}
The energy of the photon against the length of the chain. Dots: measured. Line: @eq:box-gap, computed. Both fall in the same way, and the line lies too high.
:::

What do you make of such a table? The first look is a disappointment. Every number is wrong, and the first dye should be colourless, if we believe the box. The second look is better. The order is right. The step for two more carbons is 126 nm in the model and, on average, 112 nm in the glasses. A theory that knows the mass of the electron and the length of a bond, and nothing about dyes, gets the colour of a dye to about one fifth.

## The colour that is left {#sec:box-colour-left}

A dye does not shine in the light that it takes. You see the rest (@fig:box-colour-taken-colour-seen). The first dye takes violet at 423 nm out of white light, and what is left looks yellow. The second one takes green, and red and blue are left: purple. The third takes red and looks blue-green. The fourth takes its light where your eye is nearly blind, so it looks pale.

::: figure fig:box-colour-taken-colour-seen {fig=q1-02-colour-taken-colour-seen width=0.95}
Which light the four dyes take out, and which colour is left for your eye. The bands are drawn with one invented width. Only their centres are measured.
:::

So "a longer chain looks redder" is wrong, and "a longer chain *takes* redder light" is right. The colour in the glass walks the other way round: yellow, purple, blue-green. @fig:box-three-views-dye has the whole story of one glass on one line.

::: figure fig:box-three-views-dye {fig=q1-02-three-views-dye width=1}
The second dye in three views. Left, the colour in the glass. Middle, the chain with its cloud. Right, eight electrons in the levels of a box of 1.11 nm. The jump of 2.74 eV is what the box gives. The green light that the real dye takes has 2.23 eV.
:::

## Where the box fails {#sec:box-fails}

All four errors have the same sign. The computed jump is too large, so the box is too short, or something else helps the electron. There are three suspects.

*The walls.* No molecule has hard walls. The next section shows that a wave leaks into a soft wall. Then the box acts as if it were longer.

*The ends.* The benzene rings at the ends are soft clouds, too. Kuhn knew this. For these four dyes he made the box longer by a constant piece [@kuhn1949, footnote f]. How long is this piece? That is the data lab (@lab:box-the-dyes-of-kuhn).

*The other electrons.* Six or twelve electrons share the box, and they push each other. The model does as if each one were by itself. This is its worst lie, and a longer box does not repair it. If only the ends were wrong, one extra length would mend all four dyes. @fig:box-where-the-box-fails shows that it does not.

::: figure fig:box-where-the-box-fails {fig=q1-02-where-the-box-fails width=0.9}
Computed wavelength minus measured one for the four dyes. Filled marks: the box of Kuhn. Open marks: a box that is 95 pm longer, fitted to all four. The errors get small, but a slope stays.
:::

A model that fails in a regular way is worth more than one that fits by luck. The slope in the figure is a message about the electrons. How much electrons push each other is the subject of Chapters 8 and 13.

::: check chk:box-dye
1. A dye of this family would have eleven carbons between the nitrogens. What does @eq:box-kuhn give? Then look at the four errors, and guess where the true dye takes its light (@fig:box-check-fifth-dye).
2. Take one electron away from the first dye. Which jumps are now possible with less energy than before?
3. Why does the box get two electrons more and not one when the chain gets two carbons more?
4. A friend stretches the box to 1.1 times its length to repair the first dye. By which factor does the wavelength change?
:::

::: figure fig:box-check-fifth-dye {fig=q1-02-check-fifth-dye width=0.85}
For the first question. The four dyes, computed and measured, and an empty place for a fifth one.
:::
