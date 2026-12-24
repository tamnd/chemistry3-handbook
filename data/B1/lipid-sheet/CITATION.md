# Citation

Twelve lipid molecules out of a computed sheet. Hubert Santuz (Université Paris Diderot), "MD simulation trajectory and related files for POPC bilayer (CHARMM36, Gromacs 4.5)", Zenodo, 2015, [doi:10.5281/zenodo.14066](https://doi.org/10.5281/zenodo.14066). The book reference is `santuz2015`. The file is `POPC_0CHL.gro`, 1,463,134 bytes, read on 2026-12-24.

The source file has 128 molecules of one phospholipid (POPC, with a tail of 16 carbon atoms and one of 18 with a double bond) and the water around them, at one moment of a simulation at 303 K. The box is 6.19 nm by 6.50 nm by 7.68 nm.

## Files

- `extract/twelve.csv`: one row for each of 624 atoms. The columns are the layer, the number of the molecule in the source file, the name of the atom there, and the three places in nanometres. The third one is the direction across the sheet.
- `fetch.py` cuts the twelve molecules out of the source file again, and checks that neighbours in the chains are as far apart as a bond is long.

## Uncertainty

- The places are computed and not measured. The model of the forces is CHARMM36.
- It is one moment. A moment later each atom is at another place.
- The twelve are a choice: a strip in which each layer has six whole molecules. The hydrogen atoms and all the water are left out.
- In the whole file the phosphorus atoms of the two layers are 3.94 nm apart, and one molecule takes 0.63 nm² of the sheet. These two are our own sums.
