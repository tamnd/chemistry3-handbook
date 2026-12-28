---
title: Tables
---

These are the numbers with which the volume calculates. Many of them say how good a *mean* is and not how good each case is. A number with "about" can be wrong by a factor of two, and a share of errors often by a factor of ten.

## The gene of the book {#sec:b3-gene-print}

The text is that of the reference genome GRCh38, chromosome 11, from 2,161,209 down to 2,159,779 [@ensemblinsulin2026]. It is read against the numbers of the chromosome.

| Piece | Letters of the gene | How many | What becomes of it |
| ------------ | -------------- | -------: | ------------------------------ |
| exon 1 | 1 to 42 | 42 | stays |
| intron 1 | 43 to 221 | 179 | goes |
| exon 2 | 222 to 425 | 204 | stays; the first word begins at 239 |
| intron 2 | 426 to 1212 | 787 | goes |
| exon 3 | 1213 to 1431 | 219 | stays; the stop word ends at 1358 |

::: figure fig:b3-gene-print-1 {fig=b3-00-gene-print-1 width=1}
The first half of the gene. A pale ground marks the letters that stay in the message, and a darker one the text for the protein. Under the middle letter of each word stands its amino acid.
:::

::: figure fig:b3-gene-print-2 {fig=b3-00-gene-print-2 width=1}
The second half. The V at letter 1213 belongs to a word that began before the long intron, with the G at letter 425.
:::

The chain in one line, with its four pieces: 1 to 24 a signal, 25 to 54 chain B, 55 to 89 the piece that goes, 90 to 110 chain A [@uniprotinsulinhuman2026].

## The helix and its sizes {#sec:b3-table-sizes}

| What | Its value | Where you meet it |
| ------------------------------ | -------------------- | -------------- |
| height of one pair | 0.332 nm | @sec:dhm-six-charges |
| one turn | 10.5 pairs | @sec:pkg-turn-tape |
| width of the helix | 2 nm | @sec:dhm-stiffness |
| one pair of letters | 617 g/mol in the mean | @sec:tfp-count-the-rest |
| persistence length | 50 nm, about 150 pairs | @sec:dhm-stiffness |
| DNA on one bead | 147 pairs, 1.67 turns | @sec:pkg-eight |
| insulin gene | 1431 pairs, 475 nm | @sec:dhm-six-charges |
| phage ΦX174 | 5386 letters | @sec:gtl-how-often |
| phage lambda | 48,502 pairs | @sec:gtl-moment |
| *E. coli* | 4.64 million pairs, 1.54 mm | @sec:dhm-coil |
| human, one set | 3.055 billion pairs | @sec:sqc-once-over |
| human, both sets | 6.2 billion pairs, 2.06 m | @sec:pkg-how-full |

## The ten steps {#sec:b3-table-steps}

This is what a step gives when the helix closes, in 1 mol/L of salt at 37 °C, in kJ/mol. The numbers are those of @sec:dna-sum, where you also find enthalpy and entropy. Read each step from 5′ to 3′ on either strand.

| Step | $\Delta G^\circ$ | Step | $\Delta G^\circ$ |
| -------- | -------: | -------- | -------: |
| TA | −2.50 | GT, the same as AC | −6.09 |
| AT | −3.67 | CA, the same as TG | −6.12 |
| AA, the same as TT | −4.26 | GG, the same as CC | −7.66 |
| CT, the same as AG | −5.40 | CG | −9.07 |
| GA, the same as TC | −5.51 | GC | −9.36 |

Each end costs something: 4.05 for an end with G or C, and 4.31 for an end with A or T.

## How often it goes wrong {#sec:b3-table-errors}

| Who | How often | Where you meet it |
| ------------------------------ | -------------------- | -------------- |
| the pocket of a DNA polymerase | about one letter in 100,000 | @sec:rpl-shape |
| the second look | lets about one error in 100 pass | @sec:rpl-back-to-the-end |
| mismatch repair | lets about one error in 1000 pass | @sec:rpl-product |
| all three, measured in *E. coli* | $2.1 \times 10^{-10}$, one letter in five billion | @sec:rpl-take-away |
| RNA polymerase of *E. coli* | $4.6 \times 10^{-5}$, one letter in 22,000 | @sec:trx-mistakes |
| splicing | one seam in 100,000 at best | @sec:rnp-how-often-wrong |
| loading a transfer RNA | about one in 10,000 | @sec:cdn-two-looks |
| ribosome | one word in 1000 to one in 10,000 | @sec:rbs-how-often-wrong |
| the polymerase of a PCR | one letter in 9000, by the first measurement | @sec:pcr-copies-with-mistakes |
| one read of a pore | some letters in a hundred | @sec:sqc-pore |

