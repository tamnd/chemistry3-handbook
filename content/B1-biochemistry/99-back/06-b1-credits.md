---
title: Pictures, data and where to go next
---

## The pictures

This volume has no photograph. Programs of the book drew every picture, and each program is in the folder `figs/B1` of the repository. An egg, a leaf or a hand is a drawing. The pictures of a protein, a double helix or a sheet of lipids are different: their atoms stand where a measurement or a computed model put them, and the caption names the file. The programs have the MIT licence, and you may change them.

The text has the licence CC BY-NC-SA 4.0: share it and change it, name the source, do not sell it, and pass it on under the same terms.

## The structures

The files of the Protein Data Bank have the licence CC0 1.0, so everybody may use them for everything. The people who measured them still have a right to their names, and the table in @sec:b1-table-structures has the paper of each file. The book took lines out of the files and moved no atom.

## The data

Each set stands in `data/B1` with a script that gets it or makes it, the licence that we read, and a note on its errors.

| Folder | What is in it | Source |
| ------------------------ | ------------------------------------ | -------------------- |
| `blood-colour` | how strongly haemoglobin takes each colour | [@prahlhb] |
| `blood-curve-2022` | the blood of thirty people: where it is half full of oxygen, and how steep the curve is there | [@woyke2022] |
| `dna-neighbours` | the energies of ten steps in a double helix | [@wikipedianucthermo2026; @santalucia1998] |
| `dodecamer` | a double helix with twelve pairs | [@drew1981] |
| `glucose-pairs` | the eleven ways to link two rings of glucose | [@wikipediatrehalose2026] and seven more pages |
| `haemoglobin-two-shapes` | haemoglobin and myoglobin | [@park2006; @phillips1980] |
| `lipid-ladder` | how fast ten substances pass a sheet of lipids | [@walter1986] |
| `lipid-sheet` | twelve molecules out of a computed sheet | [@santuz2015] |
| `lysozyme-letters` | the 129 letters of a protein of egg white | [@uniprotlysozyme2026] |
| `lysozyme-pocket` | the atoms around a sugar in its enzyme | [@cheetham1992] |
| `ribonuclease-bridges` | eight sulfur atoms, and what each bridge is worth | [@wlodawer1988; @klink2000] |
| `two-medicines` | the seats of aspirin and of a statin | [@lucido2016; @istvan2001] |
| `ubiquitin-backbone` | the chain of a small protein | [@vijaykumar1987] |

Four sets are not measured, and their pages say so. `invented-blood-pairs` and `invented-gel` are numbers that we chose. `lysozyme-peaks` and `ubiquitin-pieces` are computed from real sequences of UniProt [@uniprotlysozyme2026; @uniprotubiquitin2026], with a small error by chance that the program adds.

For `lipid-ladder` we found no free licence. So the folder has the ten numbers and not the table of the paper. The numbers of 1913 in Chapter 8 are in `data/P2/michaelis-menten-1913`.

We are in debt to these people. Leonor Michaelis and Maud Menten printed each of their samples and not only their curves, and more than a hundred years later one can still find their two numbers from them. Anne Walter and John Gutknecht took ten substances through one kind of sheet, and that made a ladder of what had been a list.

## The words

Each chapter ends with its own notes, where a claim or a story has its source, and with the list of the works that it cites. Several numbers for cells come from collections such as BioNumbers, and we did not open each paper behind them. Where we read only the abstract of a paper, the notes say it. A box with a wrong idea names the study with students behind it, or it says that we know of none.

## Where to go next

Not all the volumes behind these doors are written yet. The plan of the series is at github.com/tamnd/chemistry3-handbook, and it says what is ready.

- *How does a cell get its ATP?* Volume B2 goes along the paths of Chapter 14 step by step and opens the machine that puts the third phosphate on.
- *How is the text of the genes copied and read?* Volume B3 begins where Chapter 12 stops.
- *How does an enzyme do its work, second by second?* Volume B6 takes Chapters 7 to 9 further, and Volume P4 has the rates from the ground up.
- *How do the reactions go in a flask?* Volume O2 has the same steps with curved arrows, and Volume P3 has the Gibbs energy with all its conditions.
- *How do the instruments work?* Volume A3 has the columns and the spectrometers behind Chapter 13.
- *What happens to such molecules in a pot?* Volume E3 is about food.

Or stay in the kitchen. Break another egg, and count.
