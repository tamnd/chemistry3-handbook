---
title: Over Two and Three Bonds
---

## The wall gets a window {#sec:crs-hmbc}

COSY stops at a carbon atom without hydrogen. HSQC does not even see it. And just these carbon atoms are the joints: a C=O, a C-OH, the carbon atom of a ring that carries something. We need a map that looks through the wall.

The trick is a longer wait. In HSQC the signal went over by the large coupling of one bond. Between a hydrogen atom and a carbon atom further away there is a coupling, too, but it is small: some hertz and not 120 to 170. If the machine waits about twenty times as long, these small couplings have time to work.

::: definition def:crs-hmbc (HMBC map) {lean="none: a name for a measured picture, not a statement"}
An **HMBC** map has the shift of protons across and the shift of carbon down. Most of its spots join a hydrogen atom with a carbon atom that is two or three bonds away. The map does not say which of the two it is.
:::

*Heteronuclear multiple bond correlation* is the long name, and Ad Bax and Michael Summers published the experiment in 1986 [@bax1986].

Count the bonds from the hydrogen atom, not from its carbon atom. The bond H-C is the first one. So "two bonds" is the next carbon atom, and "three bonds" is the one after it, or the one behind an oxygen atom.

::: figure fig:crs-two-and-three {fig=a2-10-two-and-three-bonds width=1 interactive=reach-slider}
The reach of one $\ce{CH3}$ in linalool. Its own carbon atom is one bond away and belongs to HSQC. The next one is two bonds away, and two more, A and F, are three bonds away. On the screen you can raise the number of bonds.
:::

The C-OH of linalool is a wall for COSY. For HMBC it is the best place in the molecule, because everything around it can see it.

::: figure fig:crs-over-the-wall {fig=a2-10-hmbc-over-the-wall width=1}
The strip of the measured HMBC map under the $\ce{CH3}$ at 1.28 ppm. Three tall spots: one for the C-OH itself and two for what hangs on its other sides. Measured: record 1138 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we drew the strip from the raw file.
:::

Look what this one strip does. The proton signal i has no comb and no partner. In the proton list it was the most boring line of all. Now it has three spots, at E, F and A. In a molecule in which a $\ce{CH3}$ sits on a carbon atom, that carbon atom is two bonds away, and all its other neighbours are three bonds away. So E, A and F fit together at once: E is the centre, and A, F and the $\ce{CH3}$ stand around it. The fourth neighbour is the OH.

This is why people who solve structures like a $\ce{CH3}$. It is tall, because three hydrogen atoms speak at once, and it has no comb that would spread its signal.

## The whole map {#sec:crs-hmbc-linalool}

::: figure fig:crs-hmbc-linalool {fig=a2-10-hmbc-linalool width=1}
The HMBC map of linalool. Follow the row of E at 73.5: six different protons see the carbon atom with the OH. Measured: record 1138 of the BMRB, by M. Nesterova, L. Clos, C. Stancic, M. Anderson and J. Markley, 500 MHz, in CDCl₃; we drew the lines from the raw file.
:::

The record has no list for this map either. So we went through the raw file and wrote down the height of each spot, in units of the noise. A spot of 20 is twenty times as high as the grass around it. Here is what we found for the protons that we need:

| Proton | Strong spots, with height | Weaker ones |
| --- | --- | --- |
| a, 5.91 | E 632 | G 148, F 98 |
| b, 5.22 | E 551, A 429 | G 60, F 55 |
| c, 5.12 | J 218, H 211 | I 97, F 59 |
| d, 5.07 | E 429 | A 63, G 59, F 50 |
| e, 2.03 | C 202, B 178, F 171 | E 71 |
| h, 1.57 | G about 380, E 320, I 277, A 220, C 209 | |
| f, 1.69 | B 2728, C 2522, J 1907 | F 172, I 26 |
| g, 1.61 | B 2922, C 2618, H 2284 | F 120, I 87 |
| i, 1.28 | E 5730, F 5555, A 5308 | D 259, I 223 |

Do not try to read the height as a distance. The three hydrogen atoms of a $\ce{CH3}$ give a sharp, tall signal and tall spots. The one hydrogen atom of a spreads its signal over four teeth. The height says how easily you can trust the spot, and not how near the atoms are.

::: example ex:crs-jump (On which carbon atom of the ring is the $\ce{OCH3}$?)
Vanillin has a ring with a CHO, an OH and an $\ce{OCH3}$. The $\ce{OCH3}$ is a singlet at 3.84 ppm. COSY has nothing to say about it, because the next hydrogen atom is on the other side of an oxygen atom and a carbon atom. What does HMBC say?

The strip under 3.84 has one tall spot, at 148.2 ppm, with a height of 2824. The way is H to C, C to O, O to C of the ring: three bonds. So the $\ce{OCH3}$ sits on the carbon atom at 148.2. The line at 153.0, which looks similar, is excluded as the place, because a carbon atom that carries this group would be the one with the spot. It has the OH.

There is a second spot at 110.7, with a height of 44. That is one sixtieth of the first one, and it stands four bonds away. You will see in @sec:crs-four-bonds what such a spot is worth.

The numbers come from record 597 of the BMRB, by F. Jofre, M. Anderson and J. Markley, 500 MHz, in DMSO [@bmrb2026]. @lab:crs-vanillin-hmbc uses the whole map.
:::

| Map | Across | Down | A spot joins | Over |
| --- | --- | --- | --- | --- |
| COSY | H | H | two hydrogen atoms that are coupled | two or three bonds, now and then four |
| HSQC | H | C | a hydrogen atom and its own carbon atom | one bond |
| HMBC | H | C | a hydrogen atom and a carbon atom near it | two or three bonds, now and then four |

::: figure fig:crs-check-hmbc {fig=a2-10-check-hmbc width=1}
For the question below: ethyl propanoate, with numbers at the carbon atoms.
:::

::: check chk:crs-hmbc
Look at @fig:crs-check-hmbc.

1. The hydrogen atoms on C4 are an $\ce{OCH2}$. Which carbon atoms can they reach over two and over three bonds?
2. Which hydrogen atoms can reach the C=O?
3. One of these spots goes across the oxygen atom. Which one? What does it tell you that a COSY map cannot?
:::
