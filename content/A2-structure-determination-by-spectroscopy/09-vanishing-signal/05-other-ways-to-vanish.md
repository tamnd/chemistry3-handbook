---
title: Other Ways to Vanish
---

## Before you say "it is not there" {#sec:exh-not-there}

You can now explain one kind of missing signal: the hydrogen has swapped with the solvent. It would be a mistake to stop here. A detective who knows one trick sees this trick everywhere. There are at least five other ways to vanish, and we have seen real cases of nearly all of them on the sheets of this chapter (@fig:exh-hiding).

::: figure fig:exh-hiding {fig=a2-09-five-hiding-places width=1}
Five hiding places, and the test that opens each of them.
:::

**Under another line.** Two signals at one place look like one. In heavy water everything between about 4.6 and 4.9 lies under the line of HOD or in its feet. The test is another solvent or a stronger magnet. The area helps, too: a signal that is too large has a guest.

**Outside the window.** Somebody chose where the sheet begins and where it ends. A sheet from 0 to 10 ppm shows no acid, because the hydrogen of a $\ce{COOH}$ often stands near 12. The test is easy: look at the numbers at both ends of the axis, and ask for a wider sheet.

**Too broad.** A hill of 50 Hz with the area 1 is thirty times lower than a line of 1.6 Hz with the same area. Make it broader still, and it looks like the floor. The test is to raise the scale until you see the floor itself. Another temperature or a drier solvent makes such a hill narrow.

**Too weak.** There was too little substance, too few pushes were added up, or the pause was too short. Then small signals are lost in the noise. The test is to look at the *other* signals. If a $\ce{CH3}$ hardly rises above the noise, a single hydrogen cannot be seen, and its absence says nothing.

**Too equal.** Some signals are not missing at all. Two groups of the molecule are in the same surroundings, or they change places so fast that they seem to be. They have one signal together. Here the account comes out even: the area is all there, and only the number of signals is smaller than you thought. The test is the area.

## An acid behind the edge {#sec:exh-behind-the-edge}

Take 4-hydroxybenzoic acid, $\ce{HO-C6H4-COOH}$, with six hydrogens. In heavy water the sheet shows two signals of two hydrogens each. Two are missing, and by now you know why: OH and COOH have swapped.

In DMSO nothing should swap, so all six should be there (@fig:exh-acid-edge). The ring gives four. On the far left there is a low hill at 10.2, 46 Hz wide, with an area of 0.9. That makes five. Where is number six?

::: figure fig:exh-acid-edge {fig=a2-09-acid-behind-the-edge width=1}
4-Hydroxybenzoic acid in DMSO. Four hydrogens of the ring, one low hill, and then the sheet ends. The lower strip has a scale that is six times as large. Measured: record 583 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley, 500 MHz [@bmrb2026].
:::

Look at the left end of the axis. The instrument listened only up to about 11.7 ppm. An acid can stand at 12 or 13, and then it was never asked. Or its signal is there, and it is so broad that it has become a part of the floor. The sheet cannot tell these two apart. So what may you write in your verdict? "One hydrogen has not been found, and the window ends at 11.7." You may *not* write, "there is no acid".

## A signal that was killed {#sec:exh-killed}

The next case is the strangest one, and we found it by accident when we made the figures of this chapter. Record 540 is (3-methylphenyl)methanol, $\ce{CH3-C6H4-CH2-OH}$, in $\ce{CDCl3}$. Its table lists the group $\ce{CH2}$ at 4.655 ppm. This is a normal place for a $\ce{CH2}$ between a ring and an oxygen atom. We opened the measured curve and looked at 4.655. There was nothing. The area was 0.0 (@fig:exh-killed).

::: figure fig:exh-killed {fig=a2-09-killed-signal width=1}
Two alcohols in the same solvent. Above, (4-methylphenyl)methanol, record 520, as a drawing from its list: the $\ce{CH2}$ stands at 4.63. Below, (3-methylphenyl)methanol, record 540, as measured: at 4.66, where the list has a $\ce{CH2}$, the curve is flat. The arrow shows where the instrument sent its radio waves. BMRB, both by Francisca Jofre, Mark Anderson and John Markley, 500 MHz [@bmrb2026].
:::

A $\ce{CH2}$ cannot swap with anything. It is not outside the window, it is not broad, and its neighbours have good signals. Who took it away?

With each record lies a file with the settings of the instrument. It says that this sheet was made with a program of the name `zgpr`. This program is made for samples in water. There the line of water would be far stronger than all others. So before each push the instrument sends weak radio waves at the place of the water, for a second or so, until its protons are tired and answer no more [@nmrzgpr2022]. On the scale of our sheet the waves went to 4.64 ppm. The $\ce{CH2}$ should stand at 4.655. This is only 8 Hz away.

So the instrument made the $\ce{CH2}$ tired in place of the water, and there was not even much water in the tube. This is our conclusion from the files; the record does not say it. Can we test it? The archive has other sheets that were made with the same program. If we are right, any signal that happens to stand near the waves must be too small.

| Record | Waves at | A hydrogen near them | Distance | Its area |
| --- | --- | --- | --- | --- |
| 540 | 4.64 | $\ce{CH2}$ at 4.655 | 8 Hz | 0.0 of 2 |
| 592 | 4.70 | OH at 4.75 | 25 Hz | 0.1 of 1 |
| 602 | 4.70 | OH at 4.76 | 31 Hz | 0.2 of 1 |
| 612 | no waves | OH at 4.77 | | 0.9 of 1 |

Table: Signals near the radio waves. The three alcohols of the last three rows were measured in DMSO. The areas are ours, with the $\ce{CH2}$ beside the OH set to 2 [@bmrb2026]. {#tbl:exh-killed}

The nearer to the waves, the less is left. Without the waves the signal is there. Four sheets are no proof, but the guess has had its chance to fail, and it did not.

What do you learn from this? A sheet is not a photograph of the molecule. Somebody chose a solvent, a window, a pause and a program, and each choice can hide a signal. When something is missing, first ask what was *done*.

## The list {#sec:exh-list}

::: figure fig:exh-tests {fig=a2-09-summary-tests width=1}
From "something is missing" to a reason. Start with the account. Only then ask who is missing and how he could hide.
:::

1. *Do the account.* Pieces against the formula. How many hydrogens are missing, and which atoms are left over with them?
2. *Read the frame of the sheet.* Which solvent, which window, which program, which magnet?
3. *If O or N is left over*, think of a swap. Was the solvent heavy water? Then the sheet cannot say anything about OH, whether it is there or not.
4. *Raise the scale.* Look for low hills, above all on the left.
5. *Look at the areas.* Is one signal too large? Is the total too small everywhere?
6. *Change one thing.* Another solvent, another temperature, another magnet. A real absence stays. A hidden signal often comes out.

If all six steps leave the signal missing, then write it down, together with the tests that you made. "No signal of an aldehyde between 9 and 10.5 in $\ce{CDCl3}$; the $\ce{CH3}$ signals are a hundred times above the noise." This sentence is worth much more than "no aldehyde". Another person can check it.

::: check chk:exh-hiding
Which hiding place would you think of first, and what is your test?

1. Dimethoxymethane, $\ce{CH3-O-CH2-O-CH3}$, shows one single signal in heavy water, at 3.4. The $\ce{CH2}$ between the two oxygen atoms is not there.
2. A molecule $\ce{C8H10}$ has only two signals in the areas 4 and 6, although it has eight carbon atoms.
3. A sheet has the solvent and noise, and a wavy line where a $\ce{CH3}$ is expected.
:::
