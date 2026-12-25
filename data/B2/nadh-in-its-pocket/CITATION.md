# Citation

- Protein Data Bank, entry 1I10, "Human muscle L-lactate dehydrogenase M chain, ternary complex with NADH and oxamate", J. A. Read, V. J. Winter, C. M. Eszes, R. B. Sessions and R. L. Brady, deposited on 30 January 2001, last revision of 9 August 2023, <https://www.rcsb.org/structure/1I10>. The paper is "Structural basis for altered activity of M- and H-isozyme forms of human lactate dehydrogenase", *Proteins* 43, 175-185 (2001). The entry was read, and the paper was not. The reference of the book is `read2001ldh`.

The file came from the European copy of the archive, <https://www.ebi.ac.uk/pdbe/entry-files/download/1i10.cif>, on 2026-12-25.

## Files

The places are in Å, as the entry gives them, for the first of its eight chains (chain A). `unit` is the short name of the amino acid, NADH for the carrier (NAI in the entry), or guest for the small molecule that sits where pyruvate sits in the working enzyme. `place` is the number in the entry, and `atom` is the name of the atom there. The atom C4N is the carbon atom of the ring that gives the hydride.

| File | What it holds |
| --- | --- |
| `extract/pocket.csv` | the 44 atoms of NADH, the 6 atoms of the guest, and nine amino acids around them |
| `extract/chain.csv` | the α carbon of each of the 331 amino acids |

There is no hydrogen in the file, because X-rays of this resolution do not show it. Water and one acetate ion are left out.

## Uncertainty

The resolution is 2.3 Å. The entry gives no error for a place, and 0.3 Å is an estimate of ours. The distance between C4N and the guest is 3.29 Å in chain A, and from 3.10 to 3.52 Å in the eight chains.
