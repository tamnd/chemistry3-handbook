---
title: Notes
---

## Where the numbers come from

::: note {for=data}
Nearly all $\mathrm{p}K_\mathrm{a}$ values of this chapter are from the digital table that IUPAC made from three printed collections [@iupac2026]. Each value has a record there, with the method, the temperature and mostly a word on how good it is. We took the value with the best word, and the set `acids-o1` names each record. For some acids the table has several values, and they differ by a few hundredths, or by a few tenths for the weakest ones.

Values above 20 are of another kind. No one can measure them in water, for water itself would react first. They come from chains of comparisons in other liquids, and different books carry different numbers. In this chapter nothing depends on the exact value.
:::

::: note {for=data}
The charge maps come from a calculation that we made for this volume with the free program PySCF [@sun2026]. It gives the field around a molecule. Then small charges are put on the atoms so that they make the same field, as nearly as they can. Such charges are one possible way to write a cloud as a list of numbers, and other ways give other numbers. The set `charges-o1` has them all, with the dipole moments as a test. The same colours, with the same scale, come back in Chapters 8, 10, 13 and 14.
:::

## A story that is being rewritten

Each textbook tells the inductive effect as this chapter does in its second section: greedy atoms draw electrons through the bonds. The numbers in favour of it have been in the tables for decades. What is new is that one can now compute the charges on the atoms, and measure with great care what the water does. Then the story gets holes. The study of 2025 that we used asks in its title if our textbooks are wrong [@johnson2025]. That is a fair question, and it is open. If you study chemistry, you may read the answer one day, or find it.

## Where it goes

Chapter 4 draws the arrows from the rich places to the poor ones. In Chapter 8 a negative ion meets the blue field behind the carbon atom of a haloalkane, and the holders of charge tell you which group leaves well. In Chapter 10 the pale red field of ethene gets its visitors. Chapter 11 uses the ion of ethyne to make longer chains. And the hydrogen beside a group C=O, with the value 19.3, opens a whole world in Volume O2.

## Other books

The free textbook of Flowers and others has a chapter on acids and bases that begins earlier than this one and goes more slowly [@flowers2019]. The LibreTexts pages that gave us the values of the weakest acids are free to read, too [@libretextsalkynes2026; @libretextsacids2026]. We took no exercise from them.

## Talk about it

1. A friend says: "A rule with exceptions is no rule." Is @law:whe-stable-anion worth learning? What would you do without it?
2. The picture of the pull along the chain foretells the right order of acids, and it may be wrong about the electrons. May a teacher still teach it? What should he say with it?
3. An oxygen atom is "greedy", a proton "goes downhill", and a charge has "two homes". Such words are short and easy to remember. Which of them did this chapter use, and where could one of them lead you to a wrong answer?
