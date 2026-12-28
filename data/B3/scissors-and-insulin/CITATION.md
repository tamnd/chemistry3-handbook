# Citation

Two small tables of places in space, in ångström. Chapter 11 draws and measures with them.

- The enzyme that cuts GAATTC, on its word: entry 1ERI of the Protein Data Bank, <https://www.rcsb.org/structure/1ERI>, 2.5 Å, read on 2026-12-28. The book reference is `pdb1eri`.
- The insulin of a pig: entry 4INS, <https://www.rcsb.org/structure/4INS>, 1.5 Å, read on 2026-12-28. The paper is E. N. Baker and others, *Philosophical Transactions of the Royal Society of London B* 1988, 319, 369 to 456 (`baker1988`).

Nobody read the two papers for this table. We used the header and the coordinates of the entries.

## Files

- `extract/scissors.csv`: chain, number and name of the unit, atom, and x, y and z. Chain A is one half of the protein with the atom Cα of each amino acid, and chain B one strand of DNA with the atoms P and C1′. Chains C and D are the other halves of both. For amino acid 141 and for the units 6 and 7 of the DNA some atoms more are given, for the three hydrogen bonds.
- `extract/insulin.csv`: the atoms Cα and the sulfur atoms of one molecule, the chains A and B of the entry.
- `fetch.py` checks the tables. With a folder it gets the two files and makes the tables a second time.

## What we did with the numbers

- The entry 1ERI holds one half only. The other half comes from half a turn that the file itself gives (matrix 2 of its remark 350).
- The places are turned and shifted and not changed in another way. In the first table x runs along the DNA and y along the axis of the half turn, from the DNA to the protein. In the second one zero is the middle of the molecule, and x is its longest way.
- Of an atom with two places in the file we took the first one.

## What it does not say

- The first 15 amino acids of the enzyme were not seen in the crystal.
- The DNA in the crystal is a short piece that was made for the purpose, and it is whole: the bond between G and A is still there.
- The insulin of a pig differs from ours in the last amino acid of chain B.

## Uncertainty

At 2.5 Å the place of a single atom is good to some tenths of an ångström, and at 1.5 Å to about a tenth. The distances of the hydrogen bonds are given with two decimals, as they stand in the coordinates, and are not known so well.
