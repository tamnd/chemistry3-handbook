# Citation

The sulfur bridges of ribonuclease from the pancreas of the cow, and the melting of the protein with one bridge missing. Volume B1, Chapter 5, finds the bridges from the distances and computes what each one is worth.

A. Wlodawer, L. A. Svensson, L. Sjölin and G. L. Gilliland, "Structure of phosphate-free ribonuclease A refined at 1.26 Å", *Biochemistry* 27, 2705 (1988), doi:[10.1021/bi00408a010](https://doi.org/10.1021/bi00408a010). We read the entry 7RSA of the Protein Data Bank, <https://files.rcsb.org/download/7RSA.pdb>, on 2026-12-24, and not the paper. The reference of the book is `wlodawer1988`.

T. A. Klink, K. J. Woycechowsky, K. M. Taylor and R. T. Raines, "Contribution of disulfide bonds to the conformational stability and catalytic activity of ribonuclease A", *Eur. J. Biochem.* 267, 566 (2000), doi:[10.1046/j.1432-1327.2000.01037.x](https://doi.org/10.1046/j.1432-1327.2000.01037.x). We read the paper on 2026-12-24. The reference of the book is `klink2000`.

| File | What it holds |
| --- | --- |
| `extract/atoms.csv` | the places in ångström, as in the entry, of CA and O of all 124 residues, of CB and SG of the eight cysteines, and of the side chains of histidine 12 and histidine 119. Where the entry has two places for an atom, the first one is taken |
| `extract/melting.csv` | the melting temperature and the heat of unfolding from the calorimeter, with their errors, from Table 1 of the paper, in the units of the paper. In each row but the first, two cysteines were replaced by alanine |

## Uncertainty

- The entry gives a resolution of 1.26 ångström and an R value of 0.150. It gives no estimated error for the places of the atoms. The program that built the model held the length of an S-S bond near to its usual value, so the 2.0 ångström of the four bridges are no independent measurement. The gap to the next distance, 7.6 ångström, does not depend on that.
- The errors of the melting data are standard errors that the authors give: 0.1 to 1.0 °C and 0.7 to 3.3 kcal/mol. The two weakest forms begin to open below 15 °C and fit less well to a protein with two states.
- The chapter computes the balance at 25 °C with a heat that does not change with the temperature. For the protein with all four bridges this gives 52 kJ/mol, and with the change of 1.15 kcal/(mol K) that the authors use it gives 42 kJ/mol.
