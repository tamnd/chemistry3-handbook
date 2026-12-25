# Citation

- Protein Data Bank, entry 1HEW, "Refinement of an enzyme complex with inhibitor bound at partial occupancy. Hen egg-white lysozyme and tri-N-acetylchitotriose at 1.75 angstroms resolution", J. C. Cheetham, P. J. Artymiuk and D. C. Phillips, entry of 20 January 1992, revision 8 of 30 October 2024, <https://www.rcsb.org/structure/1HEW>. The paper is in the Journal of Molecular Biology 224, 613-628 (1992), <https://doi.org/10.1016/0022-2836(92)90548-X>. The entry was read, and the paper was not. The reference of the book is `cheetham1992`.

## Files

The places are in Å, as the entry gives them. `unit` is the short name of the amino acid, or GlcNAc for a unit of the sugar (NAG in the entry). `place` is its number in the chain of 129, or 1 to 3 for the sugar. `atom` is the name of the atom in the entry.

| File | What it holds |
| --- | --- |
| `extract/lab.csv` | the 40 atoms of the lab: the 15 atoms of the first unit of the sugar, the atom O6 of the other two units, six atoms of the protein that the text names, and the 17 atoms of the protein that lie nearest to the first unit |
| `extract/atoms.csv` | all atoms of the three units of the sugar and of twelve amino acids around them |
| `extract/chain.csv` | the α carbon of each of the 129 amino acids |

The file has no hydrogen, because X-rays of this resolution do not show it. The water is left out.

## Uncertainty

The resolution is 1.75 Å. The entry gives no error for a place. A place in such a structure is good to about 0.2 Å, and this is an estimate of ours. The title of the entry says that the sugar was not in every molecule of the crystal ("partial occupancy"), so its places are less certain than those of the protein. Two of the short distances, 2.40 and 2.41 Å at units 2 and 3, are shorter than a hydrogen bond should be and show it.
