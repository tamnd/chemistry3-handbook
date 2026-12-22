---
title: A Molecule as a List
---

Try to describe ethanol without its name and without a drawing. You could write a slip of paper like this one: *There are three atoms. Atom 1 is carbon, atom 2 is carbon, atom 3 is oxygen. Atoms 1 and 2 are joined by a single bond. Atoms 2 and 3 are joined by a single bond.*

Whoever gets the slip can draw ethanol. The hydrogens are not on it, and nobody misses them. Carbon has four bonds and oxygen two, so the reader puts three hydrogens on atom 1, two on atom 2 and one on atom 3. You did the same with skeletal formulas in Chapter 5.

Look at what the slip does not say. It says nothing about left and right, and nothing about a zigzag. It has two lists, one of atoms and one of bonds, and these are enough.

## Points and lines {#sec:smi-graph}

@fig:smi-dots shows aspirin first as you know it, and then as the slip would have it. Each atom but hydrogen has become a disc with a number, and each bond is a line between two discs.

::: figure fig:smi-dots {fig=f4-12-drawing-to-dots width=1}
Aspirin as a skeletal formula, and as numbered points with lines between them. The double bonds keep their second line.
:::

::: definition def:smi-graph (Molecular graph) {lean="none: a way to write a molecule, with no statement to prove"}
The **molecular graph** of a molecule is the list of its atoms, each with a number, together with the list of its bonds. Each bond names the two atoms that it joins and says whether it is single, double or triple. Hydrogen atoms are left out when the usual number of bonds gives them back.
:::

The word *graph* comes from mathematics. There a graph is a set of points, some of which are joined by lines. It has nothing to do with the curve that you draw on squared paper.

A program can keep the two lists as they are, or as one square table. @fig:smi-tables has both for ethanol. In the square table, row 2 and column 3 meet in a 1, because atoms 2 and 3 share a single bond. A double bond would give a 2, and two atoms with no bond between them give a 0. Each bond stands in the table twice, since row 3 and column 2 also meet in a 1.

::: figure fig:smi-tables {fig=f4-12-two-tables width=1}
One molecule, ethanol, in four forms. The frames mark one and the same bond.
:::

::: example ex:smi-tables (From two lists to a name)
Somebody sends you these lists. Which molecule is it?

| Number | Atom |
| --- | --- |
| 1 | N |
| 2 | C |
| 3 | O |
| 4 | N |

| Atoms | Bond |
| --- | --- |
| 1 and 2 | single |
| 2 and 3 | double |
| 2 and 4 | single |

*Find the centre.* Atom 2 is in every row of the second list. So the carbon is in the middle, and the other three atoms are around it.

*Draw the bonds.* The carbon has a double line to the oxygen and a single line to each nitrogen.

*Put the hydrogens back.* The carbon has $2 + 1 + 1 = 4$ bonds, so it carries none. Each nitrogen has one bond where it needs three, so it carries two. The oxygen has its two bonds.

The molecule is $\ce{H2N-CO-NH2}$, urea, with the formula $\ce{CH4N2O}$.
:::

## The numbers are only names {#sec:smi-numbers}

Who decided that the end carbon of ethanol is atom 1? You did, and you could have started with the oxygen. The first number can go to any of three atoms, the second to one of two, and the last atom takes what is left. That makes $3 \times 2 \times 1 = 6$ ways to number ethanol, and six pairs of lists that all describe the same molecule.

With 13 atoms the same count gives $13 \times 12 \times 11 \cdots 2 \times 1 = 6{,}227{,}020{,}800$ pairs of lists for aspirin. A drawing has this freedom too, and you can bend it on top of that. @fig:smi-same-graph shows ibuprofen twice. Take any number and look at its neighbours in both drawings: they are the same.

::: figure fig:smi-same-graph {fig=f4-12-same-graph width=1}
Two drawings of ibuprofen with one graph. Atom 9 has the neighbours 8, 10 and 11 in both, and atom 4 has the neighbours 2 and 5.
:::

So two drawings can look different and be the same list, and two lists can look different and be the same molecule. Keep the second half of this sentence in mind. For three atoms you see at a glance that two lists agree. How would you see it for 13? Section 12.5 has an answer, and it is not to stare longer.

## What the list leaves out {#sec:smi-forgets}

A list of atoms and bonds is much less than a molecule. @fig:smi-forgets has three things that got lost.

::: figure fig:smi-forgets {fig=f4-12-what-a-graph-forgets width=1}
Not in the list: how long a bond is and how wide an angle; how a chain is turned; and which of two mirror images is meant.
:::

The first two do no harm here. A program can calculate the lengths and angles, and a chain turns by itself all the time. Butane folded and butane stretched are in one bottle.

The third loss is another matter. L-alanine and D-alanine have the same atoms and the same bonds, so they have the same graph. But they are two substances. A code that shall name one of them needs an extra sign, and Section 12.4 has it.

There is a fourth trouble, and you can see it in @fig:smi-dots. In the ring of aspirin the bond between atoms 5 and 6 is double. In Chapter 5 you learned that you could as well draw the other three bonds as double. That is another list for the same molecule. Section 12.3 shows how to write such a ring so that nobody has to choose.

::: check chk:lists
1. A molecule has the atoms 1 C, 2 O and 3 C, with single bonds between 1 and 2 and between 2 and 3. Is it ethanol?
2. How many rows does the list of bonds of cyclohexane have? And that of hexane?
3. In the square table of a molecule, row 4 has the entries 0, 2, 0, 0, 1 and nothing else. Atom 4 is a carbon. How many hydrogens does it carry?
:::
