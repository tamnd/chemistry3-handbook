---
title: Six Lists, One Formula
---

This lab needs only a pencil. No bottle stands in it, and the six substances are here as lists of numbers. Two of them are phenols that burn the skin and poison through it [@pubchem35dimethylphenol2026; @pubchem3ethylphenol2026], so nobody should wish to have the bottles beside the lists.

## The question {#sec:cnm-six-question}

Six substances have the formula $\ce{C8H10O}$. Somebody measured the carbon lines of each, and the names fell off the files. How many of the names can you put back with counting and zones?

<!-- chb:allow H003 the substances are named here only as lines of a table; the lab uses no solvent and no liquid -->
::: lab lab:cnm-six-isomers (Six lists, one formula) {kind=activity materials=none}

The suspects are 3,5-dimethylphenol, 3-ethylphenol, 1-methoxy-4-methylbenzene, (2-methylphenyl)methanol, (3-methylphenyl)methanol and (4-methylphenyl)methanol. The last three have a $\ce{CH2OH}$ on the ring.

| File | Lines in CDCl₃, ppm |
| --- | --- |
| P | 141.02, 138.47, 128.69, 128.60, 127.98, 124.25, 65.59, 21.61 |
| Q | 157.65, 129.94, 113.81, 55.15, 20.41 |
| R | 137.94, 137.40, 129.25, 127.12, 65.29, 21.16 |
| S | 155.21, 146.38, 129.59, 120.64, 115.06, 112.78, 28.71, 15.32 |
| T | 155.15, 139.58, 122.74, 113.33, 21.16 |
| U | 138.66, 136.13, 130.35, 127.82, 127.56, 126.07, 63.57, 18.68 |

The files P, R and U are the records 540, 520 and 515 of the BMRB, by Francisca Jofre, Mark Anderson and John Markley [@bmrb2026]. Q, S and T are lists that PubChem shows [@pubchem4methylanisole2026; @pubchem3ethylphenol2026; @pubchem35dimethylphenol2026].

1. *Draw* the six suspects and count the kinds of carbon in each.
2. *Compare* with the number of lines. Remember the word "at most". Which suspects fit each file?
3. *Zones.* A carbon of a ring with an oxygen atom on it stands near 155. A $\ce{CH2OH}$ stands near 65, and an $\ce{OCH3}$ near 55. Write the names that are now left beside each file.
4. *Decide.* Which two files keep two names each?
5. *Think ahead.* Which witness could part these two, and what would you ask?

:::

## Compare {#sec:cnm-six-compare}

**The kinds** are 5 for 3,5-dimethylphenol, 6 for 1-methoxy-4-methylbenzene, 6 for (4-methylphenyl)methanol, and 8 for the other three.

**Counting first.** S, P and U have eight lines, so the three suspects with eight kinds share them. R has six lines, which leaves the two suspects with six kinds and in theory the three with eight. For Q and T any of the six could stand there by the count, because lines can fall together. Counting gives an order, and it does not close the files.

**Zones second.** Q has a line at 55.15. Only one suspect has an $\ce{OCH3}$: 1-methoxy-4-methylbenzene. Its sixth line is hidden (@sec:cnm-one-place). S and T have a line at 155 and none between 50 and 70, so they are the two phenols. S has eight lines and T has five. A suspect with five kinds cannot give eight lines, so S is 3-ethylphenol, and T is 3,5-dimethylphenol. P, R and U have a line near 65 and none near 155: these are the three with $\ce{CH2OH}$. R has six lines, and the pattern of a ring with two groups opposite each other. In P and U all eight stand apart, so neither of them is the 1,4 one with its six kinds.

**Is R safe?** Strictly, one of the other two could hide two lines and look like R. But P and U are files of their own, and each file has another name. P and U need the two names with eight kinds, and so (4-methylphenyl)methanol is left for R.

**What stays open.** P and U have eight lines, the same zones and the same DEPT pattern. (2-Methylphenyl)methanol and (3-methylphenyl)methanol stay on the list for both. The only thing that differs is a few ppm: the $\ce{CH3}$ at 18.7 in U and at 21.6 in P. A table of measured rings could turn this into an argument, and our five zones cannot. The proton spectrum can, because it sees who sits next to whom on the ring. We write: "P and U: 2-methyl or 3-methyl, open".

Four names out of six, without a single look at a proton. Did you expect more, or less?
