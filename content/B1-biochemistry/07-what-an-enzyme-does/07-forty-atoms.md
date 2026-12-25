---
title: Forty atoms
---

You have seen the pocket of lysozyme in a drawing, and somebody else had put the dotted lines in. Can you find them yourself, with nothing but a list of numbers? You need a pencil and a calculator. A spreadsheet saves time. You touch no substance.

::: lab lab:enz-pocket-distances (Find the hydrogen bonds) {kind=data data=lysozyme-pocket}

Here are 40 atoms of the file 1HEW [@cheetham1992]. On the left is the sugar, with all 15 atoms of unit 1 and one atom of each of the other two units. On the right are 23 atoms of the protein. The places $x$, $y$ and $z$ are in Å, rounded to two digits. The first letter of a name is the element. In the protein, N, CA, C and O without anything else belong to the *backbone*, and all longer names belong to a side chain. CA is the α carbon.

| Sugar | $x$ | $y$ | $z$ | Protein | $x$ | $y$ | $z$ |
| --------- | ----- | ----- | ----- | ------------- | ----- | ----- | ----- |
| C1, unit 1 | 5.99 | 25.24 | 25.98 | Glu 35, OE1 | 5.55 | 24.20 | 18.42 |
| C2, unit 1 | 4.85 | 24.30 | 26.45 | Glu 35, OE2 | 3.98 | 25.67 | 18.91 |
| C3, unit 1 | 4.05 | 24.99 | 27.54 | Asp 52, OD1 | 8.58 | 21.17 | 23.71 |
| C4, unit 1 | 5.04 | 25.55 | 28.62 | Asp 52, OD2 | 9.99 | 21.80 | 22.16 |
| C5, unit 1 | 6.31 | 26.23 | 28.11 | Leu 56, O | 2.45 | 20.88 | 20.34 |
| C6, unit 1 | 7.34 | 26.47 | 29.19 | Gln 57, O | 5.05 | 20.89 | 21.95 |
| C7, unit 1 | 3.63 | 22.67 | 25.01 | Ile 58, CA | 3.86 | 18.80 | 23.50 |
| C8, unit 1 | 2.74 | 22.56 | 23.83 | Ile 58, C | 5.16 | 18.52 | 24.26 |
| N2, unit 1 | 4.01 | 23.94 | 25.30 | Asn 59, N | 5.38 | 19.33 | 25.29 |
| O1, unit 1 | 6.69 | 24.49 | 24.99 | Asn 59, CB | 6.73 | 20.77 | 26.70 |
| O3, unit 1 | 3.15 | 24.10 | 28.22 | Asn 59, CA | 6.57 | 19.32 | 26.13 |
| O4, unit 1 | 4.20 | 26.57 | 29.46 | Trp 62, NE1 | 6.69 | 23.48 | 31.71 |
| O5, unit 1 | 6.94 | 25.34 | 27.12 | Trp 62, CD1 | 6.17 | 22.43 | 31.00 |
| O6, unit 1 | 7.94 | 25.19 | 29.72 | Trp 63, NE1 | 2.35 | 21.32 | 28.57 |
| O7, unit 1 | 4.00 | 21.79 | 25.64 | Trp 63, CD1 | 2.78 | 20.08 | 28.15 |
| O6, unit 2 | 0.15 | 25.11 | 31.89 | Trp 63, CE2 | 1.30 | 21.15 | 29.43 |
| O6, unit 3 | -0.69 | 30.49 | 34.12 | Trp 63, CZ2 | 0.54 | 22.10 | 30.10 |
|  |  |  |  | Asp 101, OD2 | -1.50 | 24.34 | 33.46 |
|  |  |  |  | Asn 103, OD1 | -0.78 | 30.09 | 31.75 |
|  |  |  |  | Ala 107, O | 2.96 | 26.39 | 24.44 |
|  |  |  |  | Trp 108, NE1 | 0.74 | 22.80 | 21.23 |
|  |  |  |  | Trp 108, CD1 | 1.42 | 23.91 | 20.76 |
|  |  |  |  | Trp 108, CE2 | -0.40 | 23.22 | 21.88 |

The distance between two atoms comes from the rule of Pythagoras in space:
$$ d = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2 + (z_1 - z_2)^2} . $$

