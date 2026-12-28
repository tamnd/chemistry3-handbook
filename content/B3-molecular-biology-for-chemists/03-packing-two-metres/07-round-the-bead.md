---
title: Round the bead
---

**A lab on paper.** You need a pencil and a pocket calculator.

## The question {#sec:pkg-data-question}

You have the places of the atoms of a real bead, and nothing is drawn yet. Can you find from two lists of numbers how the DNA goes round? I expect that one phosphorus atom is at most ______ times as far from the axis as another one.

::: lab lab:pkg-round-the-bead (Round the bead) {kind=data data=B3/path-round-the-bead}

The numbers come from entry 1KX5 of the Protein Data Bank [@davey2002]. We laid an axis through the bead, so that the DNA goes round it. The middle pair has the number 0.

*The first list* follows 22 phosphorus atoms of one strand. It gives their distance from the axis of the bead.

| Atom | nm | Atom | nm | Atom | nm |
| ---: | ---: | ---: | ---: | ---: | ---: |
| −18 | 5.24 | −10 | 4.38 | −2 | 3.17 |
| −17 | 5.14 | −9 | 4.84 | −1 | 3.56 |
| −16 | 4.85 | −8 | 5.10 | 0 | 4.17 |
| −15 | 4.34 | −7 | 5.04 | 1 | 4.68 |
| −14 | 3.67 | −6 | 4.73 | 2 | 4.93 |
| −13 | 3.40 | −5 | 4.17 | 3 | 4.97 |
| −12 | 3.42 | −4 | 3.62 | | |
| −11 | 3.82 | −3 | 3.21 | | |

*The second list* follows the middles of the pairs. It gives the angle by which the thread has gone round the axis.

| Pair | Angle | Pair | Angle | Pair | Angle |
| ---: | ---: | ---: | ---: | ---: | ---: |
| −70 | 40° | −20 | 268° | 30 | 498° |
| −60 | 85° | −10 | 314° | 40 | 544° |
| −50 | 131° | 0 | 360° | 50 | 589° |
| −40 | 177° | 10 | 406° | 60 | 635° |
| −30 | 223° | 20 | 452° | 70 | 679° |

**Your work.**

1. **Draw the first list.** Put the number of the atom to the right and the distance upward, from 3 to 5.5 nm. Join the points by a smooth line.
2. **Crests and valleys.** At which atoms is the line highest, and at which lowest? How many steps are from one crest to the next?
3. **What is the wave?** Say in one sentence why the distance goes up and down.
4. **The middle.** Take the mean of a crest and a valley. What does it tell you? And half of their difference?
5. **How many times inside?** The bead has 147 pairs. How often does this strand touch its inner side? How often do both strands together do so?
6. **Go round.** How many degrees belong to ten pairs in the middle of the second list? How many pairs make one full turn?
7. **All of it.** How many turns do 146 steps make? Compare with the 1.67 of the books.
8. **A length.** The pairs are 0.33 nm apart. How long is one turn, and which radius follows? Compare it with step 4.
:::

## Compare {#sec:pkg-data-compare}

::: figure fig:pkg-data {fig=b3-03-data-distance-round-the-bead width=1}
The distance of each phosphorus atom of one strand from the axis of the bead. The dots are the places in the entry, and the line only joins them. The flat line is the mean distance of the pairs. Data: Davey and others 2002, entry 1KX5, Protein Data Bank, CC0 1.0. We fitted the axis and computed the distances.
:::

*Step 2.* Crests at −18, −8 and 3, valleys at −13 and −2. From crest to crest are 10 and 11 steps.

*Step 3.* The strand winds round the axis of its own helix. So it is once outside and once inside in each turn of 10 or 11 pairs.

*Step 4.* $(5.10 + 3.17)/2 = 4.1$ nm. This is where the axis of the DNA runs. Half the difference is 1.0 nm, and this is about the distance of the phosphorus from the axis of the helix. Two circles of different size are in one wave.

*Step 5.* In the whole list the strand has 14 crests, so it is inside about 14 times. The other strand is inside just as often, a few pairs beside it. The protein holds the DNA where the narrow groove looks inward, between the two. So we count 14 places and not 28.

*Step 6.* About 45.8° for ten pairs. A full turn takes 79 pairs.

*Step 7.* $146 \times 4.57° = 667°$, or 1.85 turns. At the two ends the thread runs straighter, and the whole count of the entry is 1.83. The 1.67 of the books leaves out these ends. All these numbers describe the same bead.

*Step 8.* $79 \times 0.33 = 26$ nm, and $26/2\pi = 4.1$ nm. It fits step 4. *Two lists that know nothing of each other give the same circle.*

## What these numbers cannot do {#sec:pkg-data-limits}

They come from a crystal at low temperature, with a DNA text that was chosen because it makes good crystals. In the nucleus the ends of the thread come off and lie down again all the time, and the list shows only one state. It also cannot tell you what holds the thread. For this you need the atoms of the protein, and the energies.
