# Citation

The places of 70 atoms in a double helix of DNA with twelve pairs, in which light has joined two T, turned so that the axis of the helix stands upright. B3, Chapter 5, draws the helix from them and measures how the two T lean on each other.

K. McAteer, Y. Jing, J. Kao, J.-S. Taylor and M. A. Kennedy, "Solution-state structure of a DNA dodecamer duplex containing a *cis-syn* thymine cyclobutane dimer, the major UV photoproduct of DNA", *Journal of Molecular Biology* 282, 1013 (1998), doi:[10.1006/jmbi.1998.2062](https://doi.org/10.1006/jmbi.1998.2062). We read the entry 1TTD of the Protein Data Bank, <https://files.rcsb.org/view/1TTD.pdb>, on 2026-12-27, and not the paper. The book reference is `pdb1ttd`.

## Files

- `extract/places.csv`: one row for each atom. The columns are the chain (A or B), the number of the unit in its strand, the number of the pair, the letter of the base, the atom, and its place in ångström. The atoms are the phosphorus atom (P) of the 22 units that have one, the first carbon atom of the sugar (C1′) of all 24 units, and the six ring atoms of four T: the two of the block (chain A, units 8 and 9) and two sound neighbours (chain B, units 6 and 7). The entry calls the whole block unit 9 of chain A; here its two halves have the numbers 8 and 9.
- `fetch.py` checks the table. With a folder it gets the entry again and compares all distances.

## How the places were turned

We looked for the axis from which the 22 phosphorus atoms have distances that scatter least. It is the z axis here, and chain A runs up. The height 0 is the middle between the lowest and the highest atom. A turn and a shift change no distance and no hand.

## Uncertainty

- The structure was found from distances in water (NMR at 278 K) with a computer model. The entry has one model and gives no error for a single atom.
- The bonds inside the rings of the block are 1.39 ångström long in the entry also where a single bond stands. A real single bond has about 1.5. So we use the tilt of the rings and not these lengths.
- The tilt comes from the four atoms N1, C2, N3 and C4 of each ring. Another choice of atoms changes it by some degrees.
- The axis is a mean. A helix with such a block need not have one straight axis, and we give no number for a bend.
