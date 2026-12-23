---
title: Who Stands on Whom?
---

## Two different axes {#sec:crs-hsqc}

The carbon list and the proton list were taken from the same molecules, and yet they do not speak to each other. Line D and signal b: do they belong together? So far you matched them by thinking, with tables. Now a machine can do it.

Lay the proton spectrum across the top, as before. Down the side lay the *carbon* spectrum. The protons get a push and pass a part of their signal to a ¹³C nucleus, and this one turns with its own frequency for a while and passes the signal back. The wait for the passing is chosen so that it works only for a large coupling, 120 Hz and more. So large is the coupling only between a hydrogen atom and the carbon atom on which it sits. Everything further away is lost.

::: definition def:crs-hsqc (HSQC map) {lean="none: a name for a measured picture, not a statement"}
An **HSQC** map has the shift of protons across and the shift of carbon down. A spot stands for a hydrogen atom and the carbon atom to which it is bound. The two are one bond apart.
:::

The four letters are short for a long name, *heteronuclear single quantum coherence*. You need only this: one bond.

There is no diagonal in this map, because the two axes are different. So every spot counts. A spot says: "this one stands on that one".

::: figure fig:crs-hsqc-explained {fig=a2-10-hsqc-explained width=1}
How to read an HSQC map, with butan-2-one. Three carbon atoms have hydrogen, and there are three spots. The carbon atom of the C=O has a line and no spot. Computed from the shifts.
:::

## Nine spots {#sec:crs-hang}

@fig:crs-hsqc-linalool is the measured map of linalool. This time the record has a list of spots, and we use it for the numbers.

::: figure fig:crs-hsqc-linalool {fig=a2-10-hsqc-linalool width=1}
The HSQC map of linalool with its nine spots. The dashed lines are the two carbon lines on which nothing stands. Measured: record 1138 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we drew the lines from the raw file.
:::

::: example ex:crs-hang (Hang the protons on their carbon atoms)
Turn the nine spots into a table, and say which carbon atoms stay empty.

| Spot, H/C | Proton | Carbon | What it is |
| --- | --- | --- | --- |
| 5.91/144.79 | a, 1H | A | CH |
| 5.22/111.59 | b, 1H | D | half of a $\ce{CH2}$ |
| 5.12/124.31 | c, 1H | C | CH |
| 5.07/111.66 | d, 1H | D | the other half |
| 2.03/22.80 | e, 2H | I | $\ce{CH2}$ |
| 1.69/25.71 | f, 3H | H | $\ce{CH3}$ |
| 1.61/17.74 | g, 3H | J | $\ce{CH3}$ |
| 1.57/41.81 | h, 2H | F | $\ce{CH2}$ |
| 1.28/27.86 | i, 3H | G | $\ce{CH3}$ |

Empty are B at 132.01 and E at 73.51. So B is the carbon atom of the double bond that carries the two $\ce{CH3}$, and E is the one with the OH. Its hydrogen atom sits on an oxygen atom and not on carbon, so it cannot have a spot.

The shifts of the map differ from those of the carbon list by about 0.2 ppm at most. The rows of this map are 0.16 ppm apart, so a difference of this size is no contradiction.

The map also has three small marks beside the nine spots: 1.28/18.4, 1.28/37.2 and 5.91/111.6, with 68, 54 and 25 times the noise. The list of the record does not have them, and we do not use them. The first two stand exactly under the tall signal i, and @sec:crs-strips tells where such marks can come from.
:::

Now the bush at 1.6 ppm is open. In the proton spectrum h lies half under g, and in COSY both were lost in the crowd. In the HSQC map g stands at 17.74 and h at 41.81, far apart. The second axis has pulled them away from each other, as if two people who stand behind each other had been seen from the side.

*Two spots on one line.* Look at D again. One carbon atom, two spots, 5.22 and 5.07. This is the sign of a $\ce{CH2}$ whose two hydrogen atoms are different. At the end of a double bond one of them points to the side of its neighbour's hydrogen atom and the other one away from it.

::: figure fig:crs-two-spots {fig=a2-10-two-spots-one-carbon width=1}
A cut from the measured map, and the end of the molecule that belongs to it. Two hydrogen atoms on one carbon atom, in two different places. Measured: record 1138 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we drew the lines from the raw file.
:::

An HSQC map is also the best start for all that follows. From now on you can say "proton a" and "carbon A" and mean one place in the molecule.

::: figure fig:crs-check-hsqc {fig=a2-10-check-hsqc width=1}
For the question below. A table of an HSQC map with two gaps. The numbers are written for this page.
:::

::: check chk:crs-hsqc
A substance has the formula $\ce{C4H8O2}$ and four carbon lines. @fig:crs-check-hsqc has the spots of its HSQC map.

1. Which number belongs into the first gap?
2. The carbon line at 171.1 has no proton. Is a spot lost, or is this a clue?
3. Which number belongs into the second gap, if the substance has no OH? How would you see it if there were one?
:::
