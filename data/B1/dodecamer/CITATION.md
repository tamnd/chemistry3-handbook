# Citation

The places of 70 atoms in a double helix of DNA with twelve pairs, turned so that the axis of the helix stands upright. B1, Chapter 12, draws the helix from them and measures its pairs, its steps and its two grooves.

H. R. Drew, R. M. Wing, T. Takano, C. Broka, S. Tanaka, K. Itakura and R. E. Dickerson, "Structure of a B-DNA dodecamer: conformation and dynamics", *Proc. Natl. Acad. Sci. USA* 78, 2179 (1981), doi:[10.1073/pnas.78.4.2179](https://doi.org/10.1073/pnas.78.4.2179). We read the entry 1BNA of the Protein Data Bank, <https://files.rcsb.org/view/1BNA.pdb>, on 2026-12-24, and not the paper. The book reference is `drew1981`.

## Files

- `extract/places.csv`: one row for each atom. The columns are the chain (A or B), the number of the unit in the entry, the number of the pair, the letter of the base, the atom, and its place in ångström. The atoms are the phosphorus atom (P) of the 22 units that have one, the first carbon atom of the sugar (C1′) of all 24 units, and the nitrogen atom in the middle of each base pair (N1 of A and G, N3 of C and T).
- `fetch.py` checks the table. With a folder it gets the entry again and compares all distances.

## How the places were turned

The entry gives its places along the edges of the crystal. We looked for the one screw that takes each pair to the next one with the smallest error, from four atoms of each sugar. Its axis is the z axis here. The origin is the point of the axis at the height of pair 1, and the x axis points from the C1′ of chain B to the C1′ of chain A in this pair. A turn and a shift change no distance and no hand.

## Uncertainty

- The entry gives a resolution of 1.90 ångström and an R value of 0.178, and no estimated error for a single atom. Single lengths of the same kind scatter by some tenths of an ångström.
- The axis is a mean. The real helix is slightly bent, so the height and the turn of a single step depend on how the axis was chosen. The mean over the eleven steps depends on it much less.
- It is a short piece in a crystal. In water, and in a long chain, the turn of a step can differ by a degree or two.
