---
title: Old Name or New?
---

An old name is short and says nothing about the drawing. A new one is long and says everything. You will need both all your life, so this section is about two skills. One is to choose between them. The other is to get from an old name to a drawing without trusting anybody's memory, not even your own.

## Which one to write {#sec:rin-which}

Think of who will read it. In a shop, on the telephone and in the kitchen, the old name wins. Nobody finds "2-hydroxypropane-1,2,3-tricarboxylic acid" on the shelf with the baking powder, and everybody finds citric acid. In a text about structure the new name wins, because the reader can draw it.

In all other cases write both, once. "Anisole (methoxybenzene)" costs one word more. From then on you use the short one. This book does the same, and most chemical papers do too. If a mistake could hurt somebody, as with a medicine or an order for a laboratory, add a number from a register or an [[inchikey>]]. Chapter 1 has shown what happens to names on their way from one person to the next.

Some new names have never replaced the old ones. Tartaric acid from wine is 2,3-dihydroxybutanedioic acid, and people find that too long for daily use [@wikipediatrivialname2026]. An old name is a handle, and a systematic name is a plan of construction.

::: misconception mis:rin-old-is-wrong (An old name is not a wrong name)
*"Toluene is the wrong name. The right one is methylbenzene."*

Someone who has worked through three chapters of rules may well think so. But the rules themselves build on old names. You have seen in @sec:rin-twelve that phenol and aniline are parents, and that *4-methylphenol* is a correct systematic name with an old word in it. PubChem heads its record for methylbenzene with the word *toluene* [@pubchem2026].

The test of @sec:rin-both-fine is better than age: does the name lead to exactly one molecule? *Toluene* passes. *Cresol* without a number does not, since three substances share it. Teachers meet this belief, but we found no study that counts it.
:::

## How to look one up {#sec:rin-look-up}

You read *anisole* on a bottle and have no idea what it is. @fig:rin-look-up shows a path that takes two minutes.

::: figure fig:rin-look-up {fig=f4-10-how-to-look-up width=1}
From an old name to a drawing that you can trust. The count tests the drawing, and the second key tests the first record.
:::

It has four steps.

1. Search for the old name in an open record such as PubChem. Write down the formula, the systematic name and the InChIKey. Do not look at the picture yet.
2. Draw the molecule from the systematic name, with the rules of this volume.
3. Count your drawing. Does it have the formula of the record? Now look at the picture as well.
4. Open a second source and compare its InChIKey with the first one, letter by letter.

The [InChIKey]{.idx} is a row of 27 characters that a program computes from the structure. Its first part has 14 letters and depends on which atoms are connected. The second part has 10. It covers what is left, for example the hand of a molecule, and it tells the kind and version of the key. The last letter is about added or missing $\ce{H+}$ [@wikipediainchi2026]. Nobody can read a structure out of a key, and you need not try. You can compare two keys, and that is all they are for. Chapter 12 tells how they are made.

::: example ex:rin-anisole (Anisole, step by step)
*Step 1.* The record for "anisole" says $\ce{C7H8O}$ and RDOXTESZEPMUJZ-UHFFFAOYSA-N [@pubchem2026]. Its own line for the systematic name says "anisole" again, which does not help. In the list of synonyms you find *methoxybenzene*.

*Step 2.* Methoxybenzene is a benzene ring with $\ce{OCH3}$.

*Step 3.* The ring with one place taken is $\ce{C6H5}$, and with $\ce{OCH3}$ it is $\ce{C7H8O}$. This fits.

*Is the formula enough?* No. Four other substances with a ring that you met in this chapter have the formula $\ce{C7H8O}$: the three cresols, which are 2-, 3- and 4-methylphenol, and benzyl alcohol, $\ce{C6H5CH2OH}$. A wrong drawing could pass step 3.

*Step 4.* The encyclopedia has the key RDOXTESZEPMUJZ-UHFFFAOYSA-N [@wikipediaanisole2026]. It is the same, so the two sources mean one molecule. The key of 4-methylphenol begins with IWDCLRJOBJJRNH, and no letter of it is where it was.
:::

Why a second source? A single page can be wrong, and a list of synonyms is the part of a record where mistakes gather, since it is collected from many places. If two pages copy from each other, they share their mistakes. So choose two that have different authors, and draw the molecule yourself in between.