1. *Try the formula.* Take N2 of unit 1 and the O of Ala 107. Do you get \qty{2.80}{Å}?
2. *Choose.* We call it a hydrogen bond when both atoms are N or O and they are 2.6 to \qty{3.2}{Å} apart. Which atoms of the table can you leave out at once? How many pairs of a sugar atom and a protein atom stay?
3. *Save work.* If already the two values of $x$ differ by more than \qty{3.2}{Å}, the distance is larger, whatever $y$ and $z$ are. The same is true for $y$ and for $z$. Go through the pairs with this rule and do no other arithmetic. How many pairs survive?
4. *Compute* the distance for each survivor. Which ones are hydrogen bonds by our rule? Say for each one whether the backbone or a side chain holds the sugar, and who brings the H.
5. *Doubt.* Two of the distances are *shorter* than \qty{2.6}{Å}. What could be wrong with them? The title of the file is a clue: "Refinement of an enzyme complex with inhibitor bound at partial occupancy".
6. *The oily end.* C8 is the $\ce{CH3}$ of the extra group. Find its three nearest atoms in the protein. Is any of them a hydrogen bond?
7. *The scissors.* How far is each of the two O atoms of Glu 35, and of Asp 52, from the nearest atom of the sugar?

:::

## Compare {#sec:enz-atoms-compare}

Do your own work first.

*Step 2.* All C atoms go. There are 9 atoms of N and O in the sugar and 13 in the protein, so $9 \times 13 = 117$ pairs stay.

*Step 3.* Eight of the 117 survive. This trick is not a toy. Programs that look for contacts among many thousand atoms begin in the same way.

*Step 4.* Four pairs are hydrogen bonds by our rule.

| Sugar, unit 1 | Protein | $d$ in Å | Who brings the H? |
| ---------------- | ---------------------------- | -------- | ------------------------------ |
| N2 | O of Ala 107, backbone | 2.80 | the N-H of the sugar |
| O7 | N of Asn 59, backbone | 2.84 | the N-H of the protein |
| O3 | NE1 of Trp 63, side chain | 2.91 | the N-H of the protein |
| O6 | NE1 of Trp 62, side chain | 2.91 | the N-H of the protein |

In the first line the O of the protein has no H, so the sugar must bring it. In the others the protein has an N-H and no free pair to give. Look at the first two lines together. One group of the sugar, an NH beside a CO, gives a hydrogen bond on one side and takes one on the other. The backbone answers it with the same group. It is what two strands of a protein do with each other.

Two more survivors are too far apart. O4 is at \qty{4.56}{Å} from Trp 62. O7 is at \qty{3.40}{Å} from the N of Trp 63, just outside of our rule. Would you count it? The N-H of Trp 63 has only one H, and O3 has it already. So we do not. But notice what this means: *the limit of 3.2 is a choice.* Nature has no line there.

*Step 5.* The last two survivors are O6 of unit 2 with Asp 101, \qty{2.40}{Å}, and O6 of unit 3 with Asn 103, \qty{2.41}{Å}. Hydrogen bonds between O and O are hardly ever so short. "Partial occupancy" says that the sugar sat in only a part of the molecules of the crystal. In the others there was water in the pocket. The X-rays see the mean of all of them, so the places of units 2 and 3 are less sure than the places of the protein. There may well be a hydrogen bond in both cases. We would not believe its length.

*Step 6.* The nearest are the N of Trp 108 (\qty{3.29}{Å}), the O of Gln 57 (\qty{3.41}{Å}) and CD1 of Trp 108 (\qty{3.60}{Å}). None is a hydrogen bond, because C8 is a carbon atom. Atoms that only touch are 3.3 to \qty{4}{Å} apart, and that is what you see.

*Step 7.* For Glu 35 it is 6.31 and \qty{5.95}{Å}, both to C8. For Asp 52 it is 4.03 and \qty{5.11}{Å}, both to O1. Nothing will be cut here (@ex:enz-lysozyme-site).

## What the list does not say {#sec:enz-atoms-limits}

You found four contacts and named the partners. With the same steps you can open any of the many structures in the Protein Data Bank and ask who holds whom. Three things are missing, and you should know them.

There is no H in the list. X-rays are scattered by electrons, and an H atom has so few that this file does not show it. So a "hydrogen bond" here is always a guess from two heavy atoms at the right distance. For a good guess one also looks at the direction.

There is no *energy* in the list. A short distance does not say how much a contact is worth. To find this out one has to change it and measure, as in @sec:enz-worth.

And there is no *time*. The list is one mean place for each atom, and in water at 37 °C all of them move.
