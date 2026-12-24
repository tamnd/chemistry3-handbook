---
title: Where the Oxygen Atoms Stand
---

This lab is made of numbers from a real crystal [@pinkerton2010]. The substance in it is of no use to you, and you will not meet it. You have only the places of its atoms, and they are enough to settle an affair of four years with a pencil.

## The question {#sec:wrg-oxygen-question}

Is there a bridge of two oxygen atoms in hexacyclinol? The structure of 2002 has one. The structure of today has none, but two epoxides in its place. An epoxide is a ring of three, with one oxygen and two carbon atoms that all touch each other.

::: lab lab:wrg-oxygen (Seven oxygen atoms and a ruler) {kind=data data=hexacyclinol-crystal}

The table has the places of 15 of the 30 heavy atoms of one molecule, in Å, counted from a corner of the crystal cell. The atoms have the numbers of the paper. The whole list is in the file `places.csv` of the data set.

| Atom | $x$ | $y$ | $z$ | | Atom | $x$ | $y$ | $z$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O16 | 6.06 | 4.68 | 17.55 | | C5 | 2.33 | 7.51 | 22.31 |
| O21 | 2.34 | 3.02 | 17.85 | | C6 | 3.51 | 8.13 | 21.73 |
| O22 | 2.88 | 6.27 | 17.26 | | C7 | 4.39 | 7.42 | 20.74 |
| O26 | 5.41 | 1.30 | 20.24 | | C10 | 5.27 | 5.81 | 17.96 |
| O28 | 1.12 | 5.50 | 22.62 | | C11 | 4.23 | 5.96 | 16.88 |
| O29 | 3.54 | 7.63 | 23.09 | | C12 | 3.20 | 4.93 | 16.82 |
| O30 | 4.75 | 8.35 | 19.73 | | C13 | 3.18 | 3.91 | 17.90 |
| | | | | | C15 | 5.61 | 3.48 | 18.26 |

The distance of two atoms is $\sqrt{\Delta x^2 + \Delta y^2 + \Delta z^2}$. These lengths help you to judge:

| Bond | O-O | C-O | C=O | C-C |
| --- | --- | --- | --- | --- |
| Length in Å | 1.45 | 1.42 to 1.46 | 1.22 | 1.45 to 1.57 |

The first is from hydrogen peroxide [@herberth2021], the others are from this crystal.

1. *Count.* How many pairs can you make from seven oxygen atoms?
2. *Look.* You do not have to compute all of them. If two atoms differ by more than 2 Å in *one* column, they cannot be bonded. Which pairs are left after this look?
3. *Calculate.* Compute the distances O28-O29, O21-O22 and O16-O22. They are the three shortest of all pairs.
4. *Calculate.* Which carbon atoms are bonded to O29, which to O22, and which to O16?
5. *Decide.* In which of these three cases are the two carbon atoms bonded to each other? What do you call each of the three?
6. *Test it.* The places are uncertain by up to 0.003 Å. Pretend that they are ten times worse. Does your answer to question 3 change?

:::

::: figure fig:wrg-oxygen {fig=a2-13-oxygen-atoms width=1}
The molecule in the crystal with its seven oxygen atoms. The dashed line joins the two that are closest to each other. For comparison, a bridge of two oxygen atoms is drawn beside it on the same scale. Drawn from the data of the lab [@pinkerton2010].
:::

## Compare {#sec:wrg-oxygen-compare}

**The pairs.** Seven atoms make $7 \times 6/2 = 21$ pairs. The quick look strikes out *all* of them. O28 and O29 differ by 2.42 in $x$, O21 and O22 by 3.25 in $y$, O16 and O22 by 3.18 in $x$, and each other pair also has one difference above 2 Å. So the question is answered before you take a square root.

**The distances.**

| Pair | Distance in Å | |
| --- | --- | --- |
| O28-O29 | 3.26 | no bond |
| O21-O22 | 3.35 | no bond |
| O16-O22 | 3.57 | no bond |
| O29-C5, O29-C6 | 1.44, 1.45 | bonds |
| C5-C6 | 1.45 | bond |
| O22-C11, O22-C12 | 1.44, 1.45 | bonds |
| C11-C12 | 1.46 | bond |
| O16-C10, O16-C15 | 1.44, 1.47 | bonds |
| C10-C15 | 2.37 | no bond |

The last digit can differ by one from the full data set, because the table is rounded.

**The verdict.** O29 and O22 each sit in a ring of three: two epoxides. O16 stands between two carbon atoms that do not touch: an ether. The closest two oxygen atoms are 3.26 Å apart, more than twice the length of a bond. The bridge of 2002 is excluded in this crystal.

**The error.** Ten times worse is 0.03 Å. The 3.26 may then be off by some 0.05 Å. A bond would need a change of 1.8 Å.

**What the crystal does not say.** The sample was synthetic. The step from the needle to the fungus is made by the spectra of both, and they are not in this table. In your verdict this is the third line, "what is open", unless you read the papers that compare them.

## Change one thing {#sec:wrg-oxygen-change}

O21 and O28 have only one carbon neighbour each, C13 and C4, at 1.22 Å. O30 has one, too, C7, at 1.42 Å. Which two kinds of groups are these? Which of the seven is left, and what is it?
