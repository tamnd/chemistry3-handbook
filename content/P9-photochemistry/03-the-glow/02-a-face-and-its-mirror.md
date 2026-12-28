---
title: A Face and Its Mirror
---

Suppose somebody shows you the absorption of a dye and covers the other half of the sheet with a hand. Under the hand is the glow. Can you draw it without looking?

Often you can. And what you need for it is the picture of the two valleys from the last section, with the rungs drawn in.

## Rungs above, rungs below {#sec:glo-rungs}

A cold molecule starts from *one* rung, the lowest one of S₀. The light can lift it to any rung of S₁: to the lowest, to the first above it, to the second. So the absorption is a row of lines. The first line has the energy of the distance between the two lowest rungs. Each further line needs one step more. The row goes from there to *higher* energy, that is to the blue.

After the cooling the molecule sits again on one rung, the lowest one of S₁. From there it can fall to any rung of S₀. If it falls to the lowest, the photon has the full distance. If it falls to the first rung above it, one step stays behind, and the photon is smaller by this step. So the glow is a row of lines as well, and it goes from the same place to *lower* energy, that is to the red.

::: figure fig:glo-rungs {fig=p9-03-rungs-above-and-below width=1}
Four lines up, four lines down. Both rows begin at the distance of the two lowest rungs, $E_{00}$. The way up goes to the blue in steps of the upper valley, and the way down goes to the red in steps of the lower valley. A model with the step 1,200 cm⁻¹ and strengths for two equal springs.
:::

The distance between the two lowest rungs has a name of its own, $E_{00}$. We give it for a mole, in kJ/mol. It is the energy that the molecule has when it rests in S₁, and Chapter 8 will need it again and again.

Now the heights. How strong a line is depends on the overlap of the cloud of the nuclei at the start with the cloud at the end (@law:fcp-overlap). For the second line up it is the overlap of "lowest rung below" with "first rung above it, in the upper valley". For the second line down it is "lowest rung above" with "first rung in the lower valley". If the two valleys have the same shape, and one is only pushed to the side, these two overlaps are *equal*. It is the same pair of clouds, seen once from the left and once from the right. The square of the overlap does not know left from right.

So the two rows have equal steps and equal heights, one to the blue and one to the red. That is what a mirror does.

::: definition def:glo-mirror-image (Mirror image) {lean="none: a rule with conditions, tested in the text on three proteins"}
The glow of a molecule is often the **mirror image** of its absorption, on an axis of energy, with the mirror at $E_{00}$. The *mirror-image rule* holds when the two valleys have nearly the same shape, when the molecule keeps its form while it waits, and when one single state absorbs and shines.
:::

Do the valleys have the same shape? For a large dye it is close. One electron of a great many has moved, and it has moved over many bonds. Each bond feels it only a little. In a small molecule such as iodine one electron is a large share, and the steps are 126 cm⁻¹ above and 215 below [@huberherzberg2026]. There the mirror is bent.

## Three proteins on the test bench {#sec:glo-three-proteins}

::: figure fig:glo-three-proteins {fig=p9-03-three-proteins-in-and-out width=1}
The way in (thin) and the way out (thick) for three proteins. Each curve has its highest point at 1. The curves are measured [@fpbasespectra2026]. The axis is even in wavenumbers, so that a mirror is a mirror.
:::

Look at @fig:glo-three-proteins with the rule in your head. The blue one is the best teacher, for it has two hills on each side. On the way in they stand at 454 and 435 nm, on the way out at 475 and 502 nm. Two hills, two hills. The steps are 963 cm⁻¹ above and 1,132 cm⁻¹ below. They are not equal, but they are of one kind, and that is about the step of a stretching bond in a ring.

::: example ex:glo-fold-line (Three ways to the fold)
*The question.* Where is $E_{00}$ of the blue protein?

*Way 1, the inner pair.* The hills at 454 and 475 nm are the first lines of both rows. In wavenumbers they are 22,026 and 21,053. The middle is 21,540, and this is 464.3 nm.

