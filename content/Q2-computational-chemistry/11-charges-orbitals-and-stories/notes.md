---
title: Notes
---

## History

::: note {for=history}
Robert Mulliken gave the rule of halves in 1955, in the first of a row of papers on counting electrons in molecular orbitals [@mulliken1955]. The names of the five rules in this chapter come from papers between 1950 and 2013. We could open only the summary of the youngest one. For the four older ones we know the titles and what later papers say about them.
:::

::: note {for=history}
The set of a program was small in those years. With one function for each orbital of an atom, the question "to which atom does this function belong?" has a good answer. The trouble began when the sets grew. The rule stayed as it was, and the thing that it counted had changed.
:::

## Our numbers

*The runs.* All charges, dipole moments and levels without a source are our own, in `data/Q2/charges-3`, with the program that made them. The shape is the minimum of B3LYP/6-31G*. The dipole moments and charges belong to this shape and not to the measured one.

*What has not ended.* On 28 December 2026 the folder had the tables of three runs of 29, all for water. Water in def2-TZVP and aug-cc-pVTZ is still to come. So are methanol, formaldehyde, ammonia, dimethyl ether, acetone, propane and butane, the light that three molecules take up, the clouds in a large set and the potential on walls. The places in the text are marked.

*The numbers of others.* The charges in nine sets, the levels of ten molecules and the gaps are from CCCBDB, a collection of NIST [@cccbdbcharges2022; @cccbdblevels2022]. We copied them into `data/Q2/levels-and-charges`. Each stands at the shape that its own method and set found. With 6-31G\* and B3LYP this is our shape too, and still the charge of oxygen is −0.774 there and −0.794 in our run. Our program uses five d functions on an atom. Some programs use six with this set. We have not tested if this explains the difference.

*The rules in our program.* The names "Mulliken" and "Löwdin" mean what the text says. For "intrinsic" the small set is the one that PySCF brings along. For "Hirshfeld" the free atoms come from Hartree-Fock in the same set, with their electrons spread evenly over all directions. Other programs take other free atoms, and their charges can differ in the second digit. For "field" we took four walls at 1.4, 1.6, 1.8 and 2.0 times the size of the atoms, and we kept the sum of the charges at zero. We added no rule that pulls the charges toward zero, as many force fields do.

*The orbitals of water.* The pictures in Section 5 are from Hartree-Fock with the smallest set, STO-3G. They show the idea, and their levels are far from the measured lines. The maps of the density come from the same orbitals. For the turn to bonds and lone pairs we used a short program of our own with the rule of Boys. The two pictures give the same density matrix to four digits, and `fetch.py --check` tests this.

*What nobody has done.* No person has yet worked through the two labs. The numbers in them come from a program. Nobody has repeated our runs with another program.

## One open question

The rules do not agree on a number. Do they agree on an order? If you take 100 molecules and ask which has the most negative oxygen atom, will five rules give five lists or one? Studies with thousands of molecules look at such trends, and some authors look for the rule that agrees best with all others [@manz2020]. Is the rule in the middle the best one? A mean of opinions is still an opinion.

## Where it goes

Q4 cuts the density with its own hills and valleys. Q7 cuts the *energy* between two molecules into parts, and there the same quarrel comes back. O3 and O18 use orbitals to talk about reactions. Chapter 12 looks at a test that also needs a choice, and Chapter 13 has a box of water with charges on it.

## Other books

S14 explains why oxygen pulls more than carbon. P1, Chapter 11 has the dipole moment from two charges, and Q1, Chapter 14 asks what an orbital is.

## Talk about it

1. Two groups publish the charge of the same atom, −0.45 and −0.82. A journalist writes: "Scientists disagree." Do they?
2. The number of people in a city also depends on a rule. Which rules do you know? Would you say that the number is "not real"?
3. A picture of a potential goes into a school book. The red and the blue have the strongest tones of the paint box. What would you change?

And one thing to do. Find a paper or a page with charges of atoms. Look for the rule, the method and the set. Then look for a sentence in the text that uses the charges as a reason. Would it survive another rule? Tell somebody what you found.
