# Citation

- Protein Data Bank, entry 5ARA, "Bovine mitochondrial ATP synthase state 1a", from cattle, A. Zhou and others, <https://www.rcsb.org/structure/5ARA>. The paper is in *eLife* 4, e10180 (2015). The reference of the book is `zhou2015`.
- Protein Data Bank, entry 2XND, "Crystal structure of bovine F1-c8 sub-complex of ATP Synthase", from cattle, I. N. Watt and others, <https://www.rcsb.org/structure/2XND>. The paper is in *PNAS* 107, 16823-16827 (2010). The reference of the book is `watt2010`.

The files came from the European copy of the archive, <https://www.ebi.ac.uk/pdbe/entry-files/download/>, on 2026-12-27.

## Files

The places are in Å, as the entries give them. Only the α carbon of each amino acid is here. `chain` and `place` are the letter and the number in the entry, `unit` is the amino acid, and `part` is the name of the protein.

| File | What it holds |
| --- | --- |
| `extract/machine-5ara.csv` | the 4638 α carbons of the whole machine |
| `extract/motor-2xnd.csv` | the 3892 α carbons of the head, the shaft and the ring with eight teeth |

The entry 5ARA gives chain W the name of the beta subunit. By the paper it is the a subunit, the one with the two passages beside the ring, and `part` says `a`.

## Uncertainty

2XND comes from X-rays at a resolution of 3.5 Å. 5ARA comes from pictures with an electron microscope at 7.4 Å. In such a map one sees rods and not single atoms, so a place in it can be wrong by several Å. The entries give no error for a place.
