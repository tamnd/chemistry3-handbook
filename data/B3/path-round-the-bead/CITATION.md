# Citation

The way of the DNA round one nucleosome, in nanometres, turned so that the axis of the winding stands upright. B3, Chapter 3, measures the distance of each phosphorus atom from the axis and counts the turns.

C. A. Davey, D. F. Sargent, K. Luger, A. W. Maeder and T. J. Richmond, "Solvent mediated interactions in the structure of the nucleosome core particle at 1.9 Å resolution", *J. Mol. Biol.* 319, 1097 (2002), doi:[10.1016/S0022-2836(02)00386-8](https://doi.org/10.1016/S0022-2836(02)00386-8). We read the summary of the article and the entry 1KX5 of the Protein Data Bank, <https://files.rcsb.org/download/1KX5.pdb>, on 2026-12-27. The book reference is `davey2002`.

## Files

- `extract/phosphorus.csv`: the 292 phosphorus atoms. The columns are the strand (I or J), the number of the letter in the entry (−72 to 73) and the place in nanometres.
- `extract/pairs.csv`: the middle of each of the 147 pairs, numbered from −73 to 73. The middle is the point halfway between N1 of A or G and N3 of C or T.
- `extract/protein.csv`: the first carbon atom next to the acid group (Cα) of each of the 974 amino acids that have a place in the entry, with the chain (A to H), the number and the name.
- `fetch.py` checks the tables. With a folder it gets the entry again and compares the distances.

## How the places were turned

The entry gives its places along the edges of the crystal. We looked for the axis round which the 129 middle pairs, from −64 to 64, lie closest to a screw line with one radius and one pitch. The distance from this line is 0.18 nm (root of the mean square). This axis is the z axis here, and it points along the DNA. The x axis points at pair 0. A turn and a shift change no distance and no hand.

## Uncertainty

- The entry has a resolution of 1.94 ångström. An error for a single atom is not given.
- The axis is a choice. With all 147 pairs instead of 129 the radius changes by about 0.05 nm.
- The histones are those of a frog, the DNA was made for the crystal, and the bead sits in a crystal. A bead in a cell has other letters and moves.
