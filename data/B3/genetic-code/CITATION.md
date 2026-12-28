# Citation

The standard table of the genetic code, all 64 words, and one number for each of the 20 amino acids. B3, Chapter 8, draws every table and wheel from it.

- The table is common knowledge and no single work is its source. We typed it once as a string of 64 letters in the order U, C, A, G, and compared it word by word with the table "DNA and RNA codon tables" of Wikipedia, <https://en.wikipedia.org/wiki/DNA_and_RNA_codon_tables>, read on 2026-12-27. The two agree in all 64 words. The book reference is `wikipediageneticcode2026`.
- The hydropathy index is that of Kyte and Doolittle (1982), taken from the table of the page "Amino acid" of Wikipedia, `wikipediaaminoacid2026`. The article of 1982 was not read. The same numbers are in the figures of B1, Chapter 3.

## Files

- `extract/words.csv`: one row for each of the 64 words. `word` has the letters of the message, from 5′ to 3′; `letter` is the sign of the amino acid, or `*` for a stop word.
- `extract/amino-acids.csv`: the sign, the short name, the name and the hydropathy index. A high number means that the side chain stays away from water.
- `fetch.py` checks the two files and prints the counts of the chapter. With a folder it gets the page again and compares all words. With `--shuffle N` it computes N tables of chance.

## The tables of chance

A table of chance keeps the groups of words and the three stop words, and deals the 20 names out anew. Its number is the mean change of the hydropathy index over all changes of one letter that do not lead to or from a stop word; a silent change counts as 0. The standard table has 2.03. In 1,000,000 tables of chance the mean was 2.58 and the smallest 1.69, and 3011 tables were as good as ours or better. With the square of the change it was 7739. This is our own computation of 2026-12-28, with one fixed start of the random numbers. A second program with other random numbers and 20 million tables found 3080 and 7872 for each million.

## What it does not say

- It is the standard table. Mitochondria and a few living things read some words in another way.
- It does not say how often a cell uses a word.

## Uncertainty

The table is not a measured value with an error. The hydropathy index is a choice of two authors: other scales put some amino acids in another order, and then the share of better tables changes.
