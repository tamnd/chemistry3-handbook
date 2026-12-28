---
title: Shapes, solvent and fast turns
---

The file for ethanol has nine shieldings, one for each atom. Six of them belong to hydrogen. In an instrument ethanol has three kinds of protons. Where do the other three numbers go?

## Three protons, one line {#sec:irn-methyl}

Look at the CH₃ group in the anti shape of ethanol. One of its protons points away from the oxygen atom, and the other two stand at the sides (@fig:irn-methyl). In the file they have different shieldings, @hinplane ppm for the one and @hside for the other two. So a computed spectrum of a stiff molecule would have two lines for this group.

::: figure fig:irn-methyl {fig=q2-10-methyl-group-has-one-line width=1}
The CH₃ group of ethanol (anti) with the computed shifts of its three protons, B3LYP/6-31G*. The group turns, and each proton visits all three places.
:::

The instrument has one line at 1.25 ppm [@fulmer2010]. The group turns about its bond billions of times in a second (@sec:cnm-turning), and the instrument listens much longer than one turn. In this time each proton has been at each place, and all three have felt the same mean.

::: law law:irn-fast-mean (Nuclei that change places) {evidence=xp:irn-one-methyl-line lean="none: it says when an instrument sees a mean"}
If nuclei change places much faster than the distance of their lines in hertz, the instrument shows one line, at the mean of the places. So take the mean of the *shieldings*, each with the share of time that a nucleus spends at this place.
:::

::: experiment xp:irn-one-methyl-line (One line for three protons)
In the tables of Fulmer and others [@fulmer2010] the CH₃ group of ethanol has a single shift in each solvent, 1.25 ppm in chloroform with heavy hydrogen. The CH₂ group has one at 3.72. No table has two shifts for the protons of one CH₃ group.
:::

How fast is "much faster"? The two lines of the group would stand @hgap ppm apart. In an instrument of 400 MHz this is @hgaphz Hz. The group turns billions of times in this second, so there is room enough. A2 has the slow side of this story, with groups that can be stopped by cold (@sec:exh-slow-middle-fast).

## Two shapes, one line {#sec:irn-shapes}

Now the same rule for the molecule as a whole. Ethanol goes back and forth between the anti shape and the two gauche shapes, and it does so far too fast for the instrument.

::: example ex:irn-two-shapes (The mean over two shapes)
Take the shares as in Chapter 7: each shape counts $e^{-\Delta E/RT}$, and gauche counts twice, because there are two of them. In B3LYP/6-31G* gauche lies @gauchekj kJ/mol @gaucheword anti. Where does the line of the CH₃ carbon stand at 298 K?

<!-- chb:allow U003 the text gives the unit of RT, kJ/mol, after the number -->
*The shares.* $RT = 2.479$ kJ/mol. @shareline

*The mean.* The shifts of the two shapes are @cantich3 and @cgauchech3 ppm. So
$$ \delta = @shareanti\times@cantich3 + @sharegauche\times@cgauchech3 = @cmeanch3 \text{ ppm}. $$

*Look back.* The mean lies between the two, nearer to the shape with the larger share. An error of 2 kJ/mol in the energy would move the shares by much, and the line by @cshift ppm.
:::

@fig:irn-shapes-mean shows the mean for every share, for both carbon atoms.

::: figure fig:irn-shapes-mean {fig=q2-10-mean-over-shapes width=1}
The two carbon atoms of ethanol: the shift of each shape, and the mean for every share of gauche. The dot is the mean of the example. B3LYP/6-31G*.
:::

If you forget the second shape, your error is as large as the distance of the two dots at the ends. For ethanol this is @shapegap ppm at the CH₃ carbon. For a long chain with many shapes it can be larger than everything else.

## The proton that no gas calculation gets right {#sec:irn-oh}

Now take the proton on the oxygen atom of ethanol. @fig:irn-oh has one computed number for it and six measured ones.

::: figure fig:irn-oh {fig=q2-10-oh-is-lost width=1}
The OH proton of ethanol. Open mark: computed for one molecule in empty space, B3LYP/6-31G*, mean of the shapes. Filled marks: measured in six solvents [@fulmer2010].
:::

@ohtext

The calculation is not bad. It answers for a molecule without neighbours. In a solvent that takes hydrogen bonds, the proton sits between two oxygen atoms, and its electrons are pulled away. And with a trace of acid or water it wanders from one molecule to the next, so its line is a mean with the line of water (@sec:exh-mean-place). A solvent as a smooth medium does not repair it, for a hydrogen bond has a direction. You would have to compute ethanol *with* its neighbours.

## Leave these out {#sec:irn-leave-out}

A comparison is only as good as its worst pair. So strike out the pairs that cannot fit before you compute any misfit. Fix the list from what you know about the sample, and never from the misfits. @fig:irn-leave-out is our list.

::: figure fig:irn-leave-out {fig=q2-10-leave-these-out width=1}
What belongs in no comparison, or needs a mean first.
:::

The last sentence is the important one. If you strike out the pairs that *look* bad, any candidate will fit in the end.

::: check chk:irn-how-many-lines
@fig:irn-check-lines-one has three molecules.

1. How many carbon lines does an instrument show for each? The protons of a CH₃ group have one line. How many different shieldings do they have in one stiff shape?
2. For which proton of the three molecules would you not compute a shift at all?
3. In a file the two CH₃ groups of propane have shieldings that differ by 0.02 ppm. What does this tell you?
:::

::: figure fig:irn-check-lines-one {fig=q2-10-check-one-line-or-three width=1}
Propane, propene and acetic acid.
:::
