---
title: Four unknowns
---

**Not yet tested by a person.** The measured numbers come from published curves, and the computed ones from our own run. Nobody has worked through this lab for the book yet.

## The question

Four curves have no names. A computer gives you eight rows of lines, each with a name. Who is who? One of the four belongs to *none* of the eight. Will you notice it, or will you give it the name of the best row? Write down a guess first: how many of the four will you name without doubt?

::: lab lab:irn-four-unknowns (Four unknowns) {kind=data data=Q2/frozen-films}

You need this page, a pencil and an hour. You can stop after Part 2.

**The measured curves.** Each comes from a thin frozen film. For each curve the table has the main bands, as place and height. The tallest band of a curve has the height 100. The curves themselves are in @fig:irn-lab-unknowns.

| film | bands: place in cm⁻¹ (height) |
| :-: | --- |
| P | 3260 broad (82), 2952 (35), 2828 (42), 1460 (16), 1128 (8), 1028 (100) |
| Q | 2976 (42), 1828 (3), 1644 (49), 1452 (50), 1372 (13), 1044 (10), 992 (43), 908 (100) |
| R | 3400 (1), 3004 (7), 1712 (100), 1420 (18), 1364 (51), 1228 (38), 1096 (10) |
| S | 3024 very broad (42), 1728 and 1712 (100), 1408 (31), 1364 (19), 1268 and 1248 (49), 1052 (12), 1016 (19), 928 (10) |

**The computed rows.** B3LYP/6-31G*, one molecule in empty space, *before* any factor. Each row has the strongest line of the part above 2700 and the four strongest below it. The strength stands in brackets, in km/mol.

| molecule | lines in cm⁻¹ (strength) |
| --- | --- |
@unknowntable

**Part 1. Prepare.**

1. Multiply the lines below 2700 by 0.960, and round to the nearest 5.
2. What can neighbours in a film change, and by how much? Write down for which lines you allow 30 cm⁻¹, and for which you allow hundreds.

**Part 2. Name them.**

3. For each film look for the rows whose strongest line below 2000 cm⁻¹ fits.
4. Check the next two bands. Give a name, or write "none".
5. Give each name a mark: 3 for sure, 2 for likely, 1 for a guess.

**Part 3. Judge.**

6. Which bands of the films have no computed partner in their own row? Find a reason for each.
7. For the film without a name: which parts of a molecule must it have? Use the broad band and the tallest one.

*If you have Go,* run `go run ./Q2/cmd/10-labels ../data/Q2 0.96 40` in the folder `examples`. It does the same for the two bottles of Section 3, and you can change the factor and the width.

:::

::: figure fig:irn-lab-unknowns {fig=q2-10-lab-four-unknowns width=1}
The four films. Data from the Cosmic Ice Laboratory of NASA [@hudsongerakines2019; @hudson2018acetone; @luna2018].
:::

## What we found {#sec:irn-lab-found}

Finish your own marks before you read on.

@unknownfound

*Film S belongs to none.* It has a tall band near 1712, as acetone has. So a careless eye calls it acetone, and film R as well. But acetone has its next bands at 1364 and 1228, and nothing broad around 3000. Film S has a hump from 2500 to 3300, which needs an O-H bond that holds on to a neighbour. A C=O bond and such an O-H bond in one molecule: none of the eight has both. The film is acetic acid.

*Bands without a partner.* In film R the weak band at 3400 is the overtone of C=O (@xp:irn-bands-without-a-line). In film Q the one at 1828 is an overtone too, of the tall band at 908. In film P the whole hump at 3260 is an O-H bond in a crowd, and its computed line stands hundreds of cm⁻¹ higher.

**What the result rules out.** "Computed lines are useless, because they never lie on the bands." Three films got their names, with no reference curve.

**What it does not say.** It does not say that the three names are certain. Another molecule, which is not among the eight, could have the same tall bands. And the calculation did not find film S by itself. It was found because a band was *left over*.
