# Citation

Places of atoms from one entry of the Protein Data Bank, turned and shifted.

- 6ALH: J. Y. Kang and S. A. Darst, "CryoEM structure of E. coli RNA polymerase elongation complex", by electron microscopy at 4.4 ångström. Only the entry was read for these tables. The book reference is `pdb6alh`.

The entry was loaded from <https://files.rcsb.org/download/> on 2026-12-28.

## Files

- `extract/strands.csv`: 182 atoms. For each letter of the two strands of DNA (chains A and B) and of the message (chain R) there is the phosphorus (P), the carbon of the sugar that holds the base (C1′), and the one nitrogen of the base by which a pair is found (N1 or N3). The last row is the magnesium ion.
- `extract/protein.csv`: one carbon (CA) of every fifth amino acid of the machine, 631 rows, chains G, H, I, J and K.
- `fetch.py` checks the tables and counts the pairs. With a folder it gets the entry again and compares distances.

The magnesium ion is at the origin. The x axis runs along the DNA in front of the machine, away from it. The DNA behind the machine lies on the side of positive y.

## Uncertainty

- The strands were made for the experiment, and the machine stood still on them. The seven letters 7 to 13 of chain A and the first ten letters of the message were not seen. So the picture has a gap there, and not the molecule.
- At 4.4 ångström one sees the way of a strand and not single atoms. The places of the letters rest on what is known of their shape.
- The bubble is counted by the letters of chain B that have no partner in chain A, 14 to 23. A living cell need not have the same number.
