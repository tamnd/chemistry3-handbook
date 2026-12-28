---
title: Four unknowns
---

**Not yet tested by a person.** All numbers come from published curves and tables. Nobody has worked through this lab for the book yet.

## The question

Four curves have no names. You have eight rows of bands, each with the name of a molecule. Who is who? One of the four belongs to *none* of the eight. Will you notice it, or will you give it the name of the best row? Write down a guess first: how many of the four will you name without doubt?

::: lab lab:irn-four-unknowns (Four unknowns) {kind=data data=Q2/frozen-films}

You need this page, a pencil and an hour. You can stop after Part 2.

**The measured curves.** Each comes from a thin frozen film. For each curve the table has the main bands, as place and height. The tallest band of a curve has the height 100. The curves themselves are in @fig:irn-lab-unknowns.

| film | bands: place in cm⁻¹ (height) |
| :-: | --- |
| P | 3260 broad (82), 2952 (35), 2828 (42), 1460 (16), 1128 (8), 1028 (100) |
| Q | 2976 (42), 1828 (3), 1644 (49), 1452 (50), 1372 (13), 1044 (10), 992 (43), 908 (100) |
| R | 3400 (1), 3004 (7), 1712 (100), 1420 (18), 1364 (51), 1228 (38), 1096 (10) |
| S | 3024 very broad (42), 1728 and 1712 (100), 1408 (31), 1364 (19), 1268 and 1248 (49), 1052 (12), 1016 (19), 928 (10) |

**The rows with names.** Each row has the bands of the lone molecule between 800 and 1800 cm⁻¹. These are measured numbers, and they stand here for a perfect program (@sec:irn-two-on-two). Our own computed rows are still to come (@rem:irn-to-come). They will have the strengths too, which no row has here.

| molecule | bands in cm⁻¹ | from |
| ------------------ | -------------------------------------------------- | -------------------- |
| acetaldehyde | 1743, 1433, 1431, 1395, 1352, 1114, 1102, 867 | [@cccbdbethanal2022] |
| acetone | 1731, 1454, 1435, 1426, 1410, 1364, 1216, 1091, 1066, 891, 877 | [@shimanouchi1972] |
| dimethyl ether | 1464, 1452, 1244, 1227, 1179, 1150, 1102, 928 | [@cccbdbmethoxymethane2022] |
| ethane | 1469, 1379, 822 | [@shimanouchi1972] |
| ethanol | 1490, 1464, 1446, 1412, 1371, 1275, 1256, 1161, 1091, 1028, 888, 812 | [@cccbdbethanol2022] |
| formaldehyde | 1746, 1500, 1249, 1167 | [@shimanouchi1972] |
| methanol | 1477, 1455, 1345, 1165, 1060, 1033 | [@shimanouchi1972] |
| propene | 1650, 1470, 1443, 1420, 1378, 1297, 1171, 1045, 991, 963, 920, 912 | [@cccbdbpropene2022] |

(For ethane only the bands with infrared light are given.)

**Part 1. Prepare.**

1. What can neighbours in a film change, and by how much? Write down for which bands you allow 30 cm⁻¹, and for which you allow hundreds.
2. A row has *all* bands, strong and weak. So a band of a row that is missing in the film means little. What does a tall band of a film mean that is missing in a row?

**Part 2. Name them.**

3. For each film look for the rows with a band near the tallest one of the film.
4. Check the next two bands. Give a name, or write "none".
5. Give each name a mark: 3 for sure, 2 for likely, 1 for a guess.

**Part 3. Judge.**

6. Which bands of the films have no partner in their own row? Find a reason for each. (Bands above 1800 cm⁻¹ are not in the rows. Ask for them which bond could be the reason.)
7. For the film without a name: which parts of a molecule must it have? Use the broad band and the tallest one.

:::

::: figure fig:irn-lab-unknowns {fig=q2-10-lab-four-unknowns width=1}
The four films. Data from the Cosmic Ice Laboratory of NASA [@hudsongerakines2019; @hudson2018acetone; @luna2018].
:::

## What we found {#sec:irn-lab-found}

Finish your own marks before you read on.

*Film P is methanol.* The tallest band at 1028 has its partner at 1033, and 1460 lies between 1477 and 1455. The band at 1128 has only 1165 near it. Ethanol has 1028 too. But then the film should have a band near 1091 and one near 888, and it has none.

*Film Q is propene.* The tallest band at 908 has 912. The others follow: 992 has 991, 1044 has 1045, 1372 has 1378, 1452 has 1443, and 1644 has 1650. No other row has a band near 1644.

*Film R is acetone.* 1712 has 1731, 1420 lies between 1410 and 1426, 1364 has 1364, 1228 has 1216, and 1096 has 1091. Acetaldehyde has a C=O band as well, at 1743. But it has nothing near 1228, where the film has a tall band.

*Film S belongs to none.* It has a tall band near 1712, as acetone has. So a careless eye calls it acetone, and film R as well. But the film of acetone has its next bands at 1364 and 1228, and nothing broad around 3000. Film S has a hump from 2500 to 3300, which needs an O-H bond that holds on to a neighbour. A C=O bond and such an O-H bond in one molecule: none of the eight has both. The film is acetic acid.

*Bands without a partner.* In film R the weak band at 3400 is the overtone of C=O (@xp:irn-bands-without-a-line). In film Q the one at 1828 is an overtone too, of the tall band at 908. In film P the whole hump at 3260 is an O-H bond in a crowd. One molecule by itself has this band at 3681 [@shimanouchi1972].

**What the result rules out.** "The lines of a lone molecule are useless, because they never lie on the bands of a film." Three films got their names, with no reference curve.

**What it does not say.** It does not say that the three names are certain. Another molecule, which is not among the eight, could have the same tall bands. And the rows did not find film S by themselves. It was found because a band was *left over*.