*Way 2, the outer pair.* 435 and 502 nm are 22,989 and 19,920. The middle is 21,454, and this is 466.1 nm.

*Way 3, the crossing.* Draw both curves with the same height. They cross at 464.9 nm.

*Look back.* Three ways, and they differ by less than 2 nm. With 465 nm, $E_{00} = 119{,}627/465 = 257$ kJ/mol. A chemist would now ask why the inner pair does not lie on *one* place, as in @fig:glo-rungs. The first line up and the first line down should be the same line. Here they are 974 cm⁻¹ apart. Something settles while the molecule waits, besides the fine rungs, and in Section 5 you will meet it.
:::

Notice what happened to the Stokes shift. It is measured from top to top. In this protein the *second* hill is the tallest on the way in, and the *first* is the tallest on the way out. So its large shift of 1,944 cm⁻¹ contains one whole step that would vanish if the first hill were a little taller. The number in the table is right, and it says less than it seems to.

## Fold the paper {#sec:glo-fold}

Here is a test that needs no numbers. Draw both curves on an axis of wavenumbers, and fold the paper along the crossing. If the rule holds, the curves fall on each other.

::: figure fig:glo-fold {fig=p9-03-fold-the-paper width=1 interactive=fold-the-paper}
The glow of the yellow and of the blue protein, folded over on the way in. The curves are measured [@fpbasespectra2026]. The yellow one fits well, down to its shoulder. The blue one fits in the place of its hills and not in their heights, and beyond 24,000 cm⁻¹ the way in is much stronger than the folded glow. In the reader you move the fold line.
:::

The yellow protein is nearly perfect. The top, the shoulder, even the slope come out right. The blue one has its hills in the right places, but not with the right heights. And at 400 nm the way in is still strong, where the folded glow has almost ended. Nobody should be surprised. The rule assumed two equal springs, one kind of step and a molecule that keeps still. A dye has dozens of ways to shake.

*Always fold on an axis of energy.* On an axis of nanometres a true mirror image looks crooked, because the same step is wider in the red.

## Where the mirror breaks {#sec:glo-mirror-breaks}

A rule is most useful where it fails, because then it tells you that something has happened. Look at @fig:glo-mirror-breaks.

::: figure fig:glo-mirror-breaks {fig=p9-03-where-the-mirror-breaks width=1}
Four reasons for a broken mirror. Sketches, not measured. In each of them the thin curve is the way in and the thick curve the way out.
:::

*The molecule changes its shape.* If two rings are twisted against each other in S₀ and lie flat in S₁, the lower valley and the upper one do not look alike. Often the way in is a smooth hill, and the glow has fine steps.

*Two states absorb and one shines.* The way in shows a second band further to the blue. The glow has no partner for it. The next section is about this case.

*Something leaves.* The green protein of the jellyfish itself takes most light near 395 nm and glows near 509 nm [@wikipediagfp2026]. That is more than 5,000 cm⁻¹, far too much for two coolings. While the molecule waits, its dye gives a proton to a neighbour in the barrel, and it is another substance that shines [@tang2018]. Chapter 8 tells you why an excited molecule gives protons away so easily. In the changed protein EGFP the best light going in is at 488 nm, and the way back is short again.

*A second molecule joins.* An excited molecule can lie down on another one of its kind. The pair shines with a broad band without steps, much further to the red. This needs a crowd, so the band vanishes when the solution is thinned.

::: figure fig:glo-check-glow {fig=p9-03-check-draw-the-glow width=1}
For @chk:glo-which-glow. The way in of an invented dye, and three curves that could be its glow.
:::

::: check chk:glo-which-glow
1. The upper curve in @fig:glo-check-glow is the absorption of a dye. Which of the three curves below is its glow, if the mirror-image rule holds?
2. Why can the other two not be right?
3. Read $E_{00}$ from the figure, as a wavenumber and for a mole.
:::
