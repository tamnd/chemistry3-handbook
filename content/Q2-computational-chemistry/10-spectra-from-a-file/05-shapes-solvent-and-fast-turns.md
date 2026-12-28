---
title: Shapes, solvent and fast turns
---

The file for ethanol has nine shieldings, one for each atom. Six of them belong to hydrogen. In an instrument ethanol has three kinds of protons. Where do the other three numbers go?

## Three protons, one line {#sec:irn-methyl}

Look at the CH₃ group in the anti shape of ethanol. One of its protons points away from the oxygen atom, and the other two stand at the sides. These are two different places in the molecule, so a file has two different shieldings for them. A computed spectrum of a stiff molecule would have two lines for this group. (Our own numbers for them are still to come, @rem:irn-shifts-to-come.)

The instrument has one line at 1.25 ppm [@fulmer2010]. The group turns about its bond billions of times in a second (@sec:cnm-turning), and the instrument listens much longer than one turn. In this time each proton has been at each place, and all three have felt the same mean.

::: law law:irn-fast-mean (Nuclei that change places) {evidence=xp:irn-one-methyl-line lean="none: it says when an instrument sees a mean"}
If nuclei change places much faster than the distance of their lines in hertz, the instrument shows one line, at the mean of the places. So take the mean of the *shieldings*, each with the share of time that a nucleus spends at this place.
:::

::: experiment xp:irn-one-methyl-line (One line for three protons)
In the tables of Fulmer and others [@fulmer2010] the CH₃ group of ethanol has a single shift in each solvent, 1.25 ppm in chloroform with heavy hydrogen. The CH₂ group has one at 3.72. No table has two shifts for the protons of one CH₃ group.
:::

How fast is "much faster"? Say that the two lines of the group would stand 1 ppm apart. In an instrument of 400 MHz this is 400 Hz. The group turns billions of times in this second, so there is room enough. A2 has the slow side of this story, with groups that can be stopped by cold (@sec:exh-slow-middle-fast).

## Two shapes, one line {#sec:irn-shapes}

Now the same rule for the molecule as a whole. Ethanol goes back and forth between the anti shape and the two gauche shapes, and it does so far too fast for the instrument.

::: example ex:irn-two-shapes (The mean over two shapes)
Take the shares as in Chapter 7: each shape counts $e^{-\Delta E/RT}$, and gauche counts twice, because there are two of them. *Say* that gauche lies 2 kJ/mol above anti. (This is a number for the exercise. Computed ones lie between 0.3 and 0.7, see @sec:irn-candidates.) Where does the line of the CH₃ carbon stand at 298 K?

<!-- chb:allow U003 the text gives the unit of RT, kJ/mol, after the number -->
*The shares.* $RT = 2.478$ kJ/mol. Each gauche shape counts $e^{-2/2.478} = 0.446$, and both together 0.892. So anti has the share $1/1.892 = 0.53$, and gauche has 0.47.

*The mean.* Call the shifts of the two shapes $\delta_\mathrm a$ and $\delta_\mathrm g$. Then
$$ \delta = \qty{0.53}{}\,\delta_\mathrm a + \qty{0.47}{}\,\delta_\mathrm g . $$ {#eq:irn-shape-mean}

*Look back.* The line stands almost in the middle between the two. If both shapes had the same energy, gauche would have 2/3. So an error of 2 kJ/mol in the energy moves the line by $0.67-0.47 = 0.20$ of the distance between the two shifts.
:::

If you forget the second shape, your error is up to the whole distance between the two shifts. For a long chain with many shapes it can be larger than everything else.

## The proton that no gas calculation gets right {#sec:irn-oh}

Now take the proton on the oxygen atom of ethanol. @fig:irn-oh has six measured numbers for it.

::: figure fig:irn-oh {fig=q2-10-oh-is-lost width=1}
The OH proton of ethanol, measured in six solvents [@fulmer2010]. The substance is the same in all six rows.
:::

The same proton has shifts from 0.50 to 4.63 ppm. A calculation for one molecule in empty space gives *one* number. Whatever this number is, it cannot fit all six.

Such a calculation need not be bad. It answers for a molecule without neighbours. In a solvent that takes hydrogen bonds, the proton sits between two oxygen atoms, and its electrons are pulled away. And with a trace of acid or water it wanders from one molecule to the next, so its line is a mean with the line of water (@sec:exh-mean-place). A solvent as a smooth medium does not repair it, for a hydrogen bond has a direction. You would have to compute ethanol *with* its neighbours.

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
