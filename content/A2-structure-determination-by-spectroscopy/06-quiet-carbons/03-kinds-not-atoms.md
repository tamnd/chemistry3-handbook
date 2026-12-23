---
title: Kinds, Not Atoms
---

Now to the three carbon atoms that seem to be missing. They are not silent. They speak at the same time as others, and with the same note.

## Fold it, turn it {#sec:cnm-fold-turn}

Draw 1,4-dimethylbenzene on thin paper. Fold the paper along the line through the two $\ce{CH3}$ groups. The left half of the ring falls on the right half, atom on atom. Now fold it along the line across. The upper half falls on the lower one (@fig:cnm-mirror).

::: figure fig:cnm-mirror {fig=a2-06-mirror-in-the-ring width=1}
1,4-Dimethylbenzene with its two mirrors. Atoms that fall on each other get the same colour. Eight carbon atoms, three colours.
:::

What does the fold say about the atoms? An atom has a place, and the place has neighbours: near ones, far ones, all of them. When the fold puts one atom on another, both see the same molecule around them. So the electrons around them are the same, the field at both nuclei is the same, and both answer at the same frequency. No instrument can part them, because there is nothing in which they differ.

::: definition def:cnm-equivalent-nuclei (Equivalent nuclei) {lean="none: a definition; what follows from it for rings is counted in Section 6.3"}
Two nuclei of a molecule are **equivalent nuclei** if a turn or a mirror of the molecule brings one to the place of the other. A turn of a part around a single bond counts too, when it is quick. All nuclei that are equivalent to each other form one *kind*.
:::

::: theorem thm:cnm-lines (At most one line for each kind) {lean="none: a statement about a measurement, from the symmetry of the molecule"}
A carbon spectrum without splitting has at most as many lines as the molecule has kinds of carbon atoms.
:::

::: derivation der:cnm-lines (Why at most)
1. *Equivalent atoms give one line.* A turn or a mirror changes nothing in the molecule but the names that we gave to the atoms. So everything around the first nucleus is found again around the second. Both feel the same field, and both have the same frequency.

2. *So a kind gives one line and not more.* With $k$ kinds there are at most $k$ frequencies.

3. *Why not "exactly"?* Two different kinds can have the same shift by chance, or so nearly the same that the instrument shows one line. A line can also be too weak to see. So the number of lines can be smaller than $k$. It cannot be larger.
:::

Look at step 3 again. It makes the clue one-sided. If a file has seven lines, and all seven belong to the substance, then all suspects with fewer than seven kinds are struck out, for certain. A suspect with eight kinds is only in difficulty. Section 6.5 has a molecule to which this happens.

## Three xylenes {#sec:cnm-three-xylenes}

Here is the answer to the prediction. The three dimethylbenzenes have the old name xylene, and paint thinner has them in it. They burn easily and their vapour is harmful, so a bottle of paint thinner stays closed [@pubchem2026]. Their formula is the same, $\ce{C8H10}$, and nearly everything in a table of properties is close.

::: example ex:cnm-xylenes (Counting parts them)
*1,4-Dimethylbenzene.* Two mirrors. The kinds are the two $\ce{CH3}$, the two ring atoms that carry them, and the four others: 3 kinds. Measured: 134.70, 128.92 and 20.98. Three lines.

*1,2-Dimethylbenzene.* One mirror, between the two groups. Everything comes in pairs: $\ce{CH3}$, the atom that carries it, the next one, and the one after that: 4 kinds. Measured: 136.51, 129.58, 125.78 and 19.75. Four lines.

*1,3-Dimethylbenzene.* One mirror, and it goes *through* two atoms of the ring: the one between the groups and the one across. These two stand on the mirror and have no partner. So there are the two $\ce{CH3}$, the two atoms that carry them, one pair, and two single atoms: 5 kinds. Measured: 137.79, 129.91, 128.16, 126.03 and 21.35. Five lines.

*Answer.* The 1,4 one has the fewest, three. And the three substances are parted by 3, 4 and 5. You need no zone, no table and no standard. You need to count.
:::

::: figure fig:cnm-three-xylenes {fig=a2-06-three-xylenes width=1}
Three measured spectra with 4, 5 and 3 lines. The three teeth at 77 belong to the solvent, and the two short grey marks in the middle spectrum to nothing that we know. Measured: records 526, 554 and 834 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley, 500 MHz, in CDCl₃; we took steps of 0.1 ppm and cut the solvent off at the top.
:::

Does it feel odd that the molecule with two mirrors gives *less*? More symmetry means more atoms of one kind, and so fewer lines. A molecule with no symmetry at all has a line for each atom. You can turn the three molecules in @fig:cnm-space and look for their mirrors yourself.

::: figure fig:cnm-space {fig=a2-06-kinds-in-space interactive=kinds-in-space width=1}
The three molecules in space, with each kind of carbon in one colour. In the web edition you can turn them until one half hides the other. Computed shapes, and the colours are those of @fig:cnm-mirror.
:::

