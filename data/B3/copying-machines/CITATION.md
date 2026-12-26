# Citation

Places of atoms from two entries of the Protein Data Bank, turned and shifted, and one length from a third.

- 2FMS: V. K. Batra, W. A. Beard, D. D. Shock, J. M. Krahn, L. C. Pedersen and S. H. Wilson, "Magnesium-induced assembly of a complete DNA polymerase catalytic complex", *Structure* 14, 757 (2006), doi:[10.1016/j.str.2006.01.011](https://doi.org/10.1016/j.str.2006.01.011). Read in parts. The book reference is `batra2006`.
- 3BEP: R. E. Georgescu, S.-S. Kim, O. Yurieva, J. Kuriyan, X.-P. Kong and M. O'Donnell, "Structure of a sliding clamp on DNA", *Cell* 132, 43 (2008), doi:[10.1016/j.cell.2007.11.045](https://doi.org/10.1016/j.cell.2007.11.045). Read in parts. The book reference is `georgescu2008`.
- 1KLN: L. S. Beese, V. Derbyshire and T. A. Steitz, "Structure of DNA polymerase I Klenow fragment bound to duplex DNA", *Science* 260, 352 (1993). Only the entry was read. The book reference is `pdb1kln`.

The three entries were loaded from <https://files.rcsb.org/download/> on 2026-12-27.

## Files

- `extract/pocket.csv`: 66 atoms of the working place of 2FMS, a small enzyme of the human body that mends DNA. They are the last letter of the strand (DC 10), three aspartates (190, 192, 256), the two magnesium ions (339 and 340), the letter that waits (DUP 338), and two waters. The x axis runs from the O3′ of the strand to the first phosphorus of the letter that waits.
- `extract/ring.csv`: 779 atoms of 3BEP, the ring that holds the copying machine of *E. coli* on DNA. They are one carbon (CA) for each amino acid of the chains A and B, and P and C1′ of the DNA, chains C and D. The z axis is the axis of the ring, and the mean of its carbons is at 0.
- `fetch.py` checks the tables. With a folder it gets the three entries again and compares distances.

## Uncertainty

- In 2FMS the letter that waits has a nitrogen where the real one has an oxygen, so that it cannot react. The picture is that of the moment before the step. Resolution 2.0 ångström: a length is good to one or two tenths of an ångström.
- 3BEP has a resolution of 1.92 ångström. The authors give a tilt of 22 degrees for the DNA in the ring. The simple rule in `fetch.py`, a line through the middles of ten pairs, gives 18 degrees. A short thread has no sharp direction.
- The lengths from the middle of the ring are taken to one carbon of each amino acid. Side chains stand farther in and farther out.
- In 1KLN the DNA has its end in the place that cuts. The distance from one place to the other was measured between one carbon of Asp 882 and one of Asp 424.
