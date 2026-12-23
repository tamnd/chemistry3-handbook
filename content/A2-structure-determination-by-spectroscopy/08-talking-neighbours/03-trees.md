---
title: Trees
---

## Two kinds of neighbours {#sec:cpl-tree}

Linalool is one of the substances that make lavender smell of lavender. At the end of its chain is a group that chemists call vinyl: $\ce{-CH=CH2}$. The single hydrogen in the middle has two neighbours at the end. Two neighbours, so three lines, 1 to 2 to 1?

The spectrum has *four* lines, and they are nearly equally high. So $n + 1$ has failed. What went wrong? Look at the group (@fig:cpl-vinyl-three). A double bond does not turn. One of the two hydrogens at the end sits on the same side as ours, and the other one sits on the opposite side. They are not equal, and they do not couple with the same step.

::: figure fig:cpl-vinyl-three {fig=a2-08-three-hydrogens-of-vinyl width=1}
The end of the molecule of linalool. The hydrogen X has two neighbours, one on its own side of the double bond and one on the other side. The three pairs have three different steps, in hertz.
:::

With two different neighbours you cannot count heads. You have to ask them one after the other. First take the neighbour with the larger step. It splits the line into two. Then take the other one. It splits *each* of the two into two again. This drawing is called a *tree* (@fig:cpl-tree).

::: figure fig:cpl-tree {fig=a2-08-tree-two-kinds width=1}
A tree. One line, then two branches with the large step, then four with the small step. At the bottom is what the spectrum shows: a doublet of doublets, dd. Computed with 17.4 and 10.8 Hz.
:::

The comb is a *doublet of doublets*, and we write dd. All four lines have the same height, because each has exactly one way: up and up, up and down, down and up, down and down. The two middle cases do not cancel now, because the two steps are not equal.

Does it matter whom you ask first? Try it on paper. Begin with the small step and then take the large one. The four lines at the bottom stand at the same places. The order is only for your eyes, and with the large step first the branches do not cross.

## Climb the tree from below {#sec:cpl-open-a-tree}

In a spectrum you see the bottom of the tree, and you want its top. For four lines this is easy. Number them from the left, 1 to 4.

- From line 1 to line 2 it is the *small* step.
- From line 1 to line 3 it is the *large* step.
- From line 1 to line 4 it is the sum of both. This is a test, because you did not use line 4 yet.

And the gap between lines 2 and 3? It is the difference of the two steps, and it is *no coupling*. Many a reader has written it down as one.

::: example ex:cpl-vinyl (The four lines of linalool)
*The list, at 500 MHz:* 5.9419, 5.9204, 5.9072 and 5.8857 ppm [@bmrb2026].

*The small step.* $(5.9419 - 5.9204) \times 500 = 10.75$ Hz.

*The large step.* $(5.9419 - 5.9072) \times 500 = 17.35$ Hz.

*The test.* The sum is 28.1 Hz. From line 1 to line 4 it is $(5.9419 - 5.8857) \times 500 = 28.1$ Hz. The tree holds.

*What we write.* 5.91 (dd, 17.4 and 10.8 Hz, 1H).

*The partners.* Near 5.22 ppm there is a signal with the step 17.35 Hz, and near 5.07 ppm one with 10.8 Hz. Each has one hydrogen. So the two hydrogens at the end have two different shifts, and each shows one step of our tree. A single step is left over in both: 1.2 Hz. That is the coupling between the two of them, on the same carbon atom. They are not equal, so here a pair on *one* carbon shows its step.
:::

::: figure fig:cpl-linalool-vinyl {fig=a2-08-linalool-vinyl width=1}
The signal of X in linalool, measured, with its tree above it. Measured: record 1138 of the BMRB, by Nesterova, Clos, Stancic, Anderson and Markley, 500 MHz, in CDCl₃ [@bmrb2026]; we cut out one range. The tree is ours.
:::

The last lines of the example need care. In @sec:cpl-own-group you read that a group is silent about itself. This holds for hydrogens that are *equal*. In a $\ce{CH3}$ group they always are, because the group turns. In a $\ce{CH2}$ group they are often equal, and not always. At the end of a double bond, in a ring, or near a carbon with four different groups, the two can differ. Then they have two shifts, and they see each other.

## Four lines become three {#sec:cpl-tree-melts}

What happens when the two steps come closer to each other? Then lines 2 and 3 move together. When the steps are equal, they meet, and their heights add up: 1, 2, 1. The triplet is back. So Pascal is no second law beside the tree. It is the tree of neighbours with equal steps (@fig:cpl-tree-slider).

::: figure fig:cpl-tree-slider {fig=a2-08-tree-slider width=1 interactive=tree-slider}
A tree whose two steps you change. With unequal steps there are four lines, and with equal ones there are three. In between, two lines are so near to each other that the screen shows one broad line. The page shows three positions. Computed.
:::

In between there is a trap. With steps of 8.5 and 8.0 Hz the two middle lines are 0.5 Hz apart, and the line itself is wider than that. You see "a triplet", and it is a doublet of doublets. Is that an error? For most purposes it is not, and people write t. But they should not use it as a clue that the two neighbours are equal.

With more neighbours the tree gets more branches. $n$ neighbours of one kind and $m$ of another give $(n + 1)(m + 1)$ lines, if all steps are different enough. One neighbour of one kind and two of another: a doublet of triplets, dt, with six lines. If the steps are nearly equal, the lines fall on each other, and only $n + m + 1$ are left.

::: example ex:cpl-nine-lines (Seven lines in a list, eight neighbours in the molecule)
3-Methylbutanal is $\ce{(CH3)2CH-CH2-CHO}$. The list of record 1181 has seven lines for the hydrogen of the CH group: 2.247, 2.233, 2.220, 2.207, 2.193, 2.179 and 2.166 ppm [@bmrb2026]. Seven lines, so six neighbours?

*Count in the molecule.* The two $\ce{CH3}$ groups have six hydrogens, and the $\ce{CH2}$ has two. That is *eight*.

*The steps.* The $\ce{CH3}$ signal has a step of 6.7 Hz, and the $\ce{CH2}$ signal has one of 6.9 Hz. The tree has $7 \times 3 = 21$ branches, but the steps are so close that they fall into $8 + 1 = 9$ lines.

*Where are the other two?* The outer lines of nine have the height $1/70$ of the middle one, and that is 1.4 %. In the measured curve we found them at 2.260 and 2.153 ppm, with 3 % and 2 %, because the feet of the large lines add to them. The list had left them out.

*What stays.* A count of lines in a list says "at least so many". It is a clue with one open end.
:::

A small step can be a clue, too. In the same molecule the hydrogen of the CHO group stands at 9.76 ppm as a triplet with a step of only 2.3 Hz. It has two neighbours, those of the $\ce{CH2}$. The $\ce{CH2}$ knows about it. Its signal at 2.30 ppm is a doublet of doublets with 6.9 and 2.3 Hz. So 2.3 Hz stands on both sides, and the two are partners.

::: check chk:cpl-tree
@fig:cpl-check-tree has an empty tree.

1. A hydrogen has one neighbour with a step of 12 Hz and two equal ones with a step of 4 Hz. Draw the tree. How many lines are there, and how high are they?
2. Now both steps are 6 Hz. How many lines are left, and how high are they?
3. Four equally high lines stand at 0, 3, 11 and 14 Hz. What are the two steps?
4. Four equally high lines stand at 0, 3, 11 and 16 Hz. What do you say to that?
:::

::: figure fig:cpl-check-tree {fig=a2-08-check-tree width=1}
For the check. Draw the branches on squared paper. One square is 2 Hz wide.
:::