What do two keys say if only one part agrees? If the first part is equal and the second is not, the atoms are connected in the same way, and something else is different. Menthol gives a good pair. The record without a hand has the key NOOLISFMXDJSKH-UHFFFAOYSA-N, and the one for the menthol of peppermint has NOOLISFMXDJSKH-KXUCPTDWSA-N. The first part agrees. In the second record the hand of three carbons is given as well. Chapter 11 explains what a hand is.

Can two different molecules have one key? It is possible, since a short row of letters stands for a long description. It has happened, but it is extremely rare [@wikipediainchi2026].

## Names that say a wrong thing {#sec:rin-traps}

Most old names say nothing about the structure, and that is harmless. A few seem to say something, and it is false. @fig:rin-traps has three.

::: figure fig:rin-traps {fig=f4-10-trap-of-old-names width=1}
Three names and what they seem to say. Below each name you see what the molecule has.
:::

*Carbolic acid* sounds like a carboxylic acid. It is phenol, and there is no $\ce{COOH}$ in it. The name goes back to Friedlieb Runge, who got the substance from coal tar in 1834 and called it *Karbolsäure*, coal-oil acid. He was right in one point: phenol is a weak acid [@wikipediaphenol2026]. The group is the OH on the ring.

*Theobromine* has no bromine. It has the name of the cacao tree, *Theobroma*, and this is Greek for "food of the gods" [@wikipediatheobromine2026]. The atoms in it are carbon, hydrogen, nitrogen and oxygen.

*Nicotinic acid* is not nicotine. It is a form of vitamin B3, and you met it in @sec:rin-where-is-one. In 1867 it was made for the first time, out of nicotine, and it kept the name of its raw material [@wikipedianicotinicacid2026].

The worst case is a name that stands for two things. *Benzoin* is the resin from which benzoic acid got its name, and it is also a pure compound, $\ce{C14H12O2}$, which the resin does not contain [@wikipediabenzoin2026]. Whoever orders benzoin has to say which one.

::: misconception mis:rin-name-tells-content (A piece of an old name is not a piece of the molecule)
*"It ends in* -ol*, so it has an OH group. It has* brom *in it, so there is bromine."*

This is the trap for readers who have learned the rules well. In a systematic name each piece stands for a piece of the molecule, so you take the name apart and draw. Many old names were not put together in this way. *Thymol* has an OH group, and *eucalyptol* has none: its oxygen is part of a ring (@sec:rin-oxa). *Vanillin* and *benzoin* have the same ending, and it tells you nothing about either of them.

So ask first which kind of name you have. If it has numbers, or a parent that you know with groups before it, take it apart. If not, look it up. Teachers see this mistake, and we found no study about it.
:::

## Thirty old names {#sec:rin-thirty-names}

@fig:rin-old-new compares the lengths of thirty old names with those of the systematic ones. Hyphens, commas and brackets do not count. All together, the systematic names are more than twice as long.

::: figure fig:rin-old-new {fig=f4-10-old-name-new-name width=0.85}
Thirty old names. Each dot is a substance: to the right, the length of its old name, and up, the length of the systematic one, both in letters and figures.
:::

The old names have a mean length of 8.9 and the systematic names one of 19.3. Camphor grows from 7 to 32. Look at the one dot below the dashed line. It is formaldehyde, and here the old name is the longer one: *methanal* has 8 letters.

The list of all thirty stands in @lab:rin-thirty. A program has read each systematic name, and the structure agreed with the record [@pubchem2026]. You know most of these names already, or you can read them now. But two lines of that list are wrong on purpose, and the lab asks you to find them.

::: check chk:rin-five
1. You write a page for people who bake. Which name do you use for 2-hydroxypropane-1,2,3-tricarboxylic acid, and what do you do at the first place?
2. Two records have keys with the same first part and different second parts. What do you know?
3. Is there a $\ce{COOH}$ group in carbolic acid, in nicotinic acid and in salicylic acid?
4. Why is it not enough that your drawing has the right formula?
5. You find *decalin* in an old book. Which steps lead you to a drawing, and at which one do you count ten carbons?
:::
