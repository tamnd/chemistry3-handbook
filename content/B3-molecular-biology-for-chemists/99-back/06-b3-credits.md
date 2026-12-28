---
title: Pictures, data and where to go next
---

## The pictures

This volume has no photograph. Programs of the book drew every picture, and each program is in the folder `figs/B3` of the repository. Many pictures are drawings of an idea: a zip, a road or a row of tiles is not a molecule. The pictures of a helix, a bead, a ribosome or a pair of scissors are different. There the atoms stand where a measurement put them, and the caption names the entry. The programs have the MIT licence, and you may change them.

The text has the licence CC BY-NC-SA 4.0: share it and change it, name the source, do not sell it, and pass it on under the same terms.

## The structures {#sec:b3-table-structures}

The files of the Protein Data Bank have the licence CC0 1.0, so everybody may use them for everything. The people who measured them still have a right to their names. The book took atoms out of the files, and some of them were turned and shifted as a whole. This changes no distance and no hand.

| Entry | What it shows | Chapter | Source |
| ------- | -------------------------------------------- | ------- | ---------------------------- |
| 1BNA | a double helix of twelve pairs | 1 | [@drew1981] |
| 1KX5 | DNA round its bead of proteins | 3 | [@davey2002] |
| 2FMS | a copying machine with a letter in place | 4 | [@batra2006] |
| 1KLN | a copying machine with the end in the other pocket | 4 | [@pdb1kln] |
| 3BEP | the ring that slides along DNA | 4 | [@georgescu2008] |
| 1TTD | two T that light has joined | 5 | [@pdb1ttd] |
| 1EMH | a letter turned out into a pocket | 5 | [@pdb1emh] |
| 6ALH | the reading machine with its message | 6 | [@pdb6alh] |
| 4R0D | an RNA that cuts itself out | 7 | [@robart2014; @pdb4r0d] |
| 5LJ3 | the machine that splices | 7 | [@galej2016; @pdb5lj3] |
| 1EHZ | a transfer RNA | 8 | [@shimoore2000; @pdb1ehz] |
| 4Y4P | a ribosome with its three places | 9 | [@polikanov2015; @pdb4y4p] |
| 1EFA | a repressor on its place | 10 | [@bell2000; @pdb1efa] |
| 1ERI | the scissors on their word | 11 | [@pdb1eri] |
| 4INS | insulin | 11 | [@baker1988] |
| 3KTQ | the copying machine that bears the heat | 12 | [@pdb3ktq] |
| 4UV3 | a pore out of nine chains | 13 | [@pdb4uv3] |
| 4OO8 | the protein that finds a place by its RNA | 14 | [@nishimasu2014] |

## The data

Each set stands in `data/B3` with a script that gets it or checks it, the licence that we read, and a note on its errors. No set belongs to a person that a reader could find.

| Folder | What is in it | Source |
| ------------------------ | ------------------------------------ | -------------------- |
| `bands-of-1958` | seven shares of heavy and half heavy DNA, which we measured on a figure | [@meselson1958] |
| `block-of-two-t` | the atoms round two joined T | [@pdb1ttd] |
| `cold-and-warm` | how fast C becomes U in water | [@lewis2016] |
| `copying-machines` | a working place, a ring and one length | [@batra2006; @georgescu2008; @pdb1kln] |
| `errors-of-messages` | wrong letters in a million letters of RNA | [@traverse2016] |
| `genetic-code` | the table of 64 words and 20 numbers for the side chains | [@wikipediageneticcode2026] |
| `insulin-gene` | the 1431 letters of the gene and its five pieces | [@ensemblinsulin2026] |
| `insulin-protein` | the chain of 110 amino acids and its cuts | [@uniprotinsulinhuman2026] |
| `messages-of-insulin` | six messages of one gene | [@ensemblinsulin2026] |
| `path-round-the-bead` | the way of the DNA round a bead | [@davey2002] |
| `places-in-lambda` | where short words stand in the DNA of the phage lambda | [@enalambda2026; @enaecoli2026] |
| `pore-reads` | 4000 reads of the phage lambda out of pores, laid beside its text | [@ena2020lambda; @enalambda2026] |
| `reading-machine` | the atoms round the place where RNA grows | [@pdb6alh] |
| `real-curves` | the light of twelve glasses over forty cycles | [@boggy2010] |
| `repressor-on-dna` | a repressor and its bent DNA | [@pdb1efa; @bell2000] |
| `repressors-and-genes` | how far a repressor turns a gene down | [@razomejia2018] |
| `scissors-and-insulin` | the scissors on DNA, and insulin | [@pdb1eri; @baker1988] |
| `short-helices` | heat, entropy and melting of 21 short helices | [@yushin2023] |
| `sixty-one-statements` | what 61 statements on the changing of genes say | [@brokowski2018] |
| `splicing-structures` | two machines that splice, atom beside atom | [@robart2014; @pdb4r0d; @galej2016; @pdb5lj3] |
| `three-places` | the three transfer RNAs in a ribosome | [@pdb4y4p; @polikanov2015] |
| `transfer-rna` | the path of one transfer RNA | [@shimoore2000; @pdb1ehz] |
| `two-labels` | two labels, two half-lives and two shares | [@hershey1952] |

One table is not measured, and its page says so. In `two-labels` the six counts are invented: a program made them from the shares of the paper, with a scatter by chance.

For `bands-of-1958` and `cold-and-warm` we found no free licence. So these folders have single numbers and no table, picture or sentence of the paper.

We are in debt to these people. Gregory Boggy and Peter Woolf printed the light of each glass after each cycle and not only the result. So in Chapter 12 you can find for yourself where a curve crosses the line. Manuel Razo-Mejia and his colleagues gave their measured shares to everybody, and Chapter 10 could put a sum over states beside them. And a laboratory put a plain test run with the phage lambda into a public archive, so in Chapter 13 we could count real errors.

## The words

Each chapter ends with its own notes, where a claim or a story has its source, and with the list of the works that it cites. Several numbers come from collections such as BioNumbers, and we did not open each paper behind them. Where we read only the abstract of a paper, the notes or the record of the work say it. A box with a wrong idea names the study with students behind it, or it says that we know of none.

Three chapters print the numbers of old experiments with bacteria and their viruses. The volume gives no directions for such work, and that was a decision and not an oversight.

## Where to go next

Not all the volumes behind these doors are written yet. The plan of the series is at github.com/tamnd/chemistry3-handbook, and it says what is ready.

- *Can a chemist change one atom in a protein?* Volume B4 is Chemical Biology. It uses what Chapters 11 and 12 taught you.
- *Why does a chain fold, and how does a protein swing and close?* Volume B7 asks what each atom in a structure rests on.
- *Who makes the primers?* Volume B8 builds DNA and RNA letter by letter, without a cell. It also has the marks on DNA from Chapter 3.
- *How does a hormone reach a switch?* Volume B13 follows a signal from outside the cell to a gene.
- *What can one see of a single molecule?* Volume A13 has the pores of Chapter 13, and it pulls on one thread.
- *What happens when only ten molecules are there?* Volume P17 has the dice behind the switches of Chapter 10.
- *What came of the last chapter for people who are ill?* Volume B20 begins there.

Or stay with paper and pencil. Take the table of words, write a line of thirty letters, and read it in three frames. Only one of them is the one that you meant.
