---
title: Another Solvent, Another Place
---

## One molecule, two rooms {#sec:shi-other-room}

Now back to the two sheets of the opening. Both tubes held vanillin, and all five signals stand at different places. In the first tube the solvent was dimethyl sulfoxide, DMSO. In the second it was heavy water with a buffer that holds the pH at 7.4. Here are the two lists side by side [@bmrb2026]. The OH is not in them. In DMSO the curve has it at 10.26, and in heavy water it has no signal at all:

| Hydrogen | in DMSO | in water, pH 7.4 | Move |
| --- | --- | --- | --- |
| CHO | 9.77 | 9.46 | −0.31 |
| ring, between CHO and $\ce{OCH3}$ | 7.39 | 7.30 | −0.09 |
| ring, on the other side of CHO | 7.42 | 7.41 | −0.01 |
| ring, beside OH | 6.96 | 6.81 | −0.15 |
| $\ce{OCH3}$ | 3.84 | 3.83 | −0.01 |

::: figure fig:shi-vanillin-moves {fig=a2-07-vanillin-moves width=1}
Each hydrogen of vanillin in the two solvents, joined by a line. Two lines hardly lean, and two lean far. Shifts of the records 597 (in DMSO, by Francisca Jofre, Mark Anderson and John Markley) and 343 (in water, by Qiu Cui, Ian Lewis, Francisca Jofre, Mark Anderson and John Markley) of the BMRB, 500 MHz.
:::

The molecule is the same, so why does it answer differently? Because the shielding belongs to a molecule *in its place*. Around it stand other molecules, and they touch its cloud. DMSO holds on to the hydrogen of an OH. Water does this too, and it also holds on to the oxygen atoms. Charges close by pull at the cloud or push it. All of this is small compared with a chemical bond, and it moves a signal by a tenth of a ppm or a few tenths.

In a solvent with rings it can be more. In $\ce{CDCl3}$ the $\ce{CH3}$ of ethanenitrile stands at 2.10 ppm, and in deuterated benzene it stands at 0.58 [@fulmer2010]. You know why: the solvent molecules have a ring current, and it seems that this small molecule often lies against their flat sides. There the ring shields.

::: law law:shi-name-the-solvent (A shift has a room) {lean="none: a rule of good records"}
A shift belongs to a molecule in a solvent. Compare two records only if both name the solvent, and trust a difference of less than about 0.1 ppm only if the solvent was the same.
:::

## The acid that gave a proton away {#sec:shi-acid}

Why do the CHO and the hydrogen beside the OH move most? There is a second reason, and it is chemistry. The OH of vanillin sits on a ring, like the one of phenol, and it is a weak acid. Its $\mathrm{p}K_\mathrm{a}$ is 7.78 [@wikipediavanillin2026]. The buffer holds the pH at 7.4. How much of the vanillin has lost the proton of its OH?

::: example ex:shi-vanillin (Two kinds of vanillin in one tube)
The ratio of the ion to the whole molecule is $10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}} = 10^{7.4 - 7.78} = 0.42$ (@eq:buf-ratio). So of 1.42 parts 0.42 are ions, and that is 29 percent.

The $\ce{O^-}$ of the ion pushes more electrons into the ring than the OH does. More electrons mean more shielding, so the ring and the group on the other side move to the right. All three moves in the table that are not close to zero go to the right.

But why is there one CHO signal and not two, one for the molecule and one for the ion? For the same reason as in the hot annulene. The proton goes back and forth between the molecules and the water many times in the time of the measurement, and the instrument sees the mean. If the ion had its own place at $\delta_\mathrm{ion}$, the signal would stand at $0.71\,\delta_\mathrm{molecule} + 0.29\,\delta_\mathrm{ion}$.

*Caution.* We cannot say how much of the 0.31 ppm is the solvent and how much is the ion. For that somebody would have to measure in water at pH 4, where nearly all vanillin has its proton. No record of the collection does it.
:::

So the same powder gives another sheet in another tube, and also in the same water at another pH. Is the shift a bad clue, then? No. It is a clue with a label. The label says "in this solvent, at this pH", and without the label the clue loses its worth.

A small detective story belongs here. Record 343 has *two* lists of shifts for vanillin in water. In one of them all five signals stand 0.120 ppm further to the right than in the other. A solvent never moves all signals by the same amount. A ruler does. So we looked at the measured curve, in which the reference stands at 0.00, and the signals stand where the first list has them. In the second list somebody seems to have forgotten to set the zero. If you ever find that *everything* has moved by the same number, look at the zero before you look at the chemistry.

## The lines that belong to nobody {#sec:shi-solvent-lines}

Look at the sheet of 1,4-dimethylbenzene as the instrument gave it. The molecule has two kinds of hydrogen. Count the signals.

::: figure fig:shi-solvent-lines {fig=a2-07-solvent-lines width=1}
Five signals for a molecule with two kinds of hydrogen. The marked ones belong to other molecules. Measured: record 834 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley, 500 MHz, in $\ce{CDCl3}$ [@bmrb2026]; we took means of 0.002 ppm and cut the tall signals.
:::

There are five. Two belong to the molecule. One at 0.00 is the reference, which somebody put in. And two come with the solvent. The deuterium in $\ce{CDCl3}$ does not answer at the frequency of a proton, and that is why such solvents are used. But two molecules of a thousand, or fewer, are still $\ce{CHCl3}$ [@wikipediadeuteratedchloroform2026], and they give the signal at 7.24. The last signal, at 1.55, is water from the air. It is in almost every tube.

People have measured these uninvited guests with care, because every laboratory has them [@fulmer2010]:

| Solvent | Its own leftover signal | Water in it |
| --- | --- | --- |
| $\ce{CDCl3}$ | 7.26 | 1.56 |
| deuterated benzene | 7.16 | 0.40 |
| deuterated propanone (acetone) | 2.05 | 2.84 |
| deuterated DMSO | 2.50 | 3.33 |
| $\ce{D2O}$ | 4.79 | the same signal |

Read the last column. The same water stands at 0.40 in benzene and at 4.79 in water. The largest move by a solvent in this chapter belongs to the smallest molecule. The hydrogens of water hold on to an oxygen atom nearby whenever they can, and this thins their cloud. In benzene there is no oxygen atom to hold on to, and each molecule of water stays by itself.

The table is data and no reason to buy a solvent. Chloroform is toxic when somebody breathes it in, and it is suspected of causing cancer. The form with deuterium has the same warnings [@pubchem2026]. Benzene causes cancer of the blood [@ncibenzene2024]. In a laboratory trained people handle such liquids under a hood.

::: check chk:shi-uninvited
1. A substance is measured in deuterated DMSO. The sheet has signals at 7.1, 3.33, 2.50 and 2.3 ppm. Which two do you check first against the table?
2. Somebody measures the same substance in $\ce{CDCl3}$ and finds signals at 7.1 and 2.3, and one more at 1.56. The one at 3.33 has gone. What do you conclude?
3. A signal of your substance stands exactly at 7.26 in $\ce{CDCl3}$. What can you do, without a new instrument?
:::
