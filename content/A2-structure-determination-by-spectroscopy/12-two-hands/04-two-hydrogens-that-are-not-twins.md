---
title: Two Hydrogens That Are Not Twins
---

## Four spots for two groups {#sec:hnd-four-spots}

Go back to the tube with *one* hand of carvone, and no helper. Its ring has two $\ce{CH2}$ groups. In Chapter 10 you read a map that ties each hydrogen to its own carbon atom, the [[hsqc>|HSQC]]. Two groups, two spots, you would say. @fig:hnd-hsqc shows the part of the measured map with these groups. There are four spots for them, two on each carbon line.

::: figure fig:hnd-hsqc {fig=a2-12-carvone-hsqc width=1}
A part of the HSQC of (*R*)-carvone. Two spots at the height of one carbon line belong to one $\ce{CH2}$ group. The single spot at the lower left is the CH of the centre. Measured: record 1202 of the BMRB, by Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson and John Markley, 500 MHz, in CDCl₃ [@bmrb2026]; we cut out a range and drew it again.
:::

::: example ex:hnd-one-ch2 (One carbon, two shifts)
*The list of the map:* carbon 42.99 ppm has hydrogens at 2.354 and 2.582 ppm. Carbon 31.18 ppm has them at 2.292 and 2.437 ppm. The map is a second experiment with its own list. In the plain carbon spectrum the same two lines stand at 43.13 and 31.21 ppm.

*The gaps.* 0.228 ppm and 0.145 ppm. At 499.84 MHz this is 114 Hz and 72 Hz.

*Is it an error of reading?* No. A gap of 114 Hz is a hundred times as wide as a line.

*What it strikes out.* The idea "two hydrogens on one carbon atom are always one signal".
:::

The two hydrogens even talk to each other. In the proton curve of the same record the signal at 2.35 ppm has steps of 15.9 and about 13.3 Hz. The signal at 2.58 ppm shows the 15.9 Hz too. That is the step from one twin to the other, and two nuclei with *equal* shifts would show no such step (Chapter 8). The 13.3 Hz comes from the hydrogen on the centre. So large a step needs two axial neighbours. So the twin at 2.35 ppm is the axial one, and the twin at 2.58 ppm is the equatorial one.

## The test with a third group {#sec:hnd-third-group}

Which $\ce{CH2}$ groups behave like this? In a ring you may think of "up" and "down". But it also happens in chains that turn freely. You need a test that does not depend on a shape, and there is one on paper. Replace *one* of the two hydrogens by a group X that the molecule does not have yet. Then start again, and replace the *other* one. Compare the two new molecules (@fig:hnd-third).

::: figure fig:hnd-third {fig=a2-12-third-group-test width=1}
The test on three molecules. The marked hydrogens of the $\ce{CH2}$ group are replaced by X, first the one, then the other. Propane gives one molecule twice, ethanol gives a mirror pair, and (*S*)-2-bromobutane gives two diastereomers.
:::

- **The same molecule twice.** The two hydrogens are twins in every respect. No witness parts them.
- **Two mirror images.** The two hydrogens are a mirror pair inside one molecule. A magnet without a hand gives them one shift, for the reason of @law:hnd-no-hand-no-difference. In a solvent with a hand, or beside a helper, they can have two.
- **Two diastereomers.** The two hydrogens stand in different surroundings. They have two shifts.

::: definition def:hnd-diastereotopic (Diastereotopic) {lean="none: a definition by a test on paper"}
Two atoms or groups of one molecule are **diastereotopic** if the replacement of the one or of the other by a new group gives two diastereomers. Their shifts are different in principle, in every solvent.
:::

::: example ex:hnd-test (The test on 2-bromobutane)
*The molecule:* (*S*)-2-bromobutane, $\ce{CH3-CHBr-CH2-CH3}$. We ask about the $\ce{CH2}$ group and take X = Br.

*First one, then the other.* The two products are (2*S*,3*S*)- and (2*S*,3*R*)-2,3-dibromobutane. The old centre keeps its letter, and the new one can be *S* or *R*.

*Are they the same, a mirror pair, or neither?* The first one has a hand. The second one has a mirror plane inside, so it has none. They are diastereomers.

*So* the two hydrogens of the $\ce{CH2}$ group are diastereotopic, and you expect two shifts. And you needed no knowledge of which hand the bottle has: both hands of 2-bromobutane pass the test in the same way.
:::

