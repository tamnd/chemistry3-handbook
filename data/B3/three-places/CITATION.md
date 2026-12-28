# Citation

Three transfer RNAs and a message in a ribosome, and a count of the atoms near the place of the new bond. B3, Chapter 9, turns the three and draws the count.

Y. S. Polikanov, S. V. Melnikov, D. Söll and T. A. Steitz, "Structural insights into the role of rRNA modifications in protein synthesis and ribosome assembly", *Nature Structural & Molecular Biology* 22, 342 (2015), doi:[10.1038/nsmb.2992](https://doi.org/10.1038/nsmb.2992). Entry 4Y4P of the Protein Data Bank, <https://files.rcsb.org/download/4Y4P.cif.gz>, read on 2026-12-28. The book references are `polikanov2015` (abstract read) and `pdb4y4p`.

## Files

- `extract/places.csv`: places in ångström. For the message and the three transfer RNAs (`part` is `message`, `A`, `P` or `E`) the phosphorus atom `P` of each unit, and the atom `C1'` of each unit of the message and of the units 34 to 36 of a transfer RNA, which read the word. For unit 76 the oxygen `O3'`, on which the load sits. `large` and `small` are every twelfth phosphorus atom of the long RNA chain of the two halves, as a dim outline.
- `extract/shells.csv`: how many atoms of the ribosomal RNA and of the proteins lie in each shell of 5 ångström around the place of the bond. Hydrogen, water, ions, the message and the transfer RNAs are not counted.
- `extract/nearest-proteins.csv`: the eight proteins that come nearest to that place, with the nearest atom of any kind and the nearest atom of a side chain.
- `fetch.py` checks the tables. With a folder it gets the entry again and computes all three tables anew.

## What we did

The entry has two ribosomes, and we used the first one. "The place of the bond" is the point halfway between the two atoms `O3'` of the transfer RNAs in the places A and P, for the crystal has no amino acids on them. We moved the origin to the middle between the words of A and P. The x axis goes along the message from E to A, the y axis from the words to the place of the bond, and the z axis to the front. A shift and a turn change no distance and no hand.

## What it does not say

- It is one ribosome in a crystal, from the bacterium *Thermus thermophilus*. Others have the same plan and other sizes.
- The transfer RNAs carry no amino acids. In the place E there is a second copy of the transfer RNA of the place A, which is not the one that would be there in a cell.
- The count says who stands near. It does not say who does the work.

## Uncertainty

The resolution is 2.5 ångström, so the place of a single atom is known to some tenths of an ångström. The place of the bond is our own choice; if you take one of the two oxygen atoms instead, the distances to the proteins change by up to 3 ångström. The order of the nearest one stays.
