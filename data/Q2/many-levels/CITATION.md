# Citation

- **The energies and the dipole moments** are from the Computational Chemistry Comparison and Benchmark Database (CCCBDB), NIST Standard Reference Database 101, Release 22, May 2022, editor Russell D. Johnson III, <https://cccbdb.nist.gov/>. We asked the pages "energy" and "dipole" for one molecule at a time on 28 December 2026. The people who ran the programs are named there.
- **The reference energies** of the eighteen molecules are from the set W4-11 (Karton, Daon and Martin 2011, <https://doi.org/10.1016/j.cplett.2011.05.007>), as they stand in the collection GMTKN55 (Goerigk and others 2017, <https://doi.org/10.1039/C7CP04913G>).
- **The gap between two shapes of butane**, 0.598 kcal/mol, is from the set ACONF of the same collection.
- **The errors** were computed for Chemistry 3.0 by the program `fetch.py` in this folder.

## What it holds

| File | What it holds |
| --- | --- |
| `extract/energies.csv` | Total energies of eighteen molecules at nine levels, in hartree. The column `structure` says at which structure: "own" is the one that the level found itself |
| `extract/reference.csv` | The energy that takes each molecule apart into atoms, in kcal/mol, from W4-11 |
| `extract/errors.csv` | Fifteen reactions at nine levels: the reference energy and the error, computed minus reference |
| `extract/water-map.csv` | Total energies of water, hydrogen and oxygen by seven methods in seven sets, and the dipole moment of water. The pages have no dipole moment for CCSD(T) |
| `extract/water-rungs.csv` | Total energies of water by HF and MP2 on three rungs of the ladder of Dunning, with and without wide functions. Chapter 3 uses them |
| `extract/neon.csv` | Total energies of two neon atoms side by side and of one neon atom, by eight methods in aug-cc-pVTZ |
| `extract/butane.csv` | Total energies of the anti and the gauche shape of butane at the nine levels |

## How the levels were chosen

The nine levels are the smallest set and three common ones, with one method of each kind. We took those for which the pages have all eighteen molecules. There is one exception: for ethanol the pages have CCSD(T) in cc-pVDZ and cc-pVTZ only at the structure of B3LYP/6-31G*, and we took these two numbers.

## Uncertainty

- The energies are printed with six decimals in hartree, 0.0026 kJ/mol each. They are computed numbers and no measured ones.
- Each level stands at its own structure, so an error in `errors.csv` holds the error of the energy and that of the structure. For methanol the energy of CCSD(T) at the structure of B3LYP/6-31G* is 0.4 kJ/mol higher than at its own in cc-pVTZ, and 0.7 kJ/mol higher in cc-pVDZ. The two numbers for ethanol are too high by about as much.
- The pages have two lines for MP2. We took "MP2", in which the two inner electrons of an oxygen atom are not lifted, and not "MP2=FULL", in which they are. For water in cc-pVQZ the second is 0.030 hartree lower.
- No zero-point energy and no heat is in the numbers. The nuclei hold still, in the reference too.
- For hydrogen in STO-3G the pages have no number under CCSD(T). We took that of CISD, because for two electrons both are the same.
- A database can hold a wrong line. In the table of energies at the structures of other levels, some lines under CCSD(T) hold the energy of HF. Of that table we took the two numbers for ethanol and no others. We looked at the errors of all fifteen reactions at all nine levels. A wrong line of this kind would give an error of several hundred kJ/mol under CCSD(T), and there is none.
- The reference energies of W4-11 are themselves computed. We did not open the paper of 2011 and have the numbers from GMTKN55.
