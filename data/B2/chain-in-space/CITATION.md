# Citation

- Protein Data Bank, entry 1HRC, horse heart cytochrome *c*, G. W. Bushnell, G. V. Louie and G. D. Brayer, <https://www.rcsb.org/structure/1HRC>. The paper is in *J. Mol. Biol.* 214, 585-595 (1990). The reference of the book is `bushnell1990`.
- Protein Data Bank, entry 6ZK9, "Peripheral domain of open complex I during turnover", from sheep, D. Kampjut and L. A. Sazanov, <https://www.rcsb.org/structure/6ZK9>. The paper is in *Science* 370 (2020). The reference of the book is `kampjut2020`.
- Protein Data Bank, entry 1V54, "Bovine heart cytochrome c oxidase at the fully oxidized state", T. Tsukihara and others, <https://www.rcsb.org/structure/1V54>. The paper is in *PNAS* 100, 15304-15309 (2003). The reference of the book is `tsukihara2003`.

The entries were read, and the three papers were not. The files came from the European copy of the archive, <https://www.ebi.ac.uk/pdbe/entry-files/download/>, on 2026-12-26.

## Files

The places are in Å, as the entries give them. `unit` is the short name in the entry, `place` its number there, and `atom` the name of the atom.

| File | What it holds |
| --- | --- |
| `extract/cytochrome-c.csv` | the 43 atoms of the haem of 1HRC, and the four amino acids that hold it: cysteine 14 and 17, histidine 18 and methionine 80 |
| `extract/cytochrome-c-chain.csv` | the α carbon of each of its 104 amino acids |
| `extract/clusters.csv` | the flavin rings and the eight clusters of iron and sulfur of 6ZK9 |
| `extract/arm-chain.csv` | the 3480 α carbons of the same arm |
| `extract/metals.csv` | the iron of the two haems of 1V54 and its three copper atoms, for the first of two copies |

There is no hydrogen in these tables.

## Uncertainty

The resolution is 1.9 Å for 1HRC, 2.3 Å for 6ZK9 and 1.8 Å for 1V54. The entries give no error for a place, and 0.3 Å is an estimate of ours. A distance from edge to edge is the shortest one between two atoms of the two groups. For the flavin only the atoms of the three rings and the atoms that sit on them count.
