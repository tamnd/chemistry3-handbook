# Citation

The six messages of the gene of human insulin, *INS*, that Ensembl lists. B3, Chapter 7, uses them in a figure and in a data lab.

Ensembl, release 116, gene ENSG00000254647, <https://rest.ensembl.org/lookup/id/ENSG00000254647?expand=1>, read on 2026-12-27. The book reference is `ensemblinsulin2026`.

## Files

- `extract/messages.csv`: one row for each message. The columns are its name, its number at Ensembl, the class that Ensembl gives it, its exons from the first to the last letter, its letters, its amino acids, and whether the text has a stop word. `protein_coding` and `non_stop_decay` are the words of Ensembl. The second one means a message that has a start word and no stop word.
- `fetch.py` checks the table with the letters of `data/B3/insulin-gene`. With a folder it gets the entry again and compares.
- `SHA256SUMS` has the checksum of `entry.json`, the answer of Ensembl on 2026-12-28. It agrees with the table. The checksum changes with a new release of Ensembl, also when the six messages stay the same.

## How the letters are counted

Letter 1 is the first letter of the longest range in the entry, letter 2161221 of chromosome 11 in GRCh38, on the reverse strand. The gene of the book begins 12 letters later. So its letter 1 has the number 13 here, and the start word ATG has 251 to 253.

## What it does not say

- It does not say which of the six a cell makes, in which cells, or how much of each. It is a list of messages for which somebody had evidence.
- We did not look for the evidence behind each entry.
- A message of the class `non_stop_decay` may be a piece of a longer one.

## Uncertainty

The places are whole numbers without an error in the source. We checked that the exons of each message have the length that the entry gives, and that the letters give the number of amino acids of the entry.
