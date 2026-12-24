# Citation

The backbone of ubiquitin, a protein with 76 residues. Volume B1, Chapter 4, computes its bond lengths and its angles from it, and Chapter 5 looks at its middle.

S. Vijay-Kumar, C. E. Bugg and W. J. Cook, "Structure of ubiquitin refined at 1.8 Å resolution", *J. Mol. Biol.* 194, 531 (1987), doi:[10.1016/0022-2836(87)90679-6](https://doi.org/10.1016/0022-2836(87)90679-6). We read the entry 1UBQ of the Protein Data Bank, <https://files.rcsb.org/download/1UBQ.pdb>, on 2026-12-24, and not the paper. The reference of the book is `vijaykumar1987`.

| File | What it holds |
| --- | --- |
| `extract/backbone.csv` | the places of the atoms N, CA, C, O and CB of all 76 residues, in ångström, as in the entry. Glycine has no CB |
| `extract/angles.csv` | the angles φ and ψ of the residues 2 to 75, computed from these places and rounded to whole degrees. The first residue has no φ and the last one has no ψ |
| `extract/residues.csv` | for each residue the distance in ångström from the middle of its side chain (for glycine: from CA) to the middle of all atoms, and the mean of the B values of its atoms in Å² |
| `extract/side-chains.csv` | the places of the side chains of the 17 residues that are nearest to the middle, and of aspartate 52, as in the entry |

## Uncertainty

- The entry gives a resolution of 1.80 ångström and an R value of 0.176. It gives no estimated error for the places of the atoms.
- One place that is off by 0.1 ångström turns an angle of the backbone by about 4°. So a single angle is not surer than some degrees, and the whole degrees of the table only save the reader from rounding.
- The program that built the model held the bond lengths near to a table of usual values. The mean lengths of the bonds agree with that table and are no independent measurement of it.
- The hydrogen atoms are not in the entry. Where a figure shows one, the program of the figure has put it at the usual length of the bond.
