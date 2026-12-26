# Citation

Places of atoms from two introns with a branch. B3, Chapter 7, draws them and measures the distance of the two magnesium ions.

- A. R. Robart, R. T. Chan, J. K. Peters, K. R. Rajashankar and N. Toor, "Crystal structure of a eukaryotic group II intron lariat", *Nature* 514, 193 (2014), doi:[10.1038/nature13790](https://doi.org/10.1038/nature13790). Entry 4R0D of the Protein Data Bank, <https://files.rcsb.org/download/4R0D.cif>. The book references are `robart2014` (abstract read) and `pdb4r0d`.
- W. P. Galej, M. E. Wilkinson, S. M. Fica, C. Oubridge, A. J. Newman and K. Nagai, "Cryo-EM structure of the spliceosome immediately after branching", *Nature* 537, 197 (2016), doi:[10.1038/nature19316](https://doi.org/10.1038/nature19316). Entry 5LJ3, <https://files.rcsb.org/download/5LJ3.cif>. The book references are `galej2016` and `pdb5lj3`.

Both entries were read on 2026-12-27.

## Files

- `extract/lariat.csv`: from 4R0D, all 631 phosphorus atoms of the intron (chain A) and of the joined exons (chain B), the oxygen atom O2′ of unit 615 that holds the branch, and the two magnesium ions 741 and 742 that stand at the seam.
- `extract/heart.csv`: from 5LJ3, within 40 ångström of the middle of the two magnesium ions, all phosphorus atoms of RNA (chain U is U5, Z is U2, V is U6, E is exon 1, I is the intron) and the first carbon atom (CA) of each amino acid of the protein chains. Then the oxygen atom O2′ of unit 70 of the intron, which holds the branch, and the two ions.
- `fetch.py` checks the tables. With a folder it gets the entries again, compares distances, and measures how near RNA and protein come to the ions.

## How the places were turned

The entries give the places along axes that say nothing to a reader. We moved the origin, to the middle of the phosphorus atoms for 4R0D and to the middle of the two ions for 5LJ3, and turned the axes along the longest extents. A shift and a turn change no distance and no hand.

## Uncertainty

- 4R0D has a resolution of 3.68 ångström and 5LJ3 of 3.80. At this resolution one sees the path of a chain and its bases, but no single atom. The places come from a model that was fitted with the known shapes of the units. A distance between two ions can be wrong by some tenths of an ångström, or more.
- 4R0D has 617 of the 622 units of the intron; five units are missing in two gaps.
- The entry names a brown alga, *Pylaiella littoralis*, as the source of the text. The RNA was made in a glass.