## All rings with two groups {#sec:cnm-ring-table}

Rings with two groups are so common that it pays to do the count once and for all. The ring has six atoms. The groups can be equal, as in the xylenes, or different, as in most other molecules (@fig:cnm-ring-table).

::: figure fig:cnm-ring-table {fig=a2-06-ring-pattern-table width=1}
The number of lines that the six ring atoms give. Two equal groups give 3, 4 and 2 lines. Two different groups give 6, 6 and 4. One group gives 4.
:::

Learn one line of this table by heart: *a ring with two different groups opposite each other gives four lines, and two of them stand for two atoms each*. It comes back in nearly every second case of this volume. The proof of the table is @exr:cnm-prove-the-table. In @fig:cnm-count-builder you can build the rings and see the number change.

::: figure fig:cnm-count-builder {fig=a2-06-count-builder interactive=count-builder width=1}
Put groups on a ring, and watch the kinds. In the web edition you can change each corner. Here are four steps of one way: none, one, two and three groups.
:::

## Groups that turn {#sec:cnm-turning}

A drawing is flat and stands still. The molecule does neither. This matters in one place all the time: at a $\ce{CH(CH3)2}$ or a $\ce{C(CH3)3}$ (@fig:cnm-turning).

::: figure fig:cnm-turning {fig=a2-06-turning-group width=1}
Left: the ring with a CH(CH₃)₂ group. The drawing puts one CH₃ up and one down, and the mirror of the molecule brings them together. Right: three CH₃ on one carbon. The drawing shows three directions, and a turn around the bond brings each to the place of the next.
:::

Around a single bond the group turns billions of times in a second. The magnet listens for about a second. So it hears each $\ce{CH3}$ only at the average of all its places, and the average is the same for all three. They are one kind. What happens when a turn is slow is another story, and Chapter 9 tells it.

There is a trap on the other side, too. The *molecule* must have the mirror, and not only one corner of the drawing. In camphor two $\ce{CH3}$ sit on the same carbon atom, and they look like twins. But one of the two other bridges has a C=O and the other has none, so no mirror brings one of them to the other. They are two kinds. In Chapter 12 you will see pairs that look even more alike and are still two.

## Seven and seven {#sec:cnm-ten-and-seven}

Now you can open the envelope with the names. File 1 is 2,4,6-trimethylbenzaldehyde (mesitaldehyde). File 2 is 4-(propan-2-yl)benzaldehyde (cuminaldehyde).

::: example ex:cnm-ten-and-seven (Ten atoms, seven kinds, two ways)
*File 2, 4-(propan-2-yl)benzaldehyde.* A ring with two different groups opposite each other: four kinds for six atoms. The CHO is one more, the CH of the side group another, and its two $\ce{CH3}$ are one kind. That is $4 + 1 + 1 + 1 = 7$ kinds, for $6 + 1 + 1 + 2 = 10$ atoms.

*File 1, 2,4,6-trimethylbenzaldehyde.* The mirror goes through the CHO and through the $\ce{CH3}$ opposite. The ring has four kinds again. The CHO is one more. Two $\ce{CH3}$ beside the CHO are one kind, and the third is a kind of its own: $4 + 1 + 2 = 7$ kinds.

*Which file is which?* Both have seven, so the count is no clue here. Look at the right end of the lists. File 1 has 21.6 and 20.6, both typical for a $\ce{CH3}$ on a ring. File 2 has 34.6 and 23.8, a CH and the $\ce{CH3}$ that sit on it.

*Who was missing?* In file 2 the line at 130.1 stands for two atoms, so does 127.3, and so does 23.8. Three lines with a partner inside: these are the three quiet carbons. In file 1 they hide in 141.6, 130.6 and 20.6.
:::

Chemists write such a line with its number of atoms in brackets: 130.1 (2C). Three views of the same molecule stand side by side in @fig:cnm-three-views.

::: figure fig:cnm-three-views {fig=a2-06-three-views-kinds width=1}
4-Propan-2-ylbenzaldehyde in three views: the lines, the molecule with a colour for each kind, and the count. Lines drawn from the list: Chemotion, [doi:10.14272/wtwbuqjhjguzcy-uhfffaoysa-n/chmo0000595](https://doi.org/10.14272/wtwbuqjhjguzcy-uhfffaoysa-n/chmo0000595), by Simone Gräßle, CC BY 4.0; the list has no heights.
:::

::: check chk:cnm-count-lines
@fig:cnm-check-count has six molecules.

1. How many kinds of carbon atoms has each of them?
2. Which one has as many kinds as atoms, although two of its atoms look like twins?
3. A file has four lines. Which of the six suspects are struck out for certain?
:::

::: figure fig:cnm-check-count {fig=a2-06-check-count-lines width=1}
For the check. Six molecules with their names. Fold and turn them.
:::