## How fast {#sec:b3-table-speeds}

| Who | How fast | Where you meet it |
| ------------------------------ | -------------------- | -------------- |
| replication fork of *E. coli* | up to 1000 letters in a second | @sec:rpl-road |
| RNA polymerase of *E. coli* | 40 to 80 letters in a second | @sec:trx-machine |
| ribosome of *E. coli* | 12 to 20 amino acids in a second | @sec:rbs-one-step |
| a strand in a pore | about 450 letters in a second | @sec:sqc-hole |
| one purine falls off, in one human cell | about 5000 in a day | @sec:dmg-rare-and-common |

## The table of words {#sec:b3-table-words}

The table itself is @fig:cdn-two-forms. These are its counts.

| What | How many | Where you meet it |
| ------------------------------ | -------------------- | -------------- |
| words | 64, of which 61 name an amino acid and 3 mean stop | @sec:cdn-the-list |
| changes of one letter | $61 \times 9 = 549$ | @sec:cdn-change-one-letter |
| the amino acid stays | 134, or 24 percent | @sec:cdn-change-one-letter |
| another amino acid | 392, or 71 percent | @sec:cdn-change-one-letter |
| a stop word | 23, or 4 percent | @sec:cdn-change-one-letter |

## Numbers that come back {#sec:b3-table-again}

| What | Its value | Where you meet it |
| ------------------------------ | -------------------- | -------------- |
| $RT$ at 37 °C | 2.579 kJ/mol | @sec:dhm-share-of-errors |
| a factor of ten at 37 °C | 5.94 kJ/mol | @sec:trx-many-weak |
| one phosphate bond in a cell | about 50 kJ/mol | @sec:rbs-price |
| one amino acid in a protein | 4 phosphate bonds | @sec:rbs-price |
| the ribosome against water | $2 \times 10^7$ times faster, 42 kJ/mol | @sec:rbs-ten-million |
| one molecule in a bacterium of 1 fL | 1.7 nmol/L | @sec:swi-how-crowded |
| a word of 6 letters by chance | once in 4096 letters | @sec:gtl-how-often |
| a word of 20 letters by chance | once in $1.1 \times 10^{12}$ letters | @sec:cpr-exact-by-chance |
| unread letters at coverage 1 | 37 percent | @sec:sqc-once-over |

## Time line {#sec:b3-table-time}

| Year | What happened | Where you meet it |
| -----: | -------------------------------------------------- | -------------- |
| 1869 | Friedrich Miescher takes a new substance out of the nuclei of cells | @sec:tfp-two-candidates |
| 1944 | the substance that changes a bacterium is DNA | @sec:tfp-four-glasses |
| 1952 | the thread of a phage goes in, most of the coat stays outside | @sec:tfp-blender |
| 1953 | the double helix | @sec:tfp-equal-pairs |
| 1958 | each new helix has one old strand | @sec:rpl-two-pictures |
| 1961 | words of three letters, and the idea of the repressor | @sec:cdn-one-two-three, @sec:swi-idea |
| 1966 | nearly the whole table of words is read | @sec:cdn-repeats |
| 1970 | an enzyme that cuts exactly at its word | @sec:gtl-how-often |
| 1972 | DNA from two places in one ring | @sec:gtl-one-ring |
| 1974 | the bead of eight histones, foretold from weights | @sec:pkg-eight |
| 1977 | loops in the electron microscope: genes in pieces | @sec:rnp-picture-1977 |
| 1977 | a way to read the letters | @sec:sqc-one-oh-less |
| 1978 | bacteria make the two chains of human insulin | @sec:gtl-two-short-genes |
| 1982 | an RNA that cuts itself without protein | @sec:rnp-tube-1982 |
| 1985 | the first paper on PCR | @sec:pcr-hot-spring |
| 1997 | the bead with its atoms | @sec:pkg-eight |
| 2000 | the large half of the ribosome with its atoms | @sec:rbs-old-enzyme |
| 2001 | the draft of the human text | @sec:sqc-last-eight |
| 2012 | Cas9 cuts in a test tube where its guide says | @sec:cpr-guide |
| 2022 | the human text without a gap, except Y | @sec:sqc-last-eight |

This list is short, and it has only what the book tells. Behind each line stand more people than a page can name.
