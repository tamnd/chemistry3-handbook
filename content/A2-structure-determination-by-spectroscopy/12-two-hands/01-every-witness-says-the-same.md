---
title: Every Witness Says the Same
---

## Two tubes, one list {#sec:hnd-two-tubes}

First the evidence. The Biological Magnetic Resonance Data Bank has two records of carvone. They came to the data bank eight years apart. Both were measured in the same solvent, with 500 MHz for the proton. The largest difference between the two carbon lists is 0.06 ppm [@bmrb2026].

But look at the names in the records. Both tubes held the *same* hand, (*R*)-carvone. We looked for a record of the other hand and found none. So we can show you how well one hand agrees with itself. For the other hand we need an argument. @fig:hnd-same shows the measured lines on top, and below them what the argument says.

::: figure fig:hnd-same {fig=a2-12-same-spectrum-twice width=1}
The carbon lines of (*R*)-carvone on top, and below them the lines that the other hand must have. Measured, top only: record 1202 of the BMRB, by Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson and John Markley, 500 MHz, in CDCl₃; we drew the lines again from the list. The lower half is foretold with @law:hnd-no-hand-no-difference. All lines have one height.
:::

## What a mirror keeps {#sec:hnd-mirror}

What does a molecule look like for an instrument? It is a set of nuclei and electrons with certain distances between them. The distances and the charges fix the forces. The forces fix how the atoms swing, and how the electrons shield each nucleus.

Now hold the molecule in front of a mirror. Left and right change places. But the distance between two atoms is the same in the mirror as before it. So are the angles between bonds, and so are the masses. @fig:hnd-distances has six distances and the same six behind the mirror.

::: figure fig:hnd-distances {fig=a2-12-mirror-keeps-distances width=1 interactive=mirror-keeps-distances}
Six distances from the centre of carvone, in both hands. Turn the two molecules as you like: you never get one on top of the other, and all six distances stay equal. Computed from the records of the two structures, in ångström, 1 Å = 0.1 nm.
:::

This is a good hint, and not yet a proof, because the witness is part of the experiment too. So let us put the *whole* experiment before the mirror: the tube, the instrument and the screen.

::: law law:hnd-no-hand-no-difference (No hand in the witness, no difference in the reading) {lean="none: an argument in words with a mirror"}
If nothing in an experiment has a hand except the substance, and if its reading looks the same in a mirror, then both hands of the substance give the same reading.
:::

::: derivation der:hnd-mirror (Why the mirror decides) {lean="none: an argument in words with a mirror"}
1. *The mirror experiment.* Lay a mirror across the opening of the magnet. In it you see a second experiment: a mirror tube, a mirror coil and a mirror screen.
2. *It could be real.* Electric and magnetic forces keep the rule of the mirror [@wikipediaparity2026]. So what you see there could also happen in the next room, with a real tube.
3. *What is in the mirror tube?* The other hand of the substance. The solvent $\ce{CDCl3}$ has a plane of symmetry, so its mirror image is $\ce{CDCl3}$ again.
4. *What is the mirror instrument?* The same instrument. The current in its coil goes round in the same sense, so its field points the same way as before. No part of it is left-handed or right-handed.
5. *What does the mirror screen say?* The reading is a number, a frequency. A number does not change in a mirror.

So the instrument with the other hand in it gives the same number. The same steps hold for a mass, for the light that a bond takes in, and for a boiling point.
:::

Where does the argument break? At two places. *Step 4* fails if a part of the instrument has a hand. *Step 5* fails if the reading does not look the same in the mirror. An angle "to the right" becomes an angle "to the left". These two gaps are the subject of the next two sections. In the first one the reading has a hand. In the second one we put a hand into the tube.

::: figure fig:hnd-witnesses {fig=a2-12-witness-table width=1}
Eight experiments with the two hands of one substance. Look at the third column first: does anything in the experiment have a hand? The last column follows from it.
:::

## The answer to the mixture {#sec:hnd-mixture}

::: example ex:hnd-mixture (Ten, eleven or twenty?)
*The question.* The two carvones are mixed one to one. How many carbon lines?

*Each hand by itself.* Ten carbon atoms, no two of them equivalent: ten lines.

*The second hand.* By @law:hnd-no-hand-no-difference its ten lines stand at the same ten places.

*Together.* The molecules of carvone do not hold on to one another in pairs (@sec:hnd-self says what happens if they do). So the mixture changes no shift, and the lines of both hands lie on each other. The mixture has ten lines, not twenty. It has no extra line either, because no new substance came into being.

*A test in words.* Pour 90 of one hand and 10 of the other together. Again ten lines. So the list says nothing about the shares.
:::

::: check chk:hnd-who-can-tell
Look at the five experiments in @fig:hnd-check-who. For each of them, say whether it can part the two hands of carvone. Then answer:

1. Which part of the experiment has a hand, in the ones that can?
2. In one of the five the molecules of a solid have a hand, and still the experiment finds nothing. Why?
:::

::: figure fig:hnd-check-who {fig=a2-12-check-who-can-tell width=1}
Five experiments for the check question.
:::

## When the rule seems to fail {#sec:hnd-self}

There is a real exception, and it is a fine one. Some molecules hold on to one another in the tube, for example with hydrogen bonds. Then a left hand can be a neighbour of a left hand or of a right hand. The two kinds of pairs are diastereomers.

Suppose now that the left hand is more common. A left-handed molecule meets mostly left ones, and a right-handed molecule also meets mostly left ones. So the two hands live in different company, and each has its own mean shift. A few substances show two sets of lines in this way, without any helper. The first case was reported in 1969 [@aiello2023].

Does this break the law? No. The law speaks of a substance with *one* hand and of a witness without any. In this tube the majority is a witness with a hand. If you change left and right in the whole tube, you get the same spectrum again. So two pure bottles still have equal spectra. The mixture of one to one also has only one set of lines, because there both hands live in the same mean company. But this company is not that of a pure bottle, so its lines may stand at other shifts.

Carvone has no OH or NH group, so it cannot give a hydrogen bond of this kind to a second carvone. For the two bottles you may leave the exception aside.
