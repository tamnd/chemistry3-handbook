---
title: A Ruler of 220
---

All nuclei $\ce{^{13}C}$ are alike. Why do they not all answer at one frequency? If they did, the spectrum would have one line for all of chemistry, and we could stop here.

## Millionths {#sec:cnm-millionths}

The electrons are the reason. They circle round the nucleus and weaken the field that reaches it. Where there are many electrons, the nucleus feels a little less of the magnet, and where a neighbour such as oxygen pulls electrons away, it feels a little more. How this works is the case of Chapter 7. Here one fact is enough: *the place of a line depends on what is around the atom*.

The effect is tiny. At 9.40 T the carbon nuclei of nearly all molecules answer between 100.600 and 100.622 MHz. Such numbers are a nuisance to write. There is a worse thing about them, too. In another magnet, with another field, they are all different, and two laboratories could not compare their lists. So chemists do two things. They measure from a fixed line, and they divide by its frequency.

::: definition def:cnm-chemical-shift (Chemical shift) {lean="none: a definition, with nothing to prove"}
A nucleus answers at the frequency $\nu$, and the nuclei of an agreed substance, the reference, answer at $\nu_\mathrm{ref}$. The **chemical shift** of the nucleus is
$$ \delta = 10^6 \, \frac{\nu - \nu_\mathrm{ref}}{\nu_\mathrm{ref}}. $$ {#eq:cnm-shift}
It is a plain number. We write ppm behind it, for parts per million.
:::

Here ppm is a millionth of a *frequency*. It has nothing to do with an amount in a solution, where the same three letters are in use.

::: example ex:cnm-millionths (What one millionth is worth)
*Question.* How many hertz are 1 ppm for carbon at 9.40 T? And how wide is the ruler from 0 to 220 ppm?

*Way.* One millionth of 100.6 MHz is 100.6 Hz. And 220 of them are $220 \times \qty{100.6}{Hz} = \qty{22.1}{kHz}$.

*Another magnet.* The records of the BMRB in this chapter were measured at 11.7 T, where carbon answers near 125.7 MHz. There 1 ppm is 125.7 Hz.

*A pair of lines.* 1,4-Dimethylbenzene has lines at 134.70 and 128.92 ppm. They are 5.78 ppm apart: 581 Hz in the first magnet and 727 Hz in the second. The distance in hertz has grown with the field. The shift has not (@fig:cnm-two-magnets).
:::

::: figure fig:cnm-two-magnets {fig=a2-06-ppm-on-two-magnets width=1}
The same three lines on two magnets. Above, in kilohertz from the reference: the stronger magnet pulls them apart. Below, in ppm: both lists are the same. Shifts measured: record 834 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley, in CDCl₃; we drew the lines again from the list.
:::

A ruler of 220 ppm is long. Hardly any line is wider than some hertz, so thousands of them would fit side by side. For protons the ruler has only about 15 ppm [@wikipediacarbonnmr2026]. This is the second gift of carbon: its lines seldom lie on each other.

## Who stands at zero? {#sec:cnm-zero}

The reference must be something that gives one strong line, far from the others. Chemists took tetramethylsilane, $\ce{Si(CH3)4}$, or TMS for short. Its four $\ce{CH3}$ are alike, so it gives one line. Silicon does not pull electrons from carbon, so this line stands further to the right than nearly all others. It has the shift 0 by agreement [@wikipediacarbonnmr2026]. By an old habit the ruler runs from right to left: zero at the right end, 220 at the left. "At higher shift" means "further to the left".

Many laboratories leave the TMS out and use a line that is there anyway. The sample is dissolved, and the solvent has carbon atoms too. In this chapter the solvent is nearly always $\ce{CDCl3}$. This is chloroform with heavy hydrogen, and you will meet it in each organic laboratory. It is toxic when somebody breathes it in, it can make a person drowsy, and it is suspected of causing cancer [@pubchem2026]. So trained people handle it under a hood. Its carbon stands at 77.0 ppm, or at 77.2 ppm if the laboratory uses the other of two common tables. And it gives not one line but three close together (@fig:cnm-reference). They come from the heavy hydrogen, the only neighbour in this chapter that the second sender does not keep busy. When you see three equal lines near 77, say hello to the solvent and go on.

::: figure fig:cnm-reference {fig=a2-06-reference-line width=1}
Two lines that belong to no suspect: the reference at 0, and the three teeth of the solvent CDCl₃ at 77. The lower line at 73.5 belongs to the sample. The piece round 0 is drawn 20 times higher than the other one. Measured: record 1138 of the BMRB, by Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson and John Markley, 500 MHz; we cut two pieces out of the curve.
:::

## Five zones and a narrow one {#sec:cnm-zones}

Where on the ruler does which carbon sit? @fig:cnm-ruler has the map. It is coarse, and it is meant to be. You can learn it in ten minutes, and it will serve you through this volume.

::: figure fig:cnm-ruler {fig=a2-06-ruler-of-carbons width=1}
The ruler of the carbon atoms, with one measured line or two in each zone. The zones are rules of thumb. A carbon with two strong neighbours can leave its zone.
:::

| Zone, ppm | What sits there | A measured line |
| --- | --- | --- |
| 0 to 50 | $\ce{CH3}$, $\ce{CH2}$, $\ce{CH}$ and C of chains, no oxygen on them; also many carbons with one bond to nitrogen | 20.98, $\ce{CH3}$ of 1,4-dimethylbenzene |
| 50 to 90 | a carbon with one single bond to oxygen; also C≡C, and some carbons with one bond to nitrogen | 73.51, C-OH of linalool |
| 90 to 110 | a carbon with *two* single bonds to oxygen, as in sugars | 94.83 and 98.64, the two forms of glucose |
| 100 to 160 | C=C and rings of benzene; near 160 with oxygen on them; also C≡N, near 118 | 128.92 and 134.70, 1,4-dimethylbenzene |
| 160 to 185 | C=O of esters, acids and amides | 169.53, phenyl ethanoate |
| 185 to 220 | C=O of aldehydes and ketones | 192.1, file 2 of the opening |

The values are from the records 834, 1138 and 855 of the BMRB [@bmrb2026], from PubChem [@pubchemphenylacetate2026] and from the file. A printed table for students puts C=O of ketones at 205 to 220, of aldehydes at 190 to 200, of acids and esters at 170 to 185, rings at 125 to 150, C=C at 115 to 140 and $\ce{CH2OH}$ at 50 to 65 [@libretextscarbon2026]. It fits into our zones, and ours are wider. We made them wide because a zone should not throw out an honest suspect.

Nitrogen has no zone of its own. A C≡N stands among the C=C: the one of $\ce{CH3CN}$ has its line at 116.86 [@pubchemacetonitrile2026]. The C=O of an amide stands with those of esters and acids. And a carbon with a single bond to nitrogen can stand on both sides of 50. A second table gives 10 to 70 for amines [@rosehulmannmr2011].

You see one simple thing in the map. The more an atom's electrons are pulled to oxygen, the further left it stands. One single bond to oxygen moves it to 50 or 90, two to about 100, and a double bond to 160 or more. There is a second effect for C=C and rings, and it has another reason. We give none here.

Read the opening once more with this map. Both files have a line at 192 or 193: a C=O of an aldehyde or a ketone. Both have four lines between 120 and 160: most likely a ring of benzene. And below 50 there are two lines each: small pieces of chain. That is a ring (4), a C=O (1), and $D = 5$ is used up. You have not even begun to count.

Take care with the word "likely". A line at 130 ppm strikes out all suspects that have no C=C and no ring of this kind. (Near 118 a C≡N could stand there too.) It does not say "benzene".

::: check chk:cnm-zones
@fig:cnm-check-zone has five lines. Each is from another file.

1. Name the zone of each line, and say what the carbon may be.
2. One of the five carbon atoms has a double bond to oxygen *and* a single bond to a second oxygen. Which line is it?
3. In which direction do you go on the ruler when the shift gets larger?
4. A list has 77.3, 77.0 and 76.8 in it. What do you write beside them?
:::

::: figure fig:cnm-check-zone {fig=a2-06-check-zone width=1}
For the check. Five lines from five files, drawn on one ruler at one height.
:::
