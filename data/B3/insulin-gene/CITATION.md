# Citation

The gene of human insulin, *INS*: 1431 letters and the places of its five pieces. All chapters of B3 use it.

Ensembl, release 116, gene ENSG00000254647, transcript ENST00000381330.5, <https://rest.ensembl.org/sequence/id/ENST00000381330?type=genomic>, read on 2026-12-26. The book reference is `ensemblinsulin2026`. The amino acids in the check are those of UniProt, entry P01308, <https://rest.uniprot.org/uniprotkb/P01308.txt> (CC BY 4.0), read on 2026-12-25.

## Files

- `extract/gene.txt`: the gene from the first to the last letter of the message, 60 letters in a line, from 5′ to 3′. It is the strand that has the letters of the message, with T for U.
- `extract/pieces.csv`: one row for each piece. The columns are the name, the first and the last letter, counted from 1 in the gene, and the number of letters.
- `fetch.py` checks the two files. With a folder it gets the letters and the places again and compares them.

## Where the gene lies

In the assembly GRCh38 the gene is on chromosome 11, on the reverse strand, from letter 2159779 to 2161209. So letter 1 of our count is letter 2161209 of the chromosome. The start word ATG has the letters 239 to 241, and the stop word TAG the letters 1356 to 1358.

## What it does not say

- It is one reference text. People differ in single letters, and no letter here belongs to a person that a reader could find.
- Ensembl lists other messages of the same gene. This is the one that it calls canonical. How much of each a cell makes is not in the list.
- The first letter is the one with which this entry begins. It says nothing on how exactly a cell keeps to it.

## Uncertainty

A letter is not a measured value with an error, so there is no number after a plus and minus sign. The page of Ensembl gives none for this gene. We checked two things: the message has the length and the pieces that the list gives, and its text from ATG to TAG gives the 110 amino acids of the entry in UniProt without one fault. The letters outside this text, 1098 of 1431, have no such second check here.
