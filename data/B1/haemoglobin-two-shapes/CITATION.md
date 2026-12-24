# Citation

Three entries of the Protein Data Bank.

- [2DN2](https://www.rcsb.org/structure/2DN2), human haemoglobin without oxygen, and [2DN1](https://www.rcsb.org/structure/2DN1), human haemoglobin with oxygen. S.-Y. Park, T. Yokoyama, N. Shibayama, Y. Shiro and J. R. H. Tame, "1.25 Å resolution crystal structures of human haemoglobin in the oxy, deoxy and carbonmonoxy forms", *Journal of Molecular Biology* **360**, 690-701 (2006). doi:[10.1016/j.jmb.2006.05.036](https://doi.org/10.1016/j.jmb.2006.05.036). The book reference is `park2006`.
- [1MBO](https://www.rcsb.org/structure/1MBO), myoglobin of the sperm whale with oxygen. S. E. V. Phillips, "Structure and refinement of oxymyoglobin at 1.6 Å resolution", *Journal of Molecular Biology* **142**, 531-554 (1980). doi:[10.1016/0022-2836(80)90262-4](https://doi.org/10.1016/0022-2836(80)90262-4). The book reference is `phillips1980`.

We read the entries. We did not read the papers.

## What was measured

X-rays went through crystals, and the places of the atoms were computed from the spots. Haemoglobin has two alpha chains (A and C) and two beta chains (B and D), and each chain holds one haem with an iron atom. The entry 2DN1 has only the chains A and B, because the symmetry of the crystal makes the second half from the first: a point x, y, z goes to y, x, -z. `fetch.py` does this step when it reads the files.

## Files

The files are lines of the entries, taken by `fetch.py`. The columns are the entry, the chain, the residue and its number, the name of the atom, the element, and x, y, z in angstrom (0.1 nm). The residue HEM is the haem and OXY is the oxygen molecule.

- `extract/chains.csv`: the alpha carbon atom of each residue.
- `extract/near-iron.csv`: all atoms of the haems, of the oxygen molecules, and of the side chains and the chain next to them.
- `extract/contacts.csv`: all atoms of residues at the border of the two halves, at the ends of the chains and in the gap between the two beta chains.

## Uncertainty

- The resolution is 1.25 angstrom for haemoglobin and 1.6 angstrom for myoglobin. A place in a quiet part of the molecule is then known to a few hundredths of an angstrom, and one at the end of a chain to a few tenths. No hydrogen atom is seen.
- The four irons of 2DN2 stand 0.31 to 0.39 angstrom out of the plane. This spread is a fair picture of how well such a small distance is known.
- The bond between the two oxygen atoms is 1.23 angstrom in one chain of 2DN1 and 1.41 in the other. The true difference is smaller: the oxygen molecule in the crystal moves, and it sits in more than one place.
- The crystals grew at pH 6.7 (with oxygen) and 6.5 (without), and not at the pH 7.4 of blood. A crystal holds each molecule in one shape. In blood it moves.
- Where an atom has two places in the entry, we took the one with the larger share.
