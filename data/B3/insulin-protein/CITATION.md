# Citation

The 110 amino acids of the chain that a cell builds first from the message of insulin, and the parts of this chain. B3, Chapter 8, compares the translated text with it.

UniProt, entry P01308, INS_HUMAN, <https://rest.uniprot.org/uniprotkb/P01308.txt>, read on 2026-12-27. The book reference is `uniprotinsulinhuman2026`.

## Files

- `extract/chain.txt`: the 110 amino acids in one line, each with its sign of one letter, from the first one that is made to the last.
- `extract/parts.csv`: the parts of the chain with the numbers of their first and last amino acid.
- `fetch.py` checks the two files against the gene in `data/B3/insulin-gene`. With a folder it gets the entry again and compares it.

## What it does not say

- The two pairs at 55 to 56 and at 88 to 89 have no name in the entry. They are not in any part that it lists, and we call them "pair" here.
- The entry has notes on many exchanges of single amino acids that somebody found in people. We took none of them.

## Uncertainty

An amino acid at a place is not a measured value with an error. The entry agrees with the translated text of the gene at all 110 places. For the numbers 25 to 54, 57 to 87 and 90 to 110 the entry also names work on the protein itself. There two ways that do not need each other give the same chain. For the other 28 places the entry has only read genes and messages, so there the agreement tests the reading and not the table.
