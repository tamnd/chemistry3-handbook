---
title: The Maps of Vanillin
---

## Three maps and one ring {#sec:crs-vanillin}

You need a pencil and paper, and you touch no substance. This time the threads come from a real file, and you make the table yourself. Vanillin has the formula $\ce{C8H8O3}$. From the lists of Chapters 6 and 7 we take these cards for granted: a ring of the benzene kind with three hydrogen atoms, a CHO, an $\ce{OCH3}$ and an OH. Where do they sit?

The lines have letters again. Carbon: A 191.0, B 153.0, C 148.2, D 128.7, E 126.1, F 115.4, G 110.7, H 55.6. Protons: a 9.77, b 7.42, c 7.39, d 6.96, e 3.84.

::: figure fig:crs-vanillin {fig=a2-10-vanillin-map width=1}
The HMBC map of vanillin. Some of the spots stand as a pair at both sides of a proton signal. Measured: record 597 of the BMRB, by F. Jofre, M. Anderson and J. Markley, 500 MHz, in DMSO; we drew the lines from the raw file.
:::

::: lab lab:crs-vanillin-hmbc (Where do the three groups sit?) {kind=data data=bmrb-maps}

**The HSQC map** has five spots: 9.77/191.1, 7.42/126.2, 6.96/115.3, 7.39/110.5 and 3.84/55.7.

**The COSY map** has one pair of partners among the protons of the ring: 7.42 with 6.96. The record has no list for this map, so we read the raw file. Its axis down is stretched, and the signals do not stand on the diagonal. We set the axis again with the signals at 3.84, 6.96 and 9.77, and then the pair is there on both sides.

**The HMBC map.** We read the heights from the raw file, in units of the noise. The record itself lists only two of these spots.

| Proton | Spots, with height | Pairs around the signal |
| --- | --- | --- |
| a, 9.77 | D 998, G 534, E 326, C 128 | A, 174 Hz apart |
| b, 7.42 | B 625, G 483, A 289, C 62, F 44 | E, 161 Hz apart |
| c, 7.39 | B 706, E 581, A 380, C 272, D 83 | G, 158 Hz apart |
| d, 6.96 | D 998, C 870, B 329, G 73, A 27 | F, 160 Hz apart |
| e, 3.84 | C 2824, G 44 | H, 143 Hz apart |

1. *Hang.* Which proton sits on which carbon atom? Which carbon atoms have no hydrogen?
2. *Compare.* The last column has pairs. What are they? Do they agree with your answer to question 1?
3. *Start.* The CHO proton a sees four carbon atoms. Which one probably carries the CHO, and who stands beside it in the ring? Remember that a CHO has its own bond first.
4. *Walk.* Use COSY to join two CH of the ring.
5. *Close the ring.* Put the six carbon atoms of the ring in order. In a ring of this kind the spots over three bonds are mostly taller than those over two.
6. *Place.* Which carbon atom has the $\ce{OCH3}$, and which one has the OH?
7. *Doubt.* Name two spots of the table that do not help you, and say why.

:::

## Compare {#sec:crs-vanillin-compare}

**The hydrogen atoms.** a sits on A, b on E, c on G, d on F and e on H. Without hydrogen are B, C and D. The pairs of the last column stand at the same five places. They are the bonds H-C that slipped through, with 143 Hz for the $\ce{OCH3}$ and up to 174 Hz for the CHO.

**The start.** a sees D, G and E strongly. The CHO sits on one of the three, and the other two are its neighbours. G and E have hydrogen, so they cannot carry a CHO. The place is D, two bonds away, and G and E stand at its sides, three bonds away.

**The ring.** b and d are partners, so F stands beside E. Now we have G, D, E, F in a row, and only B and C are left. Which one stands beside F? For d on F the way to the direct neighbour has two bonds, and the way to the next one has three. d has 870 with C and 329 with B. So C is the far one, and B stands beside F. The ring is D, E, F, B, C, G.

::: figure fig:crs-vanillin-solved {fig=a2-10-vanillin-solved width=1}
The ring of vanillin with the letters of the lines, and the threads that we used. Blue: COSY. Dashed: HMBC.
:::

Test it with the other two. b on E should have tall spots over three bonds, with B and G: 625 and 483. It has. c on G should have them with B and E: 706 and 581. It has. For b, c and d every spot over three bonds is taller than every spot of the same proton over two bonds.

**The groups.** e, the $\ce{OCH3}$, sees C, over three bonds. So the $\ce{OCH3}$ is on C and the OH on B. In words: CHO at one corner, $\ce{OCH3}$ two corners further, OH three corners further.

**What the clue excludes.** If somebody changes the places of OH and $\ce{OCH3}$, the $\ce{OCH3}$ sits opposite the CHO. Then its carbon atom would be three bonds away from b and from c, and both should show tall spots with it. They have 62 and 272, and their tall ones go to B. This suspect is struck out, as long as you trust the rule of the tall spots. How strong is this rule? In this file it holds wherever we could test it without using it. That is one file.

**Spots that do not help.** C with a (128), C with b (62), G with d (73), A with d (27) and G with e (44) all go over four bonds. Somebody who reads "two or three" beside each of them cannot close the ring. b with F (44) goes over two bonds and is lower than several of the wrong ones. Did you pick two of these? Any two are right, if you gave a reason.

**A small thing that is wrong in the map.** In the raw file the spots stand 0.1 to 0.5 ppm further down than the carbon list says. One row of this map is 0.43 ppm wide. The table uses the letters, and so the shift does not matter.

## Change one thing {#sec:crs-vanillin-change}

Cover the column of the $\ce{OCH3}$ with your hand. How much of the molecule can you still find? And now cover COSY and use only HMBC. Which of the two maps would you give away first?