The last remark is important for the case. You need no pure hand and no helper to see such a pair. The racemate shows it too. So two shifts for one $\ce{CH2}$ group say: "there is a centre or something like it in this molecule". They do *not* say that the tube holds one hand only.

## Why does turning not help? {#sec:hnd-turning}

The three hydrogens of a $\ce{CH3}$ group are equal because the group turns and each one visits all three places. The bond to a $\ce{CH2}$ group turns just as fast. Why do its two hydrogens not become equal in the same way?

Look along the bond from the $\ce{CH2}$ group to the centre (@fig:hnd-beside). The centre has three *different* neighbours, call them 1, 2 and 3. Turn the front. The hydrogen $\ce{H_a}$ stands between 1 and 2, then between 2 and 3, then between 3 and 1. $\ce{H_b}$ comes to the same three gaps.

::: figure fig:hnd-beside {fig=a2-12-ch2-beside-a-centre width=1 interactive=ch2-beside-a-centre}
(*S*)-2-Bromobutane, seen along the bond from the $\ce{CH2}$ group to the centre, in its three staggered positions. Look at who stands beside each of the two hydrogens when it is in the gap between Br and $\ce{CH3}$. On the screen you turn the front.
:::

So both visit the same gaps, but not in the same company. When $\ce{H_a}$ is in the gap between 1 and 2, the $\ce{CH3}$ group of the front is in one of the other gaps, say between 2 and 3. When $\ce{H_b}$ is in the gap between 1 and 2, the $\ce{CH3}$ group is between 3 and 1. These are two different shapes of the molecule. They have different energies, so one is more common, and they shield the hydrogen differently. In the three positions $\ce{H_a}$ has three surroundings, $\ce{H_b}$ has three others, and none is on both lists. Two means over different lists are different numbers.

With a $\ce{CH3}$ group in front it is another matter. All three positions are then *one and the same* shape with the hydrogens renamed. Each hydrogen has the same list, and so the same mean.

## Different, but not seen {#sec:hnd-not-seen}

"They have different shifts" is a statement about the molecule. "You see two signals" is one about the instrument. The difference of the two means can be 0.2 ppm, or it can be too small for the magnet.

Linalool is a good example. You met its vinyl end in Chapter 8. It has one centre and two $\ce{CH2}$ groups in the chain, and both groups pass the test. But its record has only one shift for each of them: 1.574 and 2.026 ppm [@bmrb2026]. The two signals lie so close together that the reader of the spectrum wrote one number. So one shift for a $\ce{CH2}$ group strikes *nothing* out. It is a weak clue, and two shifts are a strong one.

The effect gets smaller with the distance from the centre. In one salt of an amino acid ester the $\ce{CH2}$ beside the centre and the $\ce{CH2}$ of the ethyl group both show two signals. In a similar ester only the near one does [@wikipediatopicity2026].

## Without any centre {#sec:hnd-without-centre}

Must the molecule have a centre? The test does not say so, and it is right. Two cases surprise most people.

*Pentan-3-ol*, $\ce{CH3CH2-CH(OH)-CH2CH3}$, has a mirror plane and no centre. Replace one hydrogen of a $\ce{CH2}$ group by X. The two ends of the chain are now different, so the middle carbon atom has become a centre, together with the new one. The two products are diastereomers. So the two hydrogens of each $\ce{CH2}$ group are diastereotopic [@wikipediatopicity2026].

*Propene*, $\ce{CH2=CH-CH3}$. The two hydrogens at the end of the double bond stand on the same side as the $\ce{CH3}$ group and on the other side. Replacement gives a cis and a trans form. These are diastereomers too. So the two signals at 4.81 and 4.76 ppm that carvone has for its $\ce{=CH2}$ group belong into the same drawer. You have known such pairs since Chapter 7, only without the word.

::: check chk:hnd-twins
@fig:hnd-check-twins has five molecules, each with one marked pair of hydrogens or of $\ce{CH3}$ groups.

1. Which pairs are diastereotopic? Use the test with a third group.
2. Which pair is a mirror pair and can be parted only by something with a hand?
3. In one of the five the pair consists of two $\ce{CH3}$ groups. How many carbon lines do you expect for the two?
:::

::: figure fig:hnd-check-twins {fig=a2-12-check-twins-or-not width=1}
Five molecules for the check question. The marked pair is in colour.
:::
