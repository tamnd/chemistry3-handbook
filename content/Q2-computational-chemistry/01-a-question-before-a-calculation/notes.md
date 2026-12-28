---
title: Notes
---

## Sources and numbers

The advice to begin with the model and not with the method is from the paper of Bursch, Mewes, Hansen and Grimme on good practice with density functionals [@bursch2022]. We read a large part of it. It is written for people who compute every day, it is free to read, and it is a good second book after this volume.

The total energies of water and of the atoms come from our own runs with PySCF 2.15.1 [@sun2026]. They lie in the folders `water-ladder` of Q2 and `atoms-hf` of Q1, each with the program that made them. The number of the first page, −76.02677 $E_\mathrm{h}$, is one of them. The friend and her message are invented. The energies and the vibrations of ethanol and dimethyl ether are not ours. They come from the database CCCBDB of NIST [@cccbdbenergy2022], and the folder `ethanol-and-ether` of Q2 holds the values that we took, with a program that computes the gaps and the heat again. The three levels of the bent shape, in the order of the text, are MP2/cc-pVTZ, HF/6-31G* and B2PLYP/aug-cc-pVTZ. The −155.0 $E_\mathrm{h}$ in @fig:pln-gas-or-bottle is B3LYP/cc-pVDZ.

The gap between the two shapes of ethanol, 0.5 kJ/mol in favour of the straight one, and the share of 62 % bent molecules come from older work with microwaves and infrared light. We took both from the introduction of a paper of 2022 [@nandi2022], and we did not open the older papers. You can check that the two numbers belong together: two bent shapes at 0.5 kJ/mol give 62 % at 25 °C.

The heats of formation of the two gases are from the tables of NIST [@nistethanolgas2026; @nistdimethylether2026]. For ethanol the table has several values, and its mean is −234 ± 2 kJ/mol.

## History

::: note {for=history}
A total energy of a molecule was once a prize. In 1933 Hubert James and Albert Coolidge computed the one of hydrogen with thirteen terms, when there were no electronic computers yet [@jamescoolidge1933]. Q1, Chapter 11, has their curve. For water a number like that of your friend takes a second today. What has not become faster is the question. Now one can answer a thousand bad questions in a night.
:::

## For teachers

::: note {for=teachers}
The activity of @lab:pln-write-the-plan needs no computer, and we would put it *before* the first hour with a program. Let the pairs exchange their pages, and collect the holes on the board by part. We expect most holes in parts 3 and 5. No class has tried it yet.

A short start for a lesson: write "−76.02677" on the board without a word and wait. Write down every question that comes. When there are seven, open the book at @fig:pln-opening.
:::

## One open question

How large is the error of a calculation for *one* molecule that nobody has measured? This chapter used the usual error of a method, a mean over many molecules. But your molecule is not a mean. It would be good if a program printed its own error bar, for this molecule and for this question. One idea is to run many slightly different functionals and to look at the spread. Another one is to fit the errors that are known. Whether such a bar is honest for a molecule unlike all the others is not settled. Chapter 12 comes back to it.

## Where to read on

- Chapter 2 has the price list: what a method costs, and what error you get for it.
- Chapter 3 is about the sets with the odd names, and why "aug" was so good for the dipole moment.
- O3, Chapter 13, is about the surface on which all these points lie (@def:dyn-surface).
- P3 has the way from a Gibbs energy to a constant (@sec:ext-factor).
