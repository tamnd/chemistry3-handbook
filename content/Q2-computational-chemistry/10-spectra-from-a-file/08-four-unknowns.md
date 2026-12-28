---
title: Four unknowns
---

**Not yet tested by a person.** The measured numbers come from published curves, and the computed ones from a public table. Nobody has worked through this lab for the book yet.

## The question

Four curves have no names. A computer gives you eight rows of lines, each with the name of a molecule. Who is who? One of the four belongs to *none* of the eight. Will you notice it, or will you give it the name of the best row? Write down a guess first: how many of the four will you name without doubt?

::: lab lab:irn-four-unknowns (Four unknowns) {kind=data data=Q2/frozen-films}

You need this page, a pencil and an hour. You can stop after Part 2.

**The measured curves.** Each comes from a thin frozen film. For each curve the table has the main bands, as place and height. The tallest band of a curve has the height 100. The curves themselves are in @fig:irn-lab-unknowns.

| film | bands: place in cm⁻¹ (height) |
| :-: | --- |
| P | 3260 broad (82), 2952 (35), 2828 (42), 1460 (16), 1128 (8), 1028 (100) |
| Q | 2976 (42), 1828 (3), 1644 (49), 1452 (50), 1372 (13), 1044 (10), 992 (43), 908 (100) |
| R | 3400 (1), 3004 (7), 1712 (100), 1420 (18), 1364 (51), 1228 (38), 1096 (10) |
| S | 3024 very broad (42), 1728 and 1712 (100), 1408 (31), 1364 (19), 1268 and 1248 (49), 1052 (12), 1016 (19), 928 (10) |

**The rows with names.** B3LYP/6-31G*, one molecule in empty space, *before* any factor, computed by others [@cccbdbwaves2022]. Each row has the strongest line above 2700 cm⁻¹, and then up to four of the strongest between 700 and 2700. The strength stands in brackets, in km/mol.

| molecule | lines in cm⁻¹ (strength) |
| ------------------ | ---------------------------------------------------------------- |
| acetaldehyde | 2899 (138), 1841 (156), 1490 (17), 1403 (18), 1137 (25) |
| acetone | 3108 (24), 1824 (152), 1499 (23), 1413 (53), 1245 (79) |
| dimethyl ether | 3022 (160), 1528 (14), 1215 (107), 1136 (38), 958 (35) |
| ethane | 3123 (148), 1538 (15), 833 (9) |
| ethanol, anti | 3007 (77), 1481 (16), 1292 (86), 1124 (23), 1043 (56) |
| formaldehyde | 2967 (165), 1851 (99), 1563 (6), 1280 (13), 1199 (1) |
| methanol | 3041 (86), 1541 (4), 1511 (7), 1400 (28), 1067 (120) |
| propene | 3144 (38), 1738 (10), 1524 (10), 1035 (10), 936 (39) |

(Ethane has only two lines in this part with a strength of at least 1. Each of the two belongs to a pair of motions.)

**Part 1. Prepare.**

1. Multiply the lines below 2700 by 0.960, and round to whole numbers.
2. What can neighbours in a film change, and by how much? Write down for which lines you allow 40 cm⁻¹, and for which you allow hundreds.

**Part 2. Name them.**

3. For each film look for the rows with a strong line near the tallest band of the film below 2000 cm⁻¹.
4. Check the next two bands. Give a name, or write "none".
5. Give each name a mark: 3 for sure, 2 for likely, 1 for a guess.

**Part 3. Judge.**

6. Which bands of the films have no partner in their own row, and which lines of a row have no band in the film? Find a reason for each.
7. For the film without a name: which parts of a molecule must it have? Use the broad band and the tallest one.

:::

::: figure fig:irn-lab-unknowns {fig=q2-10-lab-four-unknowns width=1}
The four films. Data from the Cosmic Ice Laboratory of NASA [@hudsongerakines2019; @hudson2018acetone; @luna2018].
:::

## What we found {#sec:irn-lab-found}

Finish your own marks before you read on.

*Film P is methanol.* The strongest line of this row in our part stands at 1024 after the factor, and the tallest band at 1028. The line at 1451 has the band at 1460. Ethanol has a strong line at 1001, but its strongest one stands at 1240, where the film has nothing.

*Film Q is propene.* The four lines stand at 1668, 1463, 994 and 899 after the factor. The bands are at 1644, 1452, 992 and 908, and the tallest band belongs to the strongest line. No other row has a line near 1644.

*Film R is acetone.* The four lines stand at 1751, 1439, 1356 and 1195, and the bands at 1712, 1420, 1364 and 1228. The misfit at C=O is 39 cm⁻¹ and that at 1228 is 33, so this is no close fit. Acetaldehyde has a strong C=O line as well, at 1767. But it has nothing near 1228, where the film has a tall band.

*Film S belongs to none.* It has a tall band near 1712, as acetone has. So a careless eye calls it acetone, and film R as well. But the film of acetone has its next bands at 1364 and 1228, and nothing broad around 3000. Film S has a hump from 2500 to 3300, which needs an O-H bond that holds on to a neighbour. A C=O bond and such an O-H bond in one molecule: none of the eight has both. The film is acetic acid.

*Bands without a partner.* In film R the weak band at 3400 is the overtone of C=O (@xp:irn-bands-without-a-line). In film Q the one at 1828 is an overtone too, of the tall band at 908. In film P the whole hump at 3260 is an O-H bond in a crowd. One molecule by itself has this band at 3681 [@shimanouchi1972].

*A line without a band.* The row of methanol has a line of middle strength at 1344 after the factor. The list of film P has no band there. In the gas a band stands at 1345, and a table gives it the name O-H bend (@sec:nmd-how-sure). So it belongs to the same group whose stretch is lost in the hump. What a crowd does to an O-H stretch, it does to the bend too: the band moves and gets wide.

**What the result rules out.** "Computed lines are useless, because they never lie on the bands." Three films got their names, with no reference curve.

**What it does not say.** It does not say that the three names are certain. Another molecule, which is not among the eight, could have the same tall bands. And the calculation did not find film S by itself. It was found because a band was *left over*.
