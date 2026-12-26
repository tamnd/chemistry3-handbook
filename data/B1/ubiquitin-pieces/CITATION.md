# Citation

**Simulated.** No instrument measured these twelve masses. `fetch.py` cuts a real sequence as trypsin does, computes the mass of each piece with one proton and gives it a small random error with a fixed seed. The sequences are those of ubiquitin in three entries of UniProt: P0CG47 (human, <https://rest.uniprot.org/uniprotkb/P0CG47.txt>), P0CG63 (baker's yeast, <https://rest.uniprot.org/uniprotkb/P0CG63.txt>) and P0CH32 (thale cress, <https://rest.uniprot.org/uniprotkb/P0CH32.txt>). The reference of the book is `uniprotubiquitin2026`. Cite the set as "simulated numbers, Chemistry 3.0, data set ubiquitin-pieces".

## Files

| File | What is in it |
| --- | --- |
| `extract/masses.csv` | twelve masses in g/mol, for the lab `lab:wgh-ubiquitin-pieces` in Chapter 13 of B1 |
| `fetch.py` | the three sequences, the masses of the residues, the seed, and the check of the numbers of the lab |

## Uncertainty

The error of a mass has a spread of 0.004, chosen by us as that of a good instrument for small pieces. One piece carries an oxygen atom more, because this happens often to a methionine at the end of a chain. The entries hold the chain several times, one behind the other; the program uses it once.
