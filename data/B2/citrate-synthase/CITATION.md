# Citation

Two entries of the Protein Data Bank: [1CTS](https://www.rcsb.org/structure/1CTS), citrate synthase from the heart of a pig with citrate, in its open shape, and [2CTS](https://www.rcsb.org/structure/2CTS), the same enzyme with citrate and coenzyme A, in its closed shape. S. Remington, G. Wiegand and R. Huber, "Crystallographic refinement and atomic models of two different forms of citrate synthase at 2.7 and 1.7 Å resolution", *Journal of Molecular Biology* **158**, 111-152 (1982). doi:[10.1016/0022-2836(82)90452-1](https://doi.org/10.1016/0022-2836(82)90452-1). The book references are `pdb1cts` and `pdb2cts`.

We read the entries. We did not read the paper.

## What was measured

X-rays went through crystals, and the places of the atoms were computed from the spots. Each entry has one chain of 437 residues. In the crystal and in the cell two such chains stand together, and the second one follows from the symmetry of the crystal. It is not in our files.

## Files

The files are lines of the entries, taken by `fetch.py`. The columns are the entry, the residue and its number, the name of the atom, the element, and x, y, z in angstrom (0.1 nm). The residue CIT is citrate and COA is coenzyme A.

- `extract/chain.csv`: the alpha carbon atom of each residue.
- `extract/pocket.csv`: all atoms of citrate, of coenzyme A, and of the ten residues that have an atom within 4 angstrom of citrate in one of the two entries.

`fetch.py --check` lays the two shapes on each other and computes the numbers that Chapter 7 prints: 2.40 angstrom for all residues, 292 residues with 0.51 angstrom, a turn of 18.6 degrees for the residues 276 to 378, and 12.5 angstrom for the residue that moves furthest, number 311.

## Uncertainty

- The resolution is 2.7 angstrom for the open shape and 1.7 for the closed one. A place in the open shape is known to a few tenths of an angstrom.
- "292 residues" depends on our limit of 1 angstrom, and "touch" depends on our limit of 4 angstrom.
- Both crystals hold citrate, which is a product. In 2CTS the sulfur atom of coenzyme A lies 10.7 angstrom from the citrate. The entries show two shapes and no reaction.
