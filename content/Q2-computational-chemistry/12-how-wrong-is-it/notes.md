---
title: Notes
---

## Sources and numbers

The 74 molecules with their measured and computed Gibbs energies come from version 0.52 of the file of FreeSolv [@freesolvfile2017]. The folder `hydration-kinds` of Q2 holds them with the rule by which we chose them. All sums over this list, all intervals and all lists drawn from it are ours. The program `12-doubt` in the folder of examples prints most of them, and the figures compute the others.

The stories of @sec:err-one-line and @sec:err-wrong-name are from the paper of the same table [@mobley2014]. We did not see the old review behind the line of the opening, and the text says so. The values for $\ce{H2}$ from 1960 to 1995 are from two papers that tell the story [@doran2026; @mata2017], and not from the old papers themselves. Of the paper of 2009 [@liu2009] we read the abstract.

The table of five functionals is from a paper on the statistics of errors [@pernot2018]. We changed kcal/mol to kJ/mol and rounded.

The three reference energies in @sec:err-three-ways are from the set W4-11 [@karton2011]. The errors in that section and in @sec:err-that-grow are ours. We made them from the energies of molecules and of single atoms in CCCBDB [@cccbdbenergy2022], which stand in the folders `many-levels` and `free-atoms` of Q2. The four waves of @fig:err-band-or-wave are from the same database, folder `carbon-monoxide-wave`. We did not run these calculations again. Our own runs for the error bar of alanine, with the program PySCF [@sun2026], have not ended, and @rem:err-to-come says so at the place. The two methods of @fig:err-two-heaps, the method that doubles everything, and the tables of the problems are invented, and it says so beside each one.

## History

::: note {for=history}
The idea to break a molecule on paper into small pieces with equal bonds was published in 1970 by Hehre, Ditchfield, Radom and Pople [@hehre1970]. We read only its title and what others say about it [@wikipediaisodesmic2026]. As we understand it, the idea came from need. The computers of that time could treat a small molecule only with a poor method, and energies to atoms were useless. With equal bonds on both sides the same poor method gave heats that a chemist could use.
:::

## For teachers

::: note {for=teachers}
Begin with the bus of @sec:err-next-one. Every student has a list of late buses in the head, and nobody will give the mean as an answer for tomorrow. From there it is a small step to the list of errors.

The activity of @lab:err-find-the-odd-line fits into one lesson. Let two groups change three lines each and exchange the lists. The best discussion starts when a group marks a line that is right. No class has tried it yet, so tell us how it went.

Expect the students to mix up the bar of the mean and the range of the next one. @fig:err-short-bar was drawn for this. Cover the wide band first and ask how many points the narrow one should hold.
:::

## One open question

Is there a way for a method to tell its own error, for one molecule, without any list? Some methods can be made better step by step, and the size of the last step is a sign. Other methods have no such ladder. For them people try to foretell the error with rules learned from many old errors. How well this works for a molecule that is unlike all the old ones is open, and it is the case in which one needs it most.

## Where to read on

- Chapter 13 puts the study of alanine with its error bar into a folder that a stranger can repeat.
- F3, Chapter 6, has the rules for errors with a common cause (@der:prp-shared).
- F5, Chapter 5, has the drawing from your own list and the fits that follow the noise (@def:cur-bootstrap).
- Q3 takes measured heats and high-level calculations together and makes a network of them.
