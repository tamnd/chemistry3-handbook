# Citation

Calculated for this book on 2026-12-24 with five free programs. PySCF 2.15.1 finds the electrons: Q. Sun and others, *Recent developments in the PySCF program package*, The Journal of Chemical Physics **153**, 024109 (2020), doi:[10.1063/5.0006074](https://doi.org/10.1063/5.0006074); the authors now ask for a newer paper, the book reference `sun2026`. geomeTRIC 1.1.1 (L.-P. Wang and C. Song, The Journal of Chemical Physics **144**, 214108 (2016), doi:[10.1063/1.4952956](https://doi.org/10.1063/1.4952956)) and tblite 0.8.0 find the places of the atoms, dftd4 4.3.1 adds the weak attraction between parts that do not touch, and RDKit 2026.9.3 makes the first places. Nobody else has published these numbers. The program `fetch.py` of this folder makes them again.

The methods:

- GFN2-xTB: C. Bannwarth, S. Ehlert, S. Grimme, Journal of Chemical Theory and Computation **15**, 1652 (2019), doi:[10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176).
- r2SCAN: J. W. Furness and others, The Journal of Physical Chemistry Letters **11**, 8208 (2020), doi:[10.1021/acs.jpclett.0c02405](https://doi.org/10.1021/acs.jpclett.0c02405).
- D4: E. Caldeweyher and others, The Journal of Chemical Physics **150**, 154122 (2019), doi:[10.1063/1.5090222](https://doi.org/10.1063/1.5090222).
- r2SCAN with D4: S. Ehlert and others, The Journal of Chemical Physics **154**, 061101 (2021), doi:[10.1063/5.0041008](https://doi.org/10.1063/5.0041008).

## What the numbers are

- *Energies.* One energy for each molecule at rest, in the gas. The energy is r2SCAN-D4 with the functions def2-TZVP. The places of the atoms have the least energy by r2SCAN with the functions def2-SVP for the three molecules with magnesium and for water, methane and acetone. For the ylide, the ring, the oxide, methanal and ethene they have the least energy by GFN2-xTB. We did not use GFN2-xTB with magnesium, because it bends O-Mg-Br, which is straight. The difference between products and reactants is the depth that two figures of Chapter 4 show. The ylide has three methyl groups on phosphorus. The ylide of the chapter has three rings there, and we did not calculate it.
- *Charges.* One charge for each atom of bromomethane and of methylmagnesium bromide, by the method of `data/O1/charges-o1`: B3LYP with the functions def2-TZVPD, and the point charges at the nuclei that give the calculated potential round the molecule as well as they can. Do not print a single one of them as "the charge of the atom".
- *Places in ether.* The atoms of methylmagnesium bromide with two molecules of dimethyl ether on the metal, by GFN2-xTB.

## Files

| File | What it holds |
| --- | --- |
| `extract/energies.csv` | For each molecule the number of its atoms and its energy in hartrees (1 hartree is 2625.4996 kJ/mol) |
| `extract/places.csv` | The places of the atoms of the same molecules, in angstroms |
| `extract/charges.csv` | For each atom of the two bromides its place in angstroms and its charge in units of the elementary charge |
| `extract/molecules.csv` | For each of the two bromides the number of points, the misfit and the dipole moment of the calculation |
| `extract/ether.csv` | The places of the 24 atoms of the reagent in ether, in angstroms |

## Uncertainty

- The energies are those of molecules at rest. The motion of the atoms at zero temperature, the heat and the entropy are not in them. A reaction that joins two molecules into one loses entropy, so its Gibbs energy goes down by less, by some tens of kJ/mol at room temperature.
- There is no solvent. In ether the metal holds two molecules of the solvent, before and after the reaction, and this changes the depths. We did not calculate by how much. The book says only that both ways go far down.
- One reaction of the table has measured heats: ethene and water to methanal and methane. The measured heats give +6 kJ/mol, and our method gives @@TEST@@ kJ/mol. With other functionals and more functions we got -8 kJ/mol (PBE0 with def2-TZVP) and -2 kJ/mol (r2SCAN with def2-QZVP). So a depth of this data set can be wrong by about 20 kJ/mol, and `fetch.py --check` allows 25.
- Each energy was calculated with one form of the molecule, the one that the first places lead to.
- The text gives the depths to the nearest ten kJ/mol with the word *about*, and nothing in the book depends on them more closely than on their sign and their rough size.
- The misfit of the charges and what they cannot show are described in `data/O1/charges-o1/CITATION.md`.
- The calculation of the place of a flat minimum is not sharp: a second run moves the ether molecules by some hundredths of an angstrom.
