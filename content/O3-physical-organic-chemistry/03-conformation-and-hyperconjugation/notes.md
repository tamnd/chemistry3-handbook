---
title: Notes
---

## History

::: note {for=history}
In the first years of the 1930s it was a fair guess that the two halves of ethane turn freely. A list of 1973 begins with Henry Eyring in 1932, who put the hill at 0.36 kcal/mol [@chao1973]. That is 1.5 kJ/mol, less than the thermal energy at room temperature. Then the measured heats of gases came out too small again and again, and in 1937 J. D. Kemp and Kenneth Pitzer reported 3.15 kcal/mol. A biographical article says that Pitzer found this as a graduate student, and that it upset what people took for granted [@wikipediapitzer2026].

E. Bright Wilson gave about 3 kcal/mol in 1938. The usual reason for it was the crowding of the hydrogen atoms [@wikipediahyperconjugation2026]. It stood in the books for more than sixty years. In 2001 the paper in *Nature* made it a question again.

Look at the order. The number was there first, and the reason came later. In 1937 it changed what people believed about molecules. The quarrel of 2001 did not move the number at all.

We read the articles about the papers of the 1930s, and not the papers themselves.
:::

## Where it is used today

Programs that move large molecules carry a table with a hill for each kind of single bond. Such a table does not ask who is right. It needs the heights, and it takes them from measurements and from computed curves like our own in @fig:eth-lengths.

The question of the loan is alive wherever an atom with a lone pair stands beside a bond that could break. If you know which bond stands anti to the lone pair, you know which one is likely to go first. You will use this in the chapters on reactions of this volume and in those on rings with oxygen and nitrogen.

## Where it goes

In Chapter 8 a hydrogen atom is replaced by its heavy brother at just such a place, and a reaction gets slower by a few percent. The loan has weakened the bond, and the heavy atom feels it less. In Chapter 14 the same loan holds a cation together, and there it is large. How a program splits an energy, and which rules people have written down for it, belongs to the volume on computational chemistry.

## Other books

Many books say *eclipsed* for our form on top and *staggered* for the gap form, and *synclinal* for gauche. They count in kilocalories, and ethane has 2.9 or 3.0. If a book tells you one reason only, look at its year and at its middle step. The article on hyperconjugation has both sides and calls the matter not settled [@wikipediahyperconjugation2026].

## Talk about it

1. A recipe says: "The taste comes from the salt and the sugar, 60 to 40." Can this be true? What would one have to do to check it?
2. Is a picture that foretells the right facts for the wrong reason a good picture?
3. Two teams get the same total and different parts. Should a journal print both?

## The hazards of the substances {#sec:eth-hazards}

This chapter needs no substance. All hills, lengths and shares come from tables and computations, and nothing here is a reason to buy, open or smell one. If you meet one of these in a laboratory, its own label counts. The lines below are shortened. It is not a full list, and a substance that is missing here is not harmless.

| Substance | Lines |
| --- | --- |
| ethane, propane, butane, 1,1,1-trifluoroethane | gases that catch fire extremely easily (H220) [@pubchem2026] |
| hexafluoroethane | gas under pressure; the cylinder can burst when heated (H280) [@pubchem2026] |
| methanol | liquid and vapour catch fire easily (H225); poisonous when swallowed (H301), on the skin (H311) and when breathed in (H331) [@pubchem2026] |
| methylamine | gas that catches fire extremely easily (H220); burns the skin and harms the eyes badly (H314); harmful when swallowed [@pubchem2026] |
| 1,1,1-trichloroethane | harmful when breathed in (H332); irritates the skin and the eyes (H315, H319); some lists give a line about cancer [@pubchem2026] |
| 1,2-difluoroethane | catches fire extremely easily (H224); harmful when breathed in (H332) [@pubchem2026], and highly poisonous by its own article [@wikipediadifluoroethane2026]; no instruction of this book uses it |

## Credits for the pictures and the data {#sec:eth-credits}

- *The hills* of the six molecules and the curve of butane are from the page of barriers of internal rotation of NIST [@cccbdbrotation2022], and *the shapes* from its page of experimental shapes [@nistgeometry2022]. Our tables and the distances we computed are in the data set `turn-barriers`.
- *The reported values* of 1932 to 1973 and the entropy are from the report of Chao and co-authors [@chao1973]. We typed the values twice and compared the two copies.
- *Our own computations* of ethane were made with the program PySCF [@sun2026]. They use two small methods, and the numbers are in the data set `ethane-turned`. They show directions and sizes, and they do not compete with the literature.
- *The clouds, the levels and the two rules* A and B are models drawn for this book.
