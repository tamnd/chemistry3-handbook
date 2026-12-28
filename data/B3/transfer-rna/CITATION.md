# Citation

The path of one transfer RNA of yeast through space, with its word at one end and the place for its amino acid at the other. B3, Chapter 8, draws it and measures the way between the two ends.

H. Shi and P. B. Moore, "The crystal structure of yeast phenylalanine tRNA at 1.93 Å resolution: A classic structure revisited", *RNA* 6, 1091 (2000), doi:[10.1017/S1355838200000364](https://doi.org/10.1017/S1355838200000364). Entry 1EHZ of the Protein Data Bank, <https://files.rcsb.org/download/1EHZ.cif>, read on 2026-12-27. The book references are `shimoore2000` (abstract read) and `pdb1ehz`.

## Files

- `extract/path.csv`: 80 places. For each of the 76 units the phosphorus atom, `P`. For the units 34, 35 and 36, which read the word of the message, the middle of the ring of six atoms, `ring`. For unit 76 the oxygen atom `O3'`, on which the amino acid sits. `unit` is the letter A, C, G or U from which the unit was made, and `changed` has the name of the entry when a cell changed it later.
- `fetch.py` checks the table. With a folder it gets the entry again and compares the distances.

## How the places were turned

We moved the origin to the middle of the 76 phosphorus atoms and turned the axes along the longest extents, so that the L lies in the plane of x and y. A shift and a turn change no distance and no hand.

## What it does not say

- The molecule in the crystal has no amino acid on it, and no message lies on its word. The way from the word to the place of the amino acid is that of the empty molecule.
- It is one transfer RNA of one species. Others have the same form and other letters.

## Uncertainty

At a resolution of 1.93 ångström the places of single atoms are known to a few tenths of an ångström. The end CCA moves more than the rest. From the three rings to O3′ there are 6.9 to 7.4 nanometres, so the book says "about 7 nanometres".
